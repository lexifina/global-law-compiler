"""A check that examined nothing is never credited; every verdict value is computed (no None)."""
from fixtures.synth import build
from glcv import accept, checks


def _walk(o, path="v"):
    if o is None:
        yield path
    elif isinstance(o, dict):
        for k, v in o.items():
            yield from _walk(v, "%s.%s" % (path, k))
    elif isinstance(o, (list, tuple)):
        for i, v in enumerate(o):
            yield from _walk(v, "%s[%d]" % (path, i))


def _verdict(step="0", **kw):
    b, b2, rb = build("fixture-parser-1"), build("fixture-parser-1"), build("fixture-parser-2")
    b.path = "fixture"
    return accept.verdict(b, branch="x", commit="c0", base="b0", scope="fixture", stage="prototype",
                          step=step, b2=b2, rebuild=rb, corpus={}, **kw)


def test_fixture_every_check_computes():
    res, _ = checks.run_all(build())
    assert [r["check"] for r in res if r["den"] == 0] == []


def test_no_none_anywhere_in_a_verdict():
    for step in ("0", "P6", "P7"):
        v = _verdict(step)
        assert list(_walk({k: x for k, x in v.items() if k != "manifest"})) == [], step
    b = build(); b.path = "fixture"
    v = accept.verdict(b, branch="x", commit="c0", base="b0", scope="live", stage="prototype", step="P1")
    assert list(_walk({k: x for k, x in v.items() if k != "manifest"})) == []
    assert v["pass"] is False


def test_uncomputed_rows_never_pass():
    r = accept.th("x", "pass")
    assert r["status"] == "fail" and r["computed"] is False and (r["value"], r["den"]) == (0, 0)
    assert accept.th("x", "pass", 3, 3)["status"] == "pass"


def test_empty_reference_check_fails_hard_row():
    b = build(); b.tables["reference"] = []
    h, _ = accept.hard(b, None)
    assert h["status"] == "fail" and "C05_references" in h["uncomputed"]


def test_empty_counts_labels_index_fail():
    b = build(); b.tables["stated_count"] = []; b.tables["index_act"] = []
    h, _ = accept.hard(b, None)
    assert h["status"] == "fail" and {"C03_counts", "C08_index"} <= set(h["uncomputed"])


def test_court_checks_not_applicable_only_without_decisions():
    b = build()
    for t in ("decision", "party", "opinion", "docket"):
        b.tables[t] = []
    keep = {n["tree_id"] for n in b.rows("node") if n.get("kind") == "decision"}
    b.tables["node"] = [n for n in b.rows("node") if n["tree_id"] not in keep]
    b.tables["tree"] = [t for t in b.rows("tree") if t["tree_id"] not in keep]
    b.tables["reference"] = [r for r in b.rows("reference") if not r["ref_id"].startswith("ref-d")]
    h, _ = accept.hard(b, None, step="0")
    assert "K01_decision" in h["not_applicable"] and not [c for c in h["uncomputed"] if c[0] == "K"]
    h6, _ = accept.hard(b, None, step="P6")
    assert h6["status"] == "fail" and "K01_decision" in h6["uncomputed"]


def test_decisions_without_dockets_do_not_credit_k07():
    b = build(); b.tables["docket"] = []
    h, _ = accept.hard(b, None, step="P6")
    assert h["status"] == "fail" and "K07_dockets" in h["uncomputed"]


def test_fetched_file_needs_retrieval_time():
    b = build(); b.rows("acquisition")[0].pop("retrieved_at")
    r = {x["check"]: x for x in checks.run_all(b)[0]}["C01_acquisition"]
    assert not r["ok"] and "retrieval time" in str(r["examples"])


def test_own_words_around_children_need_role_marks():
    b = build()
    n = [x for x in b.rows("node") if any(len(s) > 3 and s[3] for s in x.get("segments") or [])][0]
    ts = [s[0] for s in n["segments"]]; lo = min(s[1] for s in n["segments"]); hi = max(s[2] for s in n["segments"])
    n["segments"] = [[ts[0], lo, hi]]
    r = {x["check"]: x for x in checks.run_all(b)[0]}["C02_roles"]
    assert not r["ok"] and "without role marks" in str(r["examples"])
