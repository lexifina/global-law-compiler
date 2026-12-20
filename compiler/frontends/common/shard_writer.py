"""Deterministic, atomic shard files (pattern from jp_git run_bundle.py on main).

gzip.open/GzipFile write the current time and, for files, the file name into the gzip
header, so two runs at the same commit give different shard bytes. gzip.compress(...,
mtime=0) gives the same bytes for the same rows. The file appears only complete:
written to <dest>.part, flushed, fsynced, then os.replace'd into place.
"""
from __future__ import annotations

import gzip
import json
import os
from collections.abc import Iterable


def jsonl_bytes(rows: Iterable[dict]) -> bytes:
    """One canonical JSON object per line: sorted keys, no spaces, UTF-8, final LF."""
    return "".join(json.dumps(r, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n"
                   for r in rows).encode("utf-8")


def write_atomic(dest: str, data: bytes, *, compress: bool | None = None) -> str:
    """Write data to dest atomically; gzip with mtime=0 when compress (default: dest ends .gz).
    Returns dest."""
    if compress is None:
        compress = dest.endswith(".gz")
    payload = gzip.compress(data, compresslevel=6, mtime=0) if compress else data
    os.makedirs(os.path.dirname(os.path.abspath(dest)), exist_ok=True)
    part = dest + ".part"
    with open(part, "wb") as fh:
        fh.write(payload)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(part, dest)
    return dest


def write_jsonl(dest: str, rows: Iterable[dict], **kw) -> str:
    return write_atomic(dest, jsonl_bytes(rows), **kw)
