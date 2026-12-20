"""FLAG-20216: printed decision headings, not running text."""
from importlib.util import find_spec
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

if find_spec('compiler.frontends.courts_repo') is None:
    raise unittest.SkipTest('requires repository court frontend')

import compiler.frontends

with patch.object(sys, 'path', [str(Path(p)) for p in compiler.frontends.__path__] + sys.path):
    from compiler.frontends.courts_repo import rules_in


class Heading(unittest.TestCase):
    def classify(self, cue):
        return rules_in.decision_type(
            ('---\ncourt: test\n---\n# Court\n' + cue + '\nReasons follow.\n').encode())

    def test_variant(self):
        for cue in ('JUDGEMENT', 'ORAL JUDGEMENT', 'J U D G E M E N T'):
            with self.subTest(cue=cue):
                self.assertEqual(self.classify(cue), 'judgment')

    def test_controls(self):
        self.assertEqual(self.classify('ORAL JUDGMENT'), 'judgment')
        self.assertEqual(self.classify('ORDER\nJUDGEMENT'), 'order')
        for text in ('The JUDGEMENT was read.', 'JUDGEMENT DEBTOR',
                     'line\n' * 81 + 'JUDGEMENT'):
            self.assertEqual(self.classify(text), 'other')
