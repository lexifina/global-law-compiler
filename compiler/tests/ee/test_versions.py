"""Version records for the held Estonian history (pilot P2).

Held evidence only: the read-only clone at /data/lint/ast-inputs/estonia-law.git,
pinned. One build at the held HEAD; the pinned snapshot is the prefix of the
(linear, merge-free) history that ends at PIN. Counts are checked against the
git log text parsed here, not against the module under test.
"""
import os
import re
import subprocess

import pytest
from conftest import HISTORY
from ee_git import versions as V

H = str(HISTORY)
ENV = dict(os.environ, GIT_NO_LAZY_FETCH="1")


def _git(*a):
    return subprocess.run(["git", "-C", H, "-c", "gc.auto=0", "-c", "maintenance.auto=false",
                           *a], capture_output=True, text=True, env=ENV, check=True,
                          timeout=900).stdout


@pytest.fixture(scope="session")
def head():
    cs = V.read_log(H, V.HISTORY_HEAD)
    specs = [f"{c["sha"]}:{o}" for c in cs for st, o, cur in c["files"]
             if st != "D" and V.is_provision(cur)]
    facts = V.blob_facts(H, specs)
    return cs, facts, V.build(cs, facts)


@pytest.fixture(scope="session")
def pin(head):
    cs, facts, _ = head
    n = [c["sha"] for c in cs].index(V.PIN) + 1 if V.PIN in [c["sha"] for c in cs] else None
    if n is None:   # PIN touches no statute path: take every commit that is its ancestor
        anc = set(_git("rev-list", V.PIN).split())
        cs = [c for c in cs if c["sha"] in anc]
    else:
        cs = cs[:n]
    return cs, V.build(cs, facts)


def _shell_count(rev):
    """Provision A/M/D lines in plain git log text for the statute paths."""
    olds = sorted(V.old_paths(H, rev))
    out = _git("log", "--no-renames", "--name-status", "--format=%x40%x40", rev, "--",
               "seadused", "ps", *olds)
    pat = re.compile(r"^[AMD]\t(\S+/)?(para-[^/\t]*\.md|preambul\.md)$")
    return sum(1 for ln in out.split("\n") if pat.match(ln))


def test_linear_history(pin):
    assert _git("rev-list", "--merges", "--count", V.HISTORY_HEAD).strip() == "0"


def test_snapshot_counts(pin):
    cs, T = pin
    got = {k: len(v) for k, v in T.items()}
    assert len(cs) == 5813
    assert got == {"source": 5813, "expression": 10276, "version": 96360, "event": 3446,
                   "publication": 1957, "attribution": 10276, "observation": 103448,
                   "removal": 2619, "quarantine": 9}


@pytest.mark.parametrize("rev,which", [(V.PIN, "pin"), (V.HISTORY_HEAD, "head")])
def test_one_observation_per_dated_change(rev, which, pin, head):
    T = pin[1] if which == "pin" else head[2]
    assert len(T["observation"]) == _shell_count(rev)
    # a layout commit deletes the old path and adds the new one: both map to the
    # same current path, so the change is identified by its history path and kind
    keys = {(o["revision"], o["history_path"], o["change"]) for o in T["observation"]}
    assert len(keys) == len(T["observation"])


def test_every_change_has_its_row(pin):
    _, T = pin
    obs = T["observation"]
    am = [o for o in obs if o["change"] in "AM" and o["record_kind"] != "layout"]
    silent = sum(1 for o in am if o["text_state"] in V.SILENT + ("mixed_marker",))
    prov = sum(1 for v in T["version"] if "#" in v["subject"])
    # every added or changed text gives a status row, except bodies that state none
    assert (prov, silent) == (len(am) - silent, 1943)
    assert len(T["removal"]) == sum(1 for o in obs if o["change"] == "D"
                                    and o["record_kind"] != "layout")
    assert len(T["version"]) - prov == len(T["expression"])   # one act row per (commit, act)


