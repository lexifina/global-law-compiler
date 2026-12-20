"""Physical cuts after multibyte article text; guards must agree with the table."""
import unittest

from compiler.frontends.landact import closing
from compiler.frontends.repo_prov import embedded
from test_global_execution_space import CASES, GAPS, LEADS
from tlg_expected import known


LAND = ('In witness whereof', 'En foi de quoi', LEADS['es'], LEADS['en'], LEADS['fr'])
REPO = {'cr': ('articulo-1.md', LEADS['es']), 'pt': ('texto.md', LEADS['pt'])}


def sample(context, lead, gap):
    body = f'Article 1. This provision applies across territories: {context}.\n'
    tail = lead.replace(' ', gap) + ', on the first day of December in the year 2024.'
    return body.encode(), tail.encode()


def check(body, tail, country=None, context=False):
    raw = body + tail
    if country:
        meta = dict(path=['art:1'], file=REPO[country][0], context=context)
        return embedded._terminal_formula(raw, 0, len(raw), meta, 'n:' + country)
    _, cuts = closing.close_provision(raw, (0, len(raw)))
    if not cuts:
        return None
    (kind, start, end, _), = cuts
    if kind != 'trailing' or end != len(raw) or raw[start:end] != tail:
        raise ValueError('unexpected physical split')
    return start


class ExecutionConsumers(unittest.TestCase):
    def test_controls(self):
        for context in CASES.values():
            for lead in LAND:
                body, tail = sample(context, lead, ' ')
                self.assertEqual(check(body, tail), len(body))
            for country, (_, lead) in REPO.items():
                for gap in (' ',) + GAPS:
                    body, tail = sample(context, lead, gap)
                    if gap == ' ':
                        self.assertEqual(check(body, tail, country), len(body))
                    self.assertIsNone(check(body, tail, country, True))
                    self.assertIsNone(check(body, b'> ' + tail, country))
                    self.assertIsNone(check(body, tail + b'\nAnother sentence.', country))

    @known('FLAG-40269')
    def test_land(self):
        for lead in LAND:
            for gap in GAPS:
                with self.subTest(lead=lead, separator=repr(gap)):
                    for context in CASES.values():
                        body, tail = sample(context, lead, gap)
                        self.assertEqual(check(body, tail), len(body))

    @known('FLAG-40268')
    def test_repo(self):
        for country, (_, lead) in REPO.items():
            for gap in GAPS:
                with self.subTest(country=country, separator=repr(gap)):
                    for context in CASES.values():
                        body, tail = sample(context, lead, gap)
                        self.assertEqual(check(body, tail, country), len(body))
