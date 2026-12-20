"""Compare a consumer's explicit path pattern against a safe pinned inventory.

No file discovery or access here. The caller must have checked the inventory
for seals, staging directories and symlinks before acquiring it.
"""
from collections import Counter, defaultdict
from fnmatch import fnmatchcase
import re


UNITS = {'glc-f-courts', 'glc-f-courts-2', 'glc-f-courts-repo', 'glc-p9-lang'}


def audit(inventory, pattern):
    result = defaultdict(Counter)
    seen = set()
    pattern = pattern.split('/')
    for shard, trees, present in inventory:
        parts = shard.split('/')
        job = parts[0]
        if (shard in seen or 'coe-ecthr' in shard.lower() or
                not re.fullmatch(r'glc-(?:f|p[1-9])-[a-z0-9-]+', job) or
                len(parts) not in (2, 3, 4) or not re.fullmatch(r'gen[0-9]+', parts[1]) or
                (len(parts) == 4 and (job not in UNITS or not re.fullmatch(
                    r'[a-z][a-z0-9-]+', parts[2]))) or
                (len(parts) == 2 and job != 'glc-p2-ee') or
                (len(parts) > 2 and not re.fullmatch(r's[0-9]+', parts[-1]))):
            raise ValueError('invalid or repeated shard')
        seen.add(shard)
        parts.append('stats.jsonl')
        matches = len(parts) == len(pattern) and all(
            fnmatchcase(part, glob) for part, glob in zip(parts, pattern))
        key = 'absent' if not present else 'matched' if matches else 'missed'
        result[job][key] += 1
        result[job][key + '_trees'] += trees
    return dict(result)


def attempts(records, trees):
    """Flag aggregate gaps. A zero residual does not prove a bijection."""
    rows = errors = 0
    for record in records:
        rows += 1
        errors += bool(record.get('error'))
    return dict(rows=rows, errors=errors, extra=rows - trees,
                residual=rows - trees - errors)


def reconcile(records, trees, functional):
    """Count matching credits once per tree within a pinned shard."""
    remaining = set()
    for key in trees:
        if not key or key in remaining:
            raise ValueError('invalid tree inventory')
        remaining.add(key)
    done = set()
    c = Counter()
    for row in records:
        key = row.get('tree_id')
        if not key:
            kind = 'no_id'
        elif key in done:
            kind = 'duplicate'
        elif key not in remaining:
            kind = 'unknown'
        else:
            done.add(key)
            remaining.remove(key)
            kind = 'matched'
        c[kind] += 1
        if functional(row):
            c['positive_without_id' if not key else 'positive_' + kind] += 1
    c['unreported'] = len(remaining)
    return c
