"""Declared edition anchors, not text similarity or an authenticity inference."""
import itertools
from pathlib import Path
import tempfile
import unittest

try:
    from compiler.frontends.multilang import corpus, twins
except ModuleNotFoundError as exc:
    if exc.name not in ('compiler', 'compiler.frontends', 'compiler.frontends.multilang'):
        raise
    twins = None


# Expected policy for the two declarations; independent of the classifier.
EDITIONS = (
    ('BE', 'constitution', {'fr': 'constitution', 'nl': 'grondwet', 'de': 'verfassung'}, {'fr','nl','de'}),
    ('CH', '101', {'de': '101', 'fr': '101/fr', 'it': '101/it', 'rm': '101/rm'}, {'fr','it','de'}),
    ('BE', 'code-penal', {'fr': 'code/penal', 'nl': 'wetboek/strafwetboek'}, set()),
)


@unittest.skipIf(twins is None, 'multilingual frontend not installed')
class PublisherTwins(unittest.TestCase):
    def test_edition_status(self):
        for jur, inst, folders, declared in EDITIONS:
            expressions = set()
            for code, path in folders.items():
                file = path + '/art-001.md'
                for body in ('12', 'le texte de la loi et les actes', 'der und die in der'):
                    with self.subTest(jur=jur, file=file, body=body):
                        label = corpus.expr_lang(jur, file, body)
                        self.assertEqual(code, label['lang'])
                        expressions.add(corpus.expression(jur, label['lang']))
                        self.assertEqual('authentic' if code in declared else 'unknown',
                                         corpus.authentic(jur, corpus.act_of(jur, file), code))
            self.assertEqual(len(folders), len(expressions))

    def test_anchor(self):
        with tempfile.TemporaryDirectory() as tmp:
            for jur, inst, folders, declared in EDITIONS:
                for i, path in enumerate(folders.values()):
                    folder = Path(tmp, path)
                    folder.mkdir(parents=True, exist_ok=True)
                    for article in ('001', '002'):
                        (folder / f'art-{article}.md').write_text(str(i), encoding='utf-8')
                for a, b in itertools.permutations(folders.values(), 2):
                    with self.subTest(jur=jur, a=a, b=b):
                        src = a + '/art-001.md'
                        self.assertEqual(inst, twins.lookup(jur, a, b))
                        for dst, expected in ((b + '/art-001.md', 'verified'),
                                              (b + '/art-002.md', 'none'),
                                              (src, 'none'), ('other/art-001.md', 'unverified')):
                            self.assertEqual(expected, twins.predict(tmp, jur, src, dst))
