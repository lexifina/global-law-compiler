"""Packed shards: every tampering below is refused by check(), load() and unpack() alike
(FLAG-10177 follow-up: unpack must verify; gz hashes, byte counts, blob archive hash and
same-stem plain+gz tables are checked)."""
import gzip
import json
import os

import pytest

from compiler.frontends.repo_prov import pack
from glcv.bundle import Bundle


def _packed(tmp_path):
    (tmp_path / "tables").mkdir(parents=True)
    (tmp_path / "blobs").mkdir()
    (tmp_path / "manifest.json").write_text("{}")
    rows = [{"k": 1}, {"k": "a\u2028b"}]
    (tmp_path / "tables/node.jsonl").write_bytes(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows).encode())
    (tmp_path / "blobs" / pack._sha(b"x")).write_bytes(b"x")
    d = Bundle.load(tmp_path).digest()
    pack.pack(tmp_path, d)
    return tmp_path


def _rec(p, f):
    rec = json.load(open(p / "PACKED.json"))
    f(rec)
    (p / "PACKED.json").write_text(json.dumps(rec))


def _no_marker(p): os.remove(p / "PACKED.json")
def _truncated(p): (p / "PACKED.json").write_bytes((p / "PACKED.json").read_bytes()[:20])
def _format(p): _rec(p, lambda r: r.update(format="other/1"))
def _digest(p): _rec(p, lambda r: r.update(bundle_digest="f" * 64))
def _no_digest(p): _rec(p, lambda r: r.update(bundle_digest=None))
def _count(p): _rec(p, lambda r: r["blobs"].update(count=2))
def _raw_hash(p): _rec(p, lambda r: r["tables"]["node.jsonl"].update(sha256="0" * 64))
def _gz_hash(p): _rec(p, lambda r: r["tables"]["node.jsonl"].update(gz_sha256="0" * 64))
def _bytes(p): _rec(p, lambda r: r["tables"]["node.jsonl"].update(bytes=1))
def _blobs_gz(p): _rec(p, lambda r: r["blobs"].update(gz_sha256="0" * 64))
def _no_tables(p): _rec(p, lambda r: r.update(tables={}))
def _extra(p): (p / "tables/extra.jsonl.gz").write_bytes(gzip.compress(b'{"e": 1}\n'))
def _extra_plain(p): (p / "tables/extra.jsonl").write_text('{"e": 1}\n')
def _mixed(p): (p / "tables/node.jsonl").write_text('{"k": 1}\n{"k": 2}\n{"k": 3}\n')
def _missing_table(p): os.remove(p / "tables/node.jsonl.gz")
def _loose_blob(p): (p / "blobs" / pack._sha(b"y")).write_bytes(b"y")
def _no_archive(p): os.remove(p / "blobs/blobs.tar.gz")


CASES = [_no_marker, _truncated, _format, _digest, _no_digest, _count, _raw_hash, _gz_hash,
         _bytes, _blobs_gz, _no_tables, _extra, _extra_plain, _mixed, _missing_table,
         _loose_blob, _no_archive]


def test_untampered_passes_everywhere(tmp_path):
    p = _packed(tmp_path / "a")
    assert pack.check(p) == []
    assert len(pack.load(p).rows("node")) == 2
    pack.unpack(str(p), str(tmp_path / "u"))
    assert Bundle.load(tmp_path / "u").digest() == pack.load(p).digest()


@pytest.mark.parametrize("tamper", CASES, ids=[c.__name__ for c in CASES])
def test_tampered_is_refused_everywhere(tmp_path, tamper):
    p = _packed(tmp_path / "a")
    tamper(p)
    assert pack.is_packed(p)
    assert pack.check(p), tamper.__name__
    with pytest.raises(ValueError):
        pack.load(p)
    with pytest.raises(ValueError):
        pack.unpack(str(p), str(tmp_path / "u"))
    assert not (tmp_path / "u").exists()
