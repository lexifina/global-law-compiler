"""ADAPTER 0.1.11 (B1.md B1.3-separators-0616): a gap between two own segments merges only when it decodes
strictly as UTF-8 and every code point has Unicode White_Space. Neither bytes.strip() nor str.strip() is that
set (str.strip() also drops U+001C-001F). Negative controls: a removed Cyrillic letter, U+200B, a BOM, U+001F
and a broken UTF-8 sequence keep the gap, so the replay check still sees it."""
import pytest
from compiler.frontends.pdffam import adapter


class _N:
    def __init__(self, kind, lines, children=()):
        self.kind, self.lines, self.children = kind, list(lines), list(children)

    def span(self):
        return (min(a for a, _ in self.lines), max(b for _, b in self.lines)) if self.lines else None


def _segs(gap):
    """lead-in line, child (a), closing line, gap, closing line: the two closing segments merge or not."""
    a = "1. The Minister may make rules for:\n(a) fees,\nand the rules shall be published.\n".encode()
    b = "\nThey take effect on publication.".encode()
    A = a + gap + b
    i = A.index(b"(a)")
    j = A.index(b"and the")
    lines = [(0, i - 1), (j, len(a) - 1), (len(a) + len(gap) + 1, len(A))]
    s = adapter.role_segments(_N("provision", lines, [_N("point", [(i, j - 1)])]), "t", A)
    return A, [x for x in s if x[3] == "closing"]


@pytest.mark.parametrize("ch", ["\u2006", "\u00a0", "\u3000", "\u202f", "\u2028", "\u1680", "\u0085", "\u205f"])
def test_white_space_gap_merges(ch):
    A, s = _segs((ch * 3).encode())
    assert len(s) == 1 and s[0][2] == len(A)


@pytest.mark.parametrize("gap", ["\u2006\u0436\u2006".encode(),        # a Cyrillic letter in the gap
                                 "\u200b".encode(), "\ufeff".encode(),   # zero width space, BOM
                                 "\x1f\u2006".encode(), "\x1c".encode(),  # str.isspace() says True, not White_Space
                                 b"\xe2\x80"])                           # a split UTF-8 sequence
def test_negative_controls_keep_the_gap(gap):
    A, s = _segs(gap)
    assert len(s) == 2


def test_white_space_set_is_exact():
    ws = {0x09, 0x0A, 0x0B, 0x0C, 0x0D, 0x20, 0x85, 0xA0, 0x1680, *range(0x2000, 0x200B), 0x2028, 0x2029, 0x202F,
          0x205F, 0x3000}
    assert adapter.WHITE_SPACE == ws
    assert all(not adapter._white_space_only(chr(c).encode()) for c in (0x1C, 0x1D, 0x1E, 0x1F, 0x200B, 0xFEFF))