def test_four_times_kept_apart(pin):
    """valid_from comes only from a trailer; recorded_on only from the commit;
    observed_on is the retrieval; no value is derived from another."""
    cs, T = pin
    by = {c["sha"]: c for c in cs}
    for v in T["version"]:
        c = by[v["revision"]]
        assert v["recorded_on"] == c["committed"] and v["recorded_kind"] == "repository_commit"
        assert v["authored_on"] == c["authored"]
        assert v["observed_on"] == V.OBSERVED_ON
        if v["valid_from"] is None:
            assert v["date_basis"] == "none" and v["evidence"] is None
        else:
            key, val = v["evidence"].split(": ", 1)
            assert key in ("Version-valid-from", "In-force") and val == v["valid_from"]
            assert (key, val) in c["trailers"]


def test_missing_effective_date_stays_empty(pin):
    _, T = pin
    empty = [v for v in T["version"] if v["valid_from"] is None]
    assert len(empty) == 81
    assert {v["revision"][:11] for v in empty} == {"e6d72a60157", "e6b73e669c6"}


def test_commit_order_not_date_order(pin):
    cs, _ = pin
    assert [c["order"] for c in cs] == list(range(len(cs)))
    inv = sum(1 for a, b in zip(cs, cs[1:]) if b["committed"] < a["committed"])
    assert inv > 0          # recorded order is kept; dates are not used to sort


def test_version_valid_from_beats_in_force():
    tr = [("In-force", "2002-07-18"), ("Version-valid-from", "2002-06-01")]
    assert V.effective(tr) == ("2002-06-01", "publisher_metadata",
                               "Version-valid-from: 2002-06-01")
    # an unreadable value is not an absent one (FLAG-30103)
    assert V.effective([("In-force", "not a date")]) == (None, "invalid_metadata",
                                                        "In-force: not a date")
    assert V.effective([]) == (None, "none", None)


@pytest.mark.parametrize("cite,out", [
    ("RT I, 24.05.2024, 1", {"journal": "RT I", "year": 2024, "issue": None,
                             "position": "1", "date": "2024-05-24"}),
    ("RT I 2002, 57, 355", {"journal": "RT I", "year": 2002, "issue": "57",
                            "position": "355", "date": None}),
    ("lahend.ee", None),
])
def test_publication_forms(cite, out):
    assert V.parse_rt(cite) == out


def test_published_trailer():
    d, rt = V.published("2002-07-08 (RT I 2002, 57, 355)")
    assert d == "2002-07-08" and V.instrument_of(rt) == "rt:RT_I/2002/57/355"


def _rows(T, cs, sha):
    full = [c["sha"] for c in cs if c["sha"].startswith(sha)]
    assert len(full) == 1
    s = full[0]
    xs = [x for x in T["expression"] if x["revision"] == s]
    ix = {x["expression_id"] for x in xs}
    return (s, xs, [v for v in T["version"] if v["revision"] == s],
            [a for a in T["attribution"] if a["expression"] in ix],
            [o for o in T["observation"] if o["revision"] == s])


def test_case_amendment_rkvs(pin):
    cs, T = pin
    s, xs, vs, at, obs = _rows(T, cs, "6b382b6a0b2")
    assert [x["as_at"] for x in xs] == ["2024-10-01"] and len(vs) == 4
    assert [a["status"] for a in at] == ["stated"] and at[0]["act"] == "rt:RT_I/2024-05-24/1"
    ev = sorted((e["kind"], e["date"]) for e in T["event"] if e["subject"] == at[0]["act"])
    assert ev == [("enacted", "2024-05-07"), ("other", "2024-05-17"),
                  ("published", "2024-05-24")]
    # the publisher sets the commit time to the in-force day, so the two days
    # coincide here; valid_from still comes from the trailer, not the commit
    assert {v["evidence"] for v in vs} == {"In-force: 2024-10-01"}


