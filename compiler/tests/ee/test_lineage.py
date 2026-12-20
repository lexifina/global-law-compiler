"""Provision lineage for the held Estonian history (pilot P2, AST table 10).

Held cases come from the pinned clone and were read by hand (fixture
lineage_hand.tsv lists 131 of them with the reason: 67 file events and 64
carried-sentence splits and merges; see fixtures/README.md). Planted cases are synthetic
commits, marked planted, and are scored apart from held cases. Unknown lineage
is never re-attached: a silent body ("[Käesolevast tekstist välja jäetud.]",
"[Kehtetu]", "–") is no identity evidence.
"""
import csv
import pathlib

import pytest
from conftest import HISTORY
from ee_git import versions as V, lineage as LN

H = str(HISTORY)
FIX = pathlib.Path(__file__).parent / "fixtures" / "lineage_hand.tsv"


@pytest.fixture(scope="session")
def lin():
    commits = V.read_log(H, V.PIN)
    return commits, LN.run(H, commits)


def _find(rows, act, rev, frm, to):
    tail = lambda p: p and p.rsplit("/", 1)[-1]
    return [r for r in rows if r["act"] == act and r["revision"].startswith(rev)
            and tail(r["from_path"]) == (frm or None) and tail(r["to_path"]) == (to or None)]


def test_every_path_event_has_a_row(lin):
    commits, rows = lin
    cov = {(r["revision"], p) for r in rows for p in (r["from_path"], r["to_path"]) if p}
    ev = [(c["sha"], cur) for c in commits for st, o, cur in c["files"] if V.is_provision(cur)]
    assert len(ev) == 103448
    assert [e for e in ev if e not in cov] == []


def test_relations_and_fields(lin):
    _, rows = lin
    for r in rows:
        assert r["relation"] in LN.RELATIONS
        assert r["source"] in ("repository_record", "text_comparison")
        assert r["confidence"] in ("high", "medium", "low")
        assert r["planted"] is False
        assert r["recorded_on"] and r["revision"]
        if r["relation"] == "unknown":
            assert r["confidence"] == "low"
        if r["relation"] in ("renumbered_from", "split_from", "merged_into"):
            assert r["from_path"] and r["to_path"]


def test_silent_bodies_never_attach(lin):
    """A renumbering, split or merge asserted (not candidate) needs readable text."""
    _, rows = lin
    asserted = [r for r in rows if r["relation"] in ("renumbered_from", "split_from",
                                                      "merged_into")]
    assert all(r["source"] == "text_comparison" for r in asserted)
    assert len([r for r in asserted if r["relation"] == "renumbered_from"]) == 1


def _hand():
    with open(FIX, encoding="utf-8") as f:
        return [r for r in csv.DictReader(f, delimiter="\t")]


@pytest.mark.parametrize("case", _hand(), ids=lambda c: f'{c["act"]}-{c["revision"]}-{c["to_path"] or c["from_path"]}')
def test_hand_found(lin, case):
    _, rows = lin
    got = _find(rows, case["act"], case["revision"], case["from_path"], case["to_path"])
    assert len(got) == 1, (case, len(got))
    assert got[0]["relation"] == case["relation"]
    assert (got[0]["candidate"] or "") == case["candidate"]


def test_hand_fixture_size():
    rows = _hand()
    assert len(rows) >= 50
    assert len({(r["act"], r["revision"], r["from_path"], r["to_path"]) for r in rows}) == len(rows)


# ---- planted (synthetic) cases: kept apart from held cases, rows marked planted ----
_BODY = "\n".join(f"({i}) Lõige number {i} käesoleva paragrahvi sisuga, mis on piisavalt pikk."
                  for i in range(1, 7))
_OMIT = "[Käesolevast tekstist välja jäetud.]"


def _pc(i, files):
    return {"order": i, "sha": f"{i:040x}", "parents": [], "authored": "2020-01-01T00:00:00Z",
            "committed": "2020-01-01T00:00:00Z", "subject": "X (RT I, 01.01.2020, 1)",
            "body": "", "trailers": [("Version-valid-from", "2020-01-01")], "files": files}


