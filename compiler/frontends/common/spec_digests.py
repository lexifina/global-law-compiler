"""Table-30 spec digests and B1 list helpers, one copy for every family.

Reproduces, byte for byte, the rules that seven families wrote privately
(pl_prov, multilang, publisher idkeys on main; gazette, land-act, repo-act,
f-pdf on their branches) and the nine identical b1 list hashes.

  sha256_hex(data)            sha256 hex of bytes (same as compiler.ids.canon.sha256_hex)
  files_digest(paths)         sha256 over basename + NUL + bytes + NUL, in the order given
  schema_digest(root)         files_digest of sorted <root>/schema/core/*, or sha256("schema:absent")
  build_spec_digests(...)     dict(schema, adapter, rules, labels)
  list_hash(items)            sha256 over item + LF for each item, in the order given
  draw(eligible, seed, n)     the harness rule: sorted(Random(seed).sample(eligible, n)), all if <= n

The caller chooses the rules part explicitly (rules_text, rules_files or both),
because families differ there; schema and labels are the same everywhere.
"""
from __future__ import annotations

import functools
import hashlib
import os
import random
from collections.abc import Iterable, Sequence

ABSENT = b"schema:absent"


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(bytes(data)).hexdigest()


def files_digest(paths: Iterable[str]) -> str:
    h = hashlib.sha256()
    for p in paths:
        with open(p, "rb") as fh:
            h.update(os.path.basename(p).encode() + b"\0" + fh.read() + b"\0")
    return h.hexdigest()


@functools.lru_cache(maxsize=8)
def schema_digest(root: str) -> str:
    """root is the repository root (the folder holding schema/ and compiler/)."""
    sdir = os.path.join(root, "schema", "core")
    if not os.path.isdir(sdir):
        return sha256_hex(ABSENT)
    return files_digest(sorted(os.path.join(sdir, f) for f in os.listdir(sdir)))


def rules_digest(parser: str, rules_text: str | None = None,
                 rules_files: Sequence[str] | None = None) -> str:
    """parser only:               sha256(parser)                       (publisher)
    parser + rules_text:          sha256(parser NUL rules_text)        (pl_prov)
    rules_files only (parser=""): files_digest(rules_files)            (multilang)
    parser + rules_files:         sha256(parser NUL files_digest(...)) (gazette, land-act, repo-act)"""
    if rules_files is not None and not parser:
        return files_digest(rules_files)
    if rules_files is not None:
        return sha256_hex(parser.encode() + b"\0" + files_digest(rules_files).encode())
    if rules_text is not None:
        return sha256_hex(parser.encode() + b"\0" + rules_text.encode("utf-8"))
    return sha256_hex(parser.encode("utf-8"))


def build_spec_digests(root: str, adapter_impl: str, *, parser: str = "",
                       rules_text: str | None = None,
                       rules_files: Sequence[str] | None = None,
                       label_spec: str | None = None,
                       label_files: Sequence[str] | None = None) -> dict:
    if (label_spec is None) == (label_files is None):
        raise ValueError("give exactly one of label_spec, label_files")
    labels = (sha256_hex(label_spec.encode("utf-8")) if label_spec is not None
              else files_digest(label_files))
    return dict(schema=schema_digest(root), adapter=adapter_impl,
                rules=rules_digest(parser, rules_text, rules_files), labels=labels)


def list_hash(items: Iterable[str]) -> str:
    return hashlib.sha256("".join(x + "\n" for x in items).encode()).hexdigest()


def draw(eligible: Sequence[str], seed, n: int = 2000) -> list[str]:
    """The harness rule (glcv.baseline): Random(seed).sample(eligible, n), listed sorted;
    every item when there are n or fewer. eligible must already be in its pinned order."""
    pop = list(eligible)
    return sorted(random.Random(seed).sample(pop, n) if len(pop) > n else pop)
