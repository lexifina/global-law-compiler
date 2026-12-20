"""P8 check of persisted node page pointers against independently extracted layers."""
from bisect import bisect_left
from collections import Counter


class Layer:
    def __init__(self, raw):
        self.pages, self.ends = [], []
        self.digest = raw['text_sha256']
        pos = 0
        for page, a, z in raw['pm']:
            if not a == pos < z or (self.pages and self.pages[-1] >= page):
                raise ValueError('invalid printed page map')
            self.pages.append(page)
            self.ends.append(z)
            pos = z
        if (not pos or pos != raw['text_bytes'] or
                sorted(self.pages + raw['blank']) != list(range(1, raw['pages'] + 1))):
            raise ValueError('incomplete page partition')

    def bounds(self, segments):
        if not segments:
            raise ValueError('empty span')
        end = 0
        for text, a, z, _ in segments:
            if text != self.digest or not end <= a < z <= self.ends[-1]:
                raise ValueError('unbound or unordered span')
            end = z
        return [self.pages[bisect_left(self.ends, p)] for p in (segments[0][1] + 1, end)]


def _index(rows, key):
    out = {}
    for row in rows:
        if not row[key] or row[key] in out:
            raise ValueError(f'invalid {key}')
        out[row[key]] = row
    return out


def inspect_sample(layers, texts, renditions, trees, nodes):
    """Join by document identity and acquisition, not just a possibly repeated text hash."""
    raw = {'w:un/' + k: v for k, v in _index(layers, 'id').items()}
    text = _index(texts, 'acquisition')
    rend = _index(renditions, 'rendition_id')
    tree = _index(trees, 'tree_id')
    if not (raw and Counter(t['rendition'] for t in tree.values()) == Counter(rend.keys())
            and Counter(r['ext']['source_work'] for r in rend.values()) == Counter(raw.keys())
            and Counter(r['ext']['acquisition'] for r in rend.values()) == Counter(text.keys())):
        raise ValueError('sample mapping is not one to one')
    by_tree, ids = {}, {}
    for tid, row in tree.items():
        r = rend[row['rendition']]
        held = raw[r['ext']['source_work']]
        u = text[r['ext']['acquisition']]
        if not (u['text_sha256'] == held['text_sha256'] == r['text'] and
                u['source_sha256'] == held['source_sha256'] and u['page_map'] == held['pm'] and
                u['ext']['stream_sha256'] == held['raw_sha256'] and
                u['ext']['pages'] == held['pages'] and u['ext']['blank_pages'] == held['blank']):
            raise ValueError('layer differs: ' + held['id'])
        by_tree[tid], ids[tid] = Layer(held), held['id']
    seen, roots, errors = set(), set(), []
    kinds = Counter()
    for node in nodes:
        tid, key = node['tree_id'], node['node_key']
        if not key or key in seen or tid not in tree:
            raise ValueError('broken node binding')
        seen.add(key)
        if key == tree[tid]['root_key']:
            roots.add(tid)
        expected = by_tree[tid].bounds(node['segments'])
        actual = (node.get('ext') or {}).get('page')
        if actual != expected or any(type(x) is not int for x in actual):
            errors.append(dict(id=ids[tid], node=key, expected=expected, actual=actual))
        kinds[node['kind']] += 1
    if roots != tree.keys():
        raise ValueError('missing root')
    return dict(trees=len(tree), pages=sum(v['pages'] for v in raw.values()),
                blank=sum(len(v['blank']) for v in raw.values()), nodes=len(seen),
                correct=len(seen) - len(errors), errors=errors, kinds=dict(kinds))
