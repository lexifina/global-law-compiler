"""FLAG-60111 part 2 (K06): decision citations checked against the held decisions of the citing court."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "compiler" / "tests"))
sys.path.insert(0, str(ROOT / "compiler" / "frontends"))
from p6courts import holdings, run  # noqa: E402


def _head(docket):
    return ("BUNDESVERWALTUNGSGERICHT\n\nBESCHLUSS\n\nBVerwG " + docket + "\n\nIn dem Verfahren\n\n"
            "    wird die Beschwerde zurückgewiesen.\n\n                 Gründe:\n\n")


TXT = {
    "d1": _head("6 C 3.96") + "1   Nach dem Beschluss vom 2. Mai 1997 - BVerwG 7 C 1.97 - ist die Klage zulässig.\n\n"
                              "2   Wie der Senat (BVerwG 6 C 3.96) ausgeführt hat.\n",
    "d2": _head("7 C 1.97") + "1   Im Urteil vom 3. Mai 1996 - BVerwG 6 C 3.96 - und 8 C 9.98 ist entschieden.\n\n"
                              "2   Siehe BVerfG 1 BvR 2435/18 und 16 C 3.96.\n",
}
DOCKET = {"d1": "6 C 3.96", "d2": "7 C 1.97", "d3": "8 C 9.98"}


def _row(k):
    return dict(decision_id=k, file=k + ".txt", decision_type="B", date="2020-01-02", official_identifier="",
                official_url="https://example.invalid/" + k, source="fixture", case_number=DOCKET[k],
                court_id="", level="", language="")


def _build(tmp_path, monkeypatch, table=None):
    record = run.record

    def fixture_record(court, row):
        rec = record(court, row)
        if not (rec.get("commit") or rec.get("release")):
            rec["release"] = "synthetic-fixture-v1"
        return rec
    monkeypatch.setattr(run, "record", fixture_record)
    hd = tmp_path / "de-bverwg"
    hd.mkdir()
    for k, t in TXT.items():
        (hd / (k + ".txt")).write_text(t, encoding="utf-8")
    if table is not None:
        with open(hd / "decisions.csv", "w", encoding="utf-8", newline="") as fh:
            import csv
            w = csv.DictWriter(fh, fieldnames=list(_row("d1")))
            w.writeheader()
            for r in table:
                w.writerow(r)
    d = tmp_path / "s00"
    outcome, checks = run.build_shard([("de-bverwg", str(hd), _row("d1")), ("de-bverwg", str(hd), _row("d2"))],
                                      "test", str(d))
    return d, outcome, checks


def _refs(d):
    from glcv.bundle import Bundle
    b = Bundle.load(str(d))
    tree = {n["node_key"]: n["tree_id"] for n in b.tables["node"]}
    dec = {x["tree_id"]: x["decision_id"] for x in b.tables["decision"]}
    return b, {(dec[tree[r["from_key"]]], b.blobs[r["span"][0]][r["span"][1]:r["span"][2]].decode()): r
               for r in b.tables["reference"] if r.get("cited_as")}


def _get(refs, src, sub):
    got = [v for (s, k), v in refs.items() if s == src and (k == sub or k.endswith(" " + sub))]
    assert len(got) == 1, (src, sub, sorted(refs))
    return got[0]


def test_official_ids_proved(tmp_path, monkeypatch):
    d, _, _ = _build(tmp_path, monkeypatch)
    b, _ = _refs(d)
    ids = {x["decision_id"]: x["official_ids"] for x in b.tables["decision"]}
    assert ids == {"de-bverwg/d1": [["docket", "6 C 3.96"]], "de-bverwg/d2": [["docket", "7 C 1.97"]]}


def test_same_shard_resolves_and_checks_pass(tmp_path, monkeypatch):
    d, outcome, checks = _build(tmp_path, monkeypatch, table=[_row(k) for k in DOCKET])
    b, refs = _refs(d)
    a = _get(refs, "de-bverwg/d1", "7 C 1.97")
    assert (a["resolution"], a.get("target_decision")) == ("resolved", "de-bverwg/d2")
    c = _get(refs, "de-bverwg/d2", "6 C 3.96")
    assert (c["resolution"], c.get("target_decision")) == ("resolved", "de-bverwg/d1")
    assert all(ok for _, _, ok in checks.values()), {k: v for k, v in checks.items() if not v[2]}
    assert any(k.startswith("K06") for k in checks)
    import json
    m = json.load(open(d / "manifest.json"))
    assert m["holdings"]["resolved"] == 2 and m["holdings"]["own_id"] == 3


def test_own_id_never_resolved(tmp_path, monkeypatch):
    d, _, _ = _build(tmp_path, monkeypatch)
    _, refs = _refs(d)
    own = _get(refs, "de-bverwg/d1", "6 C 3.96")
    assert own["resolution"] == "ambiguous" and "own identifier" in own["explanation"]
    assert not own.get("target_decision")


def test_catalogue_only_named_not_targeted(tmp_path, monkeypatch):
    d, _, _ = _build(tmp_path, monkeypatch, table=[_row(k) for k in DOCKET])
    _, refs = _refs(d)
    r = _get(refs, "de-bverwg/d2", "8 C 9.98")
    assert r["resolution"] == "ambiguous" and not r.get("target_decision")
    assert r["ext"]["held_decision"] == "de-bverwg/d3" and "link time" in r["explanation"]


def test_other_court_and_longer_docket_not_matched(tmp_path, monkeypatch):
    d, _, _ = _build(tmp_path, monkeypatch, table=[_row(k) for k in DOCKET])
    _, refs = _refs(d)
    for sub in ("1 BvR 2435/18", "16 C 3.96"):
        r = _get(refs, "de-bverwg/d2", sub)
        assert r["resolution"] == "ambiguous" and not r.get("target_decision"), sub
        assert "no held decision" in r["explanation"] and r["ext"]["holdings_checked"]


def test_whole_token_guard():
    assert holdings.whole(b"BVerwG 6 C 3.96 -", b"6 C 3.96")
    assert holdings.whole(b"(6 C 3.96).", b"6 C 3.96")
    assert not holdings.whole(b"16 C 3.96", b"6 C 3.96")
    assert not holdings.whole(b"6 C 3.961", b"6 C 3.96")
    assert not holdings.whole(b"6 C 3.96/1", b"6 C 3.96")


def test_table_drops_shared_values_and_paths():
    rows = [dict(decision_id="a", case_number="II FSK 1/08", official_identifier="/doc/AAA"),
            dict(decision_id="b", case_number="II FSK 2/08; II FSK 3/08", official_identifier=""),
            dict(decision_id="c", case_number="II FSK 3/08", official_identifier="ECLI:NL:HR:2020:1")]
    t = holdings.table_ids(rows)
    assert t == {b"II FSK 1/08": "a", b"II FSK 2/08": "b", b"ECLI:NL:HR:2020:1": "c",
                 b"II FSK 3/08": (("b", "", ""), ("c", "", ""))}


def _cat_tables(own_ids=()):
    return {"decision": [dict(decision_id="pl-nsa/Z", court_id="pl-nsa", tree_id="tz", official_ids=list(own_ids))],
            "node": [dict(node_key="n", tree_id="tz")],
            "reference": [dict(from_key="n", span=["h", 0, 11], cited_as="docket", resolution="ambiguous")]}


def test_shared_catalogue_value_never_selects_one():
    """FLAG-70412: a docket the catalogue gives to two decisions is reported with both, never resolved."""
    rows = [dict(decision_id="A", case_number="II FSK 3/08", date="2009-01-02", decision_type="wyrok"),
            dict(decision_id="B", case_number="II FSK 3/08", date="2008-05-06", decision_type="postanowienie")]
    tables = _cat_tables()
    cnt = holdings.apply(tables, {"h": b"II FSK 3/08"}, {"pl-nsa": holdings.table_ids(rows)})
    r = tables["reference"][0]
    assert cnt["multiple"] == 1 and r["resolution"] == "ambiguous" and r["candidates"] == ["pl-nsa/A", "pl-nsa/B"]
    assert "target_decision" not in r and "held_decision" not in r["ext"]
    assert [(c["decision"], c["date"], c["decision_type"]) for c in r["ext"]["candidate_detail"]] == [
        ("pl-nsa/A", "2009-01-02", "wyrok"), ("pl-nsa/B", "2008-05-06", "postanowienie")]


def test_shared_with_citing_decision_stays_multiple():
    """The citing decision shares the docket with one other: the other is a candidate, not a link target."""
    rows = [dict(decision_id="Z", case_number="II FSK 3/08"), dict(decision_id="B", case_number="II FSK 3/08")]
    tables = _cat_tables()
    cnt = holdings.apply(tables, {"h": b"II FSK 3/08"}, {"pl-nsa": holdings.table_ids(rows)})
    r = tables["reference"][0]
    assert cnt["multiple"] == 1 and r["candidates"] == ["pl-nsa/B"] and "held_decision" not in r["ext"]


def test_two_local_hits_candidates():
    tables = {"decision": [dict(decision_id="x/a", court_id="x", tree_id="ta", official_ids=[["docket", "1 C 1.90"]]),
                           dict(decision_id="x/b", court_id="x", tree_id="tb", official_ids=[["docket", "2 C 2.90"]]),
                           dict(decision_id="x/c", court_id="x", tree_id="tc", official_ids=[])],
              "node": [dict(node_key="n", tree_id="tc")],
              "reference": [dict(from_key="n", span=["h", 0, 21], cited_as="docket", resolution="ambiguous")]}
    cnt = holdings.apply(tables, {"h": b"1 C 1.90 und 2 C 2.90"})
    r = tables["reference"][0]
    assert cnt["multiple"] == 1 and r["resolution"] == "ambiguous" and r["candidates"] == ["x/a", "x/b"]
    assert not r.get("target_decision")
