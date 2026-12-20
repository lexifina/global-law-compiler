"""Pre-emit self-check: printed provision markers with no node of their own.

The verifiers' "silent structural loss" test (B1.3) and spot check (B1.7) fail
when numbered provisions are collapsed into one node: a heading, preamble,
signature block or contents entry that holds "Điều 1 ... Điều 9", or
"Art. 1º ... Art. 9º", or "제1조 ... 제3조".  screen() lists every line-initial
marker that falls inside a node which does not start on that marker's line.

Interface (stable):
    screen(data, nodes, markers=DEFAULT_MARKERS) -> list[Finding]
        data   source bytes (utf-8)
        nodes  iterable of (start, end) or (start, end, label) byte spans
        markers patterns matched at line start, after markdown/space prefix
    is_sole_article(text) -> bool   stated count of one (B1.4)
    marker_number(text) -> tuple|None  (article, sub) number of one marker
    collapsed(markers, max_gap=10) -> bool  2+ DISTINCT numbers in ascending
        order: a real collapse.  The same number twice (a heading repeated in
        the body) or a descending pair (a cross-reference at line start) is
        not one.  Measured 16 Dec: raw counts flag 4,128/9,424 land-prov leaves
        and 962/7,384 repo-act leaves, most of them repeats.
Evidence: VN gazette 121-2014-nd-cp; BR-SP decreto 61460; KO 부칙; US-KY,
ZA, RS, AR repo-prov; UNTS i-580 and i-41939 (verifier notes, 16 Dec).
"""
from __future__ import annotations

import re
import unicodedata
from typing import Iterable, NamedTuple, Optional, Sequence, Union

_D = r"[0-9٠-٩۰-۹]+"
DEFAULT_MARKERS: tuple[str, ...] = (
    r"Điều\s+" + _D + r"[a-zđ]?\s*[.:]",
    r"(?:Art\.|Artigo|Artículo|ARTÍCULO|ARTIGO)\s*" + _D + r"\s*(?:[º°ºo]|\.|-|–)",
    r"제\s*" + _D + r"\s*조(?:의\s*" + _D + r")?(?=\s|\(|$)",
    r"第[0-9０-９一二三四五六七八九十百千]+条(?:の[0-9０-９一二三四五六七八九十]+)?(?=\s|　|$)",
    r"(?:Article|ARTICLE|Art\.)\s+" + _D + r"[A-Za-z]?\s*(?:[.:\-–—]|$)",
    r"(?:Член|Чл\.|Члан|Статья|Стаття)\s*" + _D + r"[а-я]?\.",
    r"(?:ماده|مادة|المادة|الفصل)\s*" + _D + r"\s*(?:[-–:.]|$)",
)
SOLE_ARTICLE_PHRASES: tuple[str, ...] = (
    "Член единствен", "Article unique", "ARTICLE UNIQUE", "Article premier et unique",
    "Single article", "SINGLE ARTICLE", "Sole article", "Artículo único", "ARTÍCULO ÚNICO",
    "Artigo único", "ARTIGO ÚNICO", "مادة وحيدة", "مادة فريدة", "ماده واحده",
    "فصل وحيد", "Articolo unico", "Enig artikel",
)
_PREFIX = re.compile(r"^[\s#*>\-\u00a0\u3000\u200c\u200f\u200e]*")
_ZW = re.compile(r"[\u200c\u200d\u200e\u200f]")
Pat = Union[str, "re.Pattern[str]"]


class Finding(NamedTuple):
    offset: int          # byte offset of the marker
    marker: str          # matched text
    node: int            # index of the innermost containing node
    label: Optional[str]


def _lines(data: bytes):
    pos = 0
    for raw in data.split(b"\n"):
        yield pos, raw
        pos += len(raw) + 1


def markers_in(data: bytes, markers: Sequence[Pat] = DEFAULT_MARKERS):
    """Yield (line_start, marker_offset, text) for every line-initial marker."""
    pats = [re.compile(p) if isinstance(p, str) else p for p in markers]
    for ls, raw in _lines(data):
        try:
            line = raw.decode("utf-8")
        except UnicodeDecodeError:
            continue
        pre = _PREFIX.match(line).end()
        body = line[pre:]
        for p in pats:
            m = p.match(body)
            if m:
                off = ls + len(line[:pre].encode("utf-8"))
                yield ls, off, m.group(0).strip()
                break


def screen(data: bytes, nodes: Iterable, markers: Sequence[Pat] = DEFAULT_MARKERS) -> list[Finding]:
    ns = []
    for n in nodes:
        s, e = int(n[0]), int(n[1])
        ns.append((s, e, n[2] if len(n) > 2 else None))
    out: list[Finding] = []
    for ls, off, text in markers_in(data, markers):
        best = None
        for i, (s, e, lab) in enumerate(ns):
            if s <= off < e and (best is None or (e - s) < (ns[best][1] - ns[best][0])):
                best = i
        if best is None:
            continue  # unowned text is B1.3's other half (common/own_gaps)
        s = ns[best][0]
        line_end = data.find(b"\n", ls)
        line_end = len(data) if line_end < 0 else line_end
        if ls <= s <= line_end:
            continue  # the node starts on the marker's own line: it owns it
        out.append(Finding(off, text, best, ns[best][2]))
    return out


def is_sole_article(text: str) -> bool:
    t = re.sub(r"\s+", " ", _ZW.sub(" ", text))
    return any(p in t for p in SOLE_ARTICLE_PHRASES)


_KANJI = {c: i for i, c in enumerate("〇一二三四五六七八九")}
_UNIT = {"十": 10, "百": 100, "千": 1000}
_NUM = re.compile(r"[0-9\u0660-\u0669\u06f0-\u06f9\uff10-\uff19]+|[〇一二三四五六七八九十百千]+")


def _to_int(tok: str) -> int:
    if tok[0] in _KANJI or tok[0] in _UNIT:
        total, cur = 0, 0
        for ch in tok:
            if ch in _UNIT:
                total += (cur or 1) * _UNIT[ch]
                cur = 0
            else:
                cur = cur * 10 + _KANJI[ch]
        return total + cur
    return int("".join(str(unicodedata.digit(c)) for c in tok))


def marker_number(text: str):
    """(article, sub) of a marker text, sub 0 when absent; None if no number."""
    toks = _NUM.findall(text)
    if not toks:
        return None
    a = _to_int(toks[0])
    b = _to_int(toks[1]) if len(toks) > 1 else 0
    return (a, b)


def collapsed(markers: Sequence[str], max_gap: int = 10) -> bool:
    """True when the markers hold 2+ distinct numbers stepping upward.

    Adjacent repeats of one number are merged first.  A step counts when the
    next number is greater and its article part is at most max_gap above.
    """
    nums = []
    for m in markers:
        n = marker_number(m)
        if n is None:
            continue
        if nums and nums[-1] == n:
            continue
        nums.append(n)
    for x, y in zip(nums, nums[1:]):
        if y > x and y[0] - x[0] <= max_gap:
            return True
    return False
