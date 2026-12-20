from unittest import TestCase
if __package__:
    from .candidate_replay import line_words, joined_words, path_fold
else:
    from candidate_replay import line_words, joined_words, path_fold


class CandidateReplay(TestCase):
    def test_pdf_reconnects_touching_but_not_distant_bytes(self):
        parts = [('h', 6, 8), ('h', 0, 3), ('h', 3, 4)]
        self.assertEqual(line_words(b'1 ab--cd', parts, '1'), 'ab cd')

    def test_pdf_keeps_nonprefix_label(self):
        self.assertEqual(line_words(b'x 1', [('h', 0, 3)], '1'), 'x 1')

    def test_mixed_layer(self):
        with self.assertRaises(ValueError):
            line_words(b'xx', [('h', 0, 1), ('b', 1, 2)], None)

    def test_repository_continuation(self):
        self.assertEqual(joined_words(b'### 1 a--b', [('h', 0, 7), ('h', 9, 10)], '1').strip(), 'a\nb')

    def test_repository_no_label(self):
        self.assertEqual(joined_words(b'## L body', [('h', 0, 9)], None), 'body')

    def test_delimiter_alias_requires_structural_comparison(self):
        a, b = ['a/b', 'c'], ['a', 'b/c']
        self.assertEqual(path_fold('w', a)[0], path_fold('w', b)[0])
        self.assertNotEqual(path_fold('w', a)[1], path_fold('w', b)[1])
