import unittest
from compiler.ids import keys

class Bundle(unittest.TestCase):
    def test_repeated_local_fragment(self):
        # First provision under thirty distinct instruments in a single tree.
        tree='t:'+'e'*64
        rows=[('001',keys.node_key(tree,[part,1])) for part in range(1,31)]
        self.assertEqual(1,len(dict(rows)))
        self.assertEqual(30,len({key for label,key in rows}))

    def test_streamed_instruments(self):
        tree='t:'+'e'*64
        self.assertEqual(30,len({keys.node_key(tree,iter([p,1])) for p in range(1,31)}))

if __name__=='__main__':unittest.main()
