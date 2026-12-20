"""A consistent hash is not evidence that the selected words were complete."""
import unittest

if __package__:
    from .heading import review
else:
    from heading import review


class Selected(unittest.TestCase):
    def test_counted_not_a_printed_heading(self):
        self.assertEqual(review('Enacted words', None, ''), {'empty', 'dropped'})
        self.assertEqual(review('Enacted words\nBody', None, 'Body'), {'dropped'})
        self.assertEqual(review('Enacted words', None, 'Enacted words'), set())

    def test_label_removed(self):
        self.assertEqual(review('§ 1\n', '§ 1', ''), {'empty'})
        self.assertEqual(review('§ 1 Title\nBody', '§ 1', 'Title Body'), set())
        self.assertEqual(review('§ 1 Title\nBody', '§ 2', 'Body'), {'missing label', 'dropped'})
        self.assertEqual(review('① a\u00a0b\nC', '①', 'a b C'), set())

    def test_mutation_of_omitted_words(self):
        self.assertEqual(review('§ 1 New title\nBody', '§ 1', 'Title Body'), {'dropped'})
