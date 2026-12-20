"""Horizontal spacing in closing leads is not a source edit."""
import unittest

from compiler.frontends.common.execution_formula import execution_line
from test_global_adjacent_quotes import CASES
from test_global_direction_matrix import EDGES, probe
from tlg_expected import known

LEADS = {
    "es": "En fe de lo cual",
    "pt": "Publique-se e cumpra-se",
    "it": "In fede di che",
    "fr": "Fait à Paris",
    "en": "Done at Geneva",
    "de": "Gegeben zu Bern",
    "id": "Ditetapkan di Jakarta",
    "vi": "TM. CHÍNH PHỦ",
    "ar": "صدر في قصر",
}
GAPS = ("\u00a0", "\u202f", "\u2009", "\u3000", "  ", "\t")


def line(lang, gap, text):
    return "## " + LEADS[lang].replace(" ", gap) + ", " + text


class ExecutionSpace(unittest.TestCase):
    def test_baseline_and_language_isolation(self):
        for lang in LEADS:
            for text in CASES.values():
                token = line(lang, " ", text)
                self.assertEqual(execution_line(token, [lang]), lang)
                self.assertIsNone(execution_line(token, set(LEADS) - {lang}))
                self.assertIsNone(execution_line("Art. 1. " + token))

    @known("FLAG-40268")
    def test_spacing(self):
        for lang in LEADS:
            for gap in GAPS:
                with self.subTest(language=lang, separator=repr(gap)):
                    self.assertEqual(execution_line(line(lang, gap, "2024"), [lang]), lang)

    def test_citation_offsets_remain_physical(self):
        for i, text in enumerate(CASES.values()):
            for gap in GAPS:
                context = line("fr", gap, text) + " "
                edge = EDGES[i % len(EDGES)]
                self.assertFalse(probe(edge, "1", True, None, context=context))
                self.assertIn("C05_references", probe(edge, "1", True, "span", context=context))
