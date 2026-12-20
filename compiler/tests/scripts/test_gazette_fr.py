"""French first-article and execution formula in mixed-language gazettes."""
from compiler.frontends.scripts import b1


def marks(line):
    a = (line + '\n    Art. 2. — Le texte.\n   Fait à Alger, le Aouel Joumada.\n').encode()
    return [(l.kind, l.raw) for _, _, l in b1.read_marks('ar-Arab/1', a, '2:dz-test')]


def test_ordinal():
    for raw in ('Article. 1er', 'Article 1er', 'Art. 1er'):
        out = marks('   ' + raw + '. — Le texte.')
        assert out[0] == ('provision', raw)
        assert [k for k, _ in out] == ['provision', 'provision', 'signature']


def test_reference():
    assert [k for k, _ in marks(' Article 1er du texte.')] == ['provision', 'signature']
