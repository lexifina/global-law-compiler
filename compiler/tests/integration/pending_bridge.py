"""One strictly aligned repository-act tree pair, inside a fixed issuer.

Both adapters use the same 80-bit suffix of the path-based work address
(first 20 hex characters of the hash). Matching it is a continuity probe,
not proof that two provisions are identical or text has stayed fixed.
"""
from collections import Counter, defaultdict
import re


def bridge(previous, candidates, blank):
    """Compare old draft keys with (address digest, expression) occurrences."""
    new = defaultdict(list)
    for address, expr in candidates:
        if not re.fullmatch('[0-9a-f]{20}', address) or not expr:
            raise ValueError('bad candidate')
        new[address].append(expr)
    seen = set()
    counts = Counter()
    for key in previous:
        if not re.fullmatch('p:.+-[0-9a-f]{20}', key):
            raise ValueError('bad old draft')
        addr = key[-20:]
        if addr in seen:
            raise ValueError('nonunique old fold')
        seen.add(addr)
        hits = new.pop(addr, [])
        if not hits:
            counts['absent'] += 1
        elif len(hits) == 1:
            counts['singleton'] += 1
            counts['empty singleton'] += hits[0] == blank
        else:
            counts['multiple'] += 1
            counts['many e'] += len(set(hits)) > 1
            counts['ambiguous rows'] += len(hits)
    counts['new groups'] = len(new)
    for group in new.values():
        counts['new rows'] += len(group)
        counts['new singletons'] += len(group) == 1
    return counts
