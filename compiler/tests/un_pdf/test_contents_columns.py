import unittest
from compiler.frontends.un_pdf import adapter


class ContentsColumns(unittest.TestCase):
    def sample(self, first='1. Objectives', restart='1.', paired=True):
        toc = ['TABLE OF CONTENTS', 'Chapter 1. Definitions', '  Article ' + first]
        for i in range(2, 6):
            toc.append(f'  Article {i}. Membership'.ljust(60) + (f'Article {i+5}. Rules' if paired else ''))
        front = ('\n'.join(toc) + '\n\n').encode()
        body = ('CHAPTER I. DEFINITIONS\nArticle ' + restart + '\nThe parties agree.\n' + ''.join(
            f'Article {i}.\nThe States agree.\n' for i in range(2, 11))).encode()
        return front, body

    def test_restart(self):
        for first, restart in [('1. Objectives', '1.'), ('I', 'I'), ('1. [Definitions]', '/. DEFINITIONS')]:
            with self.subTest(first=first):
                front, body = self.sample(first, restart)
                data = front + body
                parts = adapter.plan(data, [(1, 0, len(data))])
                provisions = [(s, t) for k, s, _, t, _ in parts if k == 'provision']
                self.assertEqual([t[1] for s, t in provisions], list(range(1, 11)))
                self.assertEqual(provisions[0][0], len(front) + body.index(b'Article'))
                if restart.startswith('/'):
                    self.assertEqual(provisions[0][1][0], 'Article /')

    def test_require_pairs_and_restart(self):
        front, body = self.sample()
        self.assertFalse(list(adapter.article_indexes(front)))
        front, body = self.sample(paired=False)
        self.assertFalse(list(adapter.article_indexes(front + body)))
        front, body = self.sample('1. [Definitions]', '/. UNRELATED')
        self.assertFalse(list(adapter.article_indexes(front + body)))
