"""Do not turn retrieval candidates into evidence of shared identity."""
import json
import unittest

from compiler.ids import crosswalk, registry


class SlashAlias(unittest.TestCase):
    def test_spacing_is_not_identity(self):
        for number, year in [('1640', '1944'), ('650', '2009'), ('1160', '04'),
                             ('٣', '٢٠٢٤'), ('๓', '๒๕๖๗'), ('१२', '२४')]:
            for sep in ('/ ', ' /', ' / ', '/\u00a0', '\t/'):
                with self.subTest(number=number, year=year, sep=sep):
                    self.check(number + '/' + year, number + sep + year)

    def check(self, compact, spaced):
        reg = registry.Registry()
        cw = crosswalk.Crosswalk(reg)
        statute, ruling = [reg.mint('work', 'test', 1) for _ in range(2)]

        def add(issuer, scheme, printed, target):
            cw.add_alias(crosswalk.alias(issuer, scheme, printed, target,
                         {'scheme': 'fixture', 'value': issuer}, shared=scheme == 'common'))

        add('legislature', 'act', compact, statute)
        self.assertEqual('missing', cw.lookup('act', spaced)['outcome'])
        add('court', 'docket', spaced, ruling)
        self.assertEqual('missing', cw.lookup('docket', compact)['outcome'])
        add('legislature', 'act', spaced, statute)
        for form in compact, spaced:
            self.assertEqual([statute], cw.lookup('act', form)['targets'])
        self.assertEqual([ruling], cw.lookup('docket', spaced)['targets'])
        add('legislature', 'common', spaced, statute)
        add('court', 'common', spaced, ruling)
        self.assertEqual('ambiguous', cw.lookup('common', spaced)['outcome'])
        self.assertEqual('missing', cw.lookup('common', compact)['outcome'])
        self.assertEqual([compact, spaced, spaced, spaced, spaced],
                         [json.loads(row)['value'] for row in cw.alias_snapshot().splitlines()])
