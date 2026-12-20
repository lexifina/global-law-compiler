"""A terminal order is not a continuation of the court's reasoning."""
from tlogb_known import known_case
from importlib.util import find_spec
from tempfile import TemporaryDirectory
import unittest

if find_spec('compiler.frontends.courts') is None:
    raise unittest.SkipTest('requires courts checkout')

from compiler.frontends.courts import adapter
from compiler.frontends.courts.ident import Minter


_CASES = {
    'test_articles': ('frontends/courts', 'FLAG-20269', [
        {'cue': ''},
    ]),
    'test_articles_after_unmarked_reasons': ('frontends/courts', 'FLAG-20269', [
        {'notice': 'sera'},
        {'notice': 'sra'},
    ]),
    'test_early_cost_and_appeal_orders': ('frontends/courts', 'FLAG-20270', [
        {'ruling': 'veroordeelt de Staat der Nederlanden tot vergoeding van de kosten.'},
        {'ruling': 'Het hoger beroep van appellante\n\n- bevestigt de aangevallen uitspraak;'},
        {'ruling': 'bevestigt de aangevallen uitspraak.'},
    ]),
    'test_early_disposition_forms': ('frontends/courts', 'FLAG-20270', [
        {'order': ' verklaart het verzet niet-ontvankelijk.'},
        {'order': ' verklaart het beroep ongegrond.'},
        {'order': ' wijst het verzoek om wraking af.'},
        {'order': ':\n\n- neemt het herhaalde verzoek om wraking niet in behandeling.'},
        {'order': '\n\n- vernietigt de aangevallen uitspraak;'},
        {'order': ' verklaart het hoger beroep niet-ontvankelijk.'},
        {'order': '\n\n- verklaart het verzet ongegrond;'},
        {'order': ':\n\n- neemt het herhaalde verzoek niet in behandeling.'},
    ]),
    'test_interim_relief_order': ('frontends/courts', 'FLAG-20270', [
        {'target': 'BESLISSING'},
        {'target': 'bevestigt'},
        {'target': 'wijst het verzoek'},
    ]),
    'test_short_order_long_reasons': ('frontends/courts', 'FLAG-20270', [
        {'court': 'nl-crvb', 'count': 0},
        {'court': 'nl-crvb', 'count': 20},
        {'court': 'nl-rvs', 'count': 0},
        {'court': 'nl-rvs', 'count': 20},
    ]),
}


