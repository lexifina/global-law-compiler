"""A lowercase heading wrap is not necessarily an inline reference."""
import unittest

from test_global_boundary_context import CASES, absorb, high
from tlg_expected import known


@unittest.skipUnless(absorb, 'requires shared absorption screen')
class WrappedDivision(unittest.TestCase):
    def check_title(self, suffix):
        for name, text in CASES.items():
            with self.subTest(context=name):
                body = text + '\nArt. 17. La règle est applicable.\n\n'
                body += '### Section 4 - Modifications à la convention\n\n' + suffix
                self.assertIn('division', high('provision', body))

    def test_upper(self):
        self.check_title('Annexe technique')

    @known('FLAG-40251')
    def test_lower(self):
        self.check_title('du 4 novembre 2008 concernant les déchets')
