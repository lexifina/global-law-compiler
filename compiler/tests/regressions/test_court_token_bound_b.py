"""Printed citation endings: reject invented prefix addresses (operational)."""
from tlogb_known import known_case
import unittest

try:
    from compiler.frontends.courts.families import family, jx
except ModuleNotFoundError as exc:
    if exc.name not in ('compiler', 'compiler.frontends', 'compiler.frontends.courts'):
        raise
    raise unittest.SkipTest('requires primary courts') from exc


def spans(text, court='de-bgh'):
    return [r['raw'] for r in jx.extract(text, family(court))['citations']]


_CASES = {
    'test_continuation': ('frontends/courts', 'FLAG-20260 FLAG-20261 FLAG-20262 FLAG-20263', [
        {'court': 'de-bgh'},
        {'court': 'cz-us'},
        {'court': 'fr-ce'},
        {'court': 'pt-sta'},
        {'court': 'ch-bger'},
        {'court': 'nl-rvs'},
    ]),
    'test_czech': ('frontends/courts', 'FLAG-20260 FLAG-20261 FLAG-20262 FLAG-20263', [
        {'court': 'cz-us', 'text': '§ 75 odst. 2 písm. zák. č. 123/1990 Sb.'},
        {'court': 'cz-us', 'text': 'čl. 6 odst. 1 Úmluvy o ochraně lidských práv a základních svobod a tedy ani žádný důvod'},
        {'court': 'cz-us', 'text': '§ 72 odst. 1 písm. a) zákona o Ústavním soudu jsou oprávněni podat ústavní stížnost fyzická nebo právnická osoba'},
        {'court': 'cz-ns', 'text': '§ 75 odst. 2 písm. zák. č. 123/1990 Sb.'},
        {'court': 'cz-ns', 'text': 'čl. 6 odst. 1 Úmluvy o ochraně lidských práv a základních svobod a tedy ani žádný důvod'},
        {'court': 'cz-ns', 'text': '§ 72 odst. 1 písm. a) zákona o Ústavním soudu jsou oprávněni podat ústavní stížnost fyzická nebo právnická osoba'},
    ]),
    'test_dutch': ('frontends/courts', 'FLAG-20260 FLAG-20261 FLAG-20262 FLAG-20263', [
        {'court': 'nl-rvs', 'locator': '1, lid 150'},
        {'court': 'nl-rvs', 'locator': '1, lid 138'},
        {'court': 'nl-rvs', 'locator': '18, lid 14b'},
        {'court': 'nl-rvs', 'locator': '10bis'},
        {'court': 'nl-rvs', 'locator': '1A.1.7'},
        {'court': 'nl-rvs', 'locator': '3, lid 3.1'},
        {'court': 'nl-rvs', 'locator': '2:33A'},
        {'court': 'nl-crvb', 'locator': '1, lid 150'},
        {'court': 'nl-crvb', 'locator': '1, lid 138'},
        {'court': 'nl-crvb', 'locator': '18, lid 14b'},
        {'court': 'nl-crvb', 'locator': '10bis'},
        {'court': 'nl-crvb', 'locator': '1A.1.7'},
        {'court': 'nl-crvb', 'locator': '3, lid 3.1'},
        {'court': 'nl-crvb', 'locator': '2:33A'},
    ]),
    'test_statute': ('frontends/courts', 'FLAG-20260 FLAG-20261 FLAG-20262 FLAG-20263', [
        {'noun': 'Prüfungsmaßstab'},
        {'noun': 'Versicherungsumfang'},
    ]),
}


class PrintedEnd(unittest.TestCase):
    def test_statute(self):
        self.assertIn('§ 249 Abs. 2 BGB', spans('§ 249 Abs. 2 BGB.'))
        for prefix, noun in [('§ 210 Abs. 2', 'Prüfungsmaßstab'), ('§ 1', 'Versicherungsumfang')]:
            with known_case(self, _CASES, noun=noun):
                text = prefix + ' ' + noun
                cites = [s for s in spans(text) if s.startswith(prefix)]
                self.assertTrue(cites)
                for s in cites:
                    self.assertIn(s, (prefix, text))

    def test_continuation(self):
        head = 'ECLI:DE:BVerwG:2017:190917B1VR8'
        for court in ('de-bgh', 'cz-us', 'fr-ce', 'pt-sta', 'ch-bger', 'nl-rvs'):
            with known_case(self, _CASES, court=court):
                self.assertIn(head, spans(head + '. Ende.', court))
                self.assertIn(head + '.17.0', spans(head + '.17.0)', court))
                self.assertNotIn(head, spans(head + '.\n    17.0)', court))

    def test_dutch(self):
        for court in ('nl-rvs', 'nl-crvb'):
            for locator in ('1, lid 150', '1, lid 138', '18, lid 14b', '10bis',
                            '1A.1.7', '3, lid 3.1', '2:33A', '1, lid 15'):
                with known_case(self, _CASES, court=court, locator=locator):
                    label = 'artikel ' + locator
                    self.assertTrue(any(s.startswith(label) for s in spans(label + ', onder a', court)))

    def test_czech(self):
        for court in ('cz-us', 'cz-ns'):
            for text in ('§ 75 odst. 2 písm. zák. č. 123/1990 Sb.',
                         'čl. 6 odst. 1 Úmluvy o ochraně lidských práv a základních svobod a tedy ani žádný důvod',
                         '§ 72 odst. 1 písm. a) zákona o Ústavním soudu jsou oprávněni podat ústavní stížnost fyzická nebo právnická osoba'):
                with known_case(self, _CASES, court=court, text=text):
                    matched = next(s for s in spans(text, court) if text.startswith(s))
                    self.assertFalse(matched[-1].isalpha() and text[len(matched):len(matched)+1].isalpha())
            self.assertIn('§ 75 odst. 2 písm. z)', spans('§ 75 odst. 2 písm. z)', court))
