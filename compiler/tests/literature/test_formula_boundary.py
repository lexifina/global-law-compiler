"""Table 12 / F5: a complete byte span is not a complete expression.

Operational P7 evidence check, not a tax parser. The diagnostic should
survive a round trip without inventing a formula or any missing bytes.
"""
import unittest

import pytest

try:
    from compiler.frontends.taxast.importer import node_faults
except ModuleNotFoundError as exc:
    if exc.name not in ('compiler', 'compiler.frontends', 'compiler.frontends.taxast',
                        'compiler.ids'):
        raise
    node_faults = None


@unittest.skipUnless(node_faults, 'requires P7 and its identity pin')
class FormulaBoundary(unittest.TestCase):
    def diagnostic(self, raw, leaf=True):
        tax = {'id': 'UK/ITA2007/s209/3'}
        node = dict(id=tax['id'], kind='subsection', text=raw, refs=[])
        faults = node_faults(node, raw, {node['id']}, tax, leaf=leaf)
        return 'content_not_held' in faults or tax.get('gap') == 'content_not_held'

    @pytest.mark.xfail(reason="FLAG-30120 (risk, open): no content_not_held at terminal formula prompts", strict=False)
    def test_end_of_leaf(self):
        # One assertion, not subTest: pytest reports a non-strict xfail parent as XPASS
        # when only its subtests fail (EXP-30230).
        missed = [p for p in ('', 'Apply this amount. ')
                  if not self.diagnostic(p + 'The formula is—')]
        self.assertEqual(missed, [])

    def test_no_blanket_rule(self):
        for text in ('The formula is— A + B', 'See the formula below.', 'The formula is amended.'):
            self.assertFalse(self.diagnostic(text))
        self.assertFalse(self.diagnostic('The formula is—', leaf=False))


@unittest.skipUnless(node_faults, 'requires P7 and its identity pin')
class TargetDepth(unittest.TestCase):
    @pytest.mark.xfail(reason="FLAG-30121 (risk, open): lettered point claim stops at the subsection leaf", strict=False)
    def test_residual_point(self):
        target = 'UK/ITA2007/s658/4'
        wrong = []  # one assertion at the end (EXP-30230)
        for tail in ('(b)', ''):
            text = 'section 658(4)' + tail
            ref = dict(raw=text, at=0, resolved=True, external=False, to=target)
            tax = {'id': 'UK/ITA2007/s1/1'}
            node = dict(id=tax['id'], kind='subsection', text=text, refs=[ref])
            node_faults(node, text, {target}, tax)
            annotated = any(n.get('ref') == 0 and n.get('claim') == 'unverified'
                            for n in tax.get('notes', []))
            if annotated != bool(tail):
                wrong.append(tail)
        self.assertEqual(wrong, [])
