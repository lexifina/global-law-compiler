"""The same words under two numbers; the same number in distinct jurisdictions."""
import unittest
from compiler.ids import crosswalk, registry
from fixtures import synth as s
from glcv.checks import run_all
from test_global_quote_owner import CASES


SHARED = (('federal', 'state', '1786', '3130'), ('code', 'procedure', '356', '503'),
          ('constitution', 'city', '120', '120'), ('first', 'second', '6', '6'))
MASKS = ('[…]', 'X.', '＊＊＊', 'س. م.')


def ruling(marker, mask, count, fault):
    b = s.Builder()
    token = marker.encode()
    data = mask.encode() + (b'\n' + token) * (count + 2)
    src, aid = b.source(data, 'synthetic/court')
    text = b.text(src, aid, data)
    name = (0, len(mask.encode()))
    children = [s.N('header', name, [s.N('party', name)])]
    kinds = ['reasoning', 'operative_part'] + ['opinion'] * count
    for i, kind in enumerate(kinds):
        a = name[1] + 1 + i * (len(token) + 1)
        span = (a, a + len(token))
        children.append(s.N(kind, span, [s.N('paragraph', span)]))
    tid, nodes = b.tree('w:fixture/court', '2024-01-01', text,
                        s.N('decision', (0, len(data)), children))
    b.add('decision', dict(decision_id='j/1', court_id='j', decision_type='judgment',
                           held_form='full_text', tree_id=tid, decision_date='2024-01-01'))
    for k, n in nodes.items():
        n['ord_source'] = 'file_order'
        if n['kind'] == 'party':
            row = dict(node=k, name_span=[text, *name], name_raw=mask)
            if fault == 'replace':
                row['name_raw'] = 'other'
            b.add('party', row)
        if n['kind'] == 'opinion':
            b.add('opinion', dict(node=k, opinion_type='unspecified' if count > 1 else 'per_curiam'))
    bundle = b.finish()
    if fault == 'drop':
        bundle.tables['opinion'].pop()
    return {r['check'] for r in run_all(bundle)[0] if not r['ok']}


class SharedText(unittest.TestCase):
    def test_shared(self):
        for marker in CASES.values():
            for a, b, x, y in SHARED:
                with self.subTest(marker=marker, pair=(a, b)):
                    reg = registry.Registry()
                    cw = crosswalk.Crosswalk(reg)
                    for scope, number in ((a, x), (b, y)):
                        work = reg.mint('work', 'fixture', 1)
                        for scheme, value in [('printed', marker), (scope, number)]:
                            cw.add_alias(crosswalk.alias(scope, scheme, value, work,
                                         {'scheme': 'fixture', 'value': value}, shared=True))
                        self.assertEqual(cw.lookup(scope, number)['targets'], [work])
                    self.assertEqual(cw.lookup('printed', marker)['outcome'], 'ambiguous')

    def test_masked(self):
        for marker in CASES.values():
            for mask in MASKS:
                for count in (1, 3):
                    with self.subTest(marker=marker, mask=mask, count=count):
                        self.assertEqual(ruling(marker, mask, count, None), set())
                        self.assertIn('K03_parties', ruling(marker, mask, count, 'replace'))
                        self.assertIn('K04_opinions', ruling(marker, mask, count, 'drop'))
