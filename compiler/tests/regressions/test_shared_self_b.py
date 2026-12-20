"""A docket naming both the writer and one other case cannot pick the other."""
import importlib
from importlib.util import find_spec
import unittest


class SharedSelf(unittest.TestCase):
    def run_case(self, family):
        if not find_spec('compiler.frontends.' + family) or not find_spec('compiler.frontends.' + family + '.holdings'):
            self.skipTest('requires ' + family)
        h = importlib.import_module('compiler.frontends.' + family + '.holdings')
        pilot = family == 'p6courts'
        court = 'fr-cass' if pilot else 'de-bgh'
        value = '20-12345' if pilot else 'VI ZR 34/20'
        blob = value.encode()
        for shared in (False, True):
            with self.subTest(shared=shared):
                dec = [dict(court_id=court, decision_id=court+'/'+i, tree_id=i,
                            official_ids=[['docket', value if i=='b' or shared else '999']])
                       for i in 'ab']
                ref = dict(from_key='n', span=['s', 0, len(blob)], cited_as='docket',
                           resolution='ambiguous')
                t = dict(decision=dec, node=[dict(node_key='n',tree_id='a')], reference=[ref])
                if pilot:
                    ids = (('a','',''),('b','','')) if shared else 'b'
                    h.apply(t, {'s':blob}, {court:{blob:ids}})
                else:
                    h.apply(court,t,{'s':blob})
                if shared:
                    self.assertEqual('ambiguous', ref['resolution'],ref)
                    self.assertFalse(ref.get('target_decision'))
                else:
                    self.assertEqual(court+'/b',ref['target_decision'])

    def test_primary(self):
        self.run_case('courts')

    def test_pilot(self):
        self.run_case('p6courts')
