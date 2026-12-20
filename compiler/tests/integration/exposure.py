"""Reconstruct the flat stats index's coverage policy without opening its paths."""
import re


_FLAT = re.compile(r'/data/lint/ast-store/(glc-[a-z0-9-]+)/gen([1-9][0-9]*)/s[0-9]+/stats\.jsonl')


def rollup(items, generations):
    out = {j: dict(latest=max(nums, default=None), counts={}, outside=[], visible=None)
           for j, nums in generations.items()}
    seen = set()
    for path, (_, values) in items:
        m = _FLAT.fullmatch(path)
        if (not m or path in seen or len(values) != 5 or
                not all(type(v) is int and v >= 0 for v in values)):
            raise ValueError('invalid flat counter')
        seen.add(path)
        job, n = m.groups()
        n = int(n)
        r = out.setdefault(job, dict(latest=None, counts={}, outside=[], visible=None))
        totals = r['counts'].setdefault(n, [0] * 6)
        for i, v in enumerate([1, *values]):
            totals[i] += v
    for j, r in out.items():
        available = set(generations.get(j, []))
        r['outside'] = sorted(set(r['counts']) - available)
        r['visible'] = max(available.intersection(r['counts']), default=None,
                           key=lambda n: (r['counts'][n][4], n))
    return out
