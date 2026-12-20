"""Trace verifier observations across two draws of the same source files.

`python -m compiler.tests.gazette.relocate OLD_SHARD NEW_SHARD CASES.json`

Read the old key, span and absolute byte together. Old keys can refer to
containers, so they cannot be used to infer the new owner. Project to a
physical leaf in the new tree, never skipping non-whitespace. This only
locates observations for review; a new node key is not evidence of a fix.
"""
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path


def _rows(path):
    with path.open(encoding='utf-8') as rows:
        yield from map(json.loads, rows)


def _load(root, cases):
    texts = defaultdict(set)
    for row in _rows(root / 'tables/text.jsonl'):
        texts[row['source_sha256']].add(row['text_sha256'])
    trees, docs = {}, {}
    for stat in _rows(root / 'stats.jsonl'):
        item = stat['eligible_id']
        if item not in cases:
            continue
        tree = stat['tree_id']
        source = stat['source_sha256']
        if tree in trees or item in docs or len(texts[source]) != 1:
            raise ValueError(f'{item}: ambiguous document')
        digest, = texts[source]
        if len(digest) != 64 or any(c not in '0123456789abcdef' for c in digest):
            raise ValueError('bad digest')
        blob = (root / 'blobs' / digest).read_bytes()
        if sha256(blob).hexdigest() != digest:
            raise ValueError(f'{item}: corrupt blob')
        trees[tree] = item
        docs[item] = source, digest, blob, []
    if docs.keys() != cases.keys():
        raise ValueError('incomplete case coverage')
    for node in _rows(root / 'tables/node.jsonl'):
        if node['tree_id'] not in trees:
            continue
        _, digest, data, nodes = docs[trees[node['tree_id']]]
        (h, a, b, _), = node['segments']
        if h != digest or not 0 <= a < b <= len(data):
            raise ValueError('invalid text coordinates')
        nodes.append((a, b, node))
    return docs


def compare(old, new, cases):
    previous, current = _load(old, cases), _load(new, cases)
    result = []
    for item, charges in cases.items():
        source, digest, data, nodes = current[item]
        if previous[item][:2] != (source, digest):
            raise ValueError(f'{item}: changed source or text')
        leaves = [(a, b, n) for a, b, n in nodes if n['kind'] not in ('division', 'instrument')]
        for charge in charges:
            offset = charge['offset']
            prior, = [n for a, b, n in previous[item][3] if a <= offset < b
                      and n['node_key'] == charge['key'] and charge['span'] == [a, b]]
            found = [(a, b, n) for a, b, n in leaves if a <= offset < b]
            if not found:
                nxt = min((a for a, _, _ in leaves if a > offset), default=len(data))
                if data[offset:nxt].strip():
                    raise ValueError(f'{item}: lost text')
                found = [(a, b, n) for a, b, n in leaves if a == nxt]
            (start, end, node), = found
            result.append(dict(eligible_id=item, digest=digest, prior=prior['node_key'],
                               offset=offset, category=charge['category'], start=start, end=end,
                               key=node['node_key'], kind=node['kind'], quality=node['quality'],
                               role=node.get('ext', {}).get('role'), label=node.get('label_raw')))
    return result


if __name__ == '__main__':
    import sys
    before, after, flags = map(Path, sys.argv[1:])
    for record in compare(before, after, json.loads(flags.read_bytes())):
        print(json.dumps(record, ensure_ascii=False, sort_keys=True))
