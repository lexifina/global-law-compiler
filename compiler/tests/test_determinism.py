from fixtures.synth import build
from glcv import checks, accept

def test_two_runs_identical():
    a, b = build(), build()
    assert a.digest() == b.digest()
    assert checks.c04_determinism(a, b)["ok"]

def test_difference_detected():
    a, b = build(), build()
    n = b.rows("node")[3]; n["label_raw"] = (n.get("label_raw") or "") + "x"
    assert not checks.c04_determinism(a, b)["ok"]
    assert accept.determinism(a, b)["status"] == "fail"

def test_missing_second_run_unavailable():
    assert accept.determinism(build(), None)["status"] == "unavailable"
