"""OJ C 202 (2016), contents pp. 13 and 47: two works in one publication."""
import unittest

from compiler.frontends.fmx import adapter
from compiler.ids import keys


class TreatyMember(unittest.TestCase):
    def test_tfeu_record_cannot_own_teu(self):
        rec = dict(record_celex='12016E/TXT', celex='12016ME/TXT',
                   source_url='https://eur-lex.europa.eu/', path='bundle.zip',
                   sha256='1' * 64, retrieved_utc='2026-01-01T00:00:00Z')
        out = {}
        for page, title in [('13', 'Treaty on European Union'),
                            ('47', 'Treaty on the Functioning of the European Union')]:
            xml = ('<ACT><TITLE><TI><P>Consolidated version of the ' + title +
                   '</P></TI></TITLE><ARTICLE><TI.ART>Article 1</TI.ART>'
                   '<PARAG><ALINEA>Text.</ALINEA></PARAG></ARTICLE></ACT>')
            adapter.emit(out, rec, xml.encode(), {'12016E/TXT', '12016M/TXT'},
                         keys, 'test', f'C_2016202EN.0100{page}01.xml', multi=True)
        self.assertEqual(len(out['source']), 2)
        for tree in out.get('tree', []):
            if tree['ext']['member'].endswith('1301.xml'):
                self.assertNotEqual(tree['work'], 'w:eu/12016E/TXT')
            else:
                self.assertNotEqual(tree['work'], 'w:eu/12016M/TXT')

    def test_parallel_annex_paths_need_scope(self):
        rec = dict(celex='32024R1689', path='act.zip', sha256='2' * 64,
                   source_url='https://eur-lex.europa.eu/',
                   retrieved_utc='2026-01-01T00:00:00Z')
        out = {}
        for part in ('A', 'B'):
            xml = ('<ANNEX><ARTICLE><TI.ART>Article 1</TI.ART>'
                   f'<PARAG><ALINEA>Text {part}</ALINEA></PARAG></ARTICLE></ANNEX>')
            adapter.emit(out, rec, xml.encode(), {'32024R1689'}, keys,
                         'test', part + '.xml', multi=True)
        provisions = [n['provision_key'] for n in out['node'] if n['kind'] == 'provision']
        self.assertEqual(len(provisions), 2)
        self.assertEqual(len(set(provisions)), 2)
