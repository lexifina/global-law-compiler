"""Acquisition evidence for a source record with no repository commit (harness C01_acquisition).

Taken from glc-f-land-prov (88c2802 release from index META.json built_at; ff4e72c crawl_time in
compiler/frontends/landprov/units.py). Not a parser or store writer. Only recorded instants are used:
a day alone is never widened to a time, and nothing is guessed.
"""
import datetime
import json
import os
import re

_UTC = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?Z")

# corpus.json fields, in order of preference: (section, key, basis name)
CRAWL_FIELDS = (("crawl", "updated", "crawl.updated"), ("crawl", "started", "crawl.started"),
                (None, "read_utc", "read_utc"), ("crawl", "checked_on", "crawl.checked_on"),
                (None, "checked_on", "checked_on"))


def _json(p):
    try:
        with open(p, encoding="utf-8") as f:
            v = json.load(f)
    except (OSError, ValueError):
        return None
    return v if isinstance(v, dict) else None


def utc(v):
    """v when it is a UTC instant (YYYY-MM-DDTHH:MM:SS[.f]Z with a real day and time), else None."""
    if not isinstance(v, str) or not v.isascii() or not _UTC.fullmatch(v):
        return None
    try:
        datetime.datetime.strptime(v[:19], "%Y-%m-%dT%H:%M:%S")
    except ValueError:
        return None
    return v


def crawl_time(corpus_root):
    """(time, basis) from corpus_root/corpus.json, or (None, None) when no field is a UTC instant."""
    cj = _json(os.path.join(corpus_root, "corpus.json")) or {}
    crawl = cj.get("crawl") if isinstance(cj.get("crawl"), dict) else {}
    for sec, key, name in CRAWL_FIELDS:
        d = crawl if sec == "crawl" else cj
        if utc(d.get(key)):
            return d[key], "corpus.json " + name
    return None, None


def index_release(index_dir, meta=None):
    """The index build as the release, for a landing folder with no repository commit:
    'index <dir> built_at <t> (META.json)'. None when META records a source commit or no instant."""
    meta = meta if meta is not None else (_json(os.path.join(index_dir, "META.json")) or {})
    if meta.get("corpus_commit") or (meta.get("retained_source_repo") and meta.get("retained_source_commit")):
        return None
    t = utc(meta.get("built_at"))
    return "index %s built_at %s (META.json)" % (index_dir, t) if t else None


def acquisition(corpus_root, index_dir=None, commit=None):
    """Fields for an acquisition row: commit, release, retrieved_at, retrieved_at_basis, and
    retrieval_gap (set only when none of commit, release or retrieved_at is evidenced)."""
    rt, rb = crawl_time(corpus_root)
    rel = None if commit else (index_release(index_dir) if index_dir else None)
    row = {"commit": commit, "release": rel, "retrieved_at": rt, "retrieved_at_basis": rb}
    row["retrieval_gap"] = (None if (commit or rel or rt) else
                            "no commit, release or retrieval time in the held source record")
    return row
