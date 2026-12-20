"""Acquisition basis of one held file (table 31: commit, release or retrieval time; never invented).

Per unit (ACQ.json beside the scope, written by acqbasis.py on the lint server from read-only sources):
  repo, commit, blob_map, prefix  the unit's files are copies of a held git corpus; a blob map lists
                                  path -> git blob id of that corpus subtree at the commit
  release                         the unit's corpus.json names the upstream dataset revision it was read from
Per file:
  commit     only when the file's bytes hash to the same git blob as the map row of its path
  release    the unit release, or the front matter archive_revision (a 40-hex archive revision)
  retrieved_at  a front matter retrieval time that is a UTC instant (an offset of +00:00 is written Z;
             no other form is converted); else the unit's corpus.json crawl time (ACQ.json retrieved_at)
  otherwise  retrieval_gap names what the held record lacks; the row stays without a basis.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import os
import re

from lawlint.adapters.core import read_frontmatter   # noqa: E402

RETRIEVAL_KEYS = ("retrieved_at", "retrieved", "retrieved_on", "source_retrieved_at", "fetched_at")
GAP = "no commit, release or retrieval time in the held source record"
_HEX40 = re.compile(r"[0-9a-f]{40}")
_UTC = re.compile(r"(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,9})?)(Z|\+00:00)")


def git_blob(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def utc(v):
    """A UTC instant as YYYY-MM-DDTHH:MM:SS[.f]Z, or None (local offsets and dates alone are not converted)."""
    m = _UTC.fullmatch(v.strip()) if isinstance(v, str) and v.isascii() else None
    return m.group(1) + "Z" if m else None


def front(data: bytes) -> dict:
    try:
        lines = data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n").split("\n")
    except UnicodeDecodeError:
        return {}
    return read_frontmatter(lines)[0]


def load(scope):
    """ACQ.json of a scope (missing: no unit basis)."""
    p = os.path.join(scope, "ACQ.json")
    if not os.path.exists(p):
        return {}
    return json.load(open(p))["units"]


def blob_rows(map_path, prefix, want):
    """path -> blob for the corpus paths in want (prefix + path is the map's path)."""
    need = {prefix + p: p for p in want}
    out = {}
    with gzip.open(map_path, "rt", encoding="utf-8") as f:
        for ln in f:
            p, _, b = ln.rstrip("\n").partition("\t")
            if p in need:
                out[need[p]] = b
    return out


def basis(unit_acq: dict, blob, data: bytes) -> dict:
    """Fields for the acquisition row: commit / release / retrieved_at / retrieval_basis, or retrieval_gap.
    blob: the map's blob id for this file's path (None when the path is not in the map)."""
    out = {}
    if unit_acq.get("commit") and unit_acq.get("verify") == "meta":
        out["commit"] = unit_acq["commit"]
    elif unit_acq.get("commit") and blob and git_blob(data) == blob:
        out["commit"] = unit_acq["commit"]
        out["retrieval_basis"] = "bytes equal git blob %s of %s at %s" % (blob, unit_acq["repo"], unit_acq["commit"])
    fm = front(data)
    rel = unit_acq.get("release")
    if not rel and _HEX40.fullmatch(fm.get("archive_revision", "") or ""):
        rel = fm["archive_revision"]
    if rel and "commit" not in out:
        out["release"] = rel
        out["retrieval_basis"] = unit_acq.get("release_basis") or "front matter archive_revision"
    for k in RETRIEVAL_KEYS:
        t = utc(fm.get(k))
        if t:
            out["retrieved_at"] = t
            break
    else:
        if utc(unit_acq.get("retrieved_at")):
            out["retrieved_at"] = unit_acq["retrieved_at"]
            out.setdefault("retrieval_basis", unit_acq.get("retrieved_at_basis") or "corpus.json crawl time")
    if not any(out.get(k) for k in ("commit", "release", "retrieved_at")):
        out["retrieval_gap"] = GAP
    return out
