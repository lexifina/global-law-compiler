"""One shard on disk: what an earlier run left behind never enters it, and is never passed off as it."""
import pathlib
import sys
import types

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT.parent))
sys.path.insert(0, str(ROOT / "tests"))
pytest.importorskip("compiler.ids.keys")
from pl_prov import run_bundle as RB               # noqa: E402
from test_adapter import files, README, A          # noqa: E402


@pytest.fixture
def shard(tmp_path, monkeypatch):
    held = {path: data for path, data, _ in files()}      # the path stands in for the blob id
    held["readme"] = README
    monkeypatch.setattr(RB, "cat", lambda blobs, remote=None: [held[s] for s in blobs])
    rows = [(path, path) for path, _, _ in files()]

    def run(chunk=rows):
        return RB.run_shard("s00", chunk, {A: "readme"},
                            types.SimpleNamespace(out=str(tmp_path), run="t", remote=None), RB.by_act(chunk))
    return run


def test_leftover_of_a_failed_run_is_dropped(shard, tmp_path):
    (tmp_path / "s00.tmp" / "blobs").mkdir(parents=True)
    (tmp_path / "s00.tmp" / "blobs" / ("0" * 64)).write_bytes(b"left by a failed run")
    ok, man, path = shard()
    assert ok and man["reload_digest_equal"]
    assert not (pathlib.Path(path) / "blobs" / ("0" * 64)).exists()


def test_equal_rerun_keeps_the_shard(shard, tmp_path):
    shard()
    ok, _, path = shard()
    assert ok and path == str(tmp_path / "s00")
    assert not (tmp_path / "s00.tmp").exists()


def test_other_build_in_place_is_not_reported_as_this_one(shard, tmp_path):
    first = shard()[1]["digest"]
    rows = [(path, path) for path, _, _ in files()]
    ok, man, path = shard(rows[:1])
    assert man["digest"] != first
    assert not ok and man["exit_code"] == 1 and path == str(tmp_path / "s00.tmp")
    assert RB.Bundle.load(str(tmp_path / "s00")).digest() == first
