"""A build outside a git checkout must not record a clean worktree: the state is unknown."""
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "frontends"))
from p6courts import run  # noqa: E402


def test_no_checkout_is_not_clean(tmp_path, monkeypatch):
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path.parent))
    monkeypatch.setattr(run, "ROOT", str(tmp_path))
    assert run.git_state() == ("", True)


@pytest.mark.skipif(not (pathlib.Path(run.ROOT) / ".git").exists(), reason="not a git checkout")
def test_checkout_gives_its_commit():
    commit, dirty = run.git_state()
    assert len(commit) == 40 and isinstance(dirty, bool)
