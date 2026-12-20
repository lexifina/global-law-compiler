"""An older digest is an independent witness, not a hash of a reserialization."""
import json
import unittest
from hashlib import sha256

if __package__:
    from .key_delta import restore
else:
    from key_delta import restore


def digest(b):
    return sha256(b).hexdigest()


def data(p='p:2', n='n:1', **kw):
    return (json.dumps(dict(node_key=n, provision_key=p, tree_id='t:1', **kw)) + '\r\n').encode()


class Delta(unittest.TestCase):
    def test_equal_key_sets_hide_swaps(self):
        after = data() + data('p:1', 'n:2')
        before = data('p:1') + data('p:2', 'n:2')
        result, changes = restore(after, digest(after), digest(before), ['p:1', 'p:2'])
        self.assertEqual(result, before)
        self.assertEqual(changes, [('t:1', 'n:1', 'p:1', 'p:2'), ('t:1', 'n:2', 'p:2', 'p:1')])

    def test_only_change_target_field(self):
        after = data(label_raw='p:2')
        before = data('p:1', label_raw='p:2')
        self.assertEqual(restore(after, digest(after), digest(before), ['p:1'])[0], before)
        with self.assertRaises(ValueError):
            restore(after, digest(after), digest(data('p:1', label_raw='p:1')), ['p:1'])

    def test_any_other_drift_is_unproved(self):
        for row in [data().replace(b' ', b''), data(label_raw='b'), data(expression_key='e:1')]:
            with self.assertRaises(ValueError):
                restore(row, digest(row), digest(data('p:1')), ['p:1'])
        with self.assertRaises(ValueError):
            restore(data(), digest(b''), digest(data('p:1')), ['p:1'])

    def test_ambiguous_or_invalid_inputs(self):
        for row, keys in [(data()*2, ['p:2']*2), (data(), []), (data(), ['p:2']*2),
                          (data('n:1'), ['n:1']), (data(), ['n:1']),
                          (data(ext={'provision_key': 'p:2'}), ['p:2'])]:
            with self.assertRaises(ValueError):
                restore(row, digest(row), digest(row), keys)

    def test_unkeyed_rows_copied_exactly(self):
        raw = data(None, 'n:3') + data()
        self.assertEqual(restore(raw, digest(raw), digest(raw), ['p:2']), (raw, []))
