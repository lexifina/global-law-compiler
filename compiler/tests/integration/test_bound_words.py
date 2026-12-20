import unittest

if __package__:
    from .bound_words import extent, local_words
else:
    from bound_words import extent, local_words


class ExpressionInput(unittest.TestCase):
    def test_subtree(self):
        a = dict(node_key='a', segments=[['z', 2, 10], ['w', 0, 22]])
        b = dict(node_key='b', segments=[['w', 0, 55]])
        c = dict(node_key='c', segments=[['z', 1, 15], ['z', 17, 21]])
        self.assertEqual(extent(a, {'a': [b], 'b': [c]}), ('z', 1, 21))
        with self.assertRaises(ValueError):
            extent(a, {'a': [b], 'b': [c, a]})

    def test_counted_article(self):
        self.assertEqual(local_words('## Heading\n \n（caption）\nA\nB', None), 'A\nB')
        self.assertEqual(local_words('（not followed by newline）', None), '（not followed by newline）')
        self.assertEqual(local_words('word\n# nested', None), 'word\n# nested')
        self.assertEqual(local_words('\n# still here', None), '\n# still here')

    def test_printed_article(self):
        self.assertEqual(local_words('## 第三条本法\nB', '第三条'), '本法\nB')
        self.assertEqual(local_words('Title\n1. text', '1'), 'Title\n1. text')
        self.assertEqual(local_words('§ 4. : A\nB', '4'), 'A\nB')
        self.assertEqual(local_words('§ 4：A', '4'), '：A')

    def test_differential_witnesses(self):
        # Reproduce an extraction policy, not an endorsement of its cuts.
        self.assertEqual(local_words('1017-12 text', '1017'), '-12 text')
        self.assertEqual(local_words('1.5 text', '1'), '5 text')
        self.assertEqual(local_words('“12” text', '12'), '” text')