def test_case_version_valid_from_rahs(pin):
    cs, T = pin
    s, xs, vs, at, obs = _rows(T, cs, "0eba85891d2")
    assert {x["history_kind"] for x in xs} == {"as_enacted"}
    assert {x["as_at"] for x in xs} == {"2002-06-01"}
    act = [v for v in vs if "#" not in v["subject"]]
    prov = [v for v in vs if "#" in v["subject"]]
    # the act's own commencement (In-force) is kept beside the text's start
    assert [(v["valid_from"], v["evidence"]) for v in act] == [("2002-04-06",
                                                               "In-force: 2002-04-06")]
    assert {v["valid_from"] for v in prov} == {"2002-06-01"}
    assert {v["evidence"] for v in prov} == {"Version-valid-from: 2002-06-01"}
    assert len(obs) == 72        # provision files; sisukord.md is not one


def test_case_original_rkvs(pin):
    cs, T = pin
    s, xs, vs, at, obs = _rows(T, cs, "6657614063a")
    assert len(obs) == 86 and xs[0]["history_kind"] == "as_enacted"
    assert {v["valid_from"] for v in vs} == {"2002-07-18"}
    pub = [p for p in T["publication"] if p["subject"] == "rt:RT_I/2002/57/355"]
    assert len(pub) == 1 and pub[0]["date"] == "2002-07-08"


def test_case_same_day_candidates_tubs(pin):
    cs, T = pin
    s, xs, vs, at, obs = _rows(T, cs, "5f6d7df5102")
    assert {a["status"] for a in at} == {"unknown"}
    assert at[0]["act"] is None
    assert at[0]["candidates"] == ["RT I, 02.01.2025, 3", "RT I, 09.01.2025, 1"]


def test_case_correction_inherits(pin):
    """A correction names the record it corrects and keeps that attribution."""
    cs, T = pin
    s, xs, vs, at, obs = _rows(T, cs, "91cb3e78901")
    assert {x["variant"] for x in xs} == {"correction"}
    src = [r for r in T["source"] if r["revision"] == s][0]
    assert src["replaces"].startswith("git:d465f6cb3b19") and \
        src["replacement_kind"] == "correction"
    assert {v["supersedes_record"][:12] for v in vs} == {"d465f6cb3b19"}
    _, _, _, base, _ = _rows(T, cs, "d465f6cb3b19")
    assert at[0]["inherits_from"].startswith("d465f6cb3b19")
    assert (at[0]["status"], at[0]["act"]) == (base[0]["status"], base[0]["act"])


def test_case_post_snapshot_correction(head):
    """After the pin (reported as post-snapshot): record and author times differ."""
    cs, _, T = head
    s, xs, vs, at, obs = _rows(T, cs, "b7f09dfdf45")
    assert {x["variant"] for x in xs} == {"correction"}
    assert {v["supersedes_record"][:11] for v in vs} == {"e6b73e669c6"}
    c = [c for c in cs if c["sha"] == s][0]
    assert c["committed"] != c["authored"]
    assert {v["recorded_on"] for v in vs} == {c["committed"]}


def test_case_post_snapshot_editorial(head):
    cs, _, T = head
    s, xs, vs, at, obs = _rows(T, cs, "28c951a83f0")
    assert {a["status"] for a in at} == {"no_act"}
    assert not any(v["valid_from"] == v["recorded_on"][:10] and v["date_basis"] == "none"
                   for v in vs)


def test_layout_commit_gives_observations_only(pin):
    cs, T = pin
    s, xs, vs, at, obs = _rows(T, cs, "7b224cf6dc7")
    assert xs == [] and vs == [] and len(obs) > 0
    assert {o["record_kind"] for o in obs} == {"layout"}


def test_source_rows_carry_licence(pin):
    _, T = pin
    assert all(r["licence"] and r["origin"] and r["retrieved"] for r in T["source"])


# ---- planted (synthetic) regressions: FLAG-10113, FLAG-10114, FLAG-10115 ----
def _planted(date, **kw):
    path = "ps/para-7.md"
    c = dict(order=0, sha="1" * 40, committed="2026-03-02", authored="2026-03-01",
             subject="PS (RT I, 02.02.2026, 3)", trailers=[("In-force", date)],
             files=[("M", path, path)])
    c.update(kw)
    return c


