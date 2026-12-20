"""A printed enactment or treaty qualification belongs with its locator."""
import unittest

from test_global_printed_id import frontend
from tlg_expected import known


class NamedStatutes(unittest.TestCase):
    def check_extent(self, court, token):
        ad = frontend('courts.adapter')
        head = '理由 « '
        text = head + token + ' ».'
        _, refs = ad.sections(text, ad.families.family(court))
        found = [text[r['start']:r['end']] for r in refs
                 if r['type'] == 'leg' and r['start'] == len(head)]
        self.assertEqual([token], found)

    def test_controls(self):
        for court, token in [('br-stj', 'art. 300 do CPC'), ('pt-sta', 'art. 300 do CPC'),
                             ('ch-bger', 'art. 8 CC'), ('ch-bger', 'Art. 55 ZPO')]:
            with self.subTest(court=court, token=token):
                self.check_extent(court, token)

    @known('FLAG-40261')
    def test_case(self):
        for court in ('br-stj', 'pt-sta'):
            for token in ('ART. 300 DO CPC', 'ART. 619 DO CPP', 'Art. 300 do CPC'):
                with self.subTest(court=court, token=token):
                    self.check_extent(court, token)

    @known('FLAG-40262')
    def test_expansion(self):
        for token in ('article 169 CC', 'article 272 CO', 'art. 6 de la Constitution'):
            with self.subTest(token=token):
                self.check_extent('ch-bger', token)

    @known('FLAG-40263')
    def test_treaty(self):
        for court in ('ch-bger', 'fr-ce'):
            with self.subTest(court=court):
                self.check_extent(court, 'art. 6 § 1 CEDH')
