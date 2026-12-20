import unittest

if __package__:
    from .caption_interval import enacted
    from .whole import expression
else:
    from caption_interval import enacted
    from whole import expression


class TestCaption(unittest.TestCase):
    def test_interposed_heading_part_of_issued_words(self):
        data = 'x. ⑦ Titre\ntexte\n'.encode()
        start = data.index('⑦'.encode())
        left = data.index(b' T')
        right = data.index(b'tex')
        spans = [('a', start, left, 'lead_in'), ('a', right, len(data), 'closing')]
        words = enacted(data, spans, '⑦', [('a', left + 1, right - 1, None)])
        self.assertEqual(expression(words), expression('Titre texte'))
        self.assertNotEqual(expression(words), expression('texte'))
        with self.assertRaises(ValueError):
            enacted(data, spans, '⑦', [])

    def test_heading_on_edge_and_counted_label(self):
        self.assertEqual(enacted(b'I II', [('a', 2, 4, None)], None,
                                 [('a', 0, 1, None)]), 'I II')

    def test_reject_different_layers_bad_label_and_offsets(self):
        for spans, label in [([('a', 0, 2), ('b', 2, 3)], None),
                             ([('a', -1, 1)], None), ([('a', 0, 5)], None),
                             ([('a', 0, 2)], 'II'), ([('a', 0, 2), ('a', 1, 3)], None),
                             ([('a', 0, 1)], None), ([], None)]:
            with self.assertRaises(ValueError):
                enacted('§ x'.encode(), spans, label, [])