def test_planted_missing_blob_quarantined():
    T = V.build([_planted("2026-02-28")], {})
    assert not any("#" in v["subject"] for v in T["version"])
    assert [q["reason"] for q in T["quarantine"]] == ["missing_blob"]
    assert len(T["observation"]) == 1 and T["observation"][0]["blob"] is None


@pytest.mark.parametrize("bad", ["2026-02-29", "2025-13-01", "2026-04-31"])
def test_planted_impossible_date(bad):
    assert V.effective([("In-force", bad)])[0] is None
    T = V.build([_planted(bad)], {"1" * 40 + ":ps/para-7.md":
                                  dict(blob="2" * 40, first="# § 7.", repealed=False)})
    assert all(v["valid_from"] is None for v in T["version"])
    assert [q["reason"] for q in T["quarantine"]] == ["invalid_calendar_date"]


def test_planted_impossible_issue_date():
    assert V.parse_rt("RT I, 31.04.2026, 1") is None
    assert V.parse_rt("RT I, 30.04.2026, 1")["date"] == "2026-04-30"
    assert V.published("2026-02-30 (RT I, 30.04.2026, 1)")[0] is None


def test_planted_dual_dates():
    c = _planted("1992-07-03", subject="PS: algtekst (RT 1992, 26, 349)",
                 committed="1992-07-03")
    c["trailers"] += [("Version-valid-from", "2002-06-01"),
                      ("Published", "1992-07-06 (RT 1992, 26, 349)")]
    T = V.build([c], {c["sha"] + ":ps/para-7.md":
                      dict(blob="2" * 40, first="# § 7.", repealed=False)})
    assert [x["as_at"] for x in T["expression"]] == ["2002-06-01"]
    act = [v for v in T["version"] if "#" not in v["subject"]]
    assert act[0]["valid_from"] == "1992-07-03" and act[0]["evidence"] == "In-force: 1992-07-03"
    prov = [v for v in T["version"] if "#" in v["subject"]]
    assert prov[0]["valid_from"] == "2002-06-01"


def test_held_text_states(pin):
    """Held bodies: only [Kehtetu] is a repeal; omission notes, dashes and empty
    bodies are observed and carry no provision status (FLAG-10116, FLAG-10117)."""
    from collections import Counter
    _, T = pin
    n = Counter(o["text_state"] for o in T["observation"])
    assert (n["repealed"], n["omitted_by_publisher"], n["placeholder"], n["empty"],
            n["struck_out"], n["mixed_marker"]) == (3331, 722, 457, 738, 18, 8)
    assert len([q for q in T["quarantine"] if q["reason"] == "mixed_marker"]) == 8
    assert sum(v["assertion"] == "repealed" for v in T["version"]) == 3331


def test_case_held_omitted_and_dash(head):
    _, facts, T = head
    # 84384a53 (the snapshot tree cited in FLAG-10116/7) carries these bodies;
    # the history commit that wrote them is 1f06d0111b9 (2011-01-01, editorial)
    om = [o for o in T["observation"] if o["revision"].startswith("1f06d0111b9")
          and o["path"].endswith(("rkvs/para-085.md", "rkvs/para-079.md"))]
    assert {o["path"].rsplit("/", 1)[-1]: o["text_state"] for o in om} == \
        {"para-085.md": "omitted_by_publisher", "para-079.md": "placeholder"}
    assert not [v for v in T["version"] if v["revision"].startswith("1f06d0111b9")
                and v["subject"].endswith(("#par:85", "#par:79"))]


@pytest.mark.parametrize("body,state", [("[Käesolevast tekstist välja jäetud.]",
                                         "omitted_by_publisher"), ("–", "placeholder"),
                                        ("[Kehtetu - RT I 2004, 1, 1 - jõust. 01.01.2004]",
                                         "repealed"), ("", "empty"),
                                        ("(1) Tekst.", "text")])
def test_planted_text_state(body, state):
    assert V.text_state(body) == state


