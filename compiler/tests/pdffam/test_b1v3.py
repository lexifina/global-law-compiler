"""ADAPTER 0.1.10 (replay check C03 at 1e63e31, unit s29): a line that holds only white space the line splitter
drops (U+2006 SIX-PER-EM SPACE, U+00A0) between two own-word lines of a node stays inside that node segment, so
the replay finds no unclassified gap; a gap of plain blanks or one that holds a child is left as before."""
from compiler.frontends.pdffam import adapter

THIN = "\u2006\u2006 \u2006"
TEXT = ("THE EXAMPLE ACT, 1960\n"
        "1. The Minister may make rules for:\n(a) fees;\n(b) forms,\n"
        "and the rules shall be published.\n" + THIN + "\nThey take effect on publication.\n"
        "2. This Act comes into force at once.\n")


def _find(node, kind):
    if node.kind == kind:
        return node
    for c in node.children:
        r = _find(c, kind)
        if r is not None:
            return r


def _gaps(A, segs):
    segs = sorted((a, b) for _, a, b, _ in segs)
    return [A[b:a] for (_, b), (a, _) in zip(segs, segs[1:]) if A[b:a].strip()]


class _N:
    def __init__(self, kind, lines, children=()):
        self.kind, self.lines, self.children = kind, list(lines), list(children)

    def span(self):
        return (min(a for a, _ in self.lines), max(b for _, b in self.lines)) if self.lines else None


def _line(A, s):
    i = A.index(s.encode())
    return (i, i + len(s.encode()))


def test_thin_space_line_stays_in_closing_segment():
    A = TEXT.encode()
    kids = [_N("point", [_line(A, "(a) fees;")]), _N("point", [_line(A, "(b) forms,")])]
    own = [_line(A, "1. The Minister may make rules for:"), _line(A, "and the rules shall be published."),
           _line(A, "They take effect on publication.")]
    pv = _N("provision", own, kids)
    old = adapter.role_segments(pv, "t")
    assert any(THIN.encode() in g for g in _gaps(A, old))      # without the bytes the gap stays (the s29 case)
    new = adapter.role_segments(pv, "t", A)
    assert not any(THIN.encode() in g for g in _gaps(A, new))
    assert [r for *_, r in new] == ["lead_in", "closing"]
    c = new[1]
    assert A[c[1]:c[2]].decode() == "and the rules shall be published.\n" + THIN + "\nThey take effect on publication."


def test_child_between_is_not_merged():
    A = TEXT.encode()
    own = [_line(A, "1. The Minister may make rules for:"), _line(A, "and the rules shall be published.")]
    pv = _N("provision", own, [_N("point", [_line(A, "(a) fees;")])])
    assert adapter.role_segments(pv, "t", A) == adapter.role_segments(pv, "t")


def test_text_gap_is_not_merged():
    A = b"aaa\nbbb\nccc"
    class N:  # a node whose own lines skip a line of real words is left with two segments
        kind, lines, children = "provision", [(0, 3), (8, 11)], []
    assert adapter.role_segments(N, "t", A) is None
