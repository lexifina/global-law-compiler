"""Objects: content keys, a tree written twice is stored once, corruption is caught."""
import hashlib
import threading

import pytest

from compiler.store import Store, StoreError
from helpers import unit_tables


def test_blob_key_is_sha256_of_bytes(store):
    data = b"one unit's table\n" * 10
    key = store.put_blob(data)
    assert key == hashlib.sha256(data).hexdigest()
    assert store.read_blob(key) == data


def test_tree_written_twice_is_stored_once(store):
    tables = unit_tables("ee/seadused", 1)
    k1 = store.put_tree(tables)
    before = store.stats()
    k2 = store.put_tree(dict(reversed(list(tables.items()))))
    after = store.stats()
    assert k1 == k2
    assert after["objects"] == before["objects"]
    assert after["bytes"] == before["bytes"]
    # one object per table plus the tree object itself
    assert before["objects"] == len(tables) + 1


def test_changed_table_changes_tree_key_and_adds_only_new_objects(store):
    a = unit_tables("ee/seadused", 1)
    k1 = store.put_tree(a)
    n1 = store.stats()["objects"]
    b = dict(a)
    b["nodes"] = a["nodes"] + b"one more row\n"
    k2 = store.put_tree(b)
    assert k1 != k2
    assert store.stats()["objects"] == n1 + 2  # the changed table and the new tree


def test_tree_key_has_no_time_or_run_component(root):
    s1 = Store.init(root / "a")
    s2 = Store.init(root / "b")
    assert s1.put_tree(unit_tables("u", 7)) == s2.put_tree(unit_tables("u", 7))


def test_concurrent_writers_of_one_blob_leave_one_intact_object(store):
    data = b"x" * 200_000
    keys, errors = [], []

    def work():
        try:
            keys.append(Store(store.root).put_blob(data))
        except Exception as e:  # pragma: no cover
            errors.append(e)

    threads = [threading.Thread(target=work) for _ in range(8)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    assert not errors
    assert len(set(keys)) == 1
    assert store.stats()["objects"] == 1
    assert store.read_blob(keys[0], check=True) == data


def test_objects_are_read_only_files(store):
    key = store.put_blob(b"abc")
    assert (store.object_path(key).stat().st_mode & 0o222) == 0


def test_verify_catches_a_flipped_byte(store):
    key = store.put_blob(b"abcdef" * 100)
    assert store.verify()["bad"] == []
    p = store.object_path(key)
    p.chmod(0o644)
    raw = bytearray(p.read_bytes())
    raw[5] ^= 1
    p.write_bytes(bytes(raw))
    assert store.verify()["bad"] == [key]
    with pytest.raises(StoreError):
        store.read_blob(key, check=True)


def test_bad_keys_are_rejected(store):
    for bad in ("", "abc", "../" + "a" * 61, "g" * 64, "A" * 64):
        with pytest.raises(StoreError):
            store.read_blob(bad)
