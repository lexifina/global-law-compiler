"""An authenticated translation changes the expression, not the instrument."""
import pytest
from importlib.util import find_spec
import unittest


@unittest.skipUnless(find_spec('compiler.frontends.multilang') and find_spec('glcv'), 'P9 + harness')
class TwinInstrument(unittest.TestCase):
    def test_registered_pair(self):
        from compiler.frontends.multilang import adapter, corpus
        from glcv import keys
        if hasattr(corpus, 'bind_listing'):
            from unittest.mock import patch
            anchors = patch.object(corpus, '_ANCHORS', {})
            anchors.start()
            self.addCleanup(anchors.stop)
            corpus.bind_listing('BE', [d + '/art-189.md' for d in
                                       ('constitution', 'grondwet', 'verfassung')])
        out = {}
        for folder, lang in [('constitution', 'fr'), ('grondwet', 'nl'), ('verfassung', 'de')]:
            path = folder + '/art-189.md'
            act = corpus.act_of('BE', path)
            self.assertEqual(corpus.authentic('BE', act, lang), 'authentic')
            adapter.emit(out, 'BE', path, lang.encode(), keys, 'r', act,
                         label={'key': 'art:189', 'source': 'readme', 'label': '189'})
        self.assertEqual(len({r['expression'] for r in out['rendition']}), 3)
        self.assertEqual(len({r['work'] for r in out['rendition']}), 1)
        ps = [n.get('provision_key') or n['ext']['provision_candidate']
              for n in out['node'] if n['kind'] == 'provision']
        self.assertEqual(len(ps), 3)
        self.assertTrue(all(ps))
        self.assertEqual(len(set(ps)), 1)

    @pytest.mark.xfail(reason="FLAG-10215", raises=AssertionError, strict=False)
    def test_declared_parallel_filenames_without_german_headings(self):
        """An alias alone still leaves the third expression on a file fallback."""
        from compiler.frontends.multilang import run_bundle as rb
        name = 'art-189.md'
        row = '| Art. 189 | [art-189.md](art-189.md) | 0 |  |'
        docs = {'constitution': row, 'grondwet': row,
                'verfassung': '215 files, named as in `grondwet/` and `constitution/`: '
                              'one per article. Headings are not included.'}
        paths = {d: [d + '/' + name] for d in docs}
        labels = rb.labels_for('BE', set(paths), paths, docs, {})
        if len(labels) != 3 or labels['verfassung/' + name]['label'] is not None:
            pytest.fail('parallel file control changed')
        # A disagreement is not evidence for automatically joining to either side.
        docs['grondwet'] = row.replace('Art. 189', 'Art. 190')
        conflict = rb.labels_for('BE', set(paths), paths, docs, {})
        if conflict['verfassung/' + name]['key'] in {'art:189', 'art:190'}:
            pytest.fail('conflicting evidence joined')
        self.assertEqual({v['key'] for v in labels.values()}, {'art:189'})
