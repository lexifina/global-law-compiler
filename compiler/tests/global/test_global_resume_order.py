"""A quoted legislative number neither ends nor advances the outer order."""
import unittest
from tlg_expected import known
from test_global_order_labels import pilot, family
from test_global_word_order import PAIRS


def order(first, inner, left, right):
    return (f'Décide :\nArticle {first} : Le code dispose : {left}\n'
            f'Article {inner} : Champ.\n{right}\nArticle 2 : Publication.')


class ResumeOrder(unittest.TestCase):
    @known("FLAG-40194")
    def test_resume(self):
        for first in ('1er', 'premier'):
            for inner in ('89', '2'):
                for left, right in PAIRS:
                    text = order(first, inner, left, right)
                    for scan in (pilot, family):
                        with self.subTest(first=first, inner=inner, mark=left, scan=scan.__name__):
                            self.assertEqual(scan(text), {text.index(f'Article {inner} : Champ.')})

    @known("FLAG-40194")
    def test_two_orders(self):
        text = ('Décide :\nArt. 1er. Annulation.\nArt. 2. Notification.\n'
                'Vu l’article 5 du code civil.\n'
                'Décide :\nArticle premier : Renvoi.\nArticle 2 : Publication.')
        self.assertEqual(pilot(text), {text.index('article 5')})
