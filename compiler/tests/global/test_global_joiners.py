"""Citation extent on source, not the byte extent of a matcher view."""
import unittest
try:
    from compiler.frontends.p6courts import cites
except ModuleNotFoundError as exc:
    if exc.name not in {'compiler', 'compiler.frontends', 'compiler.frontends.p6courts'}:
        raise
    cites = None


@unittest.skipIf(cites is None, 'court frontend not installed')
class Joiners(unittest.TestCase):
    def test_statutory_lists(self):
        prefix = '理由 : '
        for court, body in [('fr-cass', 'articles 2 et 3 du code civil'),
                            ('pl-nsa', 'art. 2 i 3'),
                            ('de-bverwg', '§ 2 und 3 BGB'),
                            ('nl-hr', 'artikel 2 en 3 BW')]:
            for space in (' ', '\xa0', '\u202f'):
                with self.subTest(court=court, space=space):
                    label = body.replace(' ', space)
                    source = prefix + label + ';'
                    found = cites.find(court, source)
                    self.assertEqual(found, [(len(prefix), len(prefix + label), 'citation',
                                              'legislation', None)])
                    a, b = found[0][:2]
                    start, stop = len(source[:a].encode()), len(source[:b].encode())
                    self.assertEqual(source.encode()[start:stop], label.encode())
