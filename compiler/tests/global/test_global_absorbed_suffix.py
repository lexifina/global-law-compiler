"""A second heading inside a provision, contrasted with a quote opening."""
import hashlib
import unittest

from tlg_expected import known

try:
    import compiler.tests.shared.absorb as detector
except ModuleNotFoundError as exc:
    if exc.name not in ('compiler.tests.shared', 'compiler.tests.shared.absorb'):
        raise
    detector = None


BASE = ('Article 2.', 'Article ٢.', 'Article ２.', 'มาตรา ๒', 'المادة ٢',
        '第２条', 'Статья 2.', 'Άρθρο 2')
EXTRA = ('Article २.', 'Article ๒.', 'Article 2 bis.', 'Article 2 ter.',
         'Article 2 quater.', 'अनुच्छेद २')


def detected(title):
    raw = ('Article 1.\nDone.\n' + title + '\nEffect.').encode()
    digest = hashlib.sha256(raw).hexdigest()
    row = dict(tree_id='tree', node_key='n', kind='provision', label_raw='1',
               segments=[[digest, 0, len(raw)]])
    hits = detector.scan_tree([row], {digest: raw}.get)
    return any(h.cls == 'provision' and h.conf == 'high' for h in hits)


@unittest.skipIf(detector is None, 'needs shared absorption screen')
class EmbeddedMarker(unittest.TestCase):
    def test_base(self):
        for title in BASE:
            self.assertTrue(detected(title), title)

    def test_quote(self):
        for title in BASE + EXTRA:
            self.assertFalse(detected('“' + title), title)

    @known('FLAG-40242')
    def test_extended(self):
        for title in EXTRA:
            with self.subTest(title=title):
                self.assertTrue(detected(title))
