"""The reader the pilots use: read-only, pinned, checks what it hands out."""
import io
import os

import pytest

from compiler.store import Store, StoreError
from helpers import release, unit_tables, TABLES


def test_reader_lists_units_and_tables_and_reads_them(store):
    m = release(store, "r1", {"ee/seadused": 1, "gb/ukpga": 4})
    rel = Store(store.root).release("current")
    assert rel.id == "r1"
    assert rel.units() == sorted(m["units"])
    assert rel.tables("gb/ukpga") == sorted(TABLES)
    assert rel.read("gb/ukpga", "nodes") == unit_tables("gb/ukpga", 4)["nodes"]
    with rel.open("ee/seadused", "versions") as f:
        assert f.read() == unit_tables("ee/seadused", 1)["versions"]
    assert rel.unit("gb/ukpga")["counts"] == m["units"]["gb/ukpga"]["counts"]
    assert rel.identity() == m["identity"]


def test_reader_resolves_previous_and_named_releases(store):
    release(store, "r1", {"u": 1})
    release(store, "r2", {"u": 2})
    assert store.release("previous").id == "r1"
    assert store.release("r2").id == "r2"
    with pytest.raises(StoreError):
        store.release("no-such-release")


def test_reader_refuses_unknown_unit_and_table(store):
    release(store, "r1", {"u": 1})
    rel = store.release("current")
    with pytest.raises(StoreError):
        rel.read("nope", "nodes")
    with pytest.raises(StoreError):
        rel.read("u", "nope")


def test_reader_files_are_opened_read_only(store):
    release(store, "r1", {"u": 1})
    with store.release("current").open("u", "nodes") as f:
        assert not f.writable()
        with pytest.raises((io.UnsupportedOperation, OSError)):
            f.write(b"x")


def test_reading_takes_no_lock_and_writes_nothing(store):
    release(store, "r1", {"u": 1})

    def snapshot():
        out = {}
        for base, _dirs, files in os.walk(store.root):
            for name in files:
                p = os.path.join(base, name)
                st = os.stat(p)
                out[p] = (st.st_size, st.st_mtime_ns)
        return out

    before = snapshot()
    with store.writer_lock():                 # a writer holds the exclusive lock
        rel = Store(store.root).release("current")
        assert rel.read("u", "nodes", check=True)
        assert rel.units() == ["u"]
    assert snapshot() == before


def test_a_release_can_be_opened_from_a_store_opened_read_only(store, root):
    release(store, "r1", {"u": 1})
    ro = Store(root, read_only=True)
    assert ro.release("current").read("u", "nodes", check=True)
    for call in (lambda: ro.put_blob(b"x"), lambda: ro.rollback(), lambda: ro.gc(),
                 lambda: ro.revoke([]), lambda: ro.promote("r1")):
        with pytest.raises(StoreError):
            call()


def test_store_version_file_is_checked(store):
    import json
    p = store.root / "STORE.json"
    d = json.loads(p.read_text())
    assert d["hash"] == "sha256" and d["format"] == 1
    d["format"] = 99
    p.write_text(json.dumps(d))
    with pytest.raises(StoreError):
        Store(store.root)
