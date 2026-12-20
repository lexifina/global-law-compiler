"""One corrupted field must not discard counts or invent a citation type."""
from fixtures.synth import build
from glcv import checks
import pytest

@pytest.mark.parametrize("key,value",[("parallel_of",["dummy"]),("ref_id",["x"]),("cited_as",["docket"]),("cited_as","ecli")])
def test_docket(key,value):
    b=build()
    b.rows("reference")[-1][key]=value
    reports=checks.run_all(b)[0]
    k=next(r for r in reports if r["check"].startswith("K06"))
    assert "check raised:" not in str(reports)
    assert k["den"]==2 and not k["ok"]
