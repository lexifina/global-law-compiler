"""Controls on source observations; no branch verdict logic."""
from unittest import TestCase
from linespot import align


# The title is not an indexed row. Offsets are in source bytes, not characters.
RAW = 'é\n\n- A\n- B\n\nArticle 1r\n\nété\n'.encode()
INDEX = [('pre', 3, 4), ('art:1r', 6, 8)]
OBS = [('art:1r', 13, 31)]


class Lines(TestCase):
    def test_metadata_preserved_without_path(self):
        same, missing, extra, notes = align(RAW, INDEX, OBS, [(4, 11)])
        self.assertEqual(same, [('art:1r', 13, 30)])
        self.assertEqual(notes, missing)
        self.assertEqual(missing, [('pre', 4, 11)])
        self.assertEqual(extra, [])

    def test_not_by_counts_or_offsets_alone(self):
        for obs in [[('art:1', 13, 31)], [('art:1r', 13, 23)]]:
            with self.subTest(obs=obs):
                same, missing, extra, notes = align(RAW, INDEX, obs, [(4, 10)])
                self.assertEqual((len(same), len(missing), len(extra), len(notes)),
                                 (0, 2, 1, 0))

    def test_assign_each_observation_at_most_once(self):
        same, missing, extra, notes = align(RAW, INDEX + INDEX, OBS, [(4, 11)])
        self.assertEqual((len(same), len(missing), len(extra), len(notes)), (1, 3, 0, 1))
        self.assertEqual(align(RAW, INDEX, OBS + OBS, [])[2], [('art:1r', 13, 30)])
        self.assertFalse(align(RAW, INDEX, [], [(13, 30)])[3])

    def test_invalid_ranges(self):
        for lines in [[('a', 0, 3)], [('a', 1, 10)], [('a', 8, 6)], [('a', 2, 2)]]:
            with self.subTest(lines=lines), self.assertRaises(ValueError):
                align(RAW, lines, [], [])
        for interval in [(1, 4), (0, 1), (4, 50), (-1, 2), (1, 0), (2, 3)]:
            with self.subTest(interval=interval), self.assertRaises(ValueError):
                align(RAW, INDEX, OBS, [interval])

    def test_crlf_without_rewriting_bytes(self):
        self.assertEqual(align(b'a\r\n b \r\n', [('b', 2, 2)], [('b', 3, 8)], []),
                         ([('b', 4, 5)], [], [], []))
