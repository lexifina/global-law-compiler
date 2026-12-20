"""Read-only tests of a *materialised* key set (not a parser input profile).

Call origin only for a single rendition text. A component of a multi-file
instrument need not have the tree's acquisition. For shape checks supply a
whole tree and flagged not_read markers or None when that bit is unavailable.
"""
from collections import defaultdict
from hashlib import sha256
from struct import pack


def origin(text_acquisitions, tree=None, rendition=None):
    choices = set(text_acquisitions) - {None}
    claimed = {tree, rendition} - {None}
    if len(claimed) > 1:
        return 'conflict'
    if not choices:
        return 'missing'
    if claimed - choices:
        return 'absent'
    return 'ambiguous' if not claimed and len(choices) > 1 else 'bound'


def _hash(tag, domain, args):
    parts = [b'glc-hash/1\0', pack('>I', len(domain)), domain, pack('>I', len(args))]
    for x in args:
        v = str(x).encode()
        parts.extend((pack('>Q', len(v)), v))
    return tag + ':' + sha256(b''.join(parts)).hexdigest()


def check_shape(tree, rows):
    """Yield local failures. Compare parents with the *recorded* child hashes
    to locate the faulty computation, not a cascade above it.
    """
    by_id, children = {}, defaultdict(list)
    for n, parent, order, kind, content, subtree, unread in rows:
        if n in by_id:
            yield 'duplicate', n
            continue
        by_id[n] = kind, content, subtree, unread
        children[parent].append((order, n))
    stack = [(root, ()) for _, root in children[None]]
    if len(stack) != 1:
        yield 'root', tree
    seen = set()
    while stack:
        n, path = stack.pop()
        seen.add(n)
        if _hash('n', b'node', (tree,) + path) != n:
            yield 'path', n
        kind, content, subtree, unread = by_id[n]
        parts = [content, kind, 'not_read' if unread else 'read']
        orders = set()
        for step, child in sorted(children.get(n, ())):
            if type(step) is not int or step < 1 or step in orders:
                yield 'order', child
            orders.add(step)
            stack.append((child, path + (step,)))
            parts.extend((by_id[child][0], by_id[child][2]))
        if _hash('b', b'subtree', parts) != subtree:
            if unread is None:
                parts[2] = 'not_read'
                if _hash('b', b'subtree', parts) == subtree:
                    continue
            yield 'subtree', n
    for n in by_id.keys() - seen:
        yield 'detached', n
