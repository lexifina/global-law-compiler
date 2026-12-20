"""Collection path, retrieval and issuing authority are different dimensions."""
import unittest
from compiler.ids import crosswalk, keys, registry


def compare(issuers, label):
    reg = registry.Registry()
    cw = crosswalk.Crosswalk(reg)
    targets = []
    for issuer in issuers:
        key = reg.mint('work', 'fixture', 1)
        targets.append(key)
        cw.add_alias(crosswalk.alias(issuer, 'printed', label, key,
                                     {'scheme': 'fixture', 'value': label},
                                     valid_from='2024-02-29', shared=True))
    return targets, cw.lookup('printed', label, at='2024-02-28'), cw.lookup(
        'printed', label, at='2024-02-29')


class SharedCollection(unittest.TestCase):
    def test_same_container(self):
        for count in (2, 3, 5):
            targets, before, start = compare([f'org-{i}' for i in range(count)], 'Article ٣')
            self.assertEqual(before['outcome'], 'missing')
            self.assertEqual(start['outcome'], 'ambiguous')
            self.assertEqual(len(set(targets)), count)
            self.assertCountEqual(start['targets'], targets)

    def test_one_work_two_holdings(self):
        sha = keys.source_key('Article ٣'.encode())
        receipts = [keys.acquisition_key(sha, h, 'act', 'release', 'r1')
                    for h in ('depositary', 'national', 'depositary')]
        self.assertNotEqual(receipts[0], receipts[1])
        self.assertEqual(receipts[0], receipts[2])

    def test_dense_shared_label_at_end_boundary(self):
        # One local constitution ID recurred in 84 national indexes. Model
        # separate works, not a finding that the actual works are distinct.
        reg = registry.Registry()
        cw = crosswalk.Crosswalk(reg)
        label = 'Préambule'
        targets = [reg.mint('work', 'fixture', 1) for _ in range(84)]
        for i, target in enumerate(targets):
            cw.add_alias(crosswalk.alias(
                f'fixture-{i}', 'printed', label, target,
                {'scheme': 'fixture', 'value': label}, valid_from='2024-02-29',
                valid_to='2024-02-29' if i else None, shared=True))
        for date, outcome, wanted in (
                ('2024-02-28', 'missing', []),
                ('2024-02-29', 'ambiguous', targets),
                ('2024-03-01', 'resolved', targets[:1]),
                (None, 'ambiguous', targets)):
            with self.subTest(date=date):
                result = cw.lookup('printed', 'Pre\u0301ambule', date)
                self.assertEqual(outcome, result['outcome'])
                self.assertCountEqual(wanted, result['targets'])
        self.assertEqual('missing', cw.lookup('printed', label.upper())['outcome'])
