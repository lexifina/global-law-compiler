"""A coverage screen, not a policy on which text a provision incorporates.

Pass the component intervals selected before heading/label removal. Return
nonblank gaps by witness node (overlapping gaps are not additive). Exclusions
prune whole subtrees. Inputs must already have validated UTF-8 boundaries.
"""
from collections import defaultdict

if __package__:
    from .whole import normal, span_ok
else:
    from whole import normal, span_ok


def omitted(blobs, rows, root, selected, *, exclude):
    children = defaultdict(list)
    by_id = {}
    for node, parent, kind, spans in rows:
        if node in by_id:
            raise ValueError('duplicate')
        by_id[node] = kind, spans
        children[parent].append(node)
    coverage = defaultdict(list)
    for component, i, j in sorted(selected):
        coverage[component].append((i, j))
    stack, visited, gaps = [root], set(), []
    while stack:
        node = stack.pop()
        if node in visited:
            raise ValueError('cycle')
        visited.add(node)
        kind, spans = by_id[node]
        if kind in exclude:
            continue
        stack.extend(children[node])
        for component, i, j in spans:
            for start, end in [*coverage[component], (j, j)]:
                k = min(start, j)
                if i < k and normal(blobs[component][i:k].decode()):
                    gaps.append((node, component, i, k))
                i = max(i, end)
                if i >= j:
                    break
    return sorted(gaps)


def after_label(data, spans, printed_label):
    """Replay a single-component contiguous extent with inline address.

    Only for profiles defining a hull (including intervening whitespace).
    Supply the provision AND its direct caption intervals. Removing the
    address from just the body may truncate text at a later reference.
    """
    parts = list(spans)
    if len({h for h, _, _ in parts}) != 1:
        raise ValueError('expected one component')
    if not all(span_ok(data, i, j) for _, i, j in parts):
        raise ValueError('invalid interval')
    start = min(i for _, i, _ in parts)
    end = max(j for _, _, j in parts)
    text = data[start:end].decode('utf-8')
    if printed_label is None:
        return text
    _, found, rest = text.partition(printed_label)
    if not found:
        raise ValueError('no printed address in extent')
    return rest


def coincident(data, left, right):
    """A strict witness: same nonblank contiguous interval in the same layer.

    Compare ordered direct spans, not hulls, subtree spans or normalized
    strings. Caller binds component ids to the same UTF-8 blob by digest.
    Discontiguous selections remain unconfirmed, not proved different.
    """
    def interval(parts):
        first = last = layer = None
        for h, i, j in parts:
            if not h or not span_ok(data, i, j) or i == j:
                return None
            if last is None:
                layer, first = h, i
            elif h != layer or i != last:
                return None
            last = j
        if last is not None and data[first:last].decode().strip():
            return layer, first, last
        return None

    value = interval(left)
    return value is not None and value == interval(right)
