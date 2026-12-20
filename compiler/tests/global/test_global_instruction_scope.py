"""A correction operand or checklist option need not start a new unit."""
import unittest

from test_global_boundary_context import CASES, absorb, high
from tlg_expected import known


@unittest.skipUnless(absorb, 'requires shared absorption screen')
class InstructionScope(unittest.TestCase):
    def check(self, lead, text, kind, expected):
        for name, prefix in CASES.items():
            with self.subTest(context=name, instruction=lead):
                body = 'Index: ' + prefix + '.\n' + lead + '\n' + text + '\nThe rule applies.'
                self.assertEqual(kind in high('provision', body), expected)

    @known('FLAG-40254')
    def test_corrections(self):
        for lead in ('Lire :', 'Lire:', 'Au lieu de :'):
            self.check(lead, 'Art. 6. — Disposition spéciale.', 'provision', False)

    @known('FLAG-40254')
    def test_option(self):
        self.check('Choose (tick as\nappropriate) –',
                   'Section 23 (conditions) of the Example Act 1990; or', 'division', False)

    def test_structure(self):
        self.check('Dispositions finales.', 'Art. 6. — Disposition spéciale.', 'provision', True)
        self.check('End of rules.', 'Section 23 General conditions', 'division', True)
        self.check('End of rules.', 'SCHEDULE', 'annex', True)
