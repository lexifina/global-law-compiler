"""Country evidence survives blank root metadata only with an explicit source."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from compiler.frontends.common import absorb_census as census
from test_global_adjacent_quotes import CASES


class CountryContext(unittest.TestCase):
    def test_source_not_mention(self):
        with tempfile.TemporaryDirectory() as tmp:
            gen = Path(tmp)
            out = gen / 'evidence'
            units = [('pl', {}, 'PL'), ('be', {}, 'BE'),
                     ('ch', {'court': 'br-tst'}, 'BR'),
                     ('jp', {'collection': '2:eu'}, 'EU'),
                     ('opaque', {}, '??')]
            shards = []
            for parent, ext, _ in units:
                rel = parent + '/s00'
                shards.append(rel)
                d = gen / rel
                (d / 'tables').mkdir(parents=True)
                (d / 'blobs').mkdir()
                rows = []
                for i, text in enumerate(CASES.values()):
                    data = ('CH Art. 1 — ' + text).encode()
                    sha = hashlib.sha256(data).hexdigest()
                    (d / 'blobs' / sha).write_bytes(data)
                    rows.append(dict(tree_id=f'{parent}:{i}', node_key=f'n{i}',
                                     kind='instrument', parent_key=None, ext=ext,
                                     segments=[[sha, 0, len(data)]]))

                    rows.append(dict(rows[-1], node_key=f'p{i}', parent_key=f'n{i}',
                                     kind='provision'))
                (d / 'tables/node.jsonl').write_text(
                    ''.join(json.dumps(row) + '\n' for row in rows))
                if not ext:
                    with self.assertRaisesRegex(ValueError, 'no unit'):
                        census.scan(gen, rel, out, 'pin', 'fixture')
                census.scan(gen, rel, out, 'pin', 'fixture', unit_from='parent')
            combined = census.combine(out, shards, 'pin')
            self.assertEqual({k: v['documents'] for k, v in combined['countries'].items()},
                             {cc: len(CASES) for _, _, cc in units})
            self.assertEqual(combined['total']['lost'], 0)
