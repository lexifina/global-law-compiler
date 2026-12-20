"""Compact contents before the same numbered text do not create provisions."""
import unittest


class TestContentsRestart(unittest.TestCase):
    def starts(self, title, restart=True):
        from compiler.frontends.un_pdf import adapter
        listing = ''.join('Article %d: Section %d\n' % (i, i) for i in range(1, 6))
        prefix = (title + '\n' + listing + '\n').encode() if restart else b''
        body = ''.join('Article %d. Section %d\nThe parties shall provide the information in writing.\n\n'
                       % (i, i) for i in range(1, 6)).encode()
        data = prefix + body
        rows = adapter.plan(data, [(1, 0, len(data))])
        actual = [row[1] for row in rows if row[0] == 'provision']
        expected = [len(prefix) + body.index(('Article %d.' % i).encode()) for i in range(1, 6)]
        self.assertEqual(expected, actual)

    def test_contents(self):
        for title in ('TABLE OF CONTENTS', 'Table des matières', 'Sommaire'):
            with self.subTest(title=title):
                self.starts(title)

    def test_damaged_restart(self):
        from compiler.frontends.un_pdf import adapter
        prefix = (b'TABLE OF CONTENTS\nArticle I    Definitions\nArticle 2    Scope\n'
                  b'Article 3    Rules for all\n             parties\nVolume 2340, 1-41939\n')
        body = (b'    Article]. Definitions\nTerms used.\nArticle 2. Scope\nApplies here.\n'
                b'Article 3. Rules for all parties\nThese are the terms.\n')
        data = prefix + body
        rows = adapter.plan(data, [(1, 0, len(prefix)), (2, len(prefix), len(data))])
        self.assertEqual(b''.join(data[a:b] for _, a, b, *_ in rows), data)
        props = [(a, info) for k, a, _, info, _ in rows if k == 'provision']
        self.assertEqual([data.index(token, len(prefix)) for token in
                          (b'Article]', b'Article 2.', b'Article 3.')], [a for a, _ in props])
        self.assertEqual(('Article]', 1), props[0][1][:2])
        self.assertTrue(props[0][1][4])

    def test_contents_followed_by_body_not_list(self):
        from compiler.frontends.un_pdf import adapter
        data = b'Contents\nArticle 1. Scope\nThe parties shall agree.\nArticle 2. Terms\nText.\nArticle 3. End\nEnd.\n'
        self.assertFalse(list(adapter.article_indexes(data)))
        self.assertFalse(list(adapter.article_indexes(b'Contents\nArtikel 1: Titel\nArticle 2: B\nArticle 3: C\n')))

    def test_inline_law_and_mismatched_title(self):
        from compiler.frontends.un_pdf import adapter
        body = b'Contents\nArticle 1. The parties agree.\nArticle 2. They shall notify.\nArticle 3. This applies.\n'
        self.assertFalse(list(adapter.article_indexes(body)))
        data = b'Contents\nArticle 1: Scope\nArticle 2: Law\nArticle 3: Time\nArticle]. Different\n'
        restarts = set()
        self.assertTrue(list(adapter.article_indexes(data, restarts)))
        self.assertFalse(restarts)

    def test_controls(self):
        self.starts('List of Articles')
        self.starts('', restart=False)


if __name__ == '__main__':
    unittest.main()
