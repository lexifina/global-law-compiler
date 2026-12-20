"""The B1 bundle declares the harness that is tracked at the built commit, never a hardcoded pin."""
import subprocess

from compiler.frontends.courts import b1


def _git(*a):
    return subprocess.run(["git", "-C", b1.ROOT] + list(a), capture_output=True, text=True).stdout.strip()


def test_harness_pin_is_tracked_glcv():
    hp = b1.harness_pin()
    assert hp["harness"] == _git("log", "-1", "--format=%H", "HEAD", "--", "compiler/tests/glcv")
    assert len(hp["harness"]) == 40
    for pth in b1.HARNESS_PATHS:
        assert hp["paths"][pth]["tree"] == _git("rev-parse", "HEAD:" + pth)


def test_no_hardcoded_harness_constant():
    assert not hasattr(b1, "HARNESS")
