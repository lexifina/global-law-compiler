"""Check sidecar keys from independent parent links. The root takes no step."""
from collections import Counter
import unittest


def binding_issues(nodes, trees, bindings, core_node_key):
    """trees maps input tree to canonical tree, bindings input node to canonical node."""
    issues = Counter()
    local = {r['node_key']: r for r in nodes}
    issues['duplicate input'] = len(nodes) - len(local)
    issues['repeat tree'] = len(trees) - len(set(trees.values()))
    issues['repeat node'] = len(bindings) - len(set(bindings.values()))
    issues['unjoined'] = len(local.keys() ^ bindings.keys())
    for k in local.keys() & bindings.keys():
        step, seen = [], set()
        r = local[k]
        tree = r['tree_id']
        if tree not in trees:
            issues['missing tree'] += 1
            continue
        while r.get('parent_key') is not None:
            if r['node_key'] in seen:
                issues['cycle'] += 1
                break
            seen.add(r['node_key'])
            step.append(r['ord'])
            r = local.get(r['parent_key'])
            if r is None or r['tree_id'] != tree:
                issues['parent'] += 1
                break
        else:
            if core_node_key(trees[tree], list(reversed(step))) != bindings[k]:
                issues['path'] += 1
    return +issues


class TestBinding(unittest.TestCase):
    def test_deterministic_but_wrong(self):
        rows = [dict(node_key=s+str(i), tree_id=s, ord=1 if not i else 3,
                     parent_key=s+'0' if i else None) for s in 'abc' for i in (0, 1)]
        trees = {s: s.upper() for s in 'abc'}

        def key(t, path):
            return t, tuple(path)

        def sample(t, prefix):
            return {s+str(i): key(t[s], prefix + ([3] if i else []))
                    for s in 'abc' for i in (0, 1)}

        right = sample(trees, [])
        self.assertFalse(binding_issues(rows[::-1], trees, right, key))
        self.assertEqual(binding_issues(rows, trees, sample(trees, [1]), key), {'path': 6})
        collapsed = dict.fromkeys(trees, 'same')
        self.assertEqual(binding_issues(rows, collapsed, sample(collapsed, []), key),
                         {'repeat tree': 2, 'repeat node': 4})
        rows[0]['parent_key'] = 'a1'
        self.assertEqual(binding_issues(rows, trees, right, key), {'cycle': 2})

    def test_removing_first_record_must_not_rebind_following_provisions(self):
        if __package__:
            from .whole import Snapshot, churn, expression
        else:
            from whole import Snapshot, churn, expression
        old = dict(zip('abc', ['p:1', 'p:2', 'p:3']))
        fresh = dict(zip('bc', ['p:1', 'p:2']))
        self.assertEqual(churn(old, fresh), (2, 2, 1, 0))
        rows = [(p, expression(a), a, 'w', a) for cut in (old, fresh) for a, p in cut.items()]
        self.assertEqual(Snapshot(rows, [], []).errors, {'reused', 'two mints'})
