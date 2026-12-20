"""Reject accidental promotion of expression-shaped metadata to a usable pair."""
from unittest import TestCase

if __package__:
    from .citation_roles import inspect_row
else:
    from citation_roles import inspect_row


P = 'p:000cdg973'
E = 'e:' + '2' * 64


class CitationRoles(TestCase):
    def test_declared(self):
        self.assertEqual(inspect_row({'provision_key': P, 'expression_key': E}),
                         ['node:paired'])

    def test_effects_are_not_expressions(self):
        self.assertEqual(inspect_row({'ext': {'candidate_effects': [{'effect_id': E}]}}),
                         ['ext.candidate_effects[].effect_id:other-e'])
        self.assertEqual(inspect_row({'effect_id': E[:26]}), ['effect_id:other-e'])

    def test_provisional(self):
        for field, candidate in [('expression_key', 'p:pk-abcdef01'),
                                 ('pexpr', {'digest': '0', 'path': []})]:
            self.assertEqual(inspect_row({'ext': {field: E, 'provision_candidate': candidate}}),
                             ['ext.' + field + ':candidate'])

    def test_no_implicit_cross_container_join(self):
        self.assertCountEqual(inspect_row({'provision_key': P, 'ext': {'pexpr': E}}),
                              ['node:p-only', 'ext.pexpr:e-only'])

    def test_different_claims(self):
        row = {'provision_key': P, 'expression_key': E, 'ext': {'pexpr': E.replace('2', '3')}}
        self.assertCountEqual(inspect_row(row),
                              ['node:paired', 'ext.pexpr:e-only', 'expression conflict'])

    def test_null_and_truncated(self):
        self.assertEqual(inspect_row({'provision_key': None, 'expression_key': E[:26]}),
                         ['node:invalid'])
        self.assertEqual(inspect_row({'expression_key': None}), ['node:vacant'])

    def test_unclassified(self):
        self.assertCountEqual(inspect_row({'child': [{'provision_key': P, 'expression_key': E}]}),
                              ['child[].provision_key:other-p', 'child[].expression_key:other-e'])
