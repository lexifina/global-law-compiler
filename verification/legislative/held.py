"""Compare reconstructed raw blobs to fresh hashes of immutable holdings.

Supply a reviewed holding -> absolute directory map, not paths computed from
untrusted URLs. Apply once per shard; also check draw, acquisition coverage,
text extraction and span replay separately. No raw source copied here.
"""
from hashlib import file_digest
from pathlib import Path
from draw import sha, guard


def fingerprints(root, roots, acquisitions):
    for a in acquisitions:
        home, name = a['holding'], a['path']
        d = guard(root, roots[home])
        rel = Path(name)
        if not rel.parts or rel.is_absolute() or '..' in rel.parts:
            raise ValueError('not relative')
        p = guard(d, d / rel)
        if not p.is_file():
            raise ValueError('not a file')
        before = p.stat()
        with p.open('rb') as f:
            digest = file_digest(f, 'sha256').hexdigest()
        after = p.stat()
        if (before.st_ino, before.st_size, before.st_ctime_ns) != (
                after.st_ino, after.st_size, after.st_ctime_ns):
            raise ValueError('changed during reading')
        yield dict(id=a['acquisition_id'], home=home, name=name,
                   path=sha(str(p).encode()), bytes=before.st_size, digest=digest)


def bind(acquisitions, readings, raw):
    by_id = {}
    for r in readings:
        if not r['id'] or r['id'] in by_id:
            raise ValueError('missing or ambiguous acquisition')
        by_id[r['id']] = r
    failed = []
    n = len(by_id)
    for a in acquisitions:
        k = a['acquisition_id']
        if k not in by_id:
            raise ValueError('unread or duplicate acquisition')
        r = by_id.pop(k)
        h = a['source_sha256'].removeprefix('sha256:')
        if (r['name'] != a['path'] or r['home'] != a['holding'] or r['digest'] != h or
                h not in raw or len(raw[h]) != r['bytes'] or sha(raw[h]) != h):
            failed.append(k)
    if not n or by_id:
        raise ValueError('unmatched or empty readings')
    return dict(drawn=n, matched=n-len(failed), exceptions=failed)
