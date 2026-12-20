"""Regression: a shard changed between enumeration and two separate reads."""
from hashlib import sha256
from unittest import TestCase

if __package__:
    from .shard_cut import compare_cut, fingerprint
else:
    from shard_cut import compare_cut, fingerprint


def row(name, data):
    return name, len(data), sha256(data).hexdigest()


class CutTests(TestCase):
    def setUp(self):
        self.rows = [row('manifest.json', b'{}'), row('tables/node.jsonl', b'{}\n'),
                     row('tables/tree.jsonl', b'{}\n')]
        self.rows.append(row('blobs/' + self.rows[1][2], b'{}\n'))

    def test_repin_is_not_a_proof_of_the_first_read(self):
        self.assertEqual(compare_cut(11, self.rows, reversed(self.rows)), 'consistent')
        self.assertEqual(compare_cut(10, self.rows, reversed(self.rows)), 'repinned')

    def test_mixed_reads_cannot_be_repinned(self):
        changed = self.rows.copy()
        changed[1:3] = [row('tables/node.jsonl', b'{}'), row('tables/tree.jsonl', b' {}\n')]
        self.assertEqual(compare_cut(11, self.rows, changed), 'different')
        self.assertEqual(compare_cut(9, self.rows, changed), 'different')

    def test_missing_added_and_rewritten(self):
        for rows in (self.rows[:-1], self.rows + [row('stats.jsonl', b'')],
                     [row('manifest.json', b'[]')] + self.rows[1:]):
            self.assertEqual(compare_cut(11, self.rows, rows), 'different')

    def test_repeat_even_identical_is_not_a_set(self):
        with self.assertRaises(ValueError):
            fingerprint(self.rows + self.rows[:1])

    def test_corrupt_even_if_copied_identically(self):
        for bad in [row(self.rows[-1][0], b'xx\n'), row('blobs/short', b''),
                    row('tables/../stats.jsonl', b''), ('x', 1, 'xyz')]:
            with self.assertRaises(ValueError):
                compare_cut(11, self.rows+[bad], self.rows+[bad])
        with self.assertRaises(ValueError):
            fingerprint(self.rows[1:])


class BoundaryTests(TestCase):
    """Stream success on an obsolete list does not attest the inventory."""
    def setUp(self):
        self.names = ['manifest.json', 'stats.jsonl', 'tables/index_act.jsonl']
        self.info = [(k, 1, 50) for k in self.names]

    def check(self, *args):
        if __package__:
            from .shard_cut import inventory_delta
        else:
            from shard_cut import inventory_delta
        return inventory_delta(*args)

    def test_shared_omission_in_two_streams(self):
        rows = [row(n, b'0') for n in self.names]
        self.assertEqual(compare_cut(3, rows, rows), 'consistent')
        extra = 'tables/tree.jsonl'
        self.assertEqual(self.check(self.info, self.info+[(extra, 0, 50)]),
                         {'added': [extra], 'removed': [], 'changed': []})

    def test_same_total_and_max_do_not_imply_same_inventory(self):
        later = [(self.names[0], 2, 49), (self.names[1], 0, 50), ('stats2', 1, 50)]
        self.assertEqual(self.check(self.info, later), {
            'added': ['stats2'], 'removed': [self.names[-1]],
            'changed': ['manifest.json', 'stats.jsonl']})

    def test_backdated_leaf_and_duplicate_fail_closed(self):
        later = [(n, s, t-(n=='stats.jsonl')) for n, s, t in self.info]
        self.assertEqual(self.check(self.info, later)['changed'], ['stats.jsonl'])
        self.assertFalse(any(self.check(iter(self.info), reversed(self.info)).values()))
        with self.assertRaises(ValueError):
            self.check(self.info, self.info*2)
