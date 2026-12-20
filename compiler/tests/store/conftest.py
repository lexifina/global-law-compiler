"""Shared fixtures for the build-store tests. Every test works in a throw-away root."""
import os
import sys
import pathlib
import pytest

REPO = pathlib.Path(__file__).resolve().parents[3]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from compiler.store import Store  # noqa: E402


@pytest.fixture
def root(tmp_path):
    # GLC_STORE_TEST_BASE lets the acceptance run place the throw-away roots
    # on the store's own filesystem; the default is pytest's temporary folder.
    base = os.environ.get("GLC_STORE_TEST_BASE")
    if base:
        import tempfile
        d = pathlib.Path(tempfile.mkdtemp(prefix="t-", dir=base))
        yield d / "store"
        import shutil
        shutil.rmtree(d, ignore_errors=True)
    else:
        yield tmp_path / "store"


@pytest.fixture
def store(root):
    return Store.init(root)


@pytest.fixture
def outside(root):
    """A sibling folder standing in for an index and results tree."""
    d = root.parent / "outside"
    (d / "index").mkdir(parents=True)
    (d / "results").mkdir()
    (d / "index" / "levels.parquet").write_bytes(b"index bytes")
    (d / "results" / "faults.jsonl").write_bytes(b"result bytes")
    return d