def _planted(steps):
    """steps: list of {path: text or None (deleted)}; returns planted rows."""
    commits, cf, have = [], {}, set()
    for i, st in enumerate(steps):
        files = []
        for p, t in st.items():
            cur = f"seadused/x/{p}"
            if t is None:
                files.append(("D", cur, cur)); have.discard(cur)
            else:
                files.append(("M" if cur in have else "A", cur, cur)); have.add(cur)
                cf[f"{i:040x}:{cur}"] = LN.content(t)
        commits.append(_pc(i, files))
    return LN.build(commits, cf, planted=True)


def _rel(rows, i):
    return sorted((r["relation"], r["candidate"], (r["from_path"] or "").split("/")[-1],
                   (r["to_path"] or "").split("/")[-1]) for r in rows if r["order"] == i)


def test_planted_renumber_with_text():
    rows = _planted([{"para-005.md": "# § 5. Pealkiri\n\n" + _BODY},
                     {"para-005.md": None, "para-007.md": "# § 7. Pealkiri\n\n" + _BODY}])
    assert _rel(rows, 1) == [("renumbered_from", None, "para-005.md", "para-007.md")]
    assert all(r["planted"] for r in rows)


def test_planted_split_with_text():
    lines = _BODY.split("\n")
    rows = _planted([{"para-005.md": "# § 5. P\n\n" + _BODY},
                     {"para-005.md": None,
                      "para-005b1.md": "# § 5¹. P\n\n" + "\n".join(lines[:3]),
                      "para-005b2.md": "# § 5². P\n\n" + "\n".join(lines[3:])}])
    assert [x[0] for x in _rel(rows, 1)] == ["split_from", "split_from"]


def test_planted_merge_with_text():
    lines = _BODY.split("\n")
    rows = _planted([{"para-005.md": "# § 5. P\n\n" + "\n".join(lines[:3]),
                      "para-006.md": "# § 6. P\n\n" + "\n".join(lines[3:])},
                     {"para-005.md": None, "para-006.md": None,
                      "para-005b1.md": "# § 5¹. P\n\n" + _BODY}])
    assert [x[0] for x in _rel(rows, 1)] == ["merged_into", "merged_into"]


def test_planted_silent_range_split_is_unknown():
    rows = _planted([{"para-51-53.md": "# § 51–53.\n\n" + _OMIT},
                     {"para-51-53.md": None, "para-051.md": "# § 51.\n\n" + _OMIT,
                      "para-053.md": "# § 53.\n\n" + _OMIT}])
    assert _rel(rows, 1) == [("unknown", "split_from", "para-51-53.md", "para-051.md"),
                             ("unknown", "split_from", "para-51-53.md", "para-053.md")]


def test_planted_silent_renumber_is_unknown():
    rows = _planted([{"para-064.md": "# § 64.\n\n" + _OMIT},
                     {"para-064.md": None, "para-067.md": "# § 67.\n\n" + _OMIT}])
    assert _rel(rows, 1) == [("unknown", "renumbered_from", "para-064.md", "para-067.md")]


def test_planted_repealed_bodies_are_no_evidence():
    rows = _planted([{"para-010.md": "# § 10.\n\n[Kehtetu]"},
                     {"para-010.md": None, "para-020.md": "# § 20.\n\n[Kehtetu]"}])
    assert _rel(rows, 1) == [("unknown", "renumbered_from", "para-010.md", "para-020.md")]
    rows = _planted([{"para-010.md": "# § 10.\n\n[Kehtetu]", "para-011.md": "# § 11.\n\n[Kehtetu]"},
                     {"para-010.md": None, "para-011.md": None, "para-020.md": "# § 20.\n\n[Kehtetu]"}])
    assert sorted(x[0] for x in _rel(rows, 1)) == ["gone", "gone", "new"]


def test_planted_unrelated_texts_stay_gone_and_new():
    rows = _planted([{"para-005.md": "# § 5. P\n\n" + _BODY},
                     {"para-005.md": None, "para-090.md": "# § 90. Q\n\nMuu sisu täiesti."}])
    assert _rel(rows, 1) == [("gone", None, "para-005.md", ""), ("new", None, "", "para-090.md")]


def test_planted_same_label_new_file_name():
    rows = _planted([{"para-034.md": "# § 35.\n\n" + _OMIT},
                     {"para-034.md": None, "para-035.md": "# § 35.\n\n" + _OMIT}])
    assert _rel(rows, 1) == [("same", None, "para-034.md", "para-035.md")]


