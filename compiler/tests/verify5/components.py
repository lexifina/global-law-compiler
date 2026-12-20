"""Check the folder profile against independent held hashes and stored blobs.

Use on both runs. Supply direct file divisions only, and an acquisition index
with unique ids. The held map must be computed separately, not from the store.
The manifest order is tested against the persisted order, not a claim about
whether the latter reflects the published table of contents.
"""
from hashlib import sha256
from unicodedata import normalize


def component_errors(row, tree, rendition, root, divisions, acqs, held, blob, recipe, rendition_key):
    tid, items = tree['tree_id'], row['components']
    if not items:
        return [('no inputs', tid)]
    errors, expected, paths, ids = [], {}, set(), set()
    if tree.get('acquisition') != items[0]['acquisition_id'] or row['tree_id'] != tid:
        errors.append(('binding', tid))
    for item in items:
        aid, h, path = item['acquisition_id'], item['source_sha256'], item['path']
        if aid in ids or path in paths:
            errors.append(('duplicate input', path))
        ids.add(aid)
        paths.add(path)
        acq = acqs.get(aid, {})
        if acq.get('source_sha256') != h:
            errors.append(('acquisition', aid))
        name = acq.get('path', '')
        if not name or not path.endswith('/' + name) or acq.get('retrieved_from') != 'file:' + path:
            errors.append(('path', path))
        if held.get(path) != h:
            errors.append(('held', path))
        data = blob(h)
        if data is None or sha256(data).hexdigest() != h:
            errors.append(('raw', path))
            continue
        try:
            text = normalize('NFC', data.decode().replace('\r\n', '\n').replace('\r', '\n')).encode()
        except UnicodeDecodeError:
            errors.append(('utf8', path))
            continue
        tx = sha256(text).hexdigest()
        if tx not in expected:
            if blob(tx) != text:
                errors.append(('normalized', path))
            expected[tx] = ([tx, 0, len(text), None], [])
        expected[tx][1].append(name)
    if not expected:
        return errors
    fmt = 'marked_text' if items[0]['path'].lower().endswith(('.md', '.markdown')) else 'plain_text'
    parts = [(tx, recipe) for tx in expected]
    if (rendition.get('format') != fmt or rendition.get('text') != parts[0][0]
            or rendition.get('components') != [list(p) for p in parts]):
        errors.append(('components', tid))
    rid = rendition_key(rendition['expression'], fmt, parts)
    if not rid == rendition['rendition_id'] == tree['rendition'] == row['rendition']:
        errors.append(('rendition', tid))
    root_key = tree['root_key']
    if root['node_key'] != root_key or root.get('segments') != [s for s, _ in expected.values()]:
        errors.append(('root', root_key))
    if len(divisions) != len(expected):
        errors.append(('file count', tid))
    ordered = sorted(divisions, key=lambda d: d['ord'])
    for div, (extent, names) in zip(ordered, expected.values()):
        ext = div.get('ext') or {}
        if (div['parent_key'] != root_key or div.get('segments') != [extent]
                or ext.get('file') != names[0] or ext.get('twins', []) != names[1:]):
            errors.append(('division', names[0]))
    return errors
