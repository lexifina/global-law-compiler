"""Historical subtree and first-line policy for differential expression tests."""


def extent(node, children):
    """Enclosing range on the principal layer, including through other layers."""
    layer = node['segments'][0][0]
    stack = [node]
    seen = set()
    spans = []
    while stack:
        row = stack.pop()
        key = row['node_key']
        if key in seen:
            raise ValueError('revisited occurrence')
        seen.add(key)
        stack.extend(children.get(key, ()))
        spans.extend((a, b) for h, a, b, *_ in row['segments'] if h == layer)
    return layer, min(x for x, _ in spans), max(y for _, y in spans)


def local_words(text, label):
    """Replay the literal first-line or counted-provision policy independently."""
    if label:
        line, sep, body = text.partition('\n')
        _, found, rest = line.partition(label)
        if not found:
            return text
        return rest.lstrip(' .:\t') + sep + body
    lines = text.split('\n')
    for i, line in enumerate(lines):
        raw = line.strip(' \t\r\v\f')
        if not raw and i or raw.startswith('#'):
            continue
        if i + 1 < len(lines) and raw.startswith('（') and raw.endswith('）'):
            continue
        return '\n'.join(lines[i:])
    return ''
