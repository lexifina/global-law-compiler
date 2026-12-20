"""RFC 8141 non-reassignment analogy: exercise the actual EE binder.

One provision per file, frozen bytes and revision. No lineage or inference
from equal wording. Compare the middle generation, not just the endpoints.
"""
import unittest

import pytest

from compiler import ids
from compiler.ids import keys, registry
from compiler.frontends.ee_git import ids_bind


def sample(names, reg, raw=b'1\nCommon wording.\n'):
    sha = keys.source_key(raw)
    text = keys.text_key(raw)
    tables = {k: [] for k in ('acquisition', 'rendition', 'tree', 'node')}
    tables['text'] = [dict(text_sha256=text, source_sha256=sha, method='as_received')]
    for name in names:
        tables['acquisition'].append(dict(acquisition_id=name, source_sha256=sha,
            holding='frozen', path=name + '.md', commit='a' * 40))
        tables['rendition'].append(dict(rendition_id=name, work=name,
            expression='edition', text=text))
        tables['tree'].append(dict(tree_id=name, root_key=name, acquisition=name,
            rendition=name, build_spec={'digests': {'file': keys.source_key(name.encode())}}))
        tables['node'].append(dict(node_key=name, parent_key=None, tree_id=name,
            ord=1, kind='provision', segments=[[text, 0, len(raw), None]],
            label_source='text', label_raw='1', provision_key='local:' + name))
    spec = dict.fromkeys(('schema', 'adapter', 'rules', 'labels'), 'b' * 64)
    result = ids_bind.bind(tables, {sha: raw, text: raw}.__getitem__, ids,
                           reg, 'frozen', spec)
    if result.errors or len(result.node) != len(names):
        raise AssertionError(result.errors)
    return {result.tree[k]['q']: (row['p'], row['e']) for k, row in result.node.items()}


class FrozenBinder(unittest.TestCase):
    @pytest.mark.xfail(reason="FLAG-30110 (risk, open, glc-p2-ee): still reproduced at glc-p2-ee 15a0833", strict=False)
    def test_sample_citation_never_redirects(self):
        before = sample('ABCD', registry.Registry())
        omitted = sample('BCD', registry.Registry())
        restored = sample('DCBA', registry.Registry())
        self.assertEqual((len(before), len(omitted)), (4, 3))
        self.assertEqual(before, restored)
        self.assertLess(omitted.keys(), before.keys())
        owners = {pair: q for q, pair in before.items()}
        self.assertEqual(len(owners), 4)
        self.assertEqual(sum(pair in owners and owners[pair] != q
                             for q, pair in omitted.items()), 0)

    def test_frozen_crosswalk_retains_existing_citations(self):
        reg = registry.Registry()
        before = sample('ABCD', reg)
        reverse = {pair: q for q, pair in before.items()}
        for names in ('BCD', 'DCBA'):
            after = sample(names, reg)
            self.assertEqual(len(after), len(names))
            joined = {(before[q][0], e): q for q, (_, e) in after.items()}
            self.assertEqual(joined, {pair: q for pair, q in reverse.items() if q in after})
        changed = sample('B', reg, b'1\nNew wording.\n')
        self.assertTrue(changed.keys().isdisjoint(before))
        self.assertNotIn(next(iter(changed.values()))[1], {e for _, e in before.values()})
