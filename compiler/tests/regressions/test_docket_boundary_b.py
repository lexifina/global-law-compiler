"""A prefix of a printed compound docket is not a proved alias."""
from importlib.util import find_spec
import unittest


@unittest.skipUnless(find_spec('compiler.frontends.courts') and
                     find_spec('compiler.frontends.courts.holdings'), 'needs holdings')
class Boundary(unittest.TestCase):
    def test_docket(self):
        from compiler.frontends.courts.families import family, jx
        from compiler.frontends.courts import holdings
        for court, base, suffix in [('cz-ns', '1 Cdo 123/2020', '-11'),
                                    ('nl-rvs', '2022000001/1', '/A2'),
                                    ('pt-stj', '123/20', '-1')]:
            for label, target in [(base, base), (base + suffix, base + suffix),
                                  (base + suffix, base)]:
                with self.subTest(court=court, label=label, target=target):
                    text = ('Acórdão n.º ' if court == 'pt-stj' else '') + label
                    cs = jx.extract(text, family(court))['citations']
                    self.assertEqual([c['raw'] for c in cs], [text])
                    data = text.encode()
                    ref = dict(from_key='k', span=['h', 0, len(data)],
                               cited_as='docket', resolution='ambiguous')
                    tables = dict(decision=[dict(tree_id='t', decision_id=court+'/a'),
                                           dict(tree_id='u', decision_id=court+'/b',
                                                official_ids=[['docket', target]])],
                                  node=[dict(tree_id='t', node_key='k')], reference=[ref])
                    holdings.apply(court, tables, {'h': data})
                    self.assertEqual(ref.get('target_decision'),
                                     court+'/b' if target == label else None)
