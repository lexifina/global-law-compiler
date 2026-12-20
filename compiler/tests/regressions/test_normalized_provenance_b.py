"""FLAG-70283: a shared text layer must not suppress a second source."""
import hashlib
import unittest

from importlib.util import find_spec
from unittest import SkipTest

if find_spec('compiler.frontends.multilang') is None:
    raise SkipTest('requires compiler.frontends.multilang checkout')

from compiler import ids
from compiler.ids import keys, registry
from compiler.frontends.multilang import ids_bind as binder


class SharedText(unittest.TestCase):
    def replay(self, other, expected, missing=False):
        normalized = 'é\n'.encode()
        digest = lambda b: hashlib.sha256(b).hexdigest()
        text = digest(normalized)
        blobs = {text: normalized, digest(other): other}
        tables = dict(acquisition=[], rendition=[], tree=[], node=[], text=[])
        for k, data in [('a', normalized), ('b', other)]:
            # Current adapter emits a derivation per (layer, acquisition).
            if k == 'a' or not missing:
                tables['text'].append(dict(acquisition=k, text_sha256=text,
                                           source_sha256=digest(data), method='as_received'))
            tables['acquisition'].append(dict(acquisition_id=k, source_sha256=digest(data),
                holding='fixture', path=k+'.txt', commit='1'*40))
            tables['rendition'].append(dict(rendition_id=k, work=k, expression=k, text=text))
            tables['tree'].append(dict(tree_id=k, acquisition=k, rendition=k, root_key=k))
            tables['node'].append(dict(node_key=k, tree_id=k, parent_key=None, kind='instrument',
                segments=[[text, 0, len(normalized), None]]))
        spec = {name: '2'*64 for name in keys.BUILD_SPEC_FIELDS}
        result = binder.bind(tables, blobs.__getitem__, ids, registry.Registry(), 'trial', spec)
        self.assertEqual(set(result.tree), set(expected), result.errors)
        self.assertEqual(set(result.node), set(expected))
        self.assertEqual(len({v['q'] for v in result.tree.values()}), len(expected))

    def test_equal_sources(self):
        self.replay('é\n'.encode(), 'ab')

    def test_crlf(self):
        self.replay('é\r\n'.encode(), 'ab')

    def test_composition(self):
        self.replay('e\u0301\n'.encode(), 'ab')

    def test_missing_derivation_must_not_borrow_other_source(self):
        self.replay('é\r\n'.encode(), 'a', missing=True)

    def test_different_source_not_replayable(self):
        self.replay(b'x\n', 'a')

    def test_emitter_preserves_both_derivations(self):
        from compiler.frontends.multilang import adapter, idkeys
        out = {}
        for i, data in enumerate(['# Art. 1\né\n', '# Art. 1\r\ne\u0301\r\n']):
            adapter.emit(out, 'CH', f'fr/{i}/art-1.md', data.encode(), idkeys,
                         'trial', f'fr/{i}')
        self.assertEqual(len({r['text_sha256'] for r in out['text']}), 1)
        owners = {(r['acquisition_id'], r['source_sha256']) for r in out['acquisition']}
        self.assertEqual(len(owners), 2)
        self.assertEqual({(r['acquisition'], r['source_sha256']) for r in out['text']}, owners)
