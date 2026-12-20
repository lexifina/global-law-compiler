"""Byte spans of a provision's enacted words, the input of the expression key.

The rule is the one P5 settled on (glc-p5-jp, compiler/frontends/jp_git/ids_bind.py, in main
since f45c452, FLAG-10216):
  * a printed label: the rest of the label line after the label (and after the separators
    " .:\\t"), then the body after that line;
  * no printed label (a counted provision): the whole extent after editorial lead lines only,
    i.e. heading lines (default "#...") and whole caption lines (default "（...）"), with the
    blank lines after them. The first operative line is kept;
  * a label not found on the first line: the whole extent, counted as label_not_located.

An earlier version dropped the whole first line when there was no label; it lost operative
words of counted provisions. Copies of that version are still in several adapters.

    enacted_spans(data, th, seg, label, tally=None, *, heading_marks=(b"#",),
                  captions=(("（", "）"),), separators=b" .:\\t") -> [(th, start, end), ...]

data is the text blob (bytes), th its text hash, seg (th, start, end) the provision's extent,
The label must stand as a whole token on the first line (FLAG-40164); at most one
separator is consumed, never a dot before a digit (FLAG-40165); separators are matched as
decoded strings, so a full-width colon is one separator (FLAG-40166).

label the printed label (str) or None. tally, when given, has inc(name).
"""
from __future__ import annotations

from typing import Iterable, Sequence

__all__ = ["enacted_spans", "lead_end"]


def lead_end(data: bytes, a: int, end: int, *, heading_marks: Iterable[bytes] = (b"#",),
             captions: Iterable[tuple[str, str]] = (("（", "）"),)) -> int:
    """Offset after the editorial lead lines at the start of data[a:end]."""
    marks = tuple(heading_marks)
    caps = tuple((o.encode("utf-8"), c.encode("utf-8")) for o, c in captions)
    pos = a
    while pos < end:
        nl = data.find(b"\n", pos, end)
        line = data[pos:end if nl < 0 else nl].strip()
        cap = nl >= 0 and any(line.startswith(o) and line.endswith(c) for o, c in caps)
        if (marks and line.startswith(marks)) or cap or (not line and pos > a):
            pos = end if nl < 0 else nl + 1
            continue
        break
    return pos


SEPARATORS = (" ", ".", ":", "\t", "\uff1a", "\uff0e")


# Scripts written without spaces between words: a label may run straight into the text.
_NOSPACE_RANGES = (
    (0x0E00, 0x0EFF),   # Thai, Lao
    (0x1000, 0x109F),   # Myanmar
    (0x1100, 0x11FF),   # Hangul Jamo
    (0x1780, 0x17FF),   # Khmer
    (0x3040, 0x30FF),   # Hiragana, Katakana
    (0x3130, 0x318F),   # Hangul compatibility Jamo
    (0x3400, 0x4DBF),   # CJK extension A
    (0x4E00, 0x9FFF),   # CJK unified
    (0xAC00, 0xD7AF),   # Hangul syllables
    (0xF900, 0xFAFF),   # CJK compatibility
    (0x20000, 0x3134F), # CJK extensions B-G
)
# A label ending in one of these is complete; what follows is text.
_LABEL_END_MARKS = "\u3001\u6761\u689d"
# a hyphen or dash joining two numerals continues a compound number (1017-12), as a dot does (FLAG-40197)
_DASHES = "-\u2010\u2011\u2012\u2013"
# a quotation mark before the label makes it quoted text, never a printed lead (FLAG-40198)
_QUOTES = "\"'\u00ab\u00bb\u201c\u201d\u201e\u2018\u2019\u201a\u2039\u203a\u300c\u300e\uff02\u300a\u3008"  # FLAG-40234: title brackets U+300A, U+3008 open a cited title; ideographic comma, jo (simplified, traditional)
# Numerals that continue a number (label "di san" is not the start of "di sanshi tiao").
_CJK_NUMERALS = "\u3007\u96f6\u4e00\u4e8c\u4e09\u56db\u4e94\u516d\u4e03\u516b\u4e5d\u5341\u767e\u5343\u4e24\u58f9\u8d30\u53c1"
# Branch-number joiners: no, no (katakana), zhi. Article 3-2 is another label than article 3.
_BRANCH_JOINERS = "\u306e\u30ce\u4e4b\uc758"  # also Korean ui (je 3 jo ui 2)
# Thai suffixes that make another section number (bis, ter, quater, ...), written after the digits.
_TH_SUFFIXES = ("\u0e17\u0e27\u0e34", "\u0e15\u0e23\u0e35", "\u0e08\u0e31\u0e15\u0e27\u0e32",
                "\u0e40\u0e1a\u0e0d\u0e08", "\u0e09", "\u0e2a\u0e31\u0e15\u0e15",
                "\u0e2d\u0e31\u0e0f\u0e10", "\u0e19\u0e27", "\u0e17\u0e28")


