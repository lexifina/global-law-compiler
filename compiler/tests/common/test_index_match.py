"""Exact-span diagnostics, never a substitute for a validator verdict."""
from dataclasses import replace
from unittest import TestCase

from frontends.common.index_match import Anchor, reconcile


class IndexMatchTests(TestCase):
    def setUp(self):
        self.body = Anchor('r', 'a', 4, 11, 'provision')
        self.node = replace(self.body, label='n')
        self.pre = Anchor('p', 'a', 0, 4, 'preamble')
        self.scope = 'unit-A/revision-1/pre-only'

    def compare(self, rows, nodes):
        return reconcile(rows, nodes, self.scope)

    def test_one_each_and_raw_totals(self):
        result = self.compare([self.body, self.pre], [self.pre, self.node])
        self.assertEqual(result.scope, self.scope)
        self.assertEqual((result.raw_rows, result.provisions), (2, 1))
        self.assertEqual(result.matched, ((self.body, self.node),))
        self.assertEqual(result.nonbody, ((self.pre, self.pre),))
        self.assertFalse(result.missing or result.extra or result.ambiguous)

    def test_same_totals_different_grounding(self):
        for change in [dict(start=5), dict(stop=12), dict(source='b'), dict(kind='annex')]:
            with self.subTest(change=change):
                other = replace(self.node, **change)
                result = self.compare([self.body], [other])
                self.assertEqual(result.missing, (self.body,))
                self.assertEqual(result.extra, (other,))
                self.assertFalse(result.matched or result.nonbody)

    def test_nonbody_categories_not_pooled(self):
        for kind in ('signature', 'toc', 'annex'):
            other = replace(self.pre, kind=kind)
            self.assertEqual(self.compare([other], [other]).nonbody, ((other, other),))
            self.assertEqual(self.compare([self.pre], [other]).missing, (self.pre,))

    def test_surplus_does_not_cover_missing_body(self):
        report = self.compare([self.body], [self.pre, replace(self.node, source='child')])
        self.assertEqual(len(report.extra), 2)
        self.assertEqual(report.missing, (self.body,))

    def test_nonunique_span_is_ambiguous_on_either_side(self):
        rs = [self.body, replace(self.body, label='s')]
        ns = [self.node, replace(self.node, label='m')]
        for rows, nodes in [(rs, ns[:1]), (rs[:1], ns), (rs, ns), (rs, [])]:
            report = self.compare(rows, nodes)
            self.assertFalse(report.matched or report.missing or report.extra)
            self.assertEqual(len(report.ambiguous), 1)
            self.assertEqual(report, self.compare(reversed(rows), reversed(nodes)))
            left, right = report.ambiguous[0]
            self.assertCountEqual(left, rows)
            self.assertCountEqual(right, nodes)

    def test_malformed_anchors_rejected(self):
        for change in [dict(label=None), dict(source=' '), dict(kind='unknown'),
                       dict(start=True), dict(start=-1), dict(start=11),
                       dict(stop=3), dict(stop=11.0)]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.compare([replace(self.body, **change)], [])
        for scope in (None, '', ' '):
            with self.assertRaises(ValueError):
                reconcile([], [], scope)
        with self.assertRaises(ValueError):
            self.compare([], [self.node, replace(self.node, source='b')])

    def test_empty_is_not_positive_evidence(self):
        result = self.compare([], [])
        self.assertEqual((result.raw_rows, result.provisions), (0, 0))
        self.assertFalse(result.matched or result.nonbody)