# FLAG-10118: held omission variants (sha prefix, path) and the state each must get
HELD_VARIANTS = [("ad9695f1", "aosrs/para-25-26.md", "omitted_by_publisher"),
                 ("3be1a5a3", "rvms/para-10-12.md", "omitted_by_publisher"),
                 ("4e39b2d3", "tsmsrs/para-12-99.md", "omitted_by_publisher"),
                 ("fbafd72f", "epvs/para-79-92.md", "mixed_marker"),
                 ("13fb37e8", "hasms/para-105.md", "omitted_by_publisher")]


@pytest.mark.parametrize("sha,path,state", HELD_VARIANTS)
def test_case_held_omission_variants(head, sha, path, state):
    cs, facts, T = head
    obs = [o for o in T["observation"] if o["revision"].startswith(sha)
           and o["path"].endswith("/" + path)]
    assert obs and {o["text_state"] for o in obs} == {state}
    assert all(o["notes"] for o in obs)          # the raw note lines are kept
    rows = [v for v in T["version"] if v["revision"] == obs[0]["revision"]
            and v["subject"].split("#")[0] == V.act_address(obs[0]["act"])
            and "#" in v["subject"]]
    keys = {v["subject"].split("#", 1)[1] for v in rows}
    lab = path.split("/")[1][5:-3].lstrip("0").split("-")[0]
    assert not any(k.split(":", 1)[1].split("..")[0] == lab for k in keys)
    if state == "mixed_marker":
        assert [q for q in T["quarantine"] if q["revision"] == obs[0]["revision"]
                and q["path"].endswith(path) and q["reason"] == "mixed_marker"]


@pytest.mark.parametrize("body,state", [
    ("[Käesolevas tekstist välja jäetud.]", "omitted_by_publisher"),
    ("[Käesolevasttekstistväljajäetud]", "omitted_by_publisher"),
    ("[Käesolevast tekstist välja jäetud] (õ) 8.03.2006 16:30", "omitted_by_publisher"),
    ("[Käeolevast tekstist välja jäetud]", "omitted_by_publisher"),
    ("91;Käesolevast tekstist välja jäetud.93;", "omitted_by_publisher"),
    ("§-d 94--97.[Käesolevast tekstist välja jäetud]", "omitted_by_publisher"),
    ("[Välja jäetud – RT I 2001, 58, 352]", "struck_out"),
    ("[Käesolevast tekstist välja jäetud]\n\n28. Seaduse jõustumine\nKäesolev seadus.",
     "mixed_marker"),
    ("(1) Tekst.\n(2) [Käesolevast tekstist välja jäetud]", "text"),
    ("Tekst.\n§-d 35--36\n[Käesolevast tekstist välja jäetud]", "text"),
    ("- 1) [Kehtetu]\n- 2) tekst;", "text")])
def test_planted_omission_variants(body, state):
    assert V.text_state(body) == state


def test_planted_mixed_keeps_lines(monkeypatch):
    from types import SimpleNamespace
    data = "# § 7.\n\n[Käesolevast tekstist välja jäetud]\nLisatud tekst.\n".encode()
    pay = b"a" * 40 + b" blob " + str(len(data)).encode() + b"\n" + data + b"\n"
    monkeypatch.setattr(V.subprocess, "run", lambda *a, **k: SimpleNamespace(stdout=pay))
    fx = V.blob_facts("fixture", ["x:ps/para-7.md"])["x:ps/para-7.md"]
    assert fx["state"] == "mixed_marker"
    assert fx["notes"] == ["[Käesolevast tekstist välja jäetud]"]


# FLAG-30102 / FLAG-30103 (planted, both record orders)
def _rec(i, kind_subject, extra):
    return dict(sha=str(i) * 40, subject=kind_subject, trailers=extra, committed="2020-01-0%d" % i,
                authored="2020-01-0%d" % i, order=i, files=[("A", "ps/para-7.md", "ps/para-7.md")])


_FX = {"1" * 40 + ":ps/para-7.md": dict(blob="a" * 40, first="# § 7.", repealed=False)}


