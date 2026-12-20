"""Read-only extraction of compact per-tree records from one build-store shard.

Input: the shard's tables (node, reference, index_act, rendition, tree) as byte streams.
Output: one JSON line per tree with the instrument identity, the provisions
(label, key used for the flat-index crosswalk, container, heading presence)
and the references carried by the tree. Nothing in the store is changed.
"""
import gzip, re, sys
import jsonshim as orjson

KEEP = (b'"kind":"instrument"', b'"kind":"provision"', b'"kind":"annex"',
        b'"kind":"division"', b'"kind":"heading"')
KEEPK = {'instrument', 'provision', 'annex', 'division', 'heading'}


def _open(path):
    if path == '-':
        return sys.stdin.buffer
    return gzip.open(path, 'rb') if path.endswith('.gz') else open(path, 'rb')


def prov_key(ext, label):
    """Key used to meet the flat index: path list, label_key, or file stem."""
    ext = ext or {}
    if ext.get('path'):
        return '/'.join(ext['path'])
    if ext.get('label_key'):
        return ext['label_key']
    if ext.get('file'):
        return 'file:' + ext['file']
    return None


def first_seg(segs):
    """(blob, start) of a node's first segment, or None."""
    best = None
    for sg in segs or []:
        if isinstance(sg, (list, tuple)) and len(sg) >= 2 and isinstance(sg[1], int):
            if best is None or sg[1] < best[1]:
                best = (sg[0], sg[1])
    return best


def doc_order(nodes, order):
    """Provision keys in document order.

    Node files need not list provisions in document order (a builder may write
    the provisions inside divisions after the top-level ones). When every
    provision has a segment and all of them lie in one blob, sort by the first
    segment start; otherwise keep file order (multi-blob trees have offsets per
    blob, which do not compare)."""
    pk = [nk for nk in order if nodes[nk]['k'] == 'provision']
    ss = [nodes[nk].get('s') for nk in pk]
    if not pk or any(x is None for x in ss) or len({x[0] for x in ss}) != 1:
        return pk
    idx = {nk: i for i, nk in enumerate(pk)}
    return sorted(pk, key=lambda nk: (nodes[nk]['s'][1], idx[nk]))


def finish(tid, nodes, order):
    root = None
    inst = {}
    provs = []
    has_head = set()
    for nk in order:
        n = nodes[nk]
        if n['k'] == 'heading' and n['p']:
            has_head.add(n['p'])
    for nk in order:
        n = nodes[nk]
        if n['k'] == 'instrument' and root is None:
            root = nk
            inst = n.get('x') or {}
    for nk in doc_order(nodes, order):
        n = nodes[nk]
        # container: nearest annex ancestor (label) or root; nesting depth in provisions
        p, cont, depth, parent_prov, inq = n['p'], '', 0, None, 0
        guard = 0
        while p and p in nodes and guard < 200:
            q = nodes[p]
            if q['k'] == 'provision':
                depth += 1
                parent_prov = parent_prov or p
            if q['k'] == 'quote':
                inq = 1
            if q['k'] == 'annex' and not cont:
                cont = q.get('l') or 'ANNEX'
            p = q['p']
            guard += 1
        # heading: own child heading or a heading child of its direct non-provision parent
        par = nodes.get(n['p'])
        hh = nk in has_head or (par is not None and par['k'] == 'division'
                                and n['p'] in has_head)
        provs.append([n.get('l'), prov_key(n.get('x'), n.get('l')), cont, depth,
                      1 if hh else 0, nk, n.get('o'), inq])
    divs = sorted({nodes[nk].get('l') for nk in order
                   if nodes[nk]['k'] == 'division' and nodes[nk].get('l')})
    annexes = [nodes[nk].get('l') for nk in order if nodes[nk]['k'] == 'annex']
    return {'tree_id': tid, 'root': root, 'inst': inst, 'provs': provs,
            'divs': divs, 'annexes': annexes}


def nodes_by_tree(stream):
    tid, nodes, order = None, {}, []
    for line in stream:
        d = orjson.loads(line)
        if d['tree_id'] != tid:
            if tid is not None:
                yield finish(tid, nodes, order)
            tid, nodes, order = d['tree_id'], {}, []
        if d['kind'] not in KEEPK:
            # other kinds are kept only as links in the parent chain
            nodes[d['node_key']] = {'k': d['kind'], 'p': d.get('parent_key')}
            order.append(d['node_key'])
            continue
        n = {'k': d['kind'], 'p': d.get('parent_key'), 'l': d.get('label_raw'), 'o': d.get('ord')}
        if d['kind'] in ('instrument', 'provision'):
            n['x'] = d.get('ext')
        if d['kind'] == 'provision':
            n['s'] = first_seg(d.get('segments'))
        nodes[d['node_key']] = n
        order.append(d['node_key'])
    if tid is not None:
        yield finish(tid, nodes, order)


def norm_label(s):
    if s is None:
        return None
    s = s.strip().rstrip('.').strip()
    s = re.sub(r'^(section|sec|article|art|regulation|reg|rule|paragraph|para|§)\.?\s*', '', s, flags=re.I)
    return s.lower()


def tree_work(tree_row, rw):
    """(work, expression) of a tree row.

    A rendition id is a content hash, so two works with identical bytes share
    one rendition id; the rendition table then maps it to only one of them.
    The tree row's own work field is authoritative; the rendition map is the
    fallback for stores whose tree rows carry no work."""
    w0, e0 = rw.get(tree_row.get('rendition'), (None, None))
    w = tree_row.get('work') or w0
    e = (tree_row.get('build_spec') or {}).get('expression') or e0
    return (w, e)


def main(argv):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--node', required=True)
    ap.add_argument('--tree')
    ap.add_argument('--rendition')
    ap.add_argument('--index-act')
    ap.add_argument('--job', required=True)
    ap.add_argument('--shard', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    work = {}
    if a.rendition and a.tree:
        rw = {}
        for l in _open(a.rendition):
            d = orjson.loads(l); rw[d['rendition_id']] = (d.get('work'), d.get('expression'))
        for l in _open(a.tree):
            d = orjson.loads(l); work[d['tree_id']] = tree_work(d, rw)
    ia = {}
    if a.index_act:
        for l in _open(a.index_act):
            d = orjson.loads(l); ia[d.get('instrument_id')] = d
    n = 0
    with gzip.open(a.out, 'wb') as out:
        for rec in nodes_by_tree(_open(a.node)):
            w, e = work.get(rec['tree_id'], (None, None))
            rec.update({'job': a.job, 'shard': a.shard, 'work': w, 'expression': e,
                        'index_act': ia.get(w)})
            out.write(orjson.dumps(rec) + b'\n'); n += 1
    print(a.job, a.shard, 'trees', n, file=sys.stderr)


if __name__ == '__main__':
    main(sys.argv[1:])
