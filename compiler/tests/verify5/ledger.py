"""Single-file draw ledger. Pass independently drawn IDs and verified skips.

Before calling, check the population, exclusions and sample order by digest_draw.
Also check source-to-tree binding and key links on *each* store. A bijection alone
will not detect a swap of two trees, or dereference a tree's root.
"""
from collections import Counter
from hashlib import sha256


def rank_bytes(seed, drawn, verified_skips):
    prefix = seed.encode() + b'\0'
    reasons = dict.fromkeys(drawn, 'sampled')
    if len(reasons) != len(drawn) or set(reasons).intersection(verified_skips):
        raise ValueError('repeated or excluded sample id')
    if not set(verified_skips.values()) <= {'tax profile', 'not held', 'not utf-8'}:
        raise ValueError('unexpected exclusion reason')
    reasons.update(verified_skips)
    lines = []
    for item, why in reasons.items():
        digest = sha256(prefix + item.encode()).hexdigest()
        lines.append(f'{digest}\t{item}\t{why}\n'.encode())
    return b''.join(sorted(lines))


def ledger_errors(sample, ranks, rows, first, second, seed, verified_skips, drawn):
    errors = []
    if sample != ''.join(item + '\n' for item in drawn).encode():
        errors.append('sample')
    if ranks != rank_bytes(seed, drawn, verified_skips):
        errors.append('ranks')
    if Counter(r.get('id') for r in rows) != Counter(drawn):
        errors.append('inputs')
    ids = Counter(r.get('tree_id') for r in rows)
    if not all(ids) or len(ids) != len(drawn) or any(n != 1 for n in ids.values()):
        errors.append('bijection')
    for name, trees in [('first', first), ('second', second)]:
        if Counter(t.get('tree_id') for t in trees) != ids:
            errors.append(name)
    return errors
