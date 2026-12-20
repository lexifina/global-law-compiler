"""The expression-key span of an unlabelled provision keeps its first operative line (Coach 0238b)."""
from compiler.frontends.multilang.ids_bind import _enacted_spans


class T:
    def __init__(self):
        self.c = {}

    def inc(self, k, n=1):
        self.c[k] = self.c.get(k, 0) + n


def _txt(data, sp):
    return b"\n".join(data[a:z] for _, a, z in sp)


def test_unlabelled_keeps_first_line():
    d = b"Each person shall file a return.\nSecond line."
    sp = _enacted_spans(d, "h", ("h", 0, len(d)), None, T())
    assert _txt(d, sp) == d


def test_unlabelled_heading_dropped():
    d = b"# Titre\n\nLe texte.\nSuite."
    sp = _enacted_spans(d, "h", ("h", 0, len(d)), None, T())
    assert _txt(d, sp) == b"Le texte.\nSuite."


def test_labelled_rest_of_line_and_body():
    d = "Art. 2. L'article\nDeux.".encode()
    sp = _enacted_spans(d, "h", ("h", 0, len(d)), "Art. 2", T())
    assert _txt(d, sp) == "L'article\nDeux.".encode()
