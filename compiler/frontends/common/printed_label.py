"""Recover printed designations before adapter numbering. Never build keys."""

import re

from compiler.tests.shared import absorb
from . import cjk_numerals as cjk
from .label_numbers import roman_canonical


# Fold only width, preserving every source index (not NFKC).
_WIDTH = {n: n - 0xfee0 for n in range(0xff01, 0xff5f)}
_CJK = r'[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]'
_TOKEN = rf'(?:[0-9]{{1,4}}|[a-zA-Z]{{1,12}}|[{cjk.CJK_CHARS}]{{1,9}}|[ァ-ヺ가-힣])'
_BRACKET = re.compile(rf'([\[(【])({_TOKEN})([\])】])')
_LIST = re.compile(rf'({_TOKEN})([.)、°º])')
_WIDE = re.compile(rf'({_TOKEN})(?=\u3000)')
_CIRCLED = re.compile('[①-⑳㉑-㉟㊱-㊿⑴-⒇㈠-㈩㊀-㊉Ⅰ-Ⅻⅰ-ⅻ]')
_NUMBERS = re.compile(r'[0-9]{1,3}(?:\.[0-9]{1,3}){1,3}\.')
_REF = re.compile(r'(?i)^(?:of|under|de|del|du|des|da|do|bis zum|pursuant|refer(?:s|red)|'
                  r'percent|million|billion|euros?|applies)\b')
_TRAILER = re.compile(r'(?i)\d+(?:[-‐‑]\d+){0,3}(?:\.[°º]|[°º]|er|\s*(?:bis|ter|quater)|[a-z])?'
                      r'(?:[-‐‑][a-z])?[.:]?')
_DATE = re.compile(r'(?i)^\s*(?:\d{1,4}\s*[./-]\s*\d|(?:\w+\.?\s+){0,2}(?:1[5-9]|20)\d\d\b)')


def _structure(line):
    hit = absorb.match_line(line)
    number = re.search('[0-9]', line[:35])
    if number:
        first = number.start()
        # The detector can stop mid ordinal or after the first hyphen.
        end = _TRAILER.match(line, first).end()
        if line[end-2:end] in ('°.', 'º.') and line[end:end+1] in ('-', '–', '—'):
            end -= 1
        remainder = line[end:]
        if (not remainder or remainder[0].isspace() or
                re.match(r'^(?:\.?[—–]|\.?-(?![0-9]))', remainder)) and not _REF.match(remainder.lstrip()):
            if not hit:
                # Require a structural match on the complete base address.
                stem = line[:first] + re.match(r'\d+[a-zA-Z]?', line[first:])[0]
                hit = absorb.match_line(stem) or absorb.match_line(stem + '.')
            if (hit and hit[0] in ('provision', 'annex', 'division')
                    and hit[2].startswith(line[:first+1])):
                return line[:end]
    if not hit or hit[0] not in ('provision', 'annex', 'division'):
        return ''
    label = re.split(r'\s+[:–—-]', hit[2])[0].rstrip('–—- ')
    tail = line[len(label):]
    if not label or not line.startswith(label) or _REF.match(tail.lstrip()):
        return ''
    if not any(ch.isnumeric() or ch in cjk.CJK_CHARS for ch in label):
        return ''
    if tail and not tail[0].isspace() and tail[0] not in '（(：:' and not tail.startswith('.-'):
        return ''
    if tail.startswith('(') and not re.match(_CJK, label):
        return ''
    return label


def _valid(token):
    if token.isdecimal():
        return not (len(token) == 4 and 1500 <= int(token) <= 2199)
    if token.isascii():
        return len(token) == 1 or roman_canonical(token)
    if token[0] in cjk.CJK_CHARS:
        return cjk.number(token) is not None
    return len(token) == 1


def printed_label(text: str, lang: str = '') -> str:
    """Return the exact first-line label (including brackets/stops), else ''.

    Call on a known node's own text or its heading, not a parent envelope,
    title page, quotation, citation list, table or prose continuation. Prefer
    parser-native designations. A match sets label_source='text'; adapters
    still enforce the expected kind and resolve addresses, including repeats.
    """
    head = text.lstrip('\ufeff \t\n\r\u3000\xa0')[:512].splitlines()
    if not head:
        return ''
    line = re.sub(r'^#{1,6}\s+', '', head[0]).rstrip()
    if not line:
        return ''
    wide = line.translate(_WIDTH)
    eastern = lang.lower().split('-')[0] in ('zh', 'ja', 'ko')
    if m := _BRACKET.match(wide):
        if m[3] != {'(': ')', '[': ']', '【': '】'}[m[1]] or not _valid(m[2]):
            return ''
    elif m := _CIRCLED.match(wide) or _NUMBERS.match(wide):
        pass
    elif (m := _LIST.match(wide)) and _valid(m[1]):
        if m[2] in '°º' and not m[1].isdecimal():
            return ''
        if (len(m[1]) == 1 and m[1].isupper() and m[2] == '.'
                and not wide[m.end():].isupper()):
            return ''
    elif eastern and (m := _WIDE.match(wide)):
        if not _valid(m[1]):
            return ''
    elif (m := re.match(r'[IVXLCM]+(?=\s+[-–—]\s)', wide)) and roman_canonical(m[0]):
        pass
    else:
        return _structure(line)
    tail = wide[m.end():]
    if tail and not tail[0].isspace() and not (eastern and re.match(_CJK, tail)):
        return ''
    if _REF.match(tail.lstrip()) or _DATE.match(tail):
        return ''
    return line[:m.end()]
