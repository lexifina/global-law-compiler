"""FLAG-20289: identical words in prose are not evidence of a printed title."""
from importlib.util import find_spec
import unittest

if find_spec('compiler.frontends.taxast') is None:
    raise unittest.SkipTest('needs tax import profile')

from compiler.frontends.taxast.importer import title_at


class TitleEvidence(unittest.TestCase):
    title = 'Feststellung der Besteuerungsgrundlagen'
    prose = '<P>(1) Text.</P><P>(2) Die ' + title + ' ist erforderlich.</P>'

    def test_body_repeat_without_title_in_span(self):
        self.assertIsNone(title_at(self.title, self.prose))

    def test_title_in_span_precedes_repeat(self):
        prefix = '<enbez>§ 51</enbez><titel format="XML">'
        span = prefix + self.title + '</titel>' + self.prose
        i = len(prefix.encode())
        self.assertEqual(title_at(self.title, span), (i, i + len(self.title.encode())))
