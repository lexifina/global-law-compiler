import unittest
from compiler.ids import keys as k

class Editions(unittest.TestCase):
    def test_origins(self):
        h=k.source_key(b'<p id="a1">1</p>')
        self.assertEqual(3,len({k.acquisition_key(h,'sample',path,'release','1') for path in ['en/a','el/a','fr/a']}))

    def test_parallel_occurrences(self):
        h=k.source_key(b'1')
        spec=dict.fromkeys(k.BUILD_SPEC_FIELDS,h)
        nodes=set()
        for expression in ('en-1','fr-1','fr-2'):
            rid=k.rendition_key(expression,'publisher_structured',[(h,'example@1')])
            nodes.add(k.node_key(k.tree_key('shared',expression,rid,spec),[1]))
        self.assertEqual(3,len(nodes))

if __name__=='__main__': unittest.main()
