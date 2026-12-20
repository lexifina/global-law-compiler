"""Check stored tree and node keys, not a parallel list of suggested keys.

Use the frozen identity module as core. Traverse children from each root:
a parent walk ending at a missing row is not a valid ordinal path. Invoke
on each complete shard, alongside the separate component and rerun checks.
"""
from collections import defaultdict


def link_errors(trees, nodes, renditions, core):
    errors = []
    refused = getattr(core, "IdentityError", ValueError)
    seen = set()
    versions = defaultdict(list)
    roots = defaultdict(list)
    children = defaultdict(list)
    reached = set()
    for r in renditions:
        versions[r['rendition_id']].append(r)
    for n in nodes:
        tid, key, parent = n['tree_id'], n['node_key'], n.get('parent_key')
        if key in seen or not key:
            errors.append((tid, 'invalid or repeated node', key))
        seen.add(key)
        if parent is None:
            roots[tid].append(n)
        else:
            children[tid, parent].append(n)
    seen.clear()
    for tree in trees:
        tid, root, rid = tree['tree_id'], tree['root_key'], tree['rendition']
        if tid in seen:
            errors.append((tid, 'repeated tree'))
            continue
        seen.add(tid)
        if len(versions[rid]) != 1:
            errors.append((tid, 'rendition multiplicity', rid, len(versions[rid])))
        else:
            r = versions[rid][0]
            spec = tree.get('build_spec') or {}
            # The same rendition may serve more than one work. A tree's
            # explicit work takes priority; a second declaration must agree.
            work = tree.get('work', r.get('work'))
            if not isinstance(work, str) or not work.strip():
                errors.append((tid, 'invalid work', work))
                work = ''
            for k, value in [('work', work), ('expression', r.get('expression'))]:
                if k in spec and spec[k] != value:
                    errors.append((tid, 'different ' + k, rid))
            try:
                want = core.tree_key(work, r['expression'], rid, spec['digests'])
                if tid != want:
                    errors.append((tid, 'tree', want))
            except (KeyError, ValueError, TypeError, refused) as e:
                errors.append((tid, 'tree refused', str(e)))
        if [n['node_key'] for n in roots[tid]] != [root]:
            errors.append((tid, 'root', root))
        stack = [(n, []) for n in roots[tid]]
        while stack:
            n, path = stack.pop()
            key = n['node_key']
            if (tid, key) in reached:
                errors.append((tid, 'revisited', key))
                continue
            reached.add((tid, key))
            if type(n.get('ord')) is not int or n['ord'] < 1:
                errors.append((tid, 'ord', key))
            try:
                want = core.node_key(tid, path)
                if key != want:
                    errors.append((tid, 'node', key, want))
            except (ValueError, TypeError, refused) as e:
                errors.append((tid, 'node refused', key, str(e)))
            for c in children.get((tid, key), ()):
                stack.append((c, path + [c.get('ord')]))
    for n in nodes:
        if (n['tree_id'], n['node_key']) not in reached:
            errors.append((n['tree_id'], 'disconnected', n['node_key']))
    return errors
