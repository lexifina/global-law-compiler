"""An act and a ruling can print the same citation without sharing source rights."""
import unittest

from compiler.ids import tombstone as ts
from fixtures import synth
from glcv.checks import Index, c01_acquisition
from test_global_quote_owner import CASES


def sources(marker):
    b = synth.Builder()
    for kind in ('act', 'ruling'):
        b.source((kind + ': ' + marker).encode(), 'synthetic/' + kind)
    b.b.manifest['releasable'] = True
    return b.b


class SourcePairs(unittest.TestCase):
    def test_independent_details(self):
        for name, marker in CASES.items():
            for slot in range(2):
                for field in ('licence', 'retrieved_at', 'retrieved_from'):
                    with self.subTest(name=name, slot=slot, field=field):
                        bundle = sources(marker)
                        self.assertTrue(c01_acquisition(Index(bundle))['ok'])
                        bundle.rows('acquisition')[slot].pop(field)
                        self.assertFalse(c01_acquisition(Index(bundle))['ok'])

    def test_revocation_wins(self):
        for name, marker in CASES.items():
            hashes = [a['source_sha256'] for a in sources(marker).rows('source')]
            for slot, reason in enumerate(('licence', 'anonymisation')):
                subject, other = hashes[slot], hashes[1 - slot]
                rows = [ts.tombstone(subject, 'source', '2024-01-01',
                                     '2024-01-02T00:00:00Z', 'publisher', reason, None, keep)
                        for keep in (True, False)]
                for order in (rows, rows[::-1]):
                    with self.subTest(name=name, slot=slot, first=order[0]['text_retained']):
                        ledger = ts.Tombstones.from_blob(ts.Tombstones(order).snapshot())
                        ledger.check_extends(rows)
                        ledger.check_served([other])
                        with self.assertRaises(ts.IdentityError):
                            ledger.check_served([other, subject])
                        with self.assertRaises(ts.IdentityError):
                            ts.Tombstones(rows[:1]).check_extends(ledger.rows)
