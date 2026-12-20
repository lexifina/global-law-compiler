"""Per-tree verdict rules: duplicates refused, red prevails, missing or zero-denominator replay is unknown."""
import pytest

from compiler.frontends.landprov import run


def R(c, ok, num=1, den=1):
    return dict(check=c, ok=ok, num=num, den=den, examples=[])


GREEN = [R("C01_replay_source", True), R("C03_replay", True), R("C03_sibling_overlap", True)]


def test_all_green_is_pass_with_denominators():
    v = run.verdicts(GREEN)
    assert (v["replay"], v["validator"]) == ("pass", "pass")
    assert v["denominators"]["C03_replay"] == [1, 1]


def test_duplicate_key_refused_even_red_then_green():
    with pytest.raises(RuntimeError):
        run.verdicts(GREEN + [R("C03_sibling_overlap", False, 0, 1)])
    with pytest.raises(RuntimeError):
        run.verdicts([R("C03_replay", False, 0, 1)] + GREEN)


def test_lone_red_fails():
    v = run.verdicts(GREEN[:2] + [R("C03_sibling_overlap", False, 4, 5)])
    assert v["validator"] == "fail" and v["failed_checks"] == ["C03_sibling_overlap"]
    v = run.verdicts([R("C01_replay_source", False, 0, 1), GREEN[1], GREEN[2]])
    assert v["replay"] == "fail"


def test_missing_replay_is_unknown_not_pass():
    v = run.verdicts([GREEN[0], GREEN[2]])
    assert v["replay"] == "unknown" and v["missing_replay"] == ["C03_replay"]


def test_zero_denominators_are_unknown_not_pass():
    v = run.verdicts([R("C01_replay_source", True, 0, 0), R("C03_replay", True, 0, 0),
                      R("C03_sibling_overlap", True, 0, 0)])
    assert (v["replay"], v["validator"]) == ("unknown", "unknown")
    assert v["denominators"] == {}
