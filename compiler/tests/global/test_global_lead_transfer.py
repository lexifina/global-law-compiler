"""Hold the lead constant across compound and quotation boundaries."""
import unittest
from tlg_expected import known
from test_global_enacted_anchor import read, enacted_spans
from test_global_quote_owner import CASES


LEADS = ('Article 3', 'المادة ٣', 'धारा ३', 'มาตรา ๓', 'статья 3',
         'άρθρο 3', 'סעיף 3', '第３', 'ماده ۳')
PAIRS = ('«»', '“”', '„“', '「」', '『』', '‹›', '‘’', '""')


@unittest.skipIf(enacted_spans is None, 'requires provider')
class LeadTransfer(unittest.TestCase):
    @known("FLAG-40164")
    def test_nested_or_printed(self):
        for frame, label in CASES.items():
            for left, right in PAIRS:
                body = '## ' + left + label + right + ' term'
                with self.subTest(frame=frame, left=left):
                    self.assertEqual(read(body, label), body)

    @known("FLAG-40165")
    def test_number_boundary(self):
        for label in LEADS:
            for join in ('-', '‐', '‑', '‒', '–', '.'):
                full = label + join + label[-1]
                body = full + ' term'
                with self.subTest(label=label, join=join):
                    self.assertEqual(read(body, label), body)
                    self.assertEqual(read(body, full), 'term')
