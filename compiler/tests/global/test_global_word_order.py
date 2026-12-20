"""Separate operative numbering from the same typography in a quoted act."""
import unittest
from tlg_expected import known
from unittest.mock import patch

from test_global_order_labels import family, pilot
from test_global_opinion_quote import CASES, CHECKS, probe


ORDER = ('Décide :\nArticle premier : Application de l’article 3 du code civil.\n'
         'Article 2 :\nLa présente décision sera publiée au Journal officiel.')
PAIRS = [('«', '»'), ('"', '"'), ('“', '”')]


def quoted(left, right, body):
    return f'Considérant ce qui suit :\nLe code dispose : {left}\n{body}\n{right}.'


class WordOrder(unittest.TestCase):
    @known("FLAG-40188")
    def test_premier(self):
        for scan in (family, pilot):
            with self.subTest(scan=scan.__name__):
                self.assertEqual(scan(ORDER), {ORDER.index('article 3')})

    def test_legislation(self):
        body = 'Article 1er : Champ.\nArticle 2 : Entrée en vigueur.'
        for left, right in PAIRS:
            text = quoted(left, right, body)
            for scan in (family, pilot):
                with self.subTest(left=left, scan=scan.__name__):
                    self.assertEqual(scan(text), {text.index('Article 1er'), text.index('Article 2')})

    def test_dissent(self):
        for frame, marker in list(CASES.items()):
            for left, right in PAIRS:
                token = quoted(left, right, 'Article premier : ' + marker + '\nArticle 2 : ' + marker)
                with self.subTest(frame=frame, left=left), patch.dict(CASES, {frame: token}):
                    self.assertFalse(probe(frame, None))
                    for fault, check in CHECKS.items():
                        self.assertIn(check, probe(frame, fault))

    @known("FLAG-40188")
    def test_printed_stops(self):
        for first, second in [('.', '.'), (' .', ' .'), (' :', '-'), ('.', ' :')]:
            text = ORDER.replace('premier :', 'premier' + first).replace('2 :', '2' + second)
            for scan in (family, pilot):
                with self.subTest(first=first, second=second, scan=scan.__name__):
                    self.assertEqual(scan(text), {text.index('article 3')})

    def test_decimal_control(self):
        text = 'Décide :\nArticle premier : Renvoi au texte suivant :\nArticle 2.1 du code civil.'
        for scan in (family, pilot):
            with self.subTest(scan=scan.__name__):
                self.assertEqual(scan(text), {text.index('Article 2')})

    @known("FLAG-40188")
    def test_order_variants(self):
        for cue in ('Décide ;', 'Décide :'):
            for first, second in [('Article premier :', 'Article 2 :'), ('Art. 1er. -', 'Art. 2. -')]:
                text = (f'{cue}\n{first} Application de l’article 3 du code civil.\n'
                        f'{second} La présente décision sera publiée.')
                for scan in (family, pilot):
                    with self.subTest(cue=cue, first=first, scan=scan.__name__):
                        self.assertEqual(scan(text), {text.index('article 3')})

    @known("FLAG-40191")
    def test_nested_number(self):
        text = ('Décide :\nArticle 1er : Sont contraires à la Constitution les dispositions '
                'suivantes de la loi :\nArticle 89 : Par le motif que cette disposition est '
                'irrégulière.\nArticle 2 : Publication.')
        for scan in (family, pilot):
            with self.subTest(scan=scan.__name__):
                self.assertEqual(scan(text), {text.index('Article 89')})