def test_planted_text_changed_in_place():
    rows = _planted([{"para-005.md": "# § 5. P\n\n" + _BODY},
                     {"para-005.md": "# § 5. P\n\n" + _BODY + "\n(7) Uus lõige."}])
    assert _rel(rows, 1) == [("text_changed", None, "para-005.md", "para-005.md")]


def test_hand_fixture_counts():
    """Documented in fixtures/README.md: tax kept out of the fresh n; splits and
    merges only from carried sentences (pass 2); candidate evidence apart."""
    from collections import Counter
    rows = _hand()
    tax = [r for r in rows if r["tax"] == "1"]
    fresh = [r for r in rows if r["tax"] != "1"]
    assert (len(rows), len(tax), len(fresh)) == (131, 5, 126)
    rel = Counter(r["relation"] for r in rows)
    assert rel["unknown"] == 47 and sum(r["relation"] == "unknown" for r in tax) == 4
    assert rel["same"] == 11
    assert rel["renumbered_from"] == 1
    assert (rel["split_from"], rel["merged_into"]) == (44, 20)
    assert all(r["candidate"] == "" for r in rows if r["relation"] in ("split_from", "merged_into"))


# pairs read by hand and rejected as a split or merge (README, pass 2)
_REJECTED = [
    ("hasms", "1a3bc8ef29f", "para-017.md", "para-033b1.md"),
    ("aes", "a41c8171fdb", "para-148.md", "para-525b1.md"),
    ("aes", "a41c8171fdb", "para-223.md", "para-525b1.md"),
    ("relvs", "402807f2ad9", "para-062b2.md", "para-062b7.md"),
    ("relvs", "402807f2ad9", "para-062b2.md", "para-062b8.md"),
    ("rls", "212f0cd1081", "para-327.md", "para-138b1.md"),
    ("rls", "212f0cd1081", "para-327.md", "para-346b1.md"),
    ("ms", "8404edbe214", "para-082.md", "preambul.md"),
    ("gmovs", "114e3513302", "para-033.md", "para-033b1.md"),
    ("paks", "e770cef8f23", "para-027.md", "para-029b1.md"),
    ("paks", "e770cef8f23", "para-031.md", "para-029b1.md"),
    ("vpts", "ad262706614", "para-237b41.md", "para-237b51.md"),
    ("vpts", "ad262706614", "para-237b43.md", "para-237b51.md"),
    ("ls", "352b4af2f59", "para-243.md", "para-243b1.md"),
    ("ls", "352b4af2f59", "para-261b1.md", "para-243b1.md"),
    ("vpts", "acd7e920146", "para-237b23.md", "para-237b36.md"),
    ("vpts", "acd7e920146", "para-237b23.md", "para-237b37.md"),
    ("vpts", "acd7e920146", "para-237b23.md", "para-237b40.md"),
    ("vpts", "acd7e920146", "para-237b23.md", "para-237b42.md"),
    ("fels", "5a378fca2ee", "para-093.md", "para-094b1.md"),
    ("fels", "5a378fca2ee", "para-093.md", "para-094b2.md"),
    ("fels", "5a378fca2ee", "para-093.md", "para-094b3.md"),
    ("aoks", "538ca3bd054", "para-238.md", "para-238b1.md"),
    ("aoks", "538ca3bd054", "para-244.md", "para-238b1.md"),
    ("aoks", "538ca3bd054", "para-244b1.md", "para-238b1.md"),
]


def test_rejected_pairs_get_no_split_or_merge(lin):
    _, rows = lin
    assert len(set(_REJECTED)) == 25
    for k in _REJECTED:
        got = [r for r in _find(rows, *k) if r["relation"] in ("split_from", "merged_into")]
        assert got == [], k


def test_carried_rows_at_pin(lin):
    _, rows = lin
    from collections import Counter
    c = Counter(r["relation"] for r in rows if (r["note"] or "").endswith("sentences carried"))
    assert (c["split_from"], c["merged_into"]) == (95, 25)


# ---- planted carried-sentence cases (pass 2: sentences that leave a section) ----
def _s(n):
    return f"Lause {n} sisaldab ainulaadset teksti selle paragrahvi jaoks ning on piisavalt pikk lugemiseks."


