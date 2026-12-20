"""Changing segment storage alone should not change ownership alerts."""
import hashlib

import pytest

A = pytest.importorskip("compiler.tests.shared.absorb")


def rows_for(first, marker, split):
    before = (first + "\nBody.\n").encode()
    data = before + (marker + "\nMore.\n").encode()
    sha = hashlib.sha256(data).hexdigest()
    start = len(before)
    end = len(data)
    cut = start + len(marker[0].encode())
    spans = [[sha, 0, end]]
    rows = [dict(kind="provision", node_key="host", segments=spans)]
    if split == "touch":
        spans[:] = [[sha, 0, cut], [sha, cut, end]]
    if split == "gap":
        spans[:] = [[sha, 0, start], [sha, cut, end]]
    if split == "child":
        rows.append(dict(kind="provision", node_key="next", parent_key="host",
                         segments=[[sha, start, end]]))
    return rows, {sha: data}, start


@pytest.mark.parametrize("marker", ["Article 2. Scope", "Artículo 2. Objeto", "第二条 目的"])
@pytest.mark.parametrize("split", [
    "whole",
    pytest.param("touch", marks=pytest.mark.xfail(raises=AssertionError, reason="FLAG-10327")),
    "gap",
    "child",
])
def test_boundaries(marker, split):
    rows, blobs, start = rows_for("Article 1. Title", marker, split)
    hits = A.scan_tree(rows, blobs.__getitem__)
    assert any(h.node_key == "host" and h.cls == "provision" and h.conf == "high"
               and h.offset == start for h in hits) == (split in ("whole", "touch"))
