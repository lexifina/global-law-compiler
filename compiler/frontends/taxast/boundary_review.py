"""Optional native-tree handoff diagnostics. Never modifies or re-parses an import.

Run with shard directories as arguments. JSON lines to stdout; no source text.
Offsets address the rendition blob, not upstream file or XML coordinates.
"""
import json
import sys
from functools import lru_cache
from pathlib import Path

from compiler.frontends.common.boundaries import partition, split_points
from compiler.tests.glcv.bundle import Bundle
from compiler.tests.glcv.checks import Index
from compiler.tests.shared.absorb import Blobs, iter_trees


def candidates(rows, blob, ix=None):
    if not rows:
        return
    profile = rows[0]['ext']['tax']
    doc = profile['doc']
    # Take out the entire extent, not just the role-marked lead-in of a child.
    ix = ix or Index(Bundle(tables={'node': rows}))
    provisions = [r for r in rows if r['kind'] == 'provision']
    for row in provisions:
        parts = ix.own_pieces(row)
        for sha, u, v in parts:
            raw = blob(sha)
            if not raw or raw.startswith(b'%PDF-'):
                continue
            terminal = row is provisions[-1] and v == max(b for h, a, b in ix.extent(row) if h == sha)
            text = raw[u:v].decode('utf-8')
            pts = split_points(text, doc.get('lang'), doc.get('cc'), terminal)
            if pts:
                yield dict(file=profile['file'], node=row['ext']['tax'].get('id'),
                           blob=sha, piece=[u, v], review_only=True,
                           proposed=[[u+x, u+y, k] for x, y, k in partition(text, pts)])


def main(dirs):
    for d in dirs:
        path = Path(d).resolve()
        if any((p / 'SEALED.md').exists() for p in (path, *path.parents)):
            raise ValueError('sealed path')
        load = Blobs(str(path))
        for rows in iter_trees(str(path)):
            for record in candidates(rows, lru_cache(16)(load)):
                print(json.dumps(record))


if __name__ == '__main__':
    main(sys.argv[1:])
