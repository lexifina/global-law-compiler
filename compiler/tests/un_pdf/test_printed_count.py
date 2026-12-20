"""Counts (B1.4): the number of articles a source prints is read from its strict article heading lines,
apart from the parse. A count is stated only for complete runs 1..N of equal length, one run per
language text, and never when a heading-shaped line cannot be numbered (a damaged source)."""
import unittest
from importlib.util import find_spec

if find_spec('compiler.frontends.un_pdf') is None:
    raise unittest.SkipTest('requires un_pdf')
from compiler.frontends.un_pdf import adapter

BODY = 'The Parties shall act in accordance with the provisions of this Agreement and inform each other.'


def run(word, nums):
    return ''.join(f'{word} {n}\n\n{BODY}\n\n' for n in nums)


class PrintedCount(unittest.TestCase):
    def test_complete_run(self):
        n, basis = adapter.printed_sequence(run('Article', range(1, 8)).encode())
        self.assertEqual(n, 7)
        self.assertIn('1..7', basis)

    def test_gap_states_none(self):
        n, why = adapter.printed_sequence(run('Article', [1, 2, 4, 5]).encode())
        self.assertIsNone(n)
        self.assertIn('gap', why)

    def test_repeat_states_none(self):
        n, _why = adapter.printed_sequence(run('Article', [1, 2, 3, 3, 4]).encode())
        self.assertIsNone(n)

    def test_two_language_runs(self):
        text = run('Article', range(1, 6)) + run('Artículo', range(1, 6))
        n, basis = adapter.printed_sequence(text.encode())
        self.assertEqual(n, 10)
        self.assertIn('2 text', basis)

    def test_unequal_runs_state_none(self):
        text = run('Article', range(1, 6)) + run('Artículo', range(1, 4))
        n, why = adapter.printed_sequence(text.encode())
        self.assertIsNone(n)
        self.assertIn('unequal', why)

    def test_no_headings(self):
        n, why = adapter.printed_sequence((BODY + '\n\n' + BODY).encode())
        self.assertIsNone(n)
        self.assertIn('no article', why)


if __name__ == '__main__':
    unittest.main()
