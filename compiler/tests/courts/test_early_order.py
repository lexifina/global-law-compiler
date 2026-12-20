"""A terminal order is not a continuation of the court's reasoning."""
from importlib.util import find_spec
from tempfile import TemporaryDirectory
import unittest

if find_spec('compiler.frontends.courts') is None:
    raise unittest.SkipTest('requires courts checkout')

from compiler.frontends.courts import adapter
from compiler.frontends.courts.ident import Minter


class OrderBoundary(unittest.TestCase):
    def roles(self, court, text, target):
        out = {}
        raw = text.encode()
        at = raw.index(target.encode())
        row = dict(decision_id='doc', source='snapshot commit ' + 'a' * 40)
        with TemporaryDirectory() as td:
            adapter.emit(out, court, row, court + '/doc.txt', raw, Minter(td + '/r'), 'test')
        return {n['kind'] for n in out['node'] for _, a, b, *_ in n['segments'] if a <= at < b}

    def test_short_order_long_reasons(self):
        for court in ('nl-crvb', 'nl-rvs'):
            for count in (0, 20):
                with self.subTest(court=court, count=count):
                    text = ('Procesverloop\n\nDe zitting.\n\nBESLISSING\n\nDe Raad bevestigt de uitspraak.'
                            '\n\nOVERWEGINGEN\n\n' + 'De Raad overweegt het volgende. ' * count)
                    self.assertIn('operative_part', self.roles(court, text, 'BESLISSING'))
                    if count: self.assertIn('reasoning', self.roles(court, text, 'De Raad overweegt'))
            self.assertNotIn('operative_part', self.roles(court, 'De BESLISSING is nog niet genomen.', 'BESLISSING'))
            for context, expected in [('De Centrale Raad van Beroep bevestigt de uitspraak.', True),
                                      ('De Raad bespreekt het geschil.', False)]:
                text = 'Procesverloop\n\nBESLISSING\n\n' + context + '\n\nOVERWEGINGEN\n' + 'tekst ' * 100
                self.assertEqual('operative_part' in self.roles(court, text, 'BESLISSING'), expected)

    def test_interim_relief_order(self):
        text = ('Procesverloop\n\nDe zitting.\n\nBESLISSING\n\n'
                'De voorzieningenrechter van de Centrale Raad van Beroep\n\n'
                'bevestigt de aangevallen uitspraak;\n\n'
                'wijst het verzoek om een voorlopige voorziening af.\n\n'
                'OVERWEGINGEN\n\n' + 'De Raad overweegt het volgende. ' * 30)
        for target in ('BESLISSING', 'bevestigt', 'wijst het verzoek'):
            with self.subTest(target=target):
                self.assertIn('operative_part', self.roles('nl-crvb', text, target))

    def test_short_objection(self):
        for ruling, expected in [('verklaart het verzet ongegrond.', True),
                                 ('verklaart de procedure nader.', False)]:
            text = ('Procesverloop\n\nBESLISSING\n\nDe Centrale Raad van Beroep ' + ruling +
                    '\n\nMOTIVERING VAN DE BESLISSING\n\n' + 'tekst ' * 100)
            self.assertEqual('operative_part' in self.roles('nl-crvb', text, 'BESLISSING'), expected)

    def test_bullets_and_grounds(self):
        for court in ('nl-crvb', 'nl-rvs'):
            for ruling in ('- vernietigt de aangevallen uitspraak;', 'veroordeelt de Staat;',
                           'Het hoger beroep van appellante\n\n- bevestigt de uitspraak.'):
                text = ('Procesverloop\n\nBESLISSING\n\nDe Centrale Raad van Beroep:\n\n' + ruling +
                        '\n\nGRONDEN VAN DE BESLISSING\n\n' + 'De motivering. ' * 100)
                self.assertIn('operative_part', self.roles(court, text, 'BESLISSING'))
                self.assertIn('reasoning', self.roles(court, text, 'De motivering.'))

    def test_qualified_requests(self):
        for ruling, expected in [
            ('verklaart het verzoek om een voorlopige voorziening\n\nniet‑ontvankelijk.', True),
            ('verklaart het hoger beroep in de zaak A niet-ontvankelijk.', True),
            ('verklaart het beroep ongegrond.', True),
            ('verklaart het verzet niet-ontvankelijk.', True),
            ('- neemt het herhaalde verzoek om wraking van de kamer niet in behandeling;', True),
            ('wijst het verzoek om herziening af.', True),
            ('wijst het verzoek aan als voorbeeld.', False),
            ('verklaart het beroep nader. Een ander verzoek is ongegrond.', False),
        ]:
            with self.subTest(ruling=ruling):
                text = ('Procesverloop\n\nBESLISSING\n\nDe Centrale Raad van Beroep ' + ruling +
                        '\n\nOVERWEGINGEN\n\n' + 'tekst ' * 100)
                self.assertEqual('operative_part' in self.roles('nl-crvb', text, 'BESLISSING'), expected)

    def test_post_order_reasons(self):
        text = ('Procesverloop\n\nBESLISSING\n\nDe Centrale Raad van Beroep bevestigt de uitspraak.'
                '\n\nDeze beslissing is uitgesproken in het openbaar. Zij is gebaseerd op de volgende '
                'overwegingen:\n\n' + 'De feiten. ' * 100)
        self.assertIn('reasoning', self.roles('nl-crvb', text, 'De feiten.'))
