# detector-id: figures engine: 6d35a6181f9246b2e363139efb373cac4e68733c
# From our linting engine, figures.py. It needs the rest of the engine to run.
"""figureSlip (owned by lane L11). Entry point for run.py: faults(row, act, pack, ctx).

- number words and figures disagree: 'thirty (40) days', '40 (thirty) days', 'R....000,00 (três mil cruzeiros)' (a unit
  word may follow the number words inside the brackets; decimals and thousands separators are read)
- a date that cannot exist: '31 February', a day 0, a three-digit year ('18 mars 203')
- a weekday that does not fall on the date given
"""
from __future__ import annotations

import datetime
import re

import regex

from lawlint.detectors.common import fault

NOTE_BLOCK = re.compile(r"(?m)AGGIORNAMENTO|^\s*-{5,}|\(Anm\.|Anmerkung:|^\s*\(?Note:|Napomena:|^\s*\[?Nota\b|N\.d\.R")
WORD = regex.compile(r"\p{L}+")
ARTICLES = {"un", "una", "uno", "une", "a", "an", "ein", "eine", "einen", "um", "uma", "en", "et", "ett", "één", "egy",
            "jeden", "jedna", "jedno", "jedan", "jedna", "edin", "един", "една", "один", "одна", "unu"}
# 'one' that is also an article: read as a number only when it stands alone in the brackets ('2 (um) cargo')
LONE_ONE = {"um", "uma", "unu", "una", "uno", "un", "une", "ein", "eine", "jeden", "jedna", "jedno", "jedan", "один", "одна", "egy", "één"}
ORDINAL = regex.compile(r"(?i)i[eè]me\b|ième\b|\bpremi|\bfirst\b|\bsecond\b|\bthird\b|th\b|"
                        r"\b(?:erste|zweite|dritte|vierte|fünfte|sechste|siebte|achte|neunte|zehnte)[nrs]?\b|ésim|esim|[ºª]|\bprim[oa]\b|\bterz|\bprimeir|\bsegund|\bterceir")


def _quoted(text, s):
    a = text.rfind("\n", 0, s) + 1
    pre = text[a:s]
    for o, c in (("«", "»"), ("„", "“"), ("„", "”"), ("“", "”"), ("‘", "’"), ("‚", "‘")):
        if pre.count(o) > pre.count(c):
            return True
    return pre.count('"') % 2 == 1


def _editorial(text, s, pack, ctx):
    """a publisher's note ('(Anm.: ...)', 'AGGIORNAMENTO'), or the amended act's words quoted by an amendment"""
    from lawlint.detectors.outdated import editorial, in_quote
    if editorial(text, s):
        return True
    if pack.note_rx is not None and pack.note_rx.match(text[text.rfind("\n", 0, s) + 1:]):
        return True
    if ctx.get("amending") and (_quoted(text, s) or in_quote(text, s)):
        # the amended act's old words ('« X » sont remplacés par ...') are not this text's; new words are
        k = min([x for x in (text.find(q, s) for q in "»”“\"") if x >= 0] or [len(text)])
        from lawlint.detectors.outdated import REPLACE_RX
        return bool(REPLACE_RX.search(text[k:k + 80]))
    return False

# ---- L11f: context tests for words and figures
SCALE_VALUES = {100, 1000, 10 ** 6, 10 ** 9, 10 ** 12}
AR_PREFIX = regex.compile(r"^(?:وال|بال|لل|ال|و|ب|ل)")
FRACTION_TAIL = {"belas", "puluh", "avos", "terço", "terços", "quintos", "décimos", "derde", "tiende", "terzi", "lid", "fıkra"}
LABEL_BEFORE = regex.compile(r"(?i)\b(?:section|sec|article|art|madde|fıkra|bent|numbered|artikel|artikelen|fasıl|فصل|الفصل)\.?\s*[\w ]{0,6}$|§\s*[\w ]{0,6}$")
LABEL_AR = regex.compile(r"^(?:ثالثا|رابعا|خامسا|سادسا|سابعا|ثامنا|تاسعا|عاشرا|أولا|ثانيا|مكرر|جديد)")
ORD2 = regex.compile(r"(?i)\b(?:eerste|tweede|derde|vierde|vijfde|birinci|ikinci|üçüncü|dördüncü|første|anden|tredje)\b")


NOT_NUM = {"nuevo", "nuevos", "nueva", "nuevas", "novo", "novos", "nova", "novas", "nouveau", "nouveaux",
           "nouvelle", "nouvelles", "neue", "neuen", "neuer", "nuovo", "nuovi", "nuova", "nuove"}


def _fold(w):
    return w.casefold().replace("ς", "σ")


def _numish(w, pack):
    """a word that looks like a number word the pack does not hold ('belas', a Ukrainian ordinal, an old spelling)"""
    w = _fold(w)
    if w in FRACTION_TAIL:
        return True
    if w in pack.num_words or w in pack.num_scales or len(w) < 4 or w in NOT_NUM:
        return False
    for k in list(pack.num_words) + list(pack.num_scales):
        if len(k) >= 4 and w[:4] == k[:4]:
            return True
    return False


