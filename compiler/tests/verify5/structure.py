"""Triage repeated printed headings in one normalized text of one tree.

Use after checking ownership. A hit needs source review (notably contents,
quotations, and subsection hierarchies). No hit is not proof of segmentation.
Supply disjoint own pieces, not parent hulls, and only validated unread marks.
Offsets and mark intervals are half-open UTF-8 bytes. The end of a marker
covers the printed number, not the end of the corresponding provision.
"""
import re
from typing import NamedTuple


class Anchor(NamedTuple):
    number: int
    start: int
    end: int


class Candidate(NamedTuple):
    anchor: Anchor
    key: str | None


_ARTICLE = re.compile(rb'(?m)^## ' + 'Điều'.encode() + rb' ([0-9]{1,6})\.(?=\s|$)')
_INITIAL = re.compile(rb'([0-9]{1,6})\. [A-Z]')
_REPEATED = re.compile(rb'(?m)^([0-9]{1,6})\.\n[A-Z][^\n]{0,180}\n\1\.(?=\s|$)')
_SECTION = re.compile(rb'# s\. ([0-9]{1,6})\n')
_CAPTION = re.compile(rb'(?m)^[A-Z][^\n.]{2,180}\n([0-9]{1,6})\.? (?=[A-Z]|\(1\))')


_DIGITS = '一二三四五六七八九'
_ART_NUMS = {s.encode(): i for i, s in enumerate(_DIGITS, 1)}
for _n in range(10, 100):
    _q, _r = divmod(_n, 10)
    _label = ('' if _q == 1 else _DIGITS[_q - 1]) + '十' + (_DIGITS[_r - 1] if _r else '')
    _ART_NUMS[_label.encode()] = _n
_CJK_ART = re.compile(r'(?m)^第(.{3,9}?)条(?=　)'.encode())
_Y = '(?:' + '|'.join(_DIGITS + '〇零') + ')'
_MD = '(?:' + '|'.join(_DIGITS + '十') + ')'
_CJK_NOTICE = re.compile(
    (rf'(?m)^{_Y}{{4}}年{_MD}{{1,2}}月{_MD}{{1,3}}日'
     r'((?:國發|国发)\[[0-9]{4}\] *([0-9]{1,4})号)$').encode())


def anchors(data: bytes) -> list[Anchor]:
    """Narrow source signatures. Do not infer totals from these sequences."""
    articles = [Anchor(int(m[1]), m.start(), m.end()) for m in _ARTICLE.finditer(data)]
    if any(a.number + 1 == b.number for a, b in zip(articles, articles[1:])):
        return articles
    units = [Anchor(_ART_NUMS[m[1]], m.start(), m.end())
             for m in _CJK_ART.finditer(data) if m[1] in _ART_NUMS]
    if any(a.number + 1 == b.number for a, b in zip(units, units[1:])):
        return units
    notices = [Anchor(int(m[2]), m.start(1), m.end(1)) for m in _CJK_NOTICE.finditer(data)]
    if len(notices) >= 2:
        return notices
    first = _INITIAL.match(data)
    section = _SECTION.match(data)
    if first:
        rest = [Anchor(int(m[1]), m.start(), m.end()) for m in _REPEATED.finditer(data)]
    elif section:
        first = section
        rest = [Anchor(int(m[1]), m.start(), m.end(1)) for m in _CAPTION.finditer(data)]
    else:
        return []
    series = [Anchor(int(first[1]), 0, first.end(1))]
    for head in rest:
        if head.number == series[-1].number + 1:
            series.append(head)
    return series if len(series) > 1 else []


def review(text, data, pieces, kinds, marks) -> list[Candidate]:
    """Flag unmarked starts outside provisions or repeating an earlier owner."""
    heads = anchors(data)
    if not heads:
        return []
    spans = sorted((a, b, k) for t, a, b, k in pieces if t == text and a < b)
    unread = [(a, b) for t, a, b in marks if t == text]
    seen = set()
    issues = []
    i = 0
    for h in heads:
        while i < len(spans) and spans[i][1] <= h.start:
            i += 1
        owner = spans[i][2] if i < len(spans) and spans[i][0] <= h.start else None
        if any(a <= h.start and h.end <= b for a, b in unread):
            seen.add(owner)
            continue
        if owner is None or kinds[owner] != 'provision' or owner in seen:
            issues.append(Candidate(h, owner))
        seen.add(owner)
    return issues
