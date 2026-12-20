"""A byte-identical sibling must not hide a missing per-acquisition text row."""
import pytest
import unittest


class MissingOrigin(AssertionError):
    pass


class TextOrigin(unittest.TestCase):
    @pytest.mark.xfail(reason="FLAG-10220", raises=MissingOrigin, strict=False)
    def test_one_twin_loses_text(self):
        try:
            from glcv.checks import run_all
            from compiler.frontends.pl_prov.run_bundle import build
        except ModuleNotFoundError as e:
            if e.name in ('glcv', 'compiler.frontends', 'compiler.frontends.pl_prov'):
                self.skipTest('requires harness and Polish adapter')
            raise
        raw = '# Art. 3.\n\n(uchylony).\n'.encode()
        files = [('rozporzadzenie/2004/%s/art-003.md' % i, raw, None)
                 for i in (86, 87)]
        b, _ = build(files, 'run-test', {})
        self.assertEqual(len(b.rows('tree')), 2)
        texts = b.rows('text')
        # Test the validator independently of whether the producer deduplicates text.
        if len(texts) == 1:
            origins = {r['acquisition'] for r in b.rows('rendition')}
            other, = origins - {texts[0]['acquisition']}
            texts.append(dict(texts[0], acquisition=other))
        self.assertEqual(len(texts), 2)
        self.assertEqual(texts[0]['text_sha256'], texts[1]['text_sha256'])
        self.assertNotEqual(texts[0]['acquisition'], texts[1]['acquisition'])
        self.assertEqual({r['acquisition'] for r in b.rows('rendition')},
                         {r['acquisition'] for r in texts})
        self.assertFalse([r for r in run_all(b)[0] if not r['ok']])
        texts.pop()
        if not [r for r in run_all(b)[0] if not r['ok']]:
            raise MissingOrigin('surviving twin masks the missing text origin')
