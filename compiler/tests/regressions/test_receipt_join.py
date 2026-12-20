"""Receipt hashes join ids with newlines: ids carrying white space or controls are refused."""
import pytest
from glcv import sample


def test_ambiguous_join_refused():
    common = ["i%02d" % i for i in range(28)]
    with pytest.raises(ValueError):
        sample.receipt({("C03", "p", "f"): common + ["x", "y\nz"]}, "s")
    with pytest.raises(ValueError):
        sample.receipt({("C03", "p", "f"): common + ["x", "x"]}, "s")
    r = sample.receipt({("C03", "p", "f"): common + ["x", "y"]}, "s")
    assert r["strata"][0]["n"] == 30