def _value_es(ws, pack):
    """'X mil Y millones Z': the pack adds 'mil' to the millions; multiply instead"""
    toks = [t for t in re.split(r"[\s\-,]+", _fold(ws)) if t and t not in pack.num_joiners]
    big = [i for i, t in enumerate(toks) if pack.num_scales.get(t) == 10 ** 6]
    if not big or "mil" not in toks[:big[0]]:
        return pack.words_value(" ".join(toks))
    i = big[0]
    left = pack.words_value(" ".join(toks[:i])) if toks[:i] else 1
    right = pack.words_value(" ".join(toks[i + 1:])) if toks[i + 1:] else 0
    if left is None or right is None:
        return None
    return left * 10 ** 6 + right


def _context_skip(text, m, ws, fs, wv, fv, words_first, pack):
    """True when the match is not a statement of one amount in words and figures"""
    s, e = m.start(), m.end()
    before = text[max(0, s - 40):s]
    after = text[e:e + 20]
    fstart = m.start(2) if words_first else m.start(1)
    cb = text[fstart - 1] if fstart > 0 else ""
    ca = text[(m.end(2) if words_first else m.end(1)):(m.end(2) if words_first else m.end(1)) + 1]
    if not words_first:
        if cb in ":'’/$-" or cb.isalnum() or ca in ("$", "/") or re.search(r"\d[ \t]$", text[max(0, fstart - 2):fstart]):
            return True                       # '19:250.000', "5'800,000", '2/3', 'sipërfaqen44 733'
        if re.search(r"[:$]\d", fs) or re.match(r"[:$\-]\d", text[m.end(1):m.end(1) + 3]):
            return True                       # '9.000.000...0', '41:000...', '18 286 092-00'
        if re.search(r"\d[ \t]*,[ \t]*$", text[max(0, fstart - 6):fstart]) or re.search(r",\s+\d{3}$", fs):
            return True                       # 'Nu. 100, 000'
        if 1800 <= fv <= 2100 and len(fs.strip()) == 4 and wv < 100:
            return True                       # 'HSG 2014 (sieben Jahre)', '2010 (Fire Test ...)'
        if re.search(r"\d+\s*(?:,|e|and|en|et|y|und|i|и|ve)\s*$", text[max(0, fstart - 12):fstart]):
            return True                       # '3 e 4 (due esami)'
        inner = text[m.start(2):m.end(0)]
        words_after = [t.strip(".,;:()'\u2019") for t in inner[len(ws):].replace("\u2019", "'").split()]
        words_after = [t for t in words_after if t]
        if words_after and (_numish(words_after[0], pack) or 0 < fv - wv < 100 and len(words_after[0]) >= 3
                            and any(len(k) >= 4 and _fold(words_after[0])[:3] == k[:3]
                                    for k in list(pack.num_words) + list(pack.num_scales))):
            return True                       # the number words run on into words the pack does not read
        if ORD2.search(inner) or re.search(r"(?i)\b(?:lid|fıkra|leden)\b", inner):
            return True
        toks = WORD.findall(ws)
        if len(toks) >= 2 and all(pack.words_value(t) is not None and pack.words_value(t) < 10 for t in toks):
            return True                       # '20 (Two Zero)': digits spelled one by one
        if ws[:1].isupper() and not ws.isupper() and wv < 10 and re.search(r"(?i)\b(?:section|YB|lots?|schedule|part)\s+\S*\s*$", text[max(0, fstart - 20):fstart]):
            return True                       # a title in brackets ('YB 4 (Two relatives)'), not an amount
    else:
        if cb == "" or re.match(r"[\d.,]", text[s - 1:s] if s else ""):
            return True
        if re.search(r"\d[\s.,]*$", before[-4:]):
            return True                       # '10 milyon (79.000.000)': a figure right before the words
        if LABEL_BEFORE.search(before):
            return True                       # 'section eighty-one (4)', 'Republic Act Numbered ...'
        prev = [_fold(w) for w in WORD.findall(before)[-2:]]
        for w in prev:
            w2 = AR_PREFIX.sub("", w) if pack.lang == "ar" else w
            if w2 in pack.num_words or w2 in pack.num_scales or _numish(w2, pack) or w in ("اثني", "اثنى", "أثنى"):
                return True                   # read only in part
        if pack.lang == "ar" and regex.match(r"^عشر[ةه]?$", ws.strip()) and prev:
            p1 = regex.sub(r"^(?:وال|بال|لل|ال|و|ب|ل)", "", regex.sub(r"[أإآ]", "ا", prev[-1]).replace("ى", "ي"))
            if regex.match(r"^(?:احد|اثن|ثلاث|اربع|خمس|ست|سبع|ثمان|تسع|حادي|ثاني|ثالث|رابع|خامس|سادس|سابع|ثامن|تاسع)", p1):
                return True               # 'الإثني عشر (12)', 'إحدى عشر (11)': the unit word before ten
        last = _fold(WORD.findall(ws)[-1]) if WORD.findall(ws) else ""
        sc = pack.num_scales.get(last)
        if sc and sc >= 1000 and fv > wv and fv % sc == 0 and not str(fv // sc).startswith(str(wv // sc)):
            return True                       # 'on milyar (...)': the words before the scale not read
        if re.search(r"(?i)\bper\s*$", before) and _fold(ws.split()[0]) in ("cento", "cent", "centum", "mille", "mil") or pack.lang == "ar" and (
                regex.search(r"(?:^|\s)(?:مائة|مئة)(?:\s|$)", ws) or regex.match(r"^ال\S+$", ws.strip())):
            return True                       # 'per cento (6)'; 'أربع مائة'; an ordinal 'الأول'
        if wv in SCALE_VALUES and fv > wv and (len(WORD.findall(ws)) == 1 or fv >= 2 * wv) and not (
                wv == 100 and fv < 200 and len(WORD.findall(ws)) == 1 and pack.lang != "ar"):  # 'εκατό (101)': no multiplier fits below 200
            return True                       # 'ستة وعشرين مليون (26.000.000)': only the scale word read
        if fv > wv and len(str(fv)) > len(str(wv)) and str(fv).endswith(str(wv)):
            return True                       # 'δεκα− πέντε (15)': the tens not read
        if re.search(r"(?i)per\s*cent[oa]?\s*$|%\s*$|prozent\s*$", before) or ORD2.search(ws):
            return True
        if ws.split()[0].casefold() in ARTICLES or ws.split()[0].casefold() in ("een", "bir", "ena", "μια", "ένα"):
            return True                       # 'een tien (10) miljoenste', 'ein vier (4)'
    if pack.lang == "ar" and LABEL_AR.match(ws.strip()):
        return True
    if pack.lang in ("sq",) and re.search(r"(?i)mijë", ws) and not re.search(r"(?i)\bmijë\b", ws):
        return True
    return False


# ---- L0a-fix (FR-L22-2): English federal text, guards from judged samples; all are applied only under the English pack
FR_PAGE_HEAD = re.compile(r"[ \t\x00]*Federal Register / Vol\. \d+, No\. \d+ / ")
_EN_WD = r"(?:mon|tues|wednes|thurs|fri|satur|sun)day"
_EN_MDY = r"(?:january|february|march|april|may|june|july|august|september|october|november|december)\s+\d{1,2},\s+\d{4}"
EN_WD_RANGE = re.compile(r"(?i)\b" + _EN_WD + r"(?:\s+(?:through|thru|to)\s+|\s*[-\u2010-\u2015]\s*)"
                         r"(?:(?:\d{1,2}(?::\d\d)?\s*[ap]\.?m\.?|sunrise|sunset|noon|midnight)\s+on\s+)?$")
EN_DATE_TO = re.compile(r"(?i)[ \t]*,?\s+(?:through|thru|to|until)\s+" + _EN_MDY)
_EN_MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
_EN_MDY2 = r"(?P<m>" + "|".join(_EN_MONTHS) + r")\s+(?P<d>\d{1,2}),\s+(?P<y>\d{4})"
EN_MDY = re.compile(r"(?i)" + _EN_MDY2)
EN_WD_AND = re.compile(r"(?i)\b(" + _EN_WD + r")\s+and\s+$")
EN_DATE_AND = re.compile(r"(?i),\s+and\s+" + _EN_MDY2 + r"\b")
ED_NOTE = re.compile(r"(?m)^[ \t]*Editorial Note: ")       # the publisher's note on a republished document, same paragraph


def _en_date_skip(text, s, e, raw, wd):
    """a weekday and date that the publisher printed around the text"""
    a = text.rfind("\n", 0, s) + 1
    h = FR_PAGE_HEAD.match(text, a)
    if h and h.end() == s:
        return True                           # 'Federal Register / Vol. 60, No. 207 / Thursday, October 25, 1995 /': a running page header
    p = max(text.rfind("\n\n", 0, s) + 1, s - 400, 0)
    if ED_NOTE.search(text[p:s]):
        return True                           # 'Editorial Note: FR Doc. 97-22903 was originally published ... in the issue of Tuesday, August 29, 1997'
    if EN_WD_RANGE.search(text[max(0, s - 60):s]) and EN_DATE_TO.match(text, e):
        return True                           # 'Monday through Friday, October 11, 2000, through November 15, 2000': days of the week within a period
    a, b = EN_WD_AND.search(text[max(0, s - 24):s]), EN_DATE_AND.match(text, e)
    d1 = EN_MDY.search(raw)
    if a and b and d1 and _en_wd_of(d1) == a.group(1).lower() and _en_wd_of(b) == wd.lower():
        return True                           # 'On Saturday and Sunday, September 17, 2016, and September 18, 2016': each day has its date in turn
    return False


def _en_wd_of(m):
    """weekday name of a matched 'September 17, 2016', or None"""
    try:
        d = datetime.date(int(m.group("y")), _EN_MONTHS.index(m.group("m").lower()) + 1, int(m.group("d")))
    except ValueError:
        return None
    return ("monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday")[d.weekday()]


EN_RATE = re.compile(r"(?i)\b(?:per(?!\s*cent)|annually)\b")
EN_LEADERS_END = re.compile(r"\.{3,}[ \t]*$")              # dot leaders of a printed table, directly before the figure
EN_SECTION_END = re.compile(r"(?i)(?:\bsections?|\bsecs?\.|§)[ \t]+$")   # 'section 1245 (zero)': the figure is a section number
EN_COUNT_UNIT = re.compile(r"(?i)^\s+(?:occurrences?|times|places|instances)\s*\)$")   # '(three occurrences)'
EN_THOUSAND_MILLION = re.compile(r"(?is)^(.*\bthousand)\s+million$")       # 'ten thousand million': thousands of millions
EN_YEAR_LABEL = re.compile(r"(?i)\byear\s+$")             # 'in year five, ...': the next number word names the year


def _en_fig_skip(text, m, ws, fs, wv, fv, words_first, pack):
    """True when the words and the figure are not one amount (English text)"""
    if not words_first:
        inner = text[m.end(2):m.end(0)]
        if EN_RATE.search(inner):
            return True                       # '12 (one notice per month)', '10 (two annually)': the bracket states a rate
        if EN_SECTION_END.search(text[max(0, m.start(1) - 12):m.start(1)]):
            if ws.strip().casefold() == "zero" and fv != 0 and inner.strip() == ")":
                return True                   # 'without regard to section 1245 (zero), (b) the ...': the bracket is an amount, not the section number
            if EN_COUNT_UNIT.match(inner):
                return True                   # 'Section 600.735 (three occurrences)': how often the section is amended
        if ws.strip().casefold() == "zero" and fv != 0 and inner.strip() == ")":
            a, b = text.rfind("\n", 0, m.start()) + 1, text.find("\n", m.end())
            line_before, line_after = text[a:m.start(1)], text[m.end():b if b >= 0 else len(text)]
            if "|" in line_before and ("|" in line_after or not line_after.strip()):
                return True                   # 'Feb. 20 | 50 (zero) |', 'Jan. 2 | 100 (zero)' at the row's end: a table row, the bracket is its next entry
            if EN_LEADERS_END.search(line_before) and line_after.startswith("..."):
                return True                   # 'Feb. 20.......  50 (zero)........': the same row printed with dot leaders
    if words_first:
        tm = EN_THOUSAND_MILLION.match(ws.strip())
        if tm:
            head = pack.words_value(tm.group(1))
            if head is not None and head * 10 ** 6 == fv:
                return True                   # 'ECU ten thousand million (10 000 000 000)': 10,000 x 1,000,000, the same amount
        toks = WORD.findall(ws)
        if len(toks) >= 2 and toks[0].casefold() == "one" and fv < 100:
            rest = ws[ws.casefold().find("one") + 3:].lstrip(" \t\n,-")
            if pack.words_value(rest) == fv and re.match(r"[ \t]*[-\u2010\u2011 ]?[ \t]*[a-z]", text[m.end():m.end() + 4]):
                return True                   # 'except for one six (6) minute period per hour': 'one' counts the periods
        first = WORD.search(ws)
        if first and EN_YEAR_LABEL.search(text[max(0, m.start(1) - 8):m.start(1)]):
            rest = ws[first.end():].lstrip(" \t\n,;:-\u2010\u2011")
            if rest and pack.words_value(rest) == fv:
                return True                   # 'in year five, twenty-five (25) percent': year five, then the amount
            if not rest and fv >= 100:
                return True                   # 'during year two (600,000)', 'in year one (2027)': the bracket is not the year's number
    return False


_FIG, _YR = {}, {}


def _line_of(text, pos):
    a = text.rfind("\n", 0, pos) + 1
    b = text.find("\n", pos)
    line = text[a: len(text) if b < 0 else b]
    if len(line) > 300:
        s = max(a, pos - 150)
        return text[s:s + 300]
    return line


def _fig_rx(pack):
    if pack.lang not in _FIG:
        ws = sorted(list(pack.num_words) + list(pack.num_scales), key=len, reverse=True)
        if not ws:
            _FIG[pack.lang] = None
        else:
            W = "|".join(regex.escape(w) for w in ws)
            J = "|".join(regex.escape(j) for j in pack.num_joiners) or "(?!)"
            words = rf"(?:{W})(?:(?:\s*-\s*|,?\s+)(?:(?:{J})(?:\s*-\s*|\s+))?(?:{W}))*"
            unit = r"(?:\s+[^\W\d][^\s()\d]{0,24}){0,3}"            # 'cruzeiros', 'per cent', 'Deutsche Mark'
            num = r"\d{1,3}(?:[.,\s ]\d{3})+(?:[.,]\d{1,2})?|\d+(?:[.,]\d{1,2})?"
            # words and bracket on one line: 'at least seven' + a new line '(2)' is a label, not figures
            _FIG[pack.lang] = (regex.compile(rf"(?<!\w)({words})(?:[ \t]*|[ \t]*\n[ \t]*(?=\(\d+\)[ \t]+(?-i:\p{{Ll}})))\(({num})\)", regex.I),
                               regex.compile(rf"(?<![\w.,])({num})[ \t]*\(({words}){unit}\s*\)", regex.I))
    return _FIG[pack.lang]


def _digits_value(s):
    s = re.sub(r"[\s ]", "", s)
    m = re.fullmatch(r"(\d{1,3}(?:([.,])\d{3})*)(?:([.,])(\d{1,2}))?", s)
    if m and (m.group(2) or m.group(3)):
        if m.group(3) and m.group(2) == m.group(3):
            return None                                    # '1.5' or '1,000,5': ambiguous
        if m.group(3) and not m.group(2) and len(m.group(1)) > 3:
            return None
        if m.group(4) and int(m.group(4)) != 0:
            return None                                    # a fraction: words seldom say it in full
        return int(re.sub(r"[.,]", "", m.group(1)))
    if s.isdigit():
        return int(s)
    return None


def _year_rx(pack):
    if pack.lang not in _YR:
        months = sorted((m for m in getattr(pack, "month_of", {}) or {} if not str(m).isdigit() and len(str(m)) >= 3),
                        key=len, reverse=True)
        _YR[pack.lang] = (regex.compile(r"(?<![\w.,/])(\d{1,2})\.?(?:\s+de)?\s+(" + "|".join(regex.escape(m) for m in months)
                                        + r")(?:\s+de)?\s+(\d{3}|\d{5})(?=[\s,.;:)]|$)(?![\s,]*\d)", regex.I)
                          if months else None)
    return _YR[pack.lang]


YEAR_NOTE = regex.compile(r"Note all|Si riporta|GUUE|In vigore dal|Omissis|Сноска|[Вв]несены изменения|в редакции|исключен[аоы]? Закон|"
                          r"This note is not part|Au lieu de|sehven|Explanatory Note|EXPLANATORY NOTE")
YEAR_AFTER = re.compile(r"\s*(?:%|Prozent|tot\b|\.\d|\d*\)|\s+I\b)")


def _year_skip(text, m, act, row):
    """a misprinted year that is not the act's own wording: a table cell, a note block, a page header, an address"""
    line = _line_of(text, m.start())
    if "|" in line:
        return True
    if YEAR_AFTER.match(text, m.end()):
        return True                                   # '1. Mai 150 Prozent', '19941)' (a note mark), '201.0'
    if YEAR_NOTE.search(text, max(0, m.start() - 600), m.start()):
        return True
    letters = [c for c in line if c.isalpha()]
    if len(letters) >= 12 and all(c.isupper() for c in letters) and "JOURNAL" in line:
        return True                                   # a gazette page header
    if re.search(r"(?:Trg|Ulica|ul\.)\s*$", text[max(0, m.start() - 8):m.start()]):
        return True
    if re.search(r"\S {2,}$", text[max(0, m.start(3) - 4):m.start(3)]):
        return True                                   # a table column
    gap = text[m.end(2):m.start(3)]
    if regex.search(r"[ \t]{2,}$", gap) and ("\n" not in gap or regex.search(r"\n[ \t]{3,}$", gap)):
        return True                                   # a long run of spaces or an indented next line: a margin number or column, not a year
    if len(m.group(3)) == 5 and getattr(_year_skip, "lang", "") == "en":
        return True                                   # a note mark printed after the year
    if len(m.group(3)) == 5:
        from lawlint.detectors.outdated import act_gate
        if not act_gate(act, row):
            return True                               # a treaty text keeps its printed note marks
    return False



# ---- L11f (2): causes of the fresh-draw wrong verdicts
JOIN_UNIT = regex.compile(r"(?i)^[ \t]*(?:e|y|i|and|et|und|dan|en)\s+\p{L}")
SPACED_FIG = regex.compile(r"(?:\d|\b[IOl]|\d[O])[.,]?[ \t]$")
LABEL_ID = regex.compile(r"(?i)\b(?:pasal|ayat|angka|huruf|m)[ \t]*$")
ID_TAIL = ("puluh", "belas", "ratus", "ribu")


def _near(a, b):
    if abs(len(a) - len(b)) > 1 or not a or a[0] != b[0]:
        return False
    return sum(x != y for x, y in zip(a, b)) + abs(len(a) - len(b)) <= 2


def _id_value(ws, pack):
    """'seribu lima ratus' is 1500: read the 'se-' prefix as one"""
    t = regex.sub(r"(?i)\bse(ribu|ratus|juta)\b", r"satu \1", ws)
    return pack.words_value(t)


def _l11f2_skip(text, m, ws, fs, wv, fv, words_first, pack):
    fstart = m.start(2) if words_first else m.start(1)
    if fv == 0:
        return True                                   # '000.000,00 (Dois milhões)': a figure cut by a break
    if not words_first:
        tail = text[m.end(2):m.end()]
        gap = fv - wv
        if JOIN_UNIT.match(tail) and 0 < gap < 1000 and gap % 10 ** (len(str(gap)) - 1) == 0:
            return True                               # '150 (cento e cinqüenta)': one more word, in a form not read
        if pack.lang in ("id", "ms"):
            w1 = (tail.split() or [""])[0].lower().strip(").,")
            if w1 and any(_near(w1, t) for t in ID_TAIL):
                return True                           # '30 (tiga putuh)': a misprinted 'puluh'
    if SPACED_FIG.search(text[max(0, fstart - 4):fstart]):
        return True                                   # 'Cr.... 500,00', 'Rp I 0.000': a figure split by a space
    if pack.lang in ("id", "ms") and LABEL_ID.search(text[max(0, fstart - 10):fstart]):
        return True                                   # 'Pasal 102 (', '70 m 2 ('
    if pack.lang in ("pt", "es", "gl") and regex.search(r"\bm[ \t]*$", text[max(0, fstart - 4):fstart]):
        return True                                   # '70 m 2 (setenta metros quadrados)'
    toks = [t for t in regex.split(r"[\s\-,]+", ws) if t]
    if len(toks) >= 4:
        vals = [pack.words_value(t) for t in toks]
        if all(v is not None and 0 <= v < 10 for v in vals):
            return True                               # an identifier spelled digit by digit
    return False


def _l11f3_skip(text, m, ws, fs, wv, fv, words_first, pack):
    """draw-2 judged samples: unit labels, a constant's value, split words, a year's last two digits"""
    wend = m.end(1) if words_first else m.end(2)
    wstart = m.start(1) if words_first else m.start(2)
    fstart = m.start(2) if words_first else m.start(1)
    toks = [t for t in regex.split(r"[\s\-,]+", ws) if t]
    if len(toks) == 1 and _fold(toks[0]) in {_fold(k) for k in pack.num_scales} and \
            regex.match(r"\s+de\s", text[wend:wend + 5]):
        return True                                   # '2016 (milhões de dólares ...)': a unit label
    if regex.search(r"[.,]\d", fs) and regex.search(r"(?i)ra[íi]z", text[max(0, min(wstart, fstart) - 40):min(wstart, fstart)]):
        return True                                   # 'raíz cuadrada de dos (1,414)': the value of a constant
    if 1900 <= wv <= 2100 and fv == wv % 100:
        return True                                   # 'mil novecientos ochenta y cuatro (84)'
    nxt = regex.match(r"[\)\]]?[ \t]*([^\W\d_]+(?:[ \t]+y[ \t]+[^\W\d_]+)?)", text[m.end():m.end() + 30])
    if words_first and nxt and pack.words_value(ws + " " + nxt.group(1)) == fv:
        return True                                   # 'doscientos (250) cincuenta': the words run on after the figure
    prev = regex.search(r"([^\W\d_]+)[ \t]+$", text[max(0, wstart - 20):wstart])
    if words_first and prev and wv >= 1000 and fv >= 1000:
        pw = _fold(prev.group(1))
        for k in pack.num_words:
            if len(k) >= 3 and pw.endswith(_fold(k)) and pw != _fold(k) and pack.words_value(k + " " + ws) == fv:
                return True                           # 'dedos mil tres (2003)': a number word run into the word before
    if regex.search(r"[lI][ \t]?$", text[max(0, fstart - 2):fstart]) and _digits_value("1" + fs) == wv:
        return True                                   # 'Cl 80.000 (ciento ochenta mil)': '1' read as a letter
    return False


TH_DIGITS = str.maketrans("๐๑๒๓๔๕๖๗๘๙", "0123456789")


def _date_skip2(text, s, e, raw):
    before = text[max(0, s - 40):s]
    if regex.search(r"(?i)sehven", before) or regex.search(r"EK-?$", before):
        return True                                   # a correction notice quoting the slip, an annex label run in
    if "กุมภาพันธ์" in raw and regex.search(r"พุทธศักราช|พ\.\s?ศ\.", text[s:e + 15]):
        ys = regex.findall(r"\d{4}", text[s:e + 15].translate(TH_DIGITS))
        if ys:
            y = int(ys[-1]) - 543
            if y % 4 == 0 and (y % 100 or y % 400 == 0):
                return True                           # a Buddhist-era year: 29 February BE 2515 is 1972
    return False


def _act_year(act, row):
    m = regex.search(r"(?<!\d)(1[5-9]\d\d|20[0-3]\d)(?!\d)", str((act or {}).get("act_id") or (row or {}).get("act_id") or ""))
    return int(m.group(1)) if m else None


def _year_skip2(text, m, act, row, pack):
    y = m.group(3)
    lang = pack.lang
    if lang == "cs" and len(y) == 3 and regex.match(r"(?:28\.?\s+října|17\.?\s+listopadu|[1-9]\.?\s+května)\s", m.group(0)):
        return True                                   # 28. října 182, nám. 5. května 127: a street and house number
    if lang == "cs" and len(y) == 5 and regex.match(r"[.,;]?[ \t]*\n+[ \t]*\d{1,3}(?:[ \t]+\d{1,3})+[ \t]*(?:\n|$)", text[m.end():m.end() + 40]):
        return True                                   # 15. února 20058 then a line 18 88 98: a note mark run into the year
    if regex.match(r"[ \t]+(?:[OolIt](?!\w)|·)", text[m.end():m.end() + 4]):
        return True                                   # '201 O', '200 l': the last digit read as a letter
    if len(y) == 3 and lang == "ar" and y.startswith("9"):
        return True                                   # '17 تموز 942': the century left out by convention
    if len(y) == 3 and lang in ("es", "pt", "gl", "ca") and not regex.search(r"\sde\s+$", text[m.end(2):m.start(3)]):
        return True                                   # '25 de Mayo 264': an address, not a date
    if (lang == "en" and len(y) == 3 and "\n" in text[m.end(2):m.start(3)]
            and regex.search(r"(?i)\bfrom\s+\d{1,2}\s+\p{L}+\s+to\s+$", text[max(0, m.start() - 40):m.start()])):
        return True                                   # 'Tomatoes, from 15 October to 30 April' then a new line '100 ()': a season without years, then the next table entry
    line = _line_of(text, m.start()).strip()
    wd = getattr(pack, "weekday_map", {}) or {}
    first = (line.split() or [""])[0].lower().strip(",")
    if first in wd and len(line) <= 60:
        return True                                   # 'Viernes 9 de enero de 201': a page header
    if len(y) == 3:
        ay = _act_year(act, row)
        if ay is not None and ay < 1900 and abs(ay - (1000 + int(y))) <= 30:
            return True                               # '28 de Junio de 836' in an act of 1836: the thousand left out
    if len(y) == 5 and lang == "pt":
        ay = _act_year(act, row)
        if ay is not None and ay < 1950:
            return True                               # old gazette OCR prints a stray digit in the year
    return False


def _hijri(text, s, e, raw):
    """a Hijri or Solar Hijri date ('30/2/1441', '29 صفر 1378 هـ'): the Gregorian calendar does not apply"""
    if any(1300 <= int(y) <= 1500 for y in re.findall(r"\d{4}", raw)):
        return True
    return bool(re.match(r"\s*(?:هـ|ه\b|ھ|ش\b|هجري|للهجرة)", text[e:e + 12]))


AR_EAST = re.compile(r"[\u0660-\u0669\u06F0-\u06F9]")


def _ar_date_skip(text, s, e, raw):
    """Arabic family: a figure that is not a printed date (judged samples): Eastern digits in scanned lists, a number
    right after 'رقم', a year past today, digits run into a word"""
    if AR_EAST.search(raw):
        return True                                   # '١١٥٨/٢ /٢٩' parcel numbers, scanned gazette digits
    if re.search(r"رقم\s*$", text[max(0, s - 8):s]):
        return True                                   # 'الجريدة رقم 31 نيسان 1922': an issue number, then a date
    if any(int(y) > 2030 for y in re.findall(r"\d{4}", raw)):
        return True                                   # '31أبريل 2113': extraction noise
    return bool(re.search(r"\d[^\W\d_]", raw))       # digits run into a word



# ---- L18d3: South-East Asian family (sea), causes of judged wrong candidates
SEA_SCALE = ("puluh", "belas", "ratus", "ribu", "juta", "miliar", "triliun")
SEA_LABEL = re.compile(r"(?i)\b(?:article|section|chapter|pasal|ayat|huruf)\s*$")


def _sea_skip(text, m, ws, words_first):
    """sea texts: a scale word left outside the brackets ('30 (tiga) puluh'), a misprinted scale word ('tiga ptrluh'),
    words split from their bracket by a line or a bracket ('lima' + new line + '(4) ratus', '(empat(2)'),
    'thousand million', and article numbers ('Article 7 (one)')"""
    import difflib
    g_w, g_f = (1, 2) if words_first else (2, 1)
    if not words_first and re.match(r"\)\s*(?:" + "|".join(SEA_SCALE) + r")\b", text[m.end(g_w):m.end(g_w) + 12], re.I):
        return True
    for t in re.findall(r"[^\W\d]+", text[m.end(g_w):m.end()]):
        if t.lower() not in SEA_SCALE and difflib.get_close_matches(t.lower(), SEA_SCALE, 1, 0.7):
            return True
    if words_first and ("\n" in text[m.end(g_w):m.start(g_f)] or text[max(0, m.start(g_w) - 1):m.start(g_w)] == "("):
        return True
    if re.search(r"(?i)thousand\s+million", ws):
        return True
    return bool(SEA_LABEL.search(text[max(0, m.start(g_f) - 12):m.start(g_f)]))


def _sea_year_skip(text, m):
    """sea texts: a year cut by a bracket ('201 ];', '202' + new line + '[;') or with a stray fifth digit (OCR)"""
    return len(m.group(3)) == 5 or bool(re.match(r"\s*[\[\]]", text[m.end():m.end() + 4]))


def _pt_skip(text, m, ws, fs, wv, fv, words_first):
    """Portuguese family, words and figures (judged samples)"""
    if not words_first and ws.strip().isupper() and wv in (1000, 10 ** 6, 10 ** 9) and 1900 <= fv <= 2100:
        return True                                   # '2013 A 2018 (MILHÕES ...)': a chart caption, the unit after a year
    if fv == wv * 10 + 2 and regex.search(r"(?i)paralel\w*[ \t]*$", text[max(0, m.start() - 20):m.start()]):
        return True                                   # 'paralelos 62 (seis)': the degree sign read as 2
    return False


def _pt_date_skip(text, s, e, raw):
    """Portuguese family, impossible dates (judged samples)"""
    before = text[max(0, s - 160):s]
    k = before.rfind("«")
    if k >= 0 and "»" not in before[k:] and regex.search(r"(?i)onde\s+se\s+l[êe]\s*$", before[:k]):
        return True                                   # 'onde se lê «... 31 de Fevereiro ...» deve ler-se': a correction quoting the slip
    return False


def _pt_year_skip(text, m, act, row, cc):
    """Portuguese family, years of 3 or 5 digits (judged samples)"""
    y = m.group(3)
    if len(y) == 5 and regex.match(r"(?:1[89]|20)\d\d", y):
        return True                                   # '19511': a year with a stray digit from the scan
    if text[m.end(3):m.end(3) + 3] == "...":
        return True                                   # 'em 31 de Dezembro de 199...': a year left open in a form
    if len(y) == 3 and cc == "pt":
        ay = _act_year(act, row)
        if ay is not None and ay < 1960:
            return True                               # '3 de Outubro de 194' in a scan of 1951: the last digit lost
    return False


def faults(row, act, pack, ctx) -> list:
    text = row.get("text") or ""
    out, meta, cc = [], ctx["meta"], ctx["cc"]
    if not text.strip():
        return out
    body = ctx.get("main_body", True)
    from lawlint.detectors.punctuation import _family
    ar = _family(ctx) == "ar"                     # Arabic family: only impossible dates are read (judged samples)
    sea = _family(ctx) == "sea"                   # South-East Asian family: guards from judged samples
    pt = _family(ctx) == "pt"                     # Portuguese family: guards from judged samples
    # ---- words and figures
    fr = _fig_rx(pack) if body and not ar else None
    if fr:
        for rx, words_first in ((fr[0], True), (fr[1], False)):
            for m in rx.finditer(text):
                ws, fs = (m.group(1), m.group(2)) if words_first else (m.group(2), m.group(1))
                lone = not words_first and ws.strip().casefold() in LONE_ONE and m.group(0).rstrip().endswith(ws.strip() + ")")
                if ORDINAL.search(ws) or re.search(r"\d", ws) or ws.strip().casefold() in ARTICLES and not lone:
                    continue                                              # '2020 (troisième)', '2 (un esame)', '4 (1er)'
                tail = m.group(0)[m.group(0).find(ws) + len(ws):] if not words_first else ""
                if tail and any(len(w) >= 3 and w in t for t in WORD.findall(tail.casefold())
                                for w in list(pack.num_words) + list(pack.num_scales)):
                    continue                                              # 'un milione novecentomila': read in part
                if words_first:
                    prev = [w.casefold() for w in WORD.findall(text[max(0, m.start() - 30):m.start()])[-2:]]
                    if any(w in pack.num_words or w in pack.num_scales for w in prev):
                        continue                                          # 'patruzeci úi cinci (45)': read in part
                if _editorial(text, m.start(), pack, ctx):
                    continue
                wv = (_value_es(ws, pack) if pack.lang in ("es", "pt", "gl", "ca") else
                      _id_value(ws, pack) if pack.lang in ("id", "ms") else pack.words_value(ws))
                fv = _digits_value(fs)
                if wv is None or fv is None or wv == fv:
                    continue
                if _context_skip(text, m, ws, fs, wv, fv, words_first, pack):
                    continue
                if pack.lang == "en" and _en_fig_skip(text, m, ws, fs, wv, fv, words_first, pack):
                    continue
                if _l11f2_skip(text, m, ws, fs, wv, fv, words_first, pack):
                    continue
                if _l11f3_skip(text, m, ws, fs, wv, fv, words_first, pack):
                    continue
                if sea and _sea_skip(text, m, ws, words_first):
                    continue
                if pt and _pt_skip(text, m, ws, fs, wv, fv, words_first):
                    continue
                if wv * 100 == fv or wv == fv * 100 or len(str(fv)) >= 4 and str(fv).startswith(str(wv)):
                    continue                                              # 'five (5.00)', '15 (fifteen per cent)'
                if not words_first and text[max(0, m.start() - 2):m.start()].rstrip().endswith(("§", "art", "Art")):
                    continue
                out.append(fault("figureSlip", row, act, _line_of(text, m.start()),
                                 f"'{m.group(0).strip()}': the words say {wv}, the figures {fv}",
                                 {"form": "words_figures", "words": ws, "figures": fs, "words_value": wv,
                                  "figures_value": fv}, "figures", meta=meta, cc=cc))
    # ---- dates
    for s, e, dt, raw, wd in pack.date_hits(text):
        if (dt is None or wd) and _editorial(text, s, pack, ctx):
            continue
        if dt is None and _date_skip2(text, s, e, raw):
            continue
        if dt is not None and wd and pack.lang == "en" and _en_date_skip(text, s, e, raw, wd):
            continue
        if dt is None and pt and _pt_date_skip(text, s, e, raw):
            continue
        if dt is None and ar and _hijri(text, s, e, raw):
            continue
        if dt is None and ar and _ar_date_skip(text, s, e, raw):
            continue
        if dt is None:
            out.append(fault("figureSlip", row, act, _line_of(text, s), f"'{raw}': no such date",
                             {"form": "date", "date": raw}, "figures", meta=meta, cc=cc))
        elif wd and not ar and pack.weekday_map.get(wd.lower()) is not None and pack.weekday_map[wd.lower()] != dt.weekday():
            out.append(fault("figureSlip", row, act, _line_of(text, s),
                             f"'{raw}': {dt.isoformat()} is not a {wd}",
                             {"form": "weekday", "date": dt.isoformat(), "weekday": wd}, "figures", meta=meta, cc=cc))
    yr = _year_rx(pack) if body and not ar else None
    if yr:
        for m in yr.finditer(text):
            if not (1 <= int(m.group(1)) <= 31) or _editorial(text, m.start(), pack, ctx):
                continue
            _year_skip.lang = pack.lang
            if _year_skip(text, m, act, row):
                continue
            if _year_skip2(text, m, act, row, pack):
                continue
            if sea and _sea_year_skip(text, m):
                continue
            if pt and _pt_year_skip(text, m, act, row, cc):
                continue
            out.append(fault("figureSlip", row, act, _line_of(text, m.start()),
                             f"'{m.group(0).strip()}': a year of {len(m.group(3))} digits",
                             {"form": "year", "date": m.group(0).strip(), "year": m.group(3)}, "figures", meta=meta,
                             cc=cc))
    return out