@pytest.mark.parametrize("vvf", [[("Version-valid-from", "2021-02-29")],
                                 [("Version-valid-from", "2021-02-28"),
                                  ("Version-valid-from", "2021-03-01")],
                                 [("Version-valid-from", "2021-03-01"),
                                  ("Version-valid-from", "2021-02-28")]])
def test_planted_unreadable_text_start_keeps_commencement(vvf):
    tr = [("In-force", "1990-01-01")] + vvf
    T = V.build([_rec(1, "Seadus: algtekst (RT I 1990, 1, 1)", tr)], _FX)
    act = [v for v in T["version"] if "#" not in v["subject"]]
    prov = [v for v in T["version"] if "#" in v["subject"]]
    assert [v["valid_from"] for v in act] == ["1990-01-01"]          # own support
    assert prov and all(v["valid_from"] is None for v in prov)       # text start unknown
    assert all(x["as_at"] is None for x in T["expression"])
    assert {q["reason"] for q in T["quarantine"]} & {"invalid_calendar_date",
                                                      "conflicting_dates"}


def test_planted_publication_union_and_contest():
    a = _rec(1, "Muutmine (RT I 2002, 102, 600)", [("Adopted", "2002-11-20")])
    b = _rec(2, "Muutmine (RT I 2002, 102, 600)",
             [("Published", "2002-12-16 (RT I 2002, 102, 600)"), ("Adopted", "2002-11-21")])
    for order in ([a, b], [b, a]):
        T = V.build(order, _FX)
        pub = [p for p in T["publication"] if p["subject"] == "rt:RT_I/2002/102/600"]
        assert len(pub) == 1 and pub[0]["date"] == "2002-12-16"
        en = sorted((e["date"], e["status"]) for e in T["event"] if e["kind"] == "enacted")
        assert en == [("2002-11-20", "contested"), ("2002-11-21", "contested")]
        assert [q["reason"] for q in T["quarantine"] if q.get("subject")] == [
            "contested_enacted_date"]


@pytest.mark.parametrize("value,ok", [("2024-02-29", True), ("2026-02-29", False), ("2026-04-31", False),
                                      ("2026-12-15", True), (20240229, False), (None, False), (b"2024-02-29", False),
                                      ("", False), ("2024-2-29", False), (" 2024-02-29", False)])
def test_calendar_ok_type_guard(value, ok):
    """Coach 21:42Z: a leap day exists only in a leap year; a non-string is rejected without an exception."""
    assert V.calendar_ok(value) is ok


def test_case_same_day_double_observations_kept_apart(pin, head):
    """Two records on one day for one path stay two observations and two version
    claims, each with its own attribution; none is collapsed or selected."""
    cs, T = pin
    for path, key in (("seadused/oos/para-018.md", "par:18"), ("seadused/oos/para-028.md", "par:28")):
        a, b = _rows(T, cs, "2b346ee294f"), _rows(T, cs, "615440a1722")
        oa = [o for o in a[4] if o["path"] == path]
        ob = [o for o in b[4] if o["path"] == path]
        assert len(oa) == len(ob) == 1 and oa[0]["blob"] != ob[0]["blob"]
        va = [v for v in a[2] if v["subject"] == "leg:ee/seadused/oos#" + key]
        vb = [v for v in b[2] if v["subject"] == "leg:ee/seadused/oos#" + key]
        assert [v["valid_from"] for v in va + vb] == ["2004-09-01", "2004-09-01"]
        assert {a[3][0]["act"], b[3][0]["act"]} == {"rt:RT_I/2003/78/526", "rt:RT_I/2004/41/275"}
    cs, _, T = head
    am = _rows(T, cs, "acbca8a6ad5")
    co = _rows(T, cs, "e6b73e669c6")
    p = "seadused/svps/para-001.md"
    assert [o["change"] for o in am[4] if o["path"] == p] == ["M"]
    assert [o["change"] for o in co[4] if o["path"] == p] == ["M"]
    assert {x["variant"] for x in co[1]} == {"correction"}
    assert [v["valid_from"] for v in am[2] if v["subject"] == "leg:ee/seadused/svps#par:1"] == ["2024-01-01"]
