"""Proposed reader regressions for a nested taxast/1 manifest. No tax material."""
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from glcv import baseline


def write(p, obj):
    p.parent.mkdir(exist_ok=True, parents=True)
    data = (obj if isinstance(obj, str) else json.dumps(obj)) + '\n'
    p.write_text(data, encoding='utf8')
    return hashlib.sha256(data.encode()).hexdigest()


class Nested(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = d = Path(tmp.name)
        self.src = d/'source'/'cn-mo/a.json'
        self.row = dict(id='cn-mo/a.json', path='/stage/cn-mo/a.json', shard='sample/s00', tree_id='t:1',
                        source_sha256=write(self.src, {'sections': 1}))
        self.table = d/'sample/s00/tables'
        write(self.table/'node.jsonl', dict(node_key='n:1', tree_id='t:1'))
        write(self.table/'tree.jsonl', dict(tree_id='t:1', file='cn-mo/a.json', root_key='n:1',
                                          sha256=self.row['source_sha256']))
        write(self.table.parent/'manifest.json', dict(commit='a'*40))
        self.index = {'index': [{'shard': 's00', 'files': 1, 'trees': 1}]}

    def read(self):
        d = self.d
        files = {'index.json': write(d/'index.json', self.index),
                 'sources.jsonl': write(d/'sources.jsonl', self.row)}
        m = dict(branch='glc-p7-tax', bundle='B1', commit='a'*40, harness='b'*40, identity='c'*40,
                 eligible=dict(count=1, sha256=write(d/'eligible.txt', 'cn-mo/a.json')),
                 sample=dict(size=1, shards=1, seed=1, sha256=write(d/'sample.txt', 'cn-mo/a.json')),
                 files_sha256=files, source_map={'from': '/stage/', 'to': str(self.src.parent.parent)+'/'})
        write(d/'bundle.json', m)
        return baseline.read_inputs(str(d/'bundle.json'))[1:]

    def test_nested(self):
        m, rows, stores = self.read()
        self.assertEqual(m['sample'], ['cn-mo/a.json'])
        self.assertEqual(rows[0]['path'], str(self.src))
        self.assertEqual(list(stores), ['sample/s00'])
        self.assertEqual(baseline.Sample(m, rows, stores).each(lambda *x: [])[:2], (1, 1))

    def test_wrong_source(self):
        self.row['path'] = '/stage/cn-mo/b.json'
        write(self.src.parent/'b.json', {'sections': 1})  # same digest, different occurrence
        with self.assertRaisesRegex(ValueError, 'source'):
            self.read()

    def test_omitted_root(self):
        write(self.table/'tree.jsonl', dict(tree_id='t:1', file='cn-mo/a.json', sha256=self.row['source_sha256']))
        self.assertEqual(baseline.Sample(*self.read()).each(lambda *x: [])[:2], (0, 1))

    def test_escape(self):
        self.index['index'][0]['shard'] = '../s00'
        with self.assertRaisesRegex(ValueError, 'shard'):
            self.read()

    def test_wrong_tree_file(self):
        write(self.table/'tree.jsonl', dict(tree_id='t:1', file='cn-mo/b.json', root_key='n:1',
                                          sha256=self.row['source_sha256']))
        with self.assertRaisesRegex(ValueError, 'source'):
            self.read()

    def test_wrong_shard_binding(self):
        self.row['shard'] = 'sample/s01'
        with self.assertRaisesRegex(ValueError, 'shard'):
            self.read()

    def test_sealed_root(self):
        write(self.src.parent.parent/'SEALED.md', 'do not open')
        with self.assertRaisesRegex(ValueError, 'source'):
            self.read()

    def test_linked_table(self):
        (self.table/'link.jsonl').symlink_to('node.jsonl')
        with self.assertRaisesRegex(ValueError, 'shard'):
            self.read()

    def test_hash_mismatch(self):
        self.row['source_sha256'] = '0'*64
        with self.assertRaisesRegex(ValueError, 'source'):
            self.read()
