"""Exact evidence and injective addresses at a multilingual boundary (copied from the glc-tlg tester suite, FLAG-40144/40145/40146)."""
from collections import Counter
from importlib.util import find_spec
import io
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch

available = all(find_spec(p) for p in ('compiler', 'compiler.frontends',
                                        'compiler.frontends.multilang'))
if available:
    from compiler.frontends.multilang import adapter, be_art, corpus, labels


@unittest.skipUnless(available, 'multilingual frontend not installed')
class HeadWitness(unittest.TestCase):
    def test_original_head(self):
        for head, key in [('Art. 38bis', '38bis'), ('Art.38bis', '38bis'),
                          ('Art.15quater', '15quater'), ('Artikel\xa02', '2'),
                          ('Article  2', '2'), ('Art. D_II.8', 'd.ii.8')]:
            with self.subTest(head=head):
                hit = labels.heading(head + '. Le droit est établi par la loi.')
                self.assertEqual(hit['key'], key)
                self.assertEqual(hit['label_raw'], head)

    def test_citation_independence(self):
        for tail in ('', '\nSelon Art. 38bis.'):
            with self.subTest(tail=tail):
                text = 'Art.38bis. Le droit est établi par la loi.' + tail
                keys = SimpleNamespace(node_key=lambda tid, path: str(path))
                nodes = adapter._be_text('t', 'k', 'th', text.encode(), text, 'fr',
                                         corpus.JUR['BE'], 'w:test', 'x:test',
                                         {'_seen': {}}, keys, Counter())
                node, = [n for n in nodes if n['kind'] == 'provision']
                self.assertEqual(node['ext']['label_key'], '38bis')
                self.assertEqual((node['label_source'], node.get('label_raw')),
                                 ('text', 'Art.38bis'))

    def test_reserved_suffix(self):
        files = ['a.md', 'b.md', 'c.md']
        readme = '\n'.join(f'| Art. {n} | [{f}]({f}) |' for n, f in
                           zip(('2', '2', '2~2'), files))
        for paths, source in [(files, readme), (['a/x.md', 'b/x.md', 'x~2.md'], '')]:
            with self.subTest(paths=paths):
                rows = be_art.act_keys('act', paths, source)
                self.assertEqual(len(rows), 3)
                self.assertEqual(len({r['key'] for r in rows}), 3, rows)

    def test_article_rule_fingerprint(self):
        original = adapter._impl()
        real_open = open

        def changed(path, *args, **kwargs):
            if Path(path).name == 'be_art.py':
                return io.BytesIO(b'def key_of(label): return label\n')
            return real_open(path, *args, **kwargs)

        with patch.object(adapter, 'open', changed, create=True):
            self.assertNotEqual(adapter._impl(), original)
