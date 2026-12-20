"""A correction for a different law cannot assert a period for this law."""
import pytest

@pytest.mark.parametrize("target", ["X", "Y"])
def test_correction_subject(target):
    from compiler.frontends.jp_git import versions as v
    c = dict.fromkeys(v.COLS, "")
    c.update(sha="a"*40, files=[], order=1, authored="2026-11-01", committed="2026-11-01",
             act_path="X", kind="correction", corrects=target+" 2024-02-29..")
    t = v.build([c])
    assert len(t["source"]) == 1
    if target == "X":
        assert t["version"][0]["valid_from"] == "2024-02-29"
    else:
        assert t["quarantine"][0]["reason"] == "corrects_other_law"
        assert not t["version"] and not t["expression"]
    counts = v.reconcile([c], t)
    assert counts['corrections_withheld'] == int(target != 'X')
    assert counts['corrections_separate']