def _sec(num, names, extra=""):
    return f"# § {num}. P\n\n" + "\n".join(f"({i}) {_s(n)}" for i, n in enumerate(names, 1)) + extra


def _carried(rows, i):
    return [x for x in _rel(rows, i) if x[0] in ("split_from", "merged_into")]


def test_planted_split_from_live_source():
    rows = _planted([{"para-005.md": _sec(5, "ABCD")},
                     {"para-005.md": _sec(5, "AB"), "para-005b1.md": _sec("5¹", "CD")}])
    assert _carried(rows, 1) == [("split_from", None, "para-005.md", "para-005b1.md")]
    r = [r for r in rows if r["order"] == 1 and r["relation"] == "split_from"][0]
    assert (r["source"], r["confidence"], r["note"]) == ("text_comparison", "medium",
                                                         "2 sentences carried")


def test_planted_merge_into_existing_that_keeps_its_text():
    rows = _planted([{"para-005.md": _sec(5, "AB"), "para-006.md": _sec(6, "CD")},
                     {"para-005.md": "# § 5.\n\n[Kehtetu]", "para-006.md": _sec(6, "CDAB")}])
    assert _carried(rows, 1) == [("merged_into", None, "para-005.md", "para-006.md")]


def test_planted_shift_into_existing_that_loses_its_text_is_no_merge():
    rows = _planted([{"para-005.md": _sec(5, "AB"), "para-006.md": _sec(6, "CD")},
                     {"para-005.md": "# § 5.\n\n[Kehtetu]", "para-006.md": _sec(6, "AB")}])
    assert _carried(rows, 1) == []


def test_planted_embedded_heading_is_no_claim():
    rows = _planted([{"para-005.md": _sec(5, "AB"), "para-006.md": _sec(6, "CD")},
                     {"para-005.md": "# § 5.\n\n[Kehtetu]",
                      "para-006.md": _sec(6, "CD", "\n\n§ 5. Teine pealkiri\n\n(1) " + _s("A")
                                      + "\n(2) " + _s("B"))}])
    assert _carried(rows, 1) == []


def test_planted_shared_wording_is_no_claim():
    rows = _planted([{"para-005.md": _sec(5, "AX"), "para-006.md": _sec(6, "XC"),
                      "para-007.md": _sec(7, "XD")},
                     {"para-005.md": _sec(5, "A"), "para-008.md": _sec(8, "XE")}])
    assert _carried(rows, 1) == []


def test_planted_short_carry_is_no_claim():
    short = lambda n: f"Lühike lause {n} on siin kirjas ja see on lõpp."
    body = lambda ns: "\n".join(f"({i}) {short(n)}" for i, n in enumerate(ns, 1))
    rows = _planted([{"para-005.md": _sec(5, "AB", "\n(3) " + _s("C").replace("Lause", "Muu"))},
                     {"para-005.md": _sec(5, "AB"), "para-005b1.md": "# § 5¹. P\n\n"
                      + "(1) " + _s("C").replace("Lause", "Muu")[:58] + "."}])
    assert _carried(rows, 1) == []
    rows = _planted([{"para-005.md": _sec(5, "AB", "\n" + body("CDE"))},
                     {"para-005.md": _sec(5, "AB"), "para-005b1.md": "# § 5¹. P\n\n" + body("CDE")}])
    assert _carried(rows, 1) == []          # 3 x 45 characters, none of 60


def test_planted_same_sentences_into_two_sections_is_no_claim():
    rows = _planted([{"para-005.md": _sec(5, "ABCD")},
                     {"para-005.md": _sec(5, "AB"), "para-005b1.md": _sec("5¹", "CD"),
                      "para-005b2.md": _sec("5²", "CD")}])
    assert _carried(rows, 1) == []


def test_planted_two_live_sources_into_one_new_section_is_no_claim():
    rows = _planted([{"para-005.md": _sec(5, "ABC"), "para-006.md": _sec(6, "DEF")},
                     {"para-005.md": _sec(5, "AB"), "para-006.md": _sec(6, "DE"),
                      "para-005b1.md": _sec("5¹", "CF")}])
    assert _carried(rows, 1) == []
