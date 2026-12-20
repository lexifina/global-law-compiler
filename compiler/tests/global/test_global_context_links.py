"""Crossed contexts, not semantic labels: dates and masks are literal text."""
import unittest

from test_global_adjacent_quotes import CASES
from test_global_calendars import PAIRS
from test_global_direction_matrix import CHECKS, EDGES, NUMBERS, probe


CONTEXTS = {
    **CASES,
    'code': 'Code civil, article premier',
    'consolidated': 'section 5 as revised through 2024',
    'amending only': 'in section 5 substitute “may” for “shall”',
    'parallel editions': 'article premier / eerste artikel',
    'single opinion': 'Opinion of the court […]',
    'seriatim cue': 'I would allow. […] I would dismiss.',
    'order before reasons': '主文 […] 理由 […]',
    'redaction': 'X.________ […] X.________',
    'ordinal words': 'artículo primero',
    'direction marks': '\u200fالمادة ٣\u200e',
}


def cases():
    for i, (name, marker) in enumerate(CONTEXTS.items()):
        for j, (source, relation, target) in enumerate(EDGES):
            calendar = tuple(PAIRS)[(i+j) % len(PAIRS)]
            pub, effective = PAIRS[calendar]
            words = f'{marker}; published {pub}; effective {effective}; {relation}'
            for ecli in (False, True):
                yield (name, relation, calendar, ecli), (
                    (source, words, target), NUMBERS[(i+j) % len(NUMBERS)], ecli)


class ContextLinks(unittest.TestCase):
    def test_context_is_not_target(self):
        for frame, args in cases():
            with self.subTest(frame=frame):
                self.assertFalse(probe(*args, None))
            for fault, check in CHECKS.items():
                with self.subTest(frame=frame, fault=fault):
                    self.assertIn(check, probe(*args, fault))
