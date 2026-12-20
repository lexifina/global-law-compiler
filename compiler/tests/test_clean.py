"""The clean fixture passes every structural check and both coverage thresholds."""
from fixtures.synth import build
from glcv import checks, accept

def test_clean_passes_every_check():
    res, ix = checks.run_all(build())
    assert [r["check"] for r in res if not r["ok"]] == []
    assert len(res) >= 30

def test_coverage_thresholds():
    rows = accept.cover(checks.Index(build()), True)
    assert {r["threshold"]: r["status"] for r in rows} == {
        "coverage_structured": "pass", "coverage_print_marked": "pass"}

def test_check_that_raises_is_a_failure():
    b = build()
    b.tables["node"] = b.rows("node") + [{"node_key": None, "kind": 7, "segments": "x"}]
    res, _ = checks.run_all(b)
    assert any(not r["ok"] for r in res)
