"""FLAG-70240. A reproducible materialization may still use an invalid root.

Run with the identity core and the multilingual frontend importable together.
Do not compare registry-based keys with the input namespace, or with another
output of the same binder. Use an independently traversed canonical tree.
"""
import unittest
from hashlib import sha256


class BoundRoot(unittest.TestCase):
    def test_bound_root_is_empty_path(self):
        try:
            import compiler.ids as ids
            from compiler.ids import canon, keys, registry
            import compiler.frontends.multilang.ids_bind as ids_bind
        except ModuleNotFoundError as exc:
            if exc.name not in {'compiler', 'compiler.ids', 'compiler.frontends',
                                'compiler.frontends.multilang',
                                'compiler.frontends.multilang.ids_bind'}:
                raise
            self.skipTest('needs multilingual frontend and identity core')
        data = b'abc\n'
        sha = sha256(data).hexdigest()
        rows = dict(
            acquisition=[dict(acquisition_id='q', holding='h', path='a.md',
                              source_sha256=sha, commit='0' * 40)],
            rendition=[dict(rendition_id='r', work='work', expression='x', text=sha)],
            text=[dict(text_sha256=sha, source_sha256=sha, method='as_received')],
            tree=[dict(tree_id='draft', acquisition='q', rendition='r', root_key='a')],
            node=[dict(tree_id='draft', node_key=k, parent_key=p, ord=1, kind=kind,
                       segments=[[sha, 0, len(data)]])
                  for k, p, kind in [('b', 'a', 'point'), ('a', None, 'work')]])
        spec = dict.fromkeys(('schema', 'adapter', 'rules', 'labels'), 'a' * 64)
        result = ids_bind.bind(rows, {sha: data}.__getitem__, ids, registry.Registry(),
                               'p9-b1', spec)
        self.assertFalse(result.errors)
        t = result.tree['draft']['t']
        for k, path in [('a', []), ('b', [1])]:
            with self.subTest(path=path):
                self.assertEqual(keys.node_key(t, path), result.node[k]['n'])
