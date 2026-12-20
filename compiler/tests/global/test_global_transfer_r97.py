"""Synthetic layouts. Keep raw case independent of any authority-key policy."""
import unittest
from tlg_expected import known
from unittest.mock import patch
from test_global_printed_id import frontend


LAYOUTS = {
    'code': 'Code § 12', 'statute': 'Act 12 s. 3',
    'consolidation': 'Article 12 bis (texte consolidé)',
    'amending only': 'À l’article 12 ter remplacer « un » par « deux »',
    'authentic parallels': 'Article premier = المادة الأولى = 第一条',
    'ordinal': 'Artículo primero', 'bis': 'Art. 12 bis', 'ter': 'Art. 12 ter',
    'quater': 'Art. 12 quater', 'publication': 'publié le 1er mars',
    'commencement': 'takes effect on the tenth day after publication',
    'placeholder': '[A] v [B]', 'omission': 'Gründe […]', 'single': 'Order: § 1',
    'seriatim': 'I. § 1; II. § 1', 'non-ECLI': 'R 17/24',
    'ECLI': 'ECLI:DE:BVerwG:2024:01', 'J3 to L2': 'code § 1',
    'incorporation': 'Treaty Article 1 has force of law',
    'codification': 'enacts the rule in R 17/24',
    'override': 'State § 1 supersedes city § 1',
}


class Transfer(unittest.TestCase):
    def test_layouts(self):
        from test_global_opinion_quote import CASES, CHECKS, probe
        with patch.dict(CASES, LAYOUTS):
            for key in LAYOUTS:
                with self.subTest(key=key):
                    self.assertFalse(probe(key, None))
                    for fault, check in CHECKS.items():
                        self.assertIn(check, probe(key, fault))

    def check_case(self, extract):
        for court in ('BVERWG', 'BVerwG'):
            with self.subTest(court=court):
                raw = f'ECLI:DE:{court}:2024:01'
                self.assertIn(raw, extract('§ 1 ' + raw + ';'))

    @known("FLAG-40154")
    def test_candidate_cz(self):
        jx = frontend('courts.families.jx')
        fam = frontend('courts.families.fam_cz')
        self.check_case(lambda t: [m['raw'] for m in jx.citations(t, fam.leg, fam.case)])

    @known("FLAG-40155")
    def test_candidate_br(self):
        find = frontend('courts2.citepat').find
        self.check_case(lambda t: [t[a:b] for _, a, b in find('br-tst', t)])

    def test_candidate_nl(self):
        find = frontend('p6courts.cites').find
        self.check_case(lambda t: [t[a:b] for a, b, *_ in find('nl-hr', t)])
