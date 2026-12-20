"""Replay source-anchored Gazette boundaries, even if node IDs change."""
import hashlib
import json
import os
from pathlib import Path
import unittest


@unittest.skipUnless(os.environ.get('GLC_GAZ_S00'), 'requires Gazette B1 s00')
class GazetteHosts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = Path(os.environ['GLC_GAZ_S00']).resolve()
        for path in [*reversed(cls.root.parents), cls.root,
                     cls.root / 'tables', cls.root / 'blobs']:
            if (path / 'SEALED.md').exists():
                raise unittest.SkipTest('excluded source')
        with (cls.root / 'tables/node.jsonl').open() as f:
            cls.nodes = list(map(json.loads, f))

    def owners(self, digest, start, end, marker):
        data = (self.root / 'blobs' / digest).read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), digest)
        self.assertIn(marker, data[start:end].decode())
        segments = [(n, a, b) for n in self.nodes for h, a, b, _ in n['segments']
                    if h == digest and a < end and b > start]
        self.assertTrue(any(n['kind'] == 'instrument' for n, _, _ in segments))
        return [n for n, a, b in segments if n['kind'] == 'provision'
                and n['quality'] == 'ok' and n['state_printed'] == 'text'
                and a <= start and b >= end]

    def test_operating_rule(self):
        self.assertEqual(len(self.owners(
            '5499da04e1092eb3bb238d13311bb6a097478f27f50821b8496db0123e1c6320',
            1945, 2006, 'MADDE 2')), 1)

    def test_not_provisions(self):
        for case, digest, a, b, marker in [
            ('facsimile', '76792f7df20ba34b66dad09970ca0898ec71d4e25653555945ce3129452a5fa2',
             849, 995, 'unsuitable for indexing'),
            ('locator', '4ebbdeb048d4f216e4b1c89329d81acdd0299ad31b27e957a6d5caa133ed2226',
             1685, 1914, '県報原本：pdf/'),
            ('division', 'fccdce0c2e5ec2cd3bac0faa1ab0d5f6f0293ce20da712713a7105f2e1cbdc37',
             4430, 4520, 'TITRE III'),
            ('chapter', '7f40e57208ba9a75161a7523c84e9c8e69908005f10c221f7df41d72cc003ac3',
             5022, 5129, 'CAPITULO IV'),
            ('following heading', 'beb5689b851e7229dcd07f92d734cbfb3cbfc49513f99d0cd2541b9aec7df3b3',
             4495, 4548, '## Article'),
        ]:
            with self.subTest(case=case):
                self.assertEqual(len(self.owners(digest, a, b, marker)), 0)
