import unittest
from .links import link_errors


class Core:
    def node_key(self, tree, path):
        return tree + ''.join(map(str, path))

    def tree_key(self, work, version, rendition, spec):
        return work + version + rendition + spec['schema']


class StoredLinks(unittest.TestCase):
    def setUp(self):
        self.tree = dict(tree_id='WVRS', root_key='WVRS', rendition='R',
                         build_spec=dict(expression='V', digests=dict(schema='S')))
        self.ren = dict(rendition_id='R', work='W', expression='V')
        self.nodes = [dict(tree_id='WVRS', parent_key=parent, ord=i, node_key=key)
                      for key, parent, i in [('WVRS', None, 1), ('WVRS1', 'WVRS', 1),
                                             ('WVRS11', 'WVRS1', 1), ('WVRS2', 'WVRS', 2)]]

    def audit(self, nodes=None, tree=None, renditions=None):
        return link_errors([tree or self.tree], self.nodes if nodes is None else nodes,
                           [self.ren] if renditions is None else renditions, Core())

    def test_references(self):
        self.assertEqual(self.audit(nodes=list(reversed(self.nodes))), [])
        self.assertTrue(self.audit(renditions=[]))
        self.assertTrue(self.audit(renditions=[self.ren, self.ren]))
        self.assertTrue(self.audit(renditions=[dict(self.ren, work='X')]))
        self.assertTrue(self.audit(tree=dict(self.tree, root_key='WVRS1')))
        # Digest matches the rendition, but the tree claims another version.
        build = dict(self.tree['build_spec'], expression='X')
        self.assertTrue(self.audit(tree=dict(self.tree, build_spec=build)))

    def test_edges(self):
        for change in (dict(parent_key='WVRS'), dict(parent_key='absent'),
                       dict(parent_key='WVRS11'), dict(tree_id='other'),
                       dict(ord=False), dict(node_key='wrong')):
            with self.subTest(change=change):
                ns = list(self.nodes)
                ns[2] = dict(ns[2], **change)
                self.assertTrue(self.audit(ns))
        self.assertTrue(self.audit(nodes=self.nodes + self.nodes[1:2]))
        self.assertTrue(self.audit(nodes=self.nodes[1:]))

    def test_contract_refusal(self):
        class Refusing(Core):
            class IdentityError(Exception):
                pass

            def node_key(self, tree, path):
                raise self.IdentityError('bad key')

            def tree_key(self, work, version, rendition, spec):
                raise self.IdentityError('bad spec')

        faults = link_errors([self.tree], self.nodes, [self.ren], Refusing())
        self.assertEqual([f[1] for f in faults], ['tree refused'] + 4 * ['node refused'])

    def test_work_per_tree(self):
        other = dict(self.tree, work='X', tree_id='XVRS', root_key='XVRS')
        root = dict(self.nodes[0], tree_id='XVRS', node_key='XVRS')
        trees = [dict(self.tree, work='W'), other]
        nodes = self.nodes + [root]
        self.assertEqual(link_errors(trees, nodes, [self.ren], Core()), [])
        for work in ['W', None, '']:
            broken = [trees[0], dict(other, work=work)]
            self.assertTrue(link_errors(broken, nodes, [self.ren], Core()))
        build = dict(other['build_spec'], work='W')
        self.assertTrue(link_errors([trees[0], dict(other, build_spec=build)],
                                    nodes, [self.ren], Core()))
