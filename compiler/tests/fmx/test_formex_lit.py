"""Formex processing instructions: check both directions of an explicit link."""
import unittest

from compiler.frontends.fmx.marks import pairs, pis


def read(open_ref='C1', close_id='C1', target='CLG.MDFO'):
    doc = (f'<A><?{target} ID="O1" IDREF="{open_ref}"?>x'
           f'<?CLG.MDFC ID="{close_id}" IDREF="O1"?></A>')
    return pairs(pis(doc.encode()))


class Formex(unittest.TestCase):
    def test_reciprocal_pair(self):
        spans, unmatched = read()
        self.assertEqual((len(spans), unmatched), (1, 0))

    def test_explicit_conflict_not_a_span(self):
        self.assertEqual(read(close_id='C2'), ([], 2))

    def test_extended_target_is_not_an_opener(self):
        # XML 1.0 [16-17]: the entire Name is the target, not its ASCII prefix.
        self.assertEqual(read(target='CLG.MDFOα'), ([], 1))
