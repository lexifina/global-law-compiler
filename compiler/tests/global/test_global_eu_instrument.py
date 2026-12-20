"""Keep the EU act number in the legislation span, not a second case."""
import unittest

from compiler.frontends.p6courts import cites, resolve
from tlg_expected import known


def spans(text):
    return [(text[i:j], kind) for i, j, _, kind, _ in cites.find('pl-nsa', text)]


class InstrumentNumber(unittest.TestCase):
    def test_simple(self):
        for s in ('art. 6 rozporządzenia nr 282/2011',
                  'art. 19 rozporządzenia nr 995/2010', 'art. 7 k.p.a.'):
            self.assertEqual(spans(s), [(s, 'legislation')])
        docket = 'sygn. II FSK 123/20'
        self.assertEqual(spans(docket), [(docket, 'decision')])

    def test_national_scope(self):
        for code, work in [('k.p.a.', '1960/168'), ('p.p.s.a.', '2002/1270')]:
            s = 'art. 7 ' + code
            self.assertEqual(resolve.resolve3('pl-nsa', 'legislation', s)[2],
                             'leg:pl/du/' + work)
        for s in ('art. 7', 'art. 7 rozporządzenia nr 995/2010'):
            result = resolve.resolve3('pl-nsa', 'legislation', s)
            self.assertFalse(str(result[2]).startswith('leg:pl/'))

    @known('FLAG-40237')
    def test_extent(self):
        for s in ('art. 6 rozporządzenia wykonawczego Rady (UE) nr 282/2011',
                  'art. 19 rozporządzenia (UE) nr 995/2010'):
            with self.subTest(s=s):
                self.assertEqual(spans(s), [(s, 'legislation')])

    @known('FLAG-40238')
    def test_not_docket(self):
        for s in ('art. 6 ust. 1 i ust. 2 rozporządzenia wykonawczego Rady (UE) Nr 282/2011',
                  'art. 19 rozporządzenia Nr 995/2010'):
            with self.subTest(s=s):
                self.assertNotIn('decision', [kind for _, kind in spans(s)])
