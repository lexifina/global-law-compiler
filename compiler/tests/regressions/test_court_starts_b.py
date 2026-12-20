"""FLAG-20291–4: printed headings, citations, parents and footnotes."""
from importlib.util import find_spec
from tempfile import TemporaryDirectory
import unittest
import pytest


if find_spec('compiler.frontends.courts') is None:
    raise unittest.SkipTest('requires courts checkout')

from compiler.frontends.courts import adapter
from compiler.frontends.courts.ident import Minter


class PrintedStarts(unittest.TestCase):
    def spans(self, court, text):
        out = {}
        row = dict(decision_id='doc', source='snapshot commit ' + 'a' * 40)
        with TemporaryDirectory() as td:
            adapter.emit(out, court, row, court + '/doc.md', text.encode(), Minter(td + '/r'), 'test')
        return [(a, b, n) for n in out['node'] for _, a, b, *_ in n['segments']]

    def nl(self, caption):
        text = 'Uitspraak\n\n' + caption + '\n\nVerloop.\n\nII. MOTIVERING\n\nTekst.\n\nIII. BESLISSING\n\nRecht.'
        return {a for a, b, n in self.spans('nl-crvb', text) if n['kind'] == 'heading'}

    def test_old_procedure(self):
        self.assertIn(11, self.nl('I. ONTSTAAN EN LOOP VAN HET GEDING'))

    def test_joined_procedure(self):
        self.assertIn(11, self.nl('I. ONTSTAAN EN LOOP VAN DE GEDINGEN'))

    def test_prose(self):
        self.assertNotIn(11, self.nl('I. ONTSTAAN EN LOOP VAN HET GEDING in deze zaak.'))
        self.assertIn(11, self.nl('I. PROCESVERLOOP'))

    def test_cz_statute(self):
        rows = self.spans('cz-us', 'Podle článku 36 odst.\n2 Listiny se soud nezabýval.')
        self.assertNotIn('2', [n.get('label_raw') for _, _, n in rows])

    def test_pt_statute(self):
        rows = self.spans('pt-sta', 'Nos termos do artigo\n\n21 do Decreto-Lei n. 39634.')
        self.assertNotIn('21', [n.get('label_raw') for _, _, n in rows])

    def test_nested(self):
        text = '1.2. Pas démontré. 3. 3.1. Selon le droit.'
        rows = self.spans('ch-bger', text)
        marker = text.encode().index(b'3.')
        self.assertFalse(any(a < marker < b and n['kind'] == 'paragraph' for a, b, n in rows))

    def test_footnote(self):
        text = 'Texto. ' * 80 + '\n\nLisboa, 16 de Janeiro de 2002.\n\nAssinado.\n\n'
        rows = self.spans('pt-stj', text + '(1) Sobre o direito.\n\n(2) Sobre a doutrina.')
        ends = [b for a, b, n in rows if n['kind'] == 'signature']
        self.assertTrue(ends)
        self.assertLessEqual(max(ends), len(text))
