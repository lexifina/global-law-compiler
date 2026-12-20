"""One edition and layer in two holdings: distinguish the occurrence groups.

Same bytes do not show which address to select. This tests for a dropped
resolver input, not any particular assignment of a provision identifier.
"""
import unittest
from hashlib import sha256


class SharedLayer(unittest.TestCase):
    def test_one_generation_one_resolution(self):
        try:
            import compiler.ids as ids
            from compiler.ids import (canon, keys, registry, resolver, crosswalk,
                                      lineage, tombstone)
            from compiler.frontends.scripts import ids_bind
        except ModuleNotFoundError as exc:
            if exc.name not in {'compiler', 'compiler.ids', 'compiler.frontends',
                                'compiler.frontends.scripts',
                                'compiler.frontends.scripts.ids_bind'}:
                raise
            self.skipTest('needs scripts frontend and identity core')
        data = b'1. Content.\n'
        sha = sha256(data).hexdigest()
        spec = dict.fromkeys(('schema', 'adapter', 'rules', 'labels'), 'a' * 64)
        for count in (1, 2):
            with self.subTest(files=count):
                rows = dict(
                    acquisition=[], tree=[], node=[],
                    rendition=[dict(rendition_id='r', work='work', expression='x', text=sha)],
                    text=[dict(text_sha256=sha, source_sha256=sha, method='as_received')])
                for k in ('1', '2')[:count]:
                    rows['acquisition'].append(dict(acquisition_id=k, holding='h', path=k+'.md',
                                                    source_sha256=sha, commit='0' * 40))
                    draft = 't:' + k * 64
                    n = keys.node_key(draft, [])
                    c = keys.content_key(data.decode())
                    subtree = keys.subtree_key(c, 'provision', [], not_read=False)
                    rows['tree'].append(dict(tree_id=draft, acquisition=k, rendition='r', root_key=n))
                    rows['node'].append(dict(tree_id=draft, node_key=n, parent_key=None, ord=1,
                                             label_source='text', label_raw='1',
                                             content_key=c, subtree_key=subtree,
                                             kind='provision', segments=[[sha, 0, len(data)]],
                                             ext={'label_key': 'article:'+k}))
                b = ids_bind.bind(rows, {sha: data}.__getitem__, ids, registry.Registry(),
                                  'scripts-b1', spec)
                self.assertEqual(len({t['t'] for t in b.tree.values()}), count)
                # Path-specific renditions and grouped resolution are both legitimate.
                self.assertEqual(len({(t['w'], t['x']) for t in b.tree.values()}), 1)
                self.assertEqual(sum('e' in n for n in b.node.values()), count)
                self.assertNotIn('persisted_mismatch', b.errors)
                self.assertNotIn('crosswalk_order', b.errors)
                self.assertFalse(b.errors)
                self.assertEqual(sum('p' in n for n in b.node.values()), count)
