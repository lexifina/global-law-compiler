"""Run with shared checks and identity packages on the import path."""
import unittest
from proof_probe import inspect, keys, Bundle, sha, Index, paths


class ProbeTests(unittest.TestCase):
    def setUp(self):
        self.raw = raw = ' § 1\nText\n'.encode()
        self.h = h = sha(raw)
        r = keys.rendition_key('e', 'plain_text', [(h, 'plain@1')])
        d = {k: sha(k.encode()) for k in keys.BUILD_SPEC_FIELDS}
        self.t = t = keys.tree_key('work', 'e', r, d)
        self.root = k = keys.node_key(t, [])
        child = keys.node_key(t, [1])
        self.tree = dict(tree_id=t, root_key=k, rendition=r, build_spec={'digests':d})
        self.nodes = [dict(tree_id=t, kind='instrument', node_key=k, ord=1,
                           segments=[[h, 0, len(raw)]]),
                      dict(tree_id=t, kind='provision', parent_key=k, node_key=child,
                           ord=1, segments=[[h, 1, 10]])]
        self.b = Bundle(tables=dict(tree=[self.tree], node=self.nodes,
            rendition=[dict(rendition_id=r, work='work', expression='e', text=h)],
            source=[dict(source_sha256=h, bytes=len(raw))],
            acquisition=[dict(acquisition_id='A', source_sha256=h)],
            text=[dict(acquisition='A', source_sha256=h, text_sha256=h, method='as_received')]),
            blobs={h:raw})

    def test_positive(self):
        self.assertEqual(paths(Index(self.b)), {(self.t, ()):self.root,
            (self.t,(1,)):keys.node_key(self.t, [1])})
        e = inspect(self.b)
        self.assertEqual([e[k] for k in ('exact', 'classified', 'tree_keys', 'node_keys')],
                         [1, 1, 1, 2])

    def test_tree_key(self):
        self.tree['build_spec']['digests']['schema'] = self.h
        self.assertEqual(inspect(self.b)['tree_keys'], 0)

    def test_node_key(self):
        self.nodes[1]['node_key'] = keys.node_key(self.t, [1,1])
        self.assertEqual(inspect(self.b)['node_keys'], 1)

    def test_cycle(self):
        self.nodes[1]['parent_key'] = self.nodes[1]['node_key']
        with self.assertRaises(ValueError):
            paths(Index(self.b))

    def test_omitted_component(self):
        self.b.tables['rendition'][0]['ext'] = dict(components=[self.h, sha(b'x')])
        self.assertEqual(inspect(self.b)['exact'], 0)

    def test_truncated_root(self):
        self.nodes[0]['segments'][0][2] = 9
        self.nodes[1]['segments'][0][2] = 9
        e = inspect(self.b)
        self.assertEqual((e['exact'], e['classified']), (0,0))

    def test_missing_pointer(self):
        self.b.tables['acquisition'][0]['source_sha256'] = sha(b'x')
        self.assertEqual(inspect(self.b)['exact'], 0)

    def test_overlap(self):
        self.nodes.append(dict(self.nodes[1], node_key=keys.node_key(self.t,[2]),ord=2))
        self.assertEqual(inspect(self.b)['classified'], 0)

    def test_unmarked_gap(self):
        self.nodes[1]['segments'][0][2] = 5
        self.assertEqual(inspect(self.b)['classified'], 0)

    def test_unparsed(self):
        self.nodes[1]['kind'] = 'unparsed'
        self.assertEqual(inspect(self.b)['classified'], 0)
        self.nodes[1]['reason'] = 'test'
        self.assertEqual(inspect(self.b)['classified'], 1)

    def test_empty(self):
        with self.assertRaises(ValueError):
            inspect(Bundle())

    def test_vector(self):
        # Common empty-root control. Keep the digest check independent of the producer.
        r = keys.rendition_key('e','plain_text',[(sha(b'x'),'copy@1')])
        t = keys.tree_key('w','e',r,{s:sha(s.encode()) for s in keys.BUILD_SPEC_FIELDS})
        self.assertEqual(t,'t:d579523d0babc7b63430d7d27041e284cac069e4a6056d3d0c7e35549fca0e97')
        self.assertEqual(keys.node_key(t,[]),
                         'n:df8f4c4fbc4be240b15f3c3fb3407276b4f790766c0df8b502af2b94a59862de')
        from glcv.keys import node_key
        for p in ([], [1], [1,1], [2]):
            for wrong in (node_key(t,p), node_key(t,[1]+p), keys.node_key(t,[1]+p)):
                self.assertNotEqual(wrong,keys.node_key(t,p))

    def test_real_plants(self):
        from proof_probe import controls
        v = controls(self.b)
        self.assertEqual((v['rejected'],v['total']), (6,6))
        self.test_positive()  # no mutation of original
        self.tree['build_spec']['time'] = 'now'
        with self.assertRaises(ValueError):
            controls(self.b)

    def test_prefix_all(self):
        for n, path in zip(self.nodes, ([1], [1,1])):
            n['node_key'] = keys.node_key(self.t,path)
        self.tree['root_key'] = self.nodes[1]['parent_key'] = self.nodes[0]['node_key']
        self.assertEqual(inspect(self.b)['node_keys'], 0)
