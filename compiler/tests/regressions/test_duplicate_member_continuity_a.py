"""FLAG-10239: operational promotion check for duplicate member migrations."""
import collections
import json
import os
from pathlib import Path
import unittest


def anchors(rows):
    instruments = {}
    values = collections.defaultdict(list)
    for row in rows:
        if row['kind'] == 'instrument':
            instruments[row['tree_id']] = row['ext']['address']
        if row.get('provision_key'):
            key = (instruments[row['tree_id']], row['kind'],
                   json.dumps(row['segments']), row['expression_key'])
            values[key].append(row['provision_key'])
    return {k: v[0] for k, v in values.items() if len(v) == 1}


def changes(old, new):
    common = old.keys() & new.keys()
    return len(common), [(k, old[k], new[k]) for k in sorted(common) if old[k] != new[k]]


class DuplicateMembers(unittest.TestCase):
    def test_detect_equal_expression_swap(self):
        def build(keys):
            rows = [{'kind': 'instrument', 'tree_id': 't', 'ext': {'address': 'act'}}]
            for i, key in enumerate(keys):
                rows.append(dict(kind='provision', tree_id='t', expression_key='e:same',
                                 segments=[['text', i, i+1]], provision_key=key))
            return anchors(rows)
        a = build(['p:a', 'p:b'])
        self.assertEqual(changes(a, a), (2, []))
        count, diff = changes(a, build(['p:b', 'p:a']))
        self.assertEqual((count, len(diff)), (2, 2))

    @unittest.skipUnless(os.getenv('LANDPROV_REPLAY_ROOT'), 'requires out4 and out5 replay')
    def test_keep_keys_on_identical_bytes(self):
        def read(gen):
            path = Path(os.environ['LANDPROV_REPLAY_ROOT']) / gen / 'sample/s00/tables/node.jsonl'
            for parent in path.parents:
                self.assertFalse((parent / 'SEALED.md').exists() or parent.is_symlink())
            self.assertFalse(path.is_symlink())
            with path.open(encoding='utf8') as stream:
                return anchors(map(json.loads, stream))
        count, diff = changes(read('out4'), read('out5'))
        self.assertGreater(count, 0)
        self.assertEqual(len(diff), 0, f'of {count}; first {diff[:1]}')
