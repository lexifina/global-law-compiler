"""Interim direct observations using the pinned checks and identity packages.

No acceptance decision. Inspect the denominators, any extraction, source map,
stated counts, eligible draw, rerun, spots and flags separately. For ordinary
one-extent-per-component legislative samples, not a general bundle reader.
"""
from collections import defaultdict
from compiler.ids import keys
from glcv import checks as c
from glcv.checks import Index, sha
from glcv.bundle import Bundle


def paths(ix):
    if (not ix.nodes or not ix.trees or ix.dup_keys or
            len(ix.trees) != len(ix.b.rows('tree')) or not c.c04_tree(ix)['ok']):
        raise ValueError('invalid forest')
    out = {}
    for n in ix.nodes:
        path = ix.ord_path(n)
        if not path or path[0] != 1 or any(type(o) is not int or o < 1 for o in path):
            raise ValueError('bad ordinal')
        coord = n['tree_id'], tuple(path[1:])
        if coord in out:
            raise ValueError('ambiguous path')
        out[coord] = n['node_key']
    return out


def _raw(ix, text):
    t = ix.texts[text]
    src = t['source_sha256']
    aq = ix.acq[t['acquisition']]
    data = ix.b.blobs[c.bare(src)]
    return (aq['source_sha256'] == src and sha(data) == c.bare(src)
            and len(data) == ix.sources[src]['bytes'])


def _replay(ix, tree, rendition):
    root = ix.by_key[tree['root_key']]
    expected = rendition.get('ext', {}).get('components') or [rendition['text']]
    ext = ix.extent(root)
    if sorted(expected) != sorted(t for t, s, e in ext) or len(set(expected)) != len(expected):
        return False
    rebuilt, gaps = c.replay_tree(ix, root)
    for t, s, e in ext:
        data = ix.text_bytes(t)
        if not data or data[:s].strip() or data[e:].strip():
            return False
        if rebuilt[t] != data[s:e] or sha(data[:s] + rebuilt[t] + data[e:]) != c.bare(t):
            return False
        if not _raw(ix, t):
            return False
    return bool(ext)


def _marked(ix, tree):
    # Count text intervals *after* subtracting child envelopes. Unlike a union,
    # a partition exposes exact duplicates and overlaps hidden by empty spans.
    root = ix.by_key[tree['root_key']]
    intervals = defaultdict(list)
    for n in ix.tree_nodes[tree['tree_id']]:
        kind = n['kind']
        if kind not in c.spec.KINDS:
            return False
        if kind == 'unparsed' and not (n.get('reason') or n.get('ext', {}).get('reason')):
            return False
        if kind in c.spec.CONTAINER and ix.own_words(n).strip():
            return False
        for t, start, end in ix.own_pieces(n):
            if start != end:
                intervals[t].append((start, end))
    for t, a, b in ix.extent(root):
        data = ix.text_bytes(t)
        pos = 0
        for s, e in sorted(intervals.pop(t, ())):
            if not pos <= s < e <= len(data) or data[pos:s].decode().strip():
                return False
            pos = e
        if data[pos:].decode().strip():
            return False
    return not intervals


def inspect(b):
    ix = Index(b)
    coords = paths(ix)
    rows = [f(ix) for f in (c.c01_source_hash, c.c01_text_hash, c.c01_replay_source,
                            c.c02_content_model, c.c03_spans, c.c03_inside_parent,
                            c.c03_sibling_overlap, c.c03_replay, c.c03_counts, c.c04_tree)]
    node_hits = tree_hits = exact = classified = 0
    misses = defaultdict(list)
    rend = {r['rendition_id']: r for r in b.rows('rendition')}
    if len(rend) != len(b.rows('rendition')):
        raise ValueError('ambiguous rendition')
    for (tid, path), key in coords.items():
        if keys.node_key(tid, path) == key:
            node_hits += 1
        elif len(misses['node']) < 3:
            misses['node'].append((tid, path, key))
    for tid, tree in ix.trees.items():
        r = rend[tree['rendition']]
        spec = tree['build_spec']
        try:
            if {"run", "time", "timestamp", "run_id"}.intersection(spec):
                raise keys.IdentityError("tree_key_field", "volatile build_spec")
            expected = keys.tree_key(r['work'], r['expression'], tree['rendition'],
                                     spec.get('digests', spec))
        except keys.IdentityError:
            expected = None
        if tid == expected:
            tree_hits += 1
        else:
            misses['tree'].append(tid)
        if _replay(ix, tree, r):
            exact += 1
        else:
            misses['replay'].append(tid)
        if _marked(ix, tree):
            classified += 1
        else:
            misses['ownership'].append(tid)
    return dict(observations=rows, trees=len(ix.trees), nodes=len(coords), exact=exact,
                classified=classified, node_keys=node_hits, tree_keys=tree_hits,
                examples={k: v[:5] for k, v in misses.items() if v})


def controls(b):
    """Additional plants against the actual identity path, on one nontrivial tree.

    The shared planted suite runs separately. A dirty selected base is not
    evidence of rejection. Never edit a store or even the loaded original.
    """
    from copy import deepcopy
    from glcv import keys as legacy, planted
    ix = Index(b)
    t = next(t for t, ns in ix.tree_nodes.items() if len(ns) >= 2)
    r = ix.trees[t]['rendition']
    selected = dict(b.tables, tree=[ix.trees[t]], node=ix.tree_nodes[t],
                    rendition=[z for z in b.rows('rendition') if z['rendition_id']==r])
    base = Bundle(b.manifest, selected, b.blobs)
    def clean(target):
        evidence = inspect(target)
        return (evidence['tree_keys'] == 1 and evidence['node_keys'] == len(ix.tree_nodes[t]))
    if not clean(base):
        raise ValueError('dirty identity base')
    results = {}
    for name in ('timestamp', 'child_digest', 'schema', 'prefixed', 'legacy', 'legacy_prefixed'):
        bundle = Bundle(b.manifest, dict(selected,tree=deepcopy(selected['tree']),
                                        node=deepcopy(selected['node'])), b.blobs)
        tree, = bundle.rows('tree')
        nodes = bundle.rows('node')
        if name == 'timestamp':
            planted.tree_id_timestamp(bundle)
        elif name == 'child_digest':
            child = next(n for n in nodes if n.get('parent_key') and
                         not ix.children.get(n['node_key']))
            child['node_key'] = 'n:' + '2'*64
        elif name == 'schema':
            spec = tree['build_spec']
            digests = spec.get('digests',spec)
            digests['schema'] = sha(digests['schema'].encode())
        else:
            convert = legacy.node_key if 'legacy' in name else keys.node_key
            remap = {n['node_key']: convert(t, ix.ord_path(n)[0 if 'prefixed' in name else 1:])
                     for n in nodes}
            tree['root_key'] = remap[tree['root_key']]
            for n in nodes:
                n['node_key'] = remap[n['node_key']]
                if n.get('parent_key'):
                    n['parent_key'] = remap[n['parent_key']]
        results[name] = not clean(bundle)
    return dict(tree=t, total=len(results), rejected=sum(results.values()), plants=results)
