"""The candidate endpoint and enumerator must agree on the provision universe."""
from importlib.util import find_spec
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest


@unittest.skipUnless(find_spec('compiler.frontends') and
                     find_spec('compiler.frontends.multilang') and
                     find_spec('compiler.frontends.multilang.twins'), 'P9 matcher required')
class Twins(unittest.TestCase):
    def compare(self, name, expected):
        from compiler.frontends.multilang import twins as t
        for cc, inst, paths in [('BE', 'constitution', {'fr': 'constitution', 'de': 'verfassung'}),
                                ('CH', '101', {'de': '101', 'fr': '101/fr'})]:
            with TemporaryDirectory() as root:
                a, b = paths
                x, y = [f'{p}/{name}' for p in paths.values()]
                for f, text in [(x, 'A'), (y, 'B\nII\nIII')]:
                    path = Path(root, f)
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(text, encoding='utf8')
                rows = t.pair_twins(root, cc, inst, paths, a, b)
                self.assertEqual([(r['a_file'], r['b_file']) for r in rows],
                                 [(x, y)] if expected else [])
                for src, dst in [(x, y), (y, x)]:
                    with self.subTest(cc=cc, src=src):
                        self.assertEqual(t.predict(root, cc, src, dst) == 'verified', expected)

    def test_metadata(self):
        self.compare('README.md', False)

    def test_sidecar(self):
        self.compare('index.txt', False)

    def test_article(self):
        self.compare('art-195.md', True)

    def test_handles(self):
        from unittest.mock import patch
        from compiler.frontends.multilang import twins as t
        with TemporaryDirectory() as root:
            path = Path(root, 'art-195.md')
            path.write_text('§ 1', encoding='utf8')
            for reader in (t._body, t.sha):
                with self.subTest(reader=reader.__name__):
                    handles = []

                    def track(*args, **kwargs):
                        handle = open(*args, **kwargs)
                        handles.append(handle)
                        return handle

                    try:
                        with patch.object(t, 'open', track, create=True):
                            reader(str(path))
                        self.assertTrue(all(h.closed for h in handles))
                    finally:
                        for h in handles:
                            h.close()
