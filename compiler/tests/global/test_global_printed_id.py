"""A held identifier can exceed the formal grammar. Never link its prefix."""
import unittest
from tlg_expected import known
from importlib import import_module


def frontend(mod):
    path = 'compiler.frontends.' + mod
    try:
        return import_module(path)
    except ModuleNotFoundError as exc:
        if exc.name not in {'compiler', 'compiler.frontends', '.'.join(path.split('.')[:3])}:
            raise
        raise unittest.SkipTest(path + ' not installed') from exc


class Printed(unittest.TestCase):
    def check_extents(self, spans):
        for head in ('理由 ', 'المادة ٣ ', 'มาตรา ๑ '):
            for end in ('17.1', 'Pl.US-st.17.2024.1', '17-st.2'):
                with self.subTest(head=head, end=end):
                    token = 'ECLI:CZ:US:2024:' + end
                    text = head + token + '.'
                    got = [text[a:b] for a, b in spans(text) if a == len(head)]
                    if '-' not in end:
                        self.assertEqual(got, [token])
                    else:
                        self.assertIn(got, ([], [token]))

    @known("FLAG-40154")
    def test_cz(self):
        jx = frontend('courts.families.jx')
        fam = frontend('courts.families.fam_cz')
        self.check_extents(lambda t: [(m['start'], m['end']) for m in
                                      jx.citations(t, fam.leg, fam.case)])

    def test_br(self):
        find = frontend('courts2.citepat').find
        self.check_extents(lambda t: [(a, b) for _, a, b in find('br-tst', t)])

    @known("FLAG-40156")
    def test_nl(self):
        find = frontend('p6courts.cites').find
        self.check_extents(lambda t: [m[:2] for m in find('nl-hr', t)])

    @known("FLAG-40157")
    def test_false_link(self):
        from test_global_citation_chain import chain
        from test_global_quote_owner import CASES
        for name, label in CASES.items():
            with self.subTest(frame=name):
                self.assertFalse(chain('17', None, True, ordinal='Pl.US', context=label + ' '))
                bad = chain('17', None, True, ordinal='Pl.US', context=label + ' ', continuation='-st.2')
                self.assertIn('K06_decision_citations', [r['check'] for r in bad])
