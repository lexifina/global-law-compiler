"""Fingerprint a saved pilot independently of the compiler, without modifying it.

Usage: python reference.py /path/to/archived/bundle
Input: pilot Bundle.save format (already canonical JSON, one object per line).
"""
import hashlib
import json
import sys
from pathlib import Path


def fingerprint(root):
    m = json.loads((root / 'manifest.json').read_bytes())
    digest = hashlib.sha256()
    rows = {}
    tables = {}
    for p in sorted((root / 'tables').glob('*.jsonl'), key=lambda p: p.stem):
        data = p.read_bytes()
        tables[p.stem] = {'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data)}
        lines = data.splitlines(keepends=True)
        rows[p.stem] = len(lines)
        digest.update(p.stem.encode() + b'\0')
        for line in sorted(lines):
            digest.update(line)
    tree = json.dumps({'tables': tables}, sort_keys=True, ensure_ascii=False,
                      separators=(',', ':')).encode()
    index = hashlib.sha256()
    paths = sorted((root / 'blobs').iterdir())
    for p in paths:
        h = hashlib.sha256(p.read_bytes())
        if h.hexdigest() != p.name:
            raise ValueError(p.name)
        digest.update(p.name.encode() + h.digest())
        index.update(p.name.encode() + b'\n')
    if not tables or not paths or m.get('digest', digest.hexdigest()) != digest.hexdigest():
        raise ValueError('incomplete or inconsistent archive')
    for name in rows:
        tables[name]['rows'] = rows[name]
    return dict(source=m.get('pin') or m['input']['corpus_pin'], run=m['run'],
                implementation=m['implementation'], key_spec=m['key_spec'],
                tree_sha256=hashlib.sha256(tree).hexdigest(), tables=tables,
                blobs=dict(count=len(paths), index_sha256=index.hexdigest()),
                bundle_sha256=digest.hexdigest())


if __name__ == '__main__':
    print(json.dumps(fingerprint(Path(sys.argv[1])), indent=2, sort_keys=True))