class OrderBoundary(unittest.TestCase):
    def roles(self, court, text, target):
        out = {}
        raw = text.encode()
        at = raw.index(target.encode())
        row = dict(decision_id='doc', source='snapshot commit ' + 'a' * 40)
        with TemporaryDirectory() as td:
            adapter.emit(out, court, row, court + '/doc.txt', raw, Minter(td + '/r'), 'test')
        return {n['kind'] for n in out['node'] for _, a, b, *_ in n['segments'] if a <= at < b}

    def test_articles(self):
        body = 'Vu la demande ;\nConsidérant que la demande doit être rejetée ;\n'
        for cue in ('D E C I D E :\n', ''):
            with known_case(self, _CASES, cue=cue):
                text = body + cue + 'Article 1er : La requête est rejetée.\nArticle 2 : La présente décision sera notifiée.'
                for item in ('Article 1er', 'Article 2'):
                    self.assertIn('operative_part', self.roles('fr-ce', text, item))
        self.assertNotIn('operative_part', self.roles('fr-ce', body + 'Article 2 : extrait cité.', 'Article 2'))

    def test_short_order_long_reasons(self):
        for court in ('nl-crvb', 'nl-rvs'):
            for count in (0, 20):
                with known_case(self, _CASES, court=court, count=count):
                    text = ('Procesverloop\n\nDe zitting.\n\nBESLISSING\n\nDe Raad bevestigt de uitspraak.'
                            '\n\nOVERWEGINGEN\n\n' + 'De Raad overweegt het volgende. ' * count)
                    self.assertIn('operative_part', self.roles(court, text, 'BESLISSING'))
                    if count: self.assertIn('reasoning', self.roles(court, text, 'De Raad overweegt'))
            self.assertNotIn('operative_part', self.roles(court, 'De BESLISSING is nog niet genomen.', 'BESLISSING'))

    def test_interim_relief_order(self):
        text = ('Procesverloop\n\nDe zitting.\n\nBESLISSING\n\n'
                'De voorzieningenrechter van de Centrale Raad van Beroep\n\n'
                'bevestigt de aangevallen uitspraak;\n\n'
                'wijst het verzoek om een voorlopige voorziening af.\n\n'
                'OVERWEGINGEN\n\n' + 'De Raad overweegt het volgende. ' * 30)
        for target in ('BESLISSING', 'bevestigt', 'wijst het verzoek'):
            with known_case(self, _CASES, target=target):
                self.assertIn('operative_part', self.roles('nl-crvb', text, target))

    def test_articles_after_unmarked_reasons(self):
        for notice, lead in (('sera', 'Vu la demande ;\nLa mesure est légale ;'),
                             ('sra', 'Vu la demande ;\nConsidérant que la mesure est légale ;')):
            with known_case(self, _CASES, notice=notice):
                text = (lead + '\nArticle 1er : La requête est rejetée.\n'
                        'Article 2 : La présente décision ' + notice + ' notifiée.')
                self.assertIn('operative_part', self.roles('fr-ce', text, 'Article 1er'))

    def test_early_disposition_forms(self):
        court = 'De Centrale Raad van Beroep'
        for order in (' verklaart het verzet niet-ontvankelijk.',
                      ' verklaart het beroep ongegrond.',
                      ' wijst het verzoek om wraking af.',
                      ':\n\n- neemt het herhaalde verzoek om wraking niet in behandeling.',
                      '\n\n- vernietigt de aangevallen uitspraak;',
                      ' verklaart het hoger beroep niet-ontvankelijk.',
                      '\n\n- verklaart het verzet ongegrond;',
                      ':\n\n- neemt het herhaalde verzoek niet in behandeling.'):
            with known_case(self, _CASES, order=order):
                text = ('Procesverloop\n\nDe zitting.\n\nBESLISSING\n\n' + court + order +
                        '\n\nOVERWEGINGEN\n\n' + 'De Raad overweegt het volgende. ' * 30)
                self.assertIn('operative_part', self.roles('nl-crvb', text, 'BESLISSING'))
                self.assertIn('reasoning', self.roles('nl-crvb', text, 'De Raad overweegt'))

    def test_early_cost_and_appeal_orders(self):
        lead = 'Procesverloop\n\nDe zitting.\n\nBESLISSING\n\nDe Centrale Raad van Beroep\n\n'
        grounds = '\n\nGRONDEN VAN DE BESLISSING\n\n' + 'De Raad overweegt het volgende. ' * 30
        for ruling in ('veroordeelt de Staat der Nederlanden tot vergoeding van de kosten.',
                       'Het hoger beroep van appellante\n\n- bevestigt de aangevallen uitspraak;',
                       'bevestigt de aangevallen uitspraak.'):
            with known_case(self, _CASES, ruling=ruling):
                text = lead + ruling + grounds
                self.assertIn('operative_part', self.roles('nl-crvb', text, 'BESLISSING'))
                self.assertIn('reasoning', self.roles('nl-crvb', text, 'De Raad overweegt'))
        title = 'BESLISSING\n\nvan de geheimhoudingskamer van de Centrale Raad van Beroep'
        self.assertNotIn('operative_part', self.roles('nl-crvb', title + grounds, 'BESLISSING'))

    def test_fused_notification(self):
        body = ('Vu la demande ;\nConsidérant que la demande est fondée ;\n'
                'Article 1er : Le jugement est annulé.\n'
                'Article 2 : La décision est annulée.\n'
                'Article 3 : La présente décisionsera notifiée.')
        for number in ('1er', '2', '3'):
            target = 'Article ' + number
            expected = {self._testMethodName: ('frontends/courts', 'FLAG-20275',
                                               [{'article': target}])}
            with known_case(self, expected, article=target):
                self.assertIn('operative_part', self.roles('fr-ce', body, target))
        gap = body.replace('Article 2', 'Article 4')
        self.assertNotIn('operative_part', self.roles('fr-ce', gap, 'Article 1er'))
