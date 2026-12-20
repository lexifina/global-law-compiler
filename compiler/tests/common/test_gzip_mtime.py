"""Rerun-hash check for gzip writers: same rows, same .gz bytes, header mtime zero."""
import gzip
import re
import time
from pathlib import Path

from compiler.frontends.common.shard_writer import write_atomic, write_jsonl

ROWS = [{"k": "a", "n": 1}, {"k": "b", "n": 2}]
FRONTENDS = Path(__file__).resolve().parents[2] / "frontends"
OPEN_RE = re.compile(r"gzip\.(open|GzipFile|compress)\(")
MTIME0 = re.compile(r"mtime\s*=\s*0")
# Census report writers (not tree shards); listed so a new one in common/ fails the test.
KNOWN_REPORTS = {"common/absorb_census.py"}


def test_write_jsonl_rerun_same_bytes(tmp_path):
    a = Path(write_jsonl(str(tmp_path / "a" / "s.jsonl.gz"), ROWS))
    time.sleep(1.1)
    b = Path(write_jsonl(str(tmp_path / "b" / "s.jsonl.gz"), ROWS))
    da, db = a.read_bytes(), b.read_bytes()
    assert da == db
    assert da[4:8] == b"\x00\x00\x00\x00"


def test_write_atomic_rerun_same_bytes(tmp_path):
    a = Path(write_atomic(str(tmp_path / "a.gz"), b"x\n"))
    time.sleep(1.1)
    b = Path(write_atomic(str(tmp_path / "b.gz"), b"x\n"))
    assert a.read_bytes()[4:8] == b"\x00\x00\x00\x00"
    assert gzip.decompress(a.read_bytes()) == gzip.decompress(b.read_bytes())
    assert a.read_bytes()[10:] == b.read_bytes()[10:] or a.read_bytes() == b.read_bytes()


def test_plain_gzip_open_differs(tmp_path):
    outs = []
    for i in range(2):
        p = tmp_path / f"p{i}.gz"
        with gzip.open(p, "wb") as f:
            f.write(b"x\n")
        outs.append(p.read_bytes()[4:8])
        time.sleep(1.1)
    assert outs[0] != outs[1]


def scan(root: Path = FRONTENDS) -> list:
    """List (file, line) of gzip writers whose call carries no mtime=0."""
    hits = []
    for py in sorted(root.rglob("*.py")):
        lines = py.read_text(encoding="utf-8", errors="replace").splitlines()
        for i, line in enumerate(lines):
            if not OPEN_RE.search(line):
                continue
            if "gzip.open(" in line and not re.search(r"[\"\x27][wax]b?t?[\"\x27]", line):
                continue
            window = " ".join(lines[i:i + 3])
            if not MTIME0.search(window):
                hits.append((str(py.relative_to(root)), i + 1))
    return hits


def test_scan_common_clean():
    hits = scan()
    for f, n in hits:
        print(f"gzip writer without mtime=0: {f}:{n}")
    assert not [h for h in hits if h[0].startswith("common/") and h[0] not in KNOWN_REPORTS]
