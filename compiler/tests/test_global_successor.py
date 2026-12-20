"""Table 7: a successor is not the target. Test byte evidence and enum separately."""
import unittest
from fixtures import synth as s
from glcv.checks import run_all


PAIRS = [('instrument', '§ 1', '§ 2'), ('instrument', '第一条', '第二条'),
         ('instrument', 'المادة ١', 'المادة ٢'), ('instrument', 'มาตรา ๑', 'มาตรา ๒'),
         ('decision', 'art. 1', 'art. 2 bis'), ('decision', 'धारा १', 'धारा २'),
         ('decision', 'άρθρο Α', 'άρθρο Β'), ('decision', 'סעיף א', 'סעיף ב')]


def failures(root, old, new, mode):
    a = old.encode()
    prefix = a + ' → «'.encode()
    data = prefix + new.encode() + '»'.encode()
    b = s.Builder()
    src, aid = b.source(data, 'synthetic/successor')
    txt = b.text(src, aid, data)
    extent = (0, len(data))
    host = 'reasoning' if root == 'decision' else 'provision'
    tid, nodes = b.tree('w:sample/1', '2024-01-01', txt,
                        s.N(root, extent, [s.N(host, extent)]))
    if root == 'decision':
        b.add('decision', dict(decision_id='c/1', court_id='c', decision_type='judgment',
                               held_form='full_text', tree_id=tid, decision_date='2024-01-01'))
    for n in nodes.values():
        n['ord_source'] = 'file_order'
    k = next(k for k, n in nodes.items() if n['kind'] == host)
    start = len(prefix)
    end = start + len(new.encode())
    assert data[start:end].decode() == new
    proof = [txt, start, end]
    ref = dict(ref_id='ref-1', from_key=k, span=[txt, 0, len(a)], role='citation',
               temporal_mode='unstated', resolution='not_held', explanation='not held',
               successor_raw=proof, successor_kind='replaced_by', basis='rule', grammar='test/1')
    if mode == 'unknown':
        proof[0] = 'b'*64
    elif mode == 'cut':
        proof[1] -= 1  # continuation byte of «
    elif mode == 'past':
        proof[2] = len(data)+1
    elif mode == 'enum':
        ref['successor_kind'] = 'not_a_kind'
    elif mode == 'control':
        ref['span'] = [txt, start-1, end]
    elif mode == 'absent':
        del ref['successor_kind'], ref['successor_raw']
    b.add('reference', ref)
    return [r['check'] for r in run_all(b.finish())[0] if not r['ok']]


class Successor(unittest.TestCase):
    def test_valid(self):
        for case in PAIRS:
            for mode in ('present', 'absent'):
                with self.subTest(case=case, mode=mode):
                    self.assertEqual(failures(*case, mode), [])

    def test_invalid(self):
        for case in PAIRS:
            for mode in ('unknown', 'cut', 'past', 'enum', 'control'):
                with self.subTest(case=case, mode=mode):
                    self.assertTrue(any(c.startswith(('C02', 'C03', 'C05'))
                                        for c in failures(*case, mode)))
