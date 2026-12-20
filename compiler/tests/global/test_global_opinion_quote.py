"""Paired legislative and judicial uses of identical text in a separate opinion.
Synthetic reference-spec harness controls only, not parser or legal conclusions.
"""
import unittest
from fixtures import synth as s
from glcv.checks import run_all
from test_global_quote_owner import CASES


def probe(case, fault):
    b = s.Builder()
    marker = CASES[case].encode()
    work = 'w:sample/act'
    src, aid = b.source(marker, 'synthetic/act')
    text = b.text(src, aid, marker)
    extent = (0, len(marker))
    _, act = b.tree(work, '2024-01-01', text, s.N('instrument', extent, [
        s.N('provision', extent, label_raw=CASES[case], label_source='text')]))
    key = next(k for k, v in act.items() if v['kind'] == 'provision')
    data = marker + b'\n' + marker + b'\n' + marker
    src, aid = b.source(data, 'synthetic/ruling')
    text = b.text(src, aid, data)
    spans = [(i*(len(marker)+1), i*(len(marker)+1)+len(marker)) for i in range(3)]
    first, middle, last = spans
    decision = s.N('decision', (0, len(data)), [
        s.N('reasoning', first, [s.N('paragraph', first)]),
        s.N('operative_part', middle, [s.N('paragraph', middle)]),
        s.N('opinion', last, [s.N('quote', last, [s.N('paragraph', last)])])])
    tid, nodes = b.tree('w:sample/j', '2024-01-02', text, decision)
    for node in nodes.values():
        node['ord_source'] = 'file_order'
    b.add('decision', dict(decision_id='c/1', court_id='c', decision_type='judgment',
                           held_form='full_text', tree_id=tid, decision_date='2024-01-02'))
    opinion = next(k for k, v in nodes.items() if v['kind'] == 'opinion')
    inner = next(k for k, v in nodes.items() if v['kind'] == 'paragraph'
                 and v['segments'][0][1] == last[0])
    b.add('opinion', dict(node=opinion, opinion_type='dissent'))
    b.add('reference', dict(ref_id='ref-q', from_key=inner, span=[text, *last],
                            role='citation', temporal_mode='static', static_date='2024-01-01',
                            resolution='resolved', target_instrument=work))
    bundle = b.finish()
    bundle.manifest['releasable'] = True
    ref = bundle.rows('reference')[0]
    if fault == 'kind':
        nodes[opinion]['kind'] = 'heading'
    elif fault == 'id':
        act[key]['label_raw'] = 'absent-marker'
    elif fault == 'span':
        ref['span'] = [text, *first]
    elif fault == 'date':
        ref['static_date'] = '2023-02-29'
    elif fault == 'ref':
        ref['target_instrument'] = key
    elif fault == 'quote':
        ref['from_key'] = opinion
    elif fault == 'opinion':
        bundle.tables['opinion'].clear()
    elif fault == 'rights':
        bundle.rows('acquisition')[1]['licence'] = 'unknown'
    return {r['check'] for r in run_all(bundle)[0] if not r['ok']}


CHECKS = {'kind': 'C02_content_model', 'id': 'C06_labels', 'span': 'C05_references',
          'date': 'C05_references', 'ref': 'C05_references', 'quote': 'C05_references',
          'opinion': 'K04_opinions', 'rights': 'C01_acquisition'}


class OpinionQuote(unittest.TestCase):
    def test_paired(self):
        for case in CASES:
            with self.subTest(case=case):
                self.assertEqual(set(), probe(case, None))
            for fault, check in CHECKS.items():
                with self.subTest(case=case, fault=fault):
                    self.assertIn(check, probe(case, fault))
