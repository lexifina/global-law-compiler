"""Packed shards: rows split only on LF (FLAG-10177, test after b55ab56 by glc-tlfix) and the
PACKED.json marker contract (format repo_prov.pack/1): a packed shard loads only with a valid marker."""
import json
import os

import pytest

from compiler.frontends.repo_prov import pack
from glcv.bundle import Bundle


def _shard(tmp_path, rows):
    (tmp_path / "tables").mkdir(parents=True)
    (tmp_path / "blobs").mkdir()
    (tmp_path / "manifest.json").write_text("{}")
    (tmp_path / "tables/node.jsonl").write_bytes(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows).encode())
    return tmp_path


@pytest.mark.parametrize("sep", ["\u2028", "\u2029", "\u0085", "\x0c", "\x1c", " "])
def test_unicode_packed_table(tmp_path, sep):
    row = {"label_raw": "Art." + sep + "12"}
    p = _shard(tmp_path, [row])
    source = Bundle.load(p)
    assert source.rows("node") == [row]
    assert pack.load(p).rows("node") == [row]
    pack.pack(p, source.digest())
    assert pack.is_packed(p)
    assert pack.load(p).rows("node") == [row]
    assert pack.check(p) == []


def _packed(tmp_path):
    p = _shard(tmp_path, [{"k": 1}, {"k": "a\u2028b"}])
    (p / "blobs" / pack._sha(b"x")).write_bytes(b"x")
    d = Bundle.load(p).digest()
    pack.pack(p, d)
    return p, d


def test_marker_contract(tmp_path):
    p, d = _packed(tmp_path)
    rec = json.load(open(p / "PACKED.json"))
    assert rec["format"] == "repo_prov.pack/1" and rec["bundle_digest"] == d
    assert set(rec["tables"]["node.jsonl"]) == {"sha256", "gz_sha256", "bytes"}
    assert set(rec["blobs"]) == {"count", "gz_sha256"} and rec["blobs"]["count"] == 1
    assert sorted(os.listdir(p / "tables")) == ["node.jsonl.gz"]
    assert pack.load(p).digest() == d
    q = tmp_path / "u"
    pack.unpack(str(p), str(q))
    assert not pack.is_packed(q)
    assert Bundle.load(q).digest() == pack.load(p).digest() == d


def test_packed_without_marker_is_refused(tmp_path):
    p, _ = _packed(tmp_path)
    os.remove(p / "PACKED.json")
    with pytest.raises(ValueError):
        pack.load(p)
    assert pack.check(p)


@pytest.mark.parametrize("bad", [b"{not json", b'{"format": "other/1"}', b"[]"])
def test_corrupt_marker_is_refused(tmp_path, bad):
    p, _ = _packed(tmp_path)
    (p / "PACKED.json").write_bytes(bad)
    with pytest.raises(ValueError):
        pack.load(p)
    assert pack.check(p)


def test_hash_mismatch_is_refused(tmp_path):
    p, _ = _packed(tmp_path)
    rec = json.load(open(p / "PACKED.json"))
    rec["tables"]["node.jsonl"]["sha256"] = "0" * 64
    (p / "PACKED.json").write_text(json.dumps(rec))
    with pytest.raises(ValueError):
        pack.load(p)
    assert ("table", "node.jsonl") in pack.check(p)


def test_digest_mismatch_and_unlisted_table_are_refused(tmp_path):
    p, _ = _packed(tmp_path)
    rec = json.load(open(p / "PACKED.json"))
    rec["bundle_digest"] = "f" * 64
    (p / "PACKED.json").write_text(json.dumps(rec))
    with pytest.raises(ValueError):
        pack.load(p)
    p2, _ = _packed(tmp_path / "b")
    (p2 / "tables" / "extra.jsonl").write_text('{"e": 1}\n')
    assert any(b[1:] == ("extra.jsonl",) for b in pack.check(p2))
    with pytest.raises(ValueError):
        pack.load(p2)
