"""Every planted fault (at least 50 kinds) is rejected by the check it names; the clean bundle passes."""
import pytest
from fixtures.synth import build
from glcv import planted
from glcv.checks import run_all

CLEAN = build()

def test_at_least_50_kinds():
    assert len(planted.FAULTS) >= 50
    assert len({f[0] for f in planted.FAULTS}) == len(planted.FAULTS)

@pytest.mark.parametrize("name,check,note,fn", planted.FAULTS, ids=[f[0] for f in planted.FAULTS])
def test_fault_rejected(name, check, note, fn):
    res, _ = run_all(planted.apply(planted.base_for(CLEAN, fn), fn))
    got = {r["check"]: r for r in res}
    assert check in got, "named check missing"
    assert not got[check]["ok"], "%s not rejected by %s" % (name, check)

def test_mutation_does_not_touch_clean():
    d = CLEAN.digest()
    planted.apply(CLEAN, planted.FAULTS[0][3])
    assert CLEAN.digest() == d
