"""Integrity of full persisted node bindings, including reverse location fields."""
from collections import Counter


def check_links(nodes, trees, bindings, node_digest):
    issues = Counter()
    local = {r['node_key']: r for r in nodes}
    tree = {r['tree_id']: r['t'] for r in trees}
    bound = {r['node_key']: r for r in bindings}
    issues['input rows'] = len(nodes) - len(local)
    issues['tree rows'] = len(trees) - len(tree)
    issues['tree collisions'] = len(tree) - len(set(tree.values()))
    issues['tree domain'] = len(tree.keys() ^ {r['tree_id'] for r in nodes})
    issues['binding rows'] = len(bindings) - len(bound)
    issues['unjoined'] = len(local.keys() ^ bound.keys())
    issues['node collisions'] = len(bound) - len({v['n'] for v in bound.values()})
    for k in local.keys() & bound.keys():
        row = local[k]
        t = tree.get(row['tree_id'])
        if t is None:
            continue
        reverse, visited = [], set()
        r = row
        while r.get('parent_key') is not None:
            if r['node_key'] in visited:
                issues['cycle'] += 1
                break
            visited.add(r['node_key'])
            reverse.append(r['ord'])
            r = local.get(r['parent_key'])
            if r is None or r['tree_id'] != row['tree_id']:
                issues['parent'] += 1
                break
        else:
            path = reverse[::-1]
            expect = {a: row.get(a) for a in ['tree_id', 'parent_key', 'ord', 'kind']}
            expect.update(t=t, path=path, n=node_digest(t, path),
                          parent_n=node_digest(t, path[:-1]) if path else None)
            for field, value in expect.items():
                if field not in bound[k] or bound[k][field] != value:
                    issues[field] += 1
    return +issues
