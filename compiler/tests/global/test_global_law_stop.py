"""Keep the instrument qualifier up to, but not through, the delimiter."""
import unittest

from test_global_printed_id import frontend
from tlg_expected import known


class LawStop(unittest.TestCase):
    def check_stops(self, stops):
        ad = frontend('courts.adapter')
        for court, token in [('fr-ce', 'ARTICLE 208 DU CODE CIVIL'),
                             ('fr-ce', 'ARTICLE 205 DU CODE CIVIL'),
                             ('ch-bger', 'art. 8 CC')]:
            for stop in stops:
                with self.subTest(court=court, token=token, stop=stop):
                    head = '§ ٣ « '
                    s = head + token + stop
                    _, refs = ad.sections(s, ad.families.family(court))
                    spans = [(x['start'], x['end']) for x in refs if x['type'] == 'leg'
                             and x['start'] == len(head)]
                    self.assertEqual([(len(head), len(head + token))], spans)

    def test_controls(self):
        self.check_stops(('; ', '.'))

    @known('FLAG-40264')
    def test_colon_and_end(self):
        self.check_stops((': ', ' : ', ''))

    @known('FLAG-40265')
    def test_cantonal(self):
        ad = frontend('courts.adapter')
        for canton in ('ZH', 'BE'):
            with self.subTest(canton=canton):
                token = 'Art. 55 ZPO-' + canton
                _, refs = ad.sections(token + '.', ad.families.family('ch-bger'))
                self.assertEqual([token], [x['raw'] for x in refs if x['type'] == 'leg'])
