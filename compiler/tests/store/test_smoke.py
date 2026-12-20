"""The smoke module of the build store: it passes on the package as it is, it reports a
store that has stopped collecting, and it removes its folder after an error. An author
self-test on synthetic data, not an acceptance result."""
import json
import os
import pathlib
import subprocess
import sys

from compiler.store import Store, StoreError, smoke

REPO = pathlib.Path(__file__).resolve().parents[3]
NOTHING = {"removed": [], "bytes": 0, "kept": 0, "spared": 0}


def collects_nothing(self, dry_run=False, grace_seconds=3600):
    return dict(NOTHING)


def test_the_smoke_run_passes_and_leaves_nothing_behind(tmp_path):
    result = smoke.run(base=tmp_path)
    assert result["error"] is None and result["failed"] == []
    assert result["ok"] is True
    assert sorted(result["checks"]) == sorted(smoke.CHECKS)
    assert all(v is True for v in result["checks"].values())
    assert list(tmp_path.iterdir()) == []


def test_the_smoke_run_reports_a_store_that_collects_nothing(tmp_path, monkeypatch):
    monkeypatch.setattr(Store, "gc", collects_nothing)
    result = smoke.run(base=tmp_path)
    assert result["ok"] is False and result["error"] is None
    assert result["failed"] == ["collection_removes_exactly_the_unneeded_objects"]
    assert list(tmp_path.iterdir()) == []


def test_a_step_that_raises_fails_every_later_check_and_the_folder_is_removed(
        tmp_path, monkeypatch):
    def refuses(self, successor=None):
        raise StoreError("no roll-back today")
    monkeypatch.setattr(Store, "rollback", refuses)
    result = smoke.run(base=tmp_path)
    assert result["ok"] is False and result["error"] == "StoreError: no roll-back today"
    at = smoke.CHECKS.index("roll_back_restores_the_release_before")
    assert result["failed"] == list(smoke.CHECKS[at:])
    assert list(tmp_path.iterdir()) == []


def test_the_command_line_prints_the_result_and_returns_zero(tmp_path, capsys):
    assert smoke.main(["--base", str(tmp_path)]) == 0
    printed = json.loads(capsys.readouterr().out)
    assert printed["ok"] is True and printed["failed"] == []


def test_the_command_line_returns_one_when_a_check_fails(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(Store, "gc", collects_nothing)
    assert smoke.main(["--base", str(tmp_path)]) == 1
    assert json.loads(capsys.readouterr().out)["ok"] is False


def test_the_module_runs_as_a_program(tmp_path):
    done = subprocess.run(
        [sys.executable, "-m", "compiler.store.smoke", "--base", str(tmp_path)],
        cwd=REPO, capture_output=True, text=True, timeout=120,
        env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
    assert done.returncode == 0, done.stderr[-400:]
    assert json.loads(done.stdout)["ok"] is True
    assert list(tmp_path.iterdir()) == []
