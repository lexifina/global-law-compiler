"""Identical printed markers do not merge individual reasons into a majority."""
import unittest
from tlg_expected import known
from fixtures import synth as s
from glcv.checks import run_all
from test_global_quote_owner import CASES


def ruling(label, profile, fault):
    count = len(profile)
    mask = 'Opinion'.encode()
    part = mask + b' ' + label.encode() + b'\n'
    data = part * count + mask
    b = s.Builder()
    src, aid = b.source(data, 'synthetic/reasons')
    text = b.text(src, aid, data)
    children = []
    for i in range(count):
        span = (i * len(part), (i+1) * len(part)-1)
        children.append(s.N('opinion', span, [s.N('paragraph', span)]))
    order = (count * len(part), len(data))
    children.append(s.N('operative_part', order, [s.N('paragraph', order)]))
    tid, nodes = b.tree('w:sample/j', '2024-01-02', text, s.N('decision', (0, len(data)), children))
    b.add('decision', dict(decision_id='c/1', court_id='c', decision_type='judgment',
                           held_form='full_text', tree_id=tid, decision_date='2024-01-02'))
    for key, node in nodes.items():
        node['ord_source'] = 'file_order'
        if node['kind'] == 'opinion':
            a = node['segments'][0][1]
            b.add('opinion', dict(node=key, opinion_type=profile[a // len(part)],
                                  type_raw=[text, a, a+len(mask)]))
    bundle = b.finish()
    rows = bundle.rows('opinion')
    assert len(rows) == count
    if fault == 'swap':
        target = len(part) if count == 1 else (rows[0]['type_raw'][1] + len(part)) % (count * len(part))
        rows[0]['type_raw'] = [text, target, target+len(mask)]
    elif fault == 'merge':
        bundle.tables['opinion'].pop()
    return {r['check'] for r in run_all(bundle)[0] if not r['ok']}


PROFILES = (('per_curiam',), ('individual',) * 3, ('lead', 'concurrence', 'concurrence'))


class Seriatim(unittest.TestCase):
    @known("FLAG-40153")
    def test_individual_reasons(self):
        for frame, label in CASES.items():
            for profile in PROFILES:
                with self.subTest(frame=frame, profile=profile):
                    self.assertEqual(set(), ruling(label, profile, None))
                    for fault in ('swap', 'merge'):
                        self.assertIn('K04_opinions', ruling(label, profile, fault))
