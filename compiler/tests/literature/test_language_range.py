"""P9: retrieval by language range must not decide authority or identity."""
import unittest

from compiler.frontends.multilang import corpus as C


def matches(request, tag):
    """RFC 4647 §3.3.1 for already valid basic ranges and language tags."""
    r, t = request.lower(), tag.lower()
    return r == '*' or t == r or t.startswith(r + '-')


class LanguageRange(unittest.TestCase):
    def test_boundary(self):
        self.assertTrue(matches('fr', 'FR'))
        self.assertTrue(matches('FR-latn', 'fr-Latn-CH'))
        self.assertFalse(matches('fr', 'frr'))
        self.assertFalse(matches('fr-CH', 'fr'))
        self.assertTrue(matches('*', 'und'))

    def test_expression_evidence(self):
        for jur, folder, base, status in (
            ('BE', 'constitution', 'fr', 'authentic'),
            ('BE', 'code/penal', 'fr', 'unknown'),
            ('CH', '101/fr', 'fr', 'authentic'),
            ('CH', '101/rm', 'rm', 'unknown'),
        ):
            with self.subTest(folder=folder):
                path = folder + '/art-001.md'
                label = C.expr_lang(jur, path, '')
                self.assertEqual(label['lang'], base)
                self.assertTrue(matches(base.upper(), label['tag']))
                self.assertFalse(matches('nl', label['tag']))
                self.assertEqual(C.authentic(jur, C.act_of(jur, path), label['lang']), status)

    def test_retrieval_not_identity(self):
        tags = [C.expr_lang(j, p, '')['tag'] for j, p in
                [('CH', '101/fr/art-001.md'), ('BE', 'constitution/art-001.md')]]
        self.assertTrue(all(matches('fr', t) for t in tags))
        self.assertNotEqual(C.expression('BE', 'fr'), C.expression('CH', 'fr'))
        self.assertNotEqual(C.expression('CH', 'fr'), C.expression('CH', 'rm'))
