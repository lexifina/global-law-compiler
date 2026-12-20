"""Evidence that one unqualified commencement date would overstate force.

The input is a consolidation. A supplementary member may be an earlier amendment,
not the latest promulgation. Keep its member number; never project its date onto
another member. No date, scoped force event or alternative version is inferred.
"""
from __future__ import annotations

import re

# The two constructions from the East Asian commencement study. Require a
# second *force* predicate; 적용한다 is applicability rather than force.
_KO = re.compile(r"시행한다\.\s*(?:다만|단)[,ㆍ\s][^.]{0,300}?(?:규정|부분|조|항|호|사항)"
                 r"[^.]{0,200}?시행(?:한다|하고|하며)")
_TW = (re.compile(r"施行[。；]\s*但[^。]{0,300}?條[^。]{0,200}?(?:施行|定之)"),
       re.compile(r"除[^。]{0,400}?條[^。]{0,200}?外[，,]\s*自[^。]{0,40}施行"))


def mark(text: str, lang: str) -> dict:
    """For one candidate clause. False denotes no evidence, not uniform force."""
    rules = {'ko': (_KO,), 'zh-Hant': _TW}.get(lang, ())
    return {'parts_unstated': any(rule.search(text) for rule in rules)}


_BUCHIK = re.compile(r'buchik-[^/]+\.md')
# Require an article boundary, not the start of a cross-reference (제2조에).
_LATER = re.compile(r'(?m)^[ \t#]*제[ \t]*(?!1[ \t]*조(?!의))[0-9]+[ \t]*조(?:의[0-9]+)?(?=[ \t(]|$)')
_ARTICLE = re.compile(r'article/([0-9]{1,8}(?:-[0-9]{1,8})*)\.md')


def candidates(unit: str, members):
    """Yield (one-based member, language, clause) in the native folder layout.

    members supplies (path relative to the act, normalized UTF-8 bytes).
    A 부칙 may be unnumbered. Do not inspect the following transitional articles.
    In the Taiwan layout 9 precedes 10, and 10-1 follows 10, regardless of listing.
    """
    if unit == 'n:kr':
        for pos, (path, data) in enumerate(members, 1):
            if _BUCHIK.fullmatch(path) or path == 'buchik.md':
                text = data.decode('utf-8')
                # The bare filename also stores inline amendments to other supplements.
                if path == 'buchik.md' and text.split('\n', 1)[0].strip() != '부칙':
                    continue
                stop = _LATER.search(text)
                yield pos, 'ko', text[:stop.start()] if stop else text
    elif unit == 'n:tw':
        numbered = []
        for pos, (path, data) in enumerate(members, 1):
            m = _ARTICLE.fullmatch(path)
            if m:
                numbered.append((tuple(map(int, m[1].split('-'))), pos, data))
        if numbered:
            _, pos, data = max(numbered)
            yield pos, 'zh-Hant', data.decode('utf-8')


def evidence(unit: str, members) -> dict:
    hits = [pos for pos, lang, text in candidates(unit, members) if mark(text, lang)['parts_unstated']]
    return {'parts_unstated': True, 'commencement_members': hits} if hits else {}
