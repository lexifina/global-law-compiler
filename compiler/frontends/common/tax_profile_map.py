"""Shared loader for the tax-effort source-hash map (inputs/tax_sha.tsv: sha256, cc, upstream_file, source).

A family routes a held file to "profile" (not parsed here: the tax effort holds its tree) when the
file bytes hash to a source in this map. Two guards every family needs:
  * the sha256 of no bytes is never a key: one tax tree (de/git_germany_sgb7.json) records an
    empty source, so without the guard every empty file in any corpus matches it;
  * an empty input never matches, whatever the map holds.
Pattern first fixed in repo_prov/ownership.py (EMPTY_SHA256, branch glc-f-repo-prov d8426e85).
"""
from __future__ import annotations

import hashlib
import os

EMPTY_SHA256 = hashlib.sha256(b"").hexdigest()


def load(path: str, *, column: int = 2) -> dict[str, str]:
    """Return {source sha256: upstream_file}; skips short rows, comment lines and the empty-bytes hash."""
    out: dict[str, str] = {}
    if not path or not os.path.exists(path):
        return out
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if not line.strip() or line.startswith("#"):
                continue
            p = line.rstrip("\n").split("\t")
            if len(p) <= column or len(p[0]) != 64:
                continue
            if p[0] == EMPTY_SHA256:
                continue
            out.setdefault(p[0], p[column])
    return out


def match(data: bytes | None, table: dict[str, str]) -> str | None:
    """upstream_file whose source equals these bytes, or None (always None for empty or missing bytes)."""
    if not data:
        return None
    return table.get(hashlib.sha256(data).hexdigest())


def match_any(files: dict[str, bytes], table: dict[str, str]) -> str | None:
    """First (by name) non-empty member of an act folder whose bytes are a tax source, else None."""
    for name in sorted(files):
        hit = match(files[name], table)
        if hit:
            return hit
    return None
