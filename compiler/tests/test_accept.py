"""Verdict rules: pending/unavailable never pass; fixture never live pass; self-test never pass."""
from glcv import accept

R = lambda s: {"threshold": "x", "status": s}

def test_overall_rules():
    assert accept.overall([R("pass")], "live", False) == "pass"
    assert accept.overall([R("pass"), R("pending")], "live", False) == "incomplete"
    assert accept.overall([R("pass"), R("unavailable")], "live", False) == "incomplete"
    assert accept.overall([R("pass"), R("fail"), R("pending")], "live", False) == "fail"
    assert accept.overall([R("pass")], "fixture", False) == "fixture-pass"
    assert accept.overall([R("pass")], "live", True) == "self-test-only"
    assert accept.overall([R("pass"), R("not_applicable")], "live", False) == "pass"

def test_blind_without_verdicts_pending():
    assert accept.blind_rows(None, None)[0]["status"] == "pending"

def test_pilot_unavailable():
    assert accept.pilot_rows("P7")[0]["status"] == "unavailable"

def test_merge_checks_gate_format():
    rows = [accept.th("a", "pass", 5, 5, ">=5"), accept.th("a", "pending"), accept.th("b", "not_applicable")]
    c = accept.merge_checks(rows)
    assert set(c) == {"a", "a#2", "b"}
    assert c["a"] == {"value": 5, "denominator": 5, "pass": True, "status": "pass", "threshold": ">=5",
                      "computed": True}
    assert c["a#2"]["pass"] is False and c["b"]["pass"] is False

def test_verdict_top_level_fixture():
    from fixtures.synth import build
    b, b2, rb = build("fixture-parser-1"), build("fixture-parser-1"), build("fixture-parser-2")
    v = accept.verdict(b, branch="x", commit="c0", base="b0", scope="fixture", stage="prototype", step="0",
                       b2=b2, rebuild=rb, corpus={})
    assert v["branch"] == "x" and v["commit"] == "c0" and isinstance(v["checks"], dict)
    # blind samples are pending without reader verdicts, so the gate is closed
    assert v["pass"] is False and v["checks"]["blind_samples"]["pass"] is False
    st = accept.verdict(b, branch="x", commit="c0", base="b0", scope="fixture", stage="prototype", step="0",
                        b2=b2, rebuild=rb, corpus={}, self_test=True)
    assert st["pass"] is False
    pv = accept.verdict(b, branch="x", commit="c0", base="b0", scope="fixture", stage="prototype", step="P7",
                        b2=b2, rebuild=rb, corpus={})
    assert pv["pass"] is False
