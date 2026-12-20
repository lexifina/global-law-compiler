"""Paired ownership probes for previously confirmed independent boundaries."""
from hashlib import sha256
from types import SimpleNamespace
import unittest

from glcv.checks import Index


class Pairs(unittest.TestCase):
    def probe(self, labels, grouping=None, roles='hp', child=False, member=None):
        from owner_pairs import inspect_pair
        data = (' ... '.join(labels) + '.').encode()
        tx = sha256(data).hexdigest()
        marks = [(data.index(s.encode()), data.index(s.encode()) + len(s.encode()))
                 for s in labels]
        cut = marks[1][0]
        edges = [0, cut, len(data)]
        nodes = [dict(node_key='r',tree_id='t',kind='instrument',segments=[[tx,0,len(data)]])]
        names = {'h':'heading', 'p':'provision', 'f':'furniture', 's':'signature'}
        for j, role in enumerate(roles):
            if j and grouping == 'merged':
                break
            kind = 'provision' if grouping == 'merged' else names[role]
            end = len(data) if grouping == 'merged' or child else edges[j+1]
            nodes.append(dict(node_key=str(j),kind=kind,tree_id='t',ord=j,
                              parent_key='0' if child and j else 'r',segments=[[tx,edges[j],end]]))
        b = SimpleNamespace(rows=lambda name: nodes if name == 'node' else [], blobs={tx:data})
        return inspect_pair(Index(b), 't', tx, marks, operative=tuple(r=='p' for r in roles), member=member)

    def test_reject_merged_reviewed_pairs_and_recognize_split(self):
        for labels, roles in [
            (('čl. 3','čl. 6'),'pp'), (('SECTION 2.', 'Report'),'pf'),
            (('제5조','## 부 칙'),'ph'), (('Άρθρο 59','ΚΕΦΑΛΑΙΟ Β'),'ph'),
            (('2 §','Helsingissä'),'ps'), (('1.', '2.'),'pp'), (('2.', 'Раиси'),'ps'),
            (('ALLEGATO','Art. 1.'),'hp')]:
            with self.subTest(labels=labels):
                self.assertEqual(self.probe(labels, 'merged', roles).issue, 'one owner')
                self.assertIsNone(self.probe(labels, None, roles).issue)

    def test_page_and_history_are_separate_diagnostics(self):
        for label in ('Page 10 of 13', 'Source: Added'):
            with self.subTest(label=label):
                self.assertEqual(self.probe(('Section', label), 'merged', 'pf').issue, 'one owner')
                self.assertIsNone(self.probe(('Section', label), None, 'pf', child=True).issue)

    def test_incomplete_or_invalid_evidence_raises(self):
        with self.assertRaises(ValueError):
            self.probe(('A','B'), roles='hp', member='0')
        with self.assertRaises(ValueError):
            self.probe(('A','B'), roles='hf')

    def test_wrong_operative_role(self):
        from owner_pairs import inspect_pair
        d = b'1. 2.'
        k = sha256(d).hexdigest()
        rows = [dict(tree_id='t', node_key='a', kind='note', segments=[[k,0,3]]),
                dict(tree_id='t', node_key='b', kind='provision', segments=[[k,3,5]])]
        ix = Index(SimpleNamespace(blobs={k:d}, rows=lambda n: rows if n=='node' else []))
        self.assertEqual(inspect_pair(ix,'t',k,[(0,2),(3,5)],(True,True)).issue, 'not provision')
        with self.assertRaises(ValueError):
            inspect_pair(ix,'t',k,[(0,2)],(True,))
