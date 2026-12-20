import gzip
import os
import time

from compiler.frontends.common.shard_writer import jsonl_bytes, write_atomic, write_jsonl

ROWS = [{"k": "b", "n": 2, "t": "č§"}, {"n": 1, "k": "a"}]


def test_same_rows_same_bytes(tmp_path):
    a = write_jsonl(str(tmp_path / "x" / "a.jsonl.gz"), ROWS)
    time.sleep(1.1)
    b = write_jsonl(str(tmp_path / "y" / "a.jsonl.gz"), ROWS)
    assert open(a, "rb").read() == open(b, "rb").read()


def test_gzip_open_is_not_deterministic(tmp_path):
    """The reason for this module: the default header carries the time."""
    outs = []
    for i in range(2):
        p = tmp_path / ("g%d.gz" % i)
        with gzip.open(p, "wb") as fh:
            fh.write(jsonl_bytes(ROWS))
        outs.append(p.read_bytes()[4:8])  # MTIME field
        time.sleep(1.1)
    assert outs[0] != outs[1]


def test_roundtrip_and_no_part_left(tmp_path):
    p = write_jsonl(str(tmp_path / "s.jsonl.gz"), ROWS)
    assert gzip.decompress(open(p, "rb").read()) == jsonl_bytes(ROWS)
    assert not os.path.exists(p + ".part")
    assert jsonl_bytes(ROWS).endswith(b"\n") and b'"k":"a","n":1' in jsonl_bytes(ROWS)


def test_plain_when_not_gz(tmp_path):
    p = write_atomic(str(tmp_path / "s.jsonl"), b"x\n")
    assert open(p, "rb").read() == b"x\n"
