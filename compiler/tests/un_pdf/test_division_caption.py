"""Absorb class: a division line with a mixed-case or same-line caption inside an article run
("Chapitre IV.   DISPOSITIONS FINALES", "Section I - La Conference", "CHAPITRE UNIQUE") is a
heading of its own, not text of the article before it."""
import unittest
from importlib.util import find_spec

if find_spec('compiler.frontends.un_pdf') is None:
    raise unittest.SkipTest('requires un_pdf')
from compiler.frontends.un_pdf import adapter

DIVS = [b'                 Chapitre IV.       DISPOSITIONS FINALES',
        b'       Section I - La Conference',
        b'                  Section 5.    PROVISIONAL MEASURES IN THE REQUESTED STATE',
        b'                SECTION    II-FRANCE (Special Clauses)',
        b'                         Chapitre II. Organes ex\xc3\xa9cutifs du Trait\xc3\xa9',
        b'                  TITRE 3. PRINCIPES GENERAUX RELATIFS A L\'ENTRAIDE',
        b'                                       CHAPITRE UNIQUE']


def doc(div, word='Article'):
    text = b''
    for i in range(1, 9):
        if i == 5:
            text += div + b'\n\n'
        text += (f'{word} {i}\n\nThe Parties shall act in accordance with the provisions of '
                 'this Agreement and shall inform each other.\n\n').encode()
    return text


class DivisionCaption(unittest.TestCase):
    def rows(self, text):
        return list(adapter.plan(text, [(1, 0, len(text))]))

    def test_division_not_in_article(self):
        for div in DIVS:
            with self.subTest(div=div.strip()[:30]):
                text = doc(div)
                rows = self.rows(text)
                pos = text.index(div.strip())
                self.assertFalse(any(k == 'provision' and a <= pos < b for k, a, b, _, _ in rows))
                self.assertTrue(any(k == 'heading' and a <= pos < b for k, a, b, _, _ in rows))
                self.assertEqual([i[1] for k, _, _, i, _ in rows if k == 'provision'], list(range(1, 9)))

    def test_reference_in_text_stays(self):
        # a sentence that starts with a division word stays in its article
        for div in (b'Chapter II of this Agreement shall apply to all Parties.',
                    b'Section 5 applies mutatis mutandis.'):
            with self.subTest(div=div[:20]):
                text = doc(div)
                rows = self.rows(text)
                pos = text.index(div)
                self.assertTrue(any(k == 'provision' and a <= pos < b for k, a, b, _, _ in rows))

    def test_not_before_text(self):
        # a section caption followed by running paragraphs, with no article heading near, is not cut
        text = doc(b'') .replace(b'Article 5\n', b'Section 8.-Terminal and transit charges\n'
                                 + b'(i) The terminal charges shall be uniform in all cases '
                                 * 1 + b'\n' + b'x' * 450 + b'\n\nArticle 5\n')
        rows = self.rows(text)
        pos = text.index(b'Section 8')
        self.assertTrue(any(k == 'provision' and a <= pos < b for k, a, b, _, _ in rows))


if __name__ == '__main__':
    unittest.main()
