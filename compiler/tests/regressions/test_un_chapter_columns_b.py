"""FLAG-20250: a chapter at left does not own the parallel article."""
from importlib.util import find_spec
import unittest

if find_spec('compiler.frontends.un_pdf') is None:
    raise unittest.SkipTest('requires un_pdf')
from compiler.frontends.un_pdf import adapter


class ChapterColumns(unittest.TestCase):
    def parse(self, mixed):
        lines = ['ARTICLE 1', 'Each State shall keep records.', '']
        if mixed:
            lines.extend(['                   CHAPTER II'.ljust(77) + 'ARTICLE 4', '',
                          ' GENERAL REGULATIONS'.ljust(55) + 'Control of imports', '',
                          ' ' * 60 + 'A Party which permits the import and use',
                          '                     ARTICLE 2'.ljust(56) + 'of the goods shall:',
                          'Administration'.ljust(56) + '(a) Enact all such laws as may',
                          'The States shall meet.'.ljust(56) + 'be necessary.', ''])
        else:
            lines.extend(['                   CHAPTER II', '', ' GENERAL REGULATIONS', '',
                          '                     ARTICLE 2', 'Administration', 'The States shall meet.', ''])
        for i in range(3, 10):
            if not mixed or i != 4:
                lines.extend([f'ARTICLE {i}', 'Each State shall keep records.', ''])
        text = '\n'.join(lines).encode()
        return text, list(adapter.plan(text, [(1, 0, len(text))]))

    def test_clean(self):
        _, rows = self.parse(False)
        self.assertEqual([i[1] for k, _, _, i, _ in rows if k == 'provision'], list(range(1, 10)))

    def test_parallel(self):
        text, rows = self.parse(True)
        for token in (b'ARTICLE 4', b'A Party which', b'of the goods', b'(a) Enact'):
            with self.subTest(token=token):
                pos = text.index(token)
                kind, _, _, info, _ = next(r for r in rows if r[1] <= pos < r[2])
                self.assertTrue(kind == 'unparsed' or (kind == 'provision' and info[1] == 4),
                                (kind, info))

    def test_translated_displays(self):
        for chapter, article in [('CHAPITRE', 'ARTICLE'), ('CAPÍTULO', 'ARTÍCULO'),
                                 ('CAPITULO', 'ARTICULO')]:
            for mixed in (False, True):
                with self.subTest(chapter=chapter, mixed=mixed):
                    text, _ = self.parse(mixed)
                    text = text.replace(b'CHAPTER', chapter.encode()).replace(b'ARTICLE', article.encode())
                    rows = list(adapter.plan(text, [(1, 0, len(text))]))
                    self.assertEqual(b''.join(text[s:e] for _, s, e, _, _ in rows), text)
                    if not mixed:
                        self.assertEqual([i[1] for k, _, _, i, _ in rows if k == 'provision'],
                                         list(range(1, 10)))
                        continue
                    for token in ((article + ' 4').encode(), b'of the goods', b'(a) Enact'):
                        pos = text.index(token)
                        kind, _, _, info, _ = next(r for r in rows if r[1] <= pos < r[2])
                        self.assertTrue(kind == 'unparsed' or (kind == 'provision' and info[1] == 4),
                                        (kind, info))

    def test_title_case_before_first_article(self):
        lines = ['Convención', '', ' ' * 18 + 'Capítulo I' + ' ' * 41 + 'ARTÍCULO 2',
                 '       DISPOSICIONES GENERALES'.ljust(63) + 'Obligaciones generales',
                 '                  ARTÍCULO 1'.ljust(54) + 'Todo apatrida tiene, respecto del país donde',
                 '       Definición del término'.ljust(54) + 'se encuentra, deberes.',
                 '    1. A los efectos de la presente Convención, se aplicará la ley.']
        for i in range(3, 12):
            lines.extend([f'ARTÍCULO {i}', 'Las partes se reunirán.', ''])
        text = '\n'.join(lines).encode()
        pos = text.index(b'Todo apatrida')
        kind, _, _, info, _ = next(r for r in adapter.plan(text, [(1, 0, len(text))]) if r[1] <= pos < r[2])
        self.assertTrue(kind == 'unparsed' or (kind == 'provision' and info[1] == 2), (kind, info))

    def test_parallel_contents_not_provisions(self):
        index = ['AGREEMENT', '', ' ' * 57 + 'CONTENTS', '', 'Chapter I. Objectives',
                 '  Article 1.  Objectives', 'Chapter II. Definitions'.ljust(65) + 'Article 6. Composition',
                 '  Article 2.  Definitions'.ljust(65) + 'Article 7. Decisions', 'Chapter III. Membership']
        for i in range(3, 6):
            index.append(f'  Article {i}.  Membership'.ljust(65) + f'Article {i+5}. Rules')
        front = ('\n'.join(index) + '\n\n').encode()
        body = ''.join(f'Article {i}.\nEach State shall keep records.\n\n' for i in range(1, 11)).encode()
        rows = list(adapter.plan(front + body, [(1, 0, len(front)), (2, len(front), len(front + body))]))
        self.assertEqual([i[1] for k, s, _, i, _ in rows if s >= len(front) and k == 'provision'],
                         list(range(1, 11)))
        self.assertFalse(any(k == 'provision' and s < len(front) for k, s, *_ in rows))

    def test_right_article_beside_title_below_chapter(self):
        for mixed in (False, True):
            with self.subTest(mixed=mixed):
                lines = ['Convention', '                  Chapter I', "          GENERAL 'PROVISIONS",
                         '                  ARTICLE 1', '   Definition of the term',
                         '   1. For the purpose of this Convention, the',
                         'term denotes a status determined under', 'the operation of its law.']
                if mixed:
                    for i, width, right in [(2, 69, 'ARTICLE 2'), (3, 65, 'General obligations'),
                                            (4, 53, 'Every person has duties'), (5, 51, 'which require'),
                                            (6, 51, 'respect for measures taken for the'),
                                            (7, 51, 'maintenance of public order.')]:
                        lines[i] = lines[i].ljust(width) + right
                for i in range(3 if mixed else 2, 12):
                    lines.extend([f'ARTICLE {i}', 'Each State shall keep records.', ''])
                text = '\n'.join(lines).encode()
                rows = list(adapter.plan(text, [(1, 0, len(text))]))
                self.assertEqual(b''.join(text[s:e] for _, s, e, _, _ in rows), text)
                if not mixed:
                    self.assertEqual([i[1] for k, _, _, i, _ in rows if k == 'provision'],
                                     list(range(1, 12)))
                    continue
                pos = text.index(b'maintenance of public order.')
                kind, _, _, info, _ = next(r for r in rows if r[1] <= pos < r[2])
                self.assertTrue(kind == 'unparsed' or (kind == 'provision' and info[1] == 2),
                                (kind, info))
