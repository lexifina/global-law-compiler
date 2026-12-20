"""Compact contents before the same numbered text do not create provisions."""
import pytest
pytest.importorskip("compiler.frontends.un_pdf")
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

    def test_controls(self):
        self.starts('List of Articles')
        self.starts('', restart=False)


if __name__ == '__main__':
    unittest.main()
