"""Compare independent reads of an unpacked shard's explicit audit surface.

Include manifest, selected sidecars, tables and loose blobs, each exactly once.
Neither metadata nor this test authenticates the producer or proves atomicity.
"""
from hashlib import sha256
import json
import re


def fingerprint(rows):
    leaves = {}
    for name, size, digest in rows:
        if (name in leaves or {'', '.', '..'}.intersection(name.split('/')) or
                type(size) is not int or size < 0 or not re.fullmatch('[0-9a-f]{64}', digest)):
            raise ValueError('invalid or duplicate leaf')
        if name.startswith('blobs/') and name != 'blobs/' + digest:
            raise ValueError('content address mismatch')
        leaves[name] = (size, digest)
    if 'manifest.json' not in leaves:
        raise ValueError('manifest required')
    data = json.dumps(leaves, sort_keys=True, separators=(',', ':')).encode()
    return len(leaves), sum(s for s, _ in leaves.values()), sha256(data).hexdigest()


def compare_cut(first_bytes, staged, independent):
    """Initial byte total covers the same files, including blobs."""
    observed = fingerprint(staged)
    if observed != fingerprint(independent):
        return 'different'
    return 'consistent' if observed[1] == first_bytes else 'repinned'


def inventory_delta(before, after):
    """Use independent directory enumerations, not the sender's allow-list.

    Input (relative path, size, mtime_ns) per member. No changes here is
    weaker than hash agreement; metadata equality is only a reuse hint.
    """
    def index(rows):
        result = {}
        for path, size, mtime in rows:
            if not path or path in result or type(size) is not int or size < 0 or type(mtime) is not int:
                raise ValueError('invalid inventory')
            result[path] = size, mtime
        return result

    a, b = index(before), index(after)
    return {'added': sorted(b.keys()-a.keys()), 'removed': sorted(a.keys()-b.keys()),
            'changed': sorted(k for k in a.keys() & b.keys() if a[k] != b[k])}