def _nospace(c: str) -> bool:
    o = ord(c)
    return any(a <= o <= b for a, b in _NOSPACE_RANGES)


def _boundary_ok(line: str, i: int, j: int) -> bool:
    """The label occupies line[i:j] as a whole token: no letter or digit just before it,
    none just after it, and no dot and digit after it (3 in 3.5 is not label 3).
    In scripts without word spaces (CJK, kana, hangul, Thai, Lao, Khmer, Myanmar) a letter
    may follow the label: the label ends there when its last character or the next one is
    in such a script, or when it ends in an ideographic comma or jo, unless a numeral
    continues the number or a branch joiner and a numeral follow."""
    if i > 0 and line[i - 1].isalnum():
        return False
    if j < len(line):
        c = line[j]
        if c.isalnum():
            last = line[j - 1] if j > i else ""
            if not (last and (last in _LABEL_END_MARKS or _nospace(last) or _nospace(c))):
                return False
            if last.isdigit() and c.isdigit():
                return False
            if last in _CJK_NUMERALS and c in _CJK_NUMERALS:
                return False
            if (c in _BRANCH_JOINERS and j + 1 < len(line)
                    and (line[j + 1].isdigit() or line[j + 1] in _CJK_NUMERALS)):
                return False
            if last.isdigit() and line.startswith(_TH_SUFFIXES, j):
                return False
        if c in ".\uff0e" and j + 1 < len(line) and line[j + 1].isdigit():
            return False
        if c in _DASHES and line[j - 1].isdigit() and j + 1 < len(line) and line[j + 1].isdigit():
            return False
    return True


def _find_label(line: str, lab: str) -> int:
    """Offset of the printed label: it must lead the line. Only markup (no letter or digit:
    "#", "*", spaces, brackets) may come before it; a label quoted inside text ("Repeal
    <<section 3>>") is not a printed lead (FLAG-40164)."""
    k = line.find(lab)
    while k >= 0:
        if any(ch.isalnum() or ch in _QUOTES for ch in line[:k]):
            return -1
        if _boundary_ok(line, k, k + len(lab)):
            return k
        k = line.find(lab, k + 1)
    return -1


def _skip_one_separator(line: str, j: int, separators) -> int:
    """Consume at most ONE separator (a whole decoded string), then spaces and tabs.
    A dot is not consumed when a digit follows it (".5%" stays ".5%")."""
    for sep in sorted(separators, key=len, reverse=True):
        if sep and line.startswith(sep, j):
            if sep in (".", "\uff0e") and j + len(sep) < len(line) and line[j + len(sep)].isdigit():
                break
            j += len(sep)
            break
    while j < len(line) and line[j] in " \t":
        j += 1
    return j


def enacted_spans(data: bytes, th: str, seg: Sequence, label: str | None, tally=None, *,
                  heading_marks: Iterable[bytes] = (b"#",),
                  captions: Iterable[tuple[str, str]] = (("\uff08", "\uff09"),),
                  separators=SEPARATORS) -> list[tuple[str, int, int]]:
    a, end = seg[1], seg[2]
    inc = tally.inc if tally is not None else (lambda k, n=1: None)
    if not label:
        inc("label_counted")
        return [(th, lead_end(data, a, end, heading_marks=heading_marks, captions=captions), end)]
    if isinstance(separators, (bytes, bytearray)):
        # decode once: each decoded character is one separator (b" .:\\t" -> " ", ".", ":",
        # "\\t"; "\uff1a".encode() -> the full-width colon, not three byte characters)
        separators = tuple(bytes(separators).decode("utf-8"))
    nl = data.find(b"\n", a, end)
    h_end = end if nl < 0 else nl
    try:
        line = data[a:h_end].decode("utf-8")
    except UnicodeDecodeError:
        inc("label_not_located")
        return [(th, a, end)]
    k = _find_label(line, label)
    if k < 0:
        inc("label_not_located")
        return [(th, a, end)]
    j = _skip_one_separator(line, k + len(label), separators)
    start = a + len(line[:j].encode("utf-8"))
    return [(th, start, h_end), (th, min(h_end + 1, end), end)]
