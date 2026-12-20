"""Operational extent tests: retain subdivisions and authority in a single span."""
import unittest
from tlg_expected import known
from unittest.mock import patch
from test_global_printed_id import frontend

FRAMES = {
    'NL J1': '[verdachte] Beslissing: artikel 6, eerste lid, van het EVRM',
    'NL J3': '[appellant] Overwegingen: artikel 8:1 van de Awb',
    'DE J2': 'Gründe: […] Art. 9\n     Abs. 2 GG',
    'DE J3': 'beschlossen: § 133 Abs. 3\n     Satz 3 VwGO',
    'BR J1': 'RELATÓRIO\nVOTO\nVOTO\nEXTRATO DE ATA',
    'EAC J4': 'Judgment: Article 1 of the Treaty',
}


class BodyExtent(unittest.TestCase):
    def test_frames(self):
        from test_global_opinion_quote import CASES, CHECKS, probe
        with patch.dict(CASES, FRAMES):
            for name in FRAMES:
                with self.subTest(frame=name):
                    self.assertFalse(probe(name, None))
                    for fault, check in CHECKS.items():
                        self.assertIn(check, probe(name, fault))

    def extent(self, lang, scan):
        if lang == 'nl':
            tokens = ('artikel 6 EVRM', 'artikel 6, eerste lid, van het EVRM',
                      'artikel 8:1, tweede lid, van de Awb', 'artikel 12 van de Grondwet')
        else:
            tokens = [t.replace('~', gap) for gap in (' ', '\n     ')
                      for t in ('§ 133 Abs. 3~Satz 3 VwGO', 'Art. 9~Abs. 2 GG', 'Art. 6~Abs. 1 EMRK')]
            tokens += ['Art.\n     33 Abs. 2 GG', '§\n     137 Abs. 2 VwGO']
        for token in tokens:
            with self.subTest(token=token):
                text = '«' + token + '».'
                self.assertEqual([text[a:b] for a, b in scan(text)], [token])

        if lang == 'de':
            with self.subTest(boundary='adjacent'):
                text = 'Art. 2 Abs. 1 Art. 3 Abs. 1 GG'
                self.assertEqual([text[a:b] for a, b in scan(text)],
                                 ['Art. 2 Abs. 1', 'Art. 3 Abs. 1 GG'])

    def family(self, lang):
        f = frontend('courts.families.fam_' + lang)
        jx = frontend('courts.families.jx')
        self.extent(lang, lambda t: [(m['start'], m['end']) for m in
                                   jx.citations(t, f.leg, f.case) if m['type'] == 'leg'])

    def pilot(self, court):
        find = frontend('p6courts.cites').find
        self.extent(court[:2], lambda t: [(a, b) for a, b, _, kind, _ in find(court, t)
                                         if kind == 'legislation'])

    def test_family_nl(self):
        self.family('nl')

    @known("FLAG-40162")
    def test_family_de(self):
        self.family('de')

    def test_pilot_nl(self):
        self.pilot('nl-hr')

    def test_pilot_de(self):
        self.pilot('de-bverwg')
