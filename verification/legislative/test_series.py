"""Advisory controls on already reviewed operative marks; no global count rule."""
import unittest
from hashlib import sha256
from types import SimpleNamespace
from glcv.checks import Index


class Series(unittest.TestCase):
    def setup_index(self, cuts):
        self.data = ('Heading\nMadde\n1 - cite Madde 2.\nHeading II\nMadde\n2 - B.\n'
                     'Geçici\nMadde 1 - C.\nMadde 3 - D.').encode()
        self.tx = sha256(self.data).hexdigest()
        self.starts = [self.data.index(s) for s in
                       (b'Madde\n1', b'Madde\n2', b'Madde 1', b'Madde 3')]
        self.marks = [(s, s + 7) for s in self.starts]
        tx = self.tx
        nodes = [dict(node_key='r', kind='instrument', tree_id='t', segments=[[tx,0,len(self.data)]])]
        bounds = [0] + [self.data.index(s) for s in cuts] + [len(self.data)]
        for i,(a,z) in enumerate(zip(bounds, bounds[1:]),1):
            nodes.append(dict(node_key=str(i),parent_key='r',kind='provision',ord=i,
                              tree_id='t',segments=[[tx,a,z]]))
        b = SimpleNamespace(rows=lambda name: nodes if name=='node' else [], blobs={tx:self.data})
        return Index(b),nodes

    def test_wrapped_prefixed_temporary_not_citation(self):
        from series import trace
        q,ns=self.setup_index([b'Heading II', 'Geçici'.encode(), b'Madde 3'])
        rows=trace(q,'t',self.tx,self.marks)
        self.assertEqual([i.key for i in rows], ['1','2','3','4'])
        self.assertEqual([i.exact for i in rows], [False, False, False, True])

    def test_two_heads_in_one_and_reset(self):
        from series import trace
        q,ns=self.setup_index(['Geçici'.encode()])
        rows=trace(q,'t',self.tx,self.marks)
        self.assertEqual([i.key for i in rows], ['1','1','2','2'])

    def test_non_provision_and_gap(self):
        from series import trace
        q,ns=self.setup_index([b'Heading II'])
        ns[1]['kind']='note'
        ns[2]['segments'][0][1]=self.starts[1]+1
        rows=trace(q,'t',self.tx,self.marks)
        self.assertEqual([i.kind for i in rows], ['note',None,'provision','provision'])

    def test_overlap_and_missing(self):
        from series import trace
        q,ns=self.setup_index([b'Heading II'])
        ns[1]['segments'][0][2]=self.starts[1]+7
        with self.assertRaises(ValueError): trace(q,'t',self.tx,self.marks)
        with self.assertRaises(ValueError): trace(q,'t',self.tx,[])
        with self.assertRaises(ValueError): trace(q,'x',self.tx,self.marks)
