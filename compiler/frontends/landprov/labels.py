"""Designations printed at the start of a line (path-blind: read from the words, never from file names).

line_label(line) -> (key, raw) where key is 'unit:number' (art, pt, trans, chap, div, part, ann) and raw is
the exact printed designation as it stands in the line (so it occurs in the node's bytes), or None.
The patterns follow the measured layouts of the F2A units (zh 第N条, es Artículo N / Transitorio I,
lv N. pants / N. punkts / N. point lines, en SEC. N.)."""
from __future__ import annotations

import re

from ..common.label_numbers import ROMAN_SMALL, roman_value

KN = "〇零一二两三四五六七八九十百千万０-９"
KD = {c: i for i, c in enumerate("〇一二三四五六七八九")}
KD.update({"零": 0, "两": 2})
KU = {"十": 10, "百": 100, "千": 1000}
KD0 = {"〇", "零"}
FW = {0xFF10 + i: 0x30 + i for i in range(10)}
ROMAN = {"i": 1, "v": 5, "x": 10, "l": 50, "c": 100}
ORD = {"primero": 1, "segundo": 2, "tercero": 3, "cuarto": 4, "quinto": 5, "sexto": 6, "septimo": 7,
       "séptimo": 7, "octavo": 8, "noveno": 9, "decimo": 10, "décimo": 10, "unico": 1, "único": 1}
LEAD = re.compile(r"^[\s#*_]*")
PATS = [
    ("cjk", re.compile(r"第[ \t\u3000]*([0-9%s]+)[ \t\u3000]*(条|條)(?:(?:之|の)([0-9%s]+))?" % (KN, KN))),
    ("cjkc", re.compile(r"第([0-9%s]+)(章|节|節|编|編)(?=$|[\s\u3000]|[^第項号及又若、・，,中にをはがと乃からのでまへ条節款(（\d０-９])" % KN)),
    ("es", re.compile(r"art[íi]culo\s+(\d+)\s*[º°]\s*(bis|ter|qu[aá]ter)\b", re.I)),
    ("es", re.compile(r"article\s+(\d+)([a-z]{1,2})\b", re.I | re.ASCII)),
    ("es", re.compile(r"(?:art[íi]culo|article)\s+(\d+)\s*(bis|ter|qu[aá]ter)?\s*[º°o]?\s*(?=[.\-—–:]|$|[A-ZÁÉÍÓÚÑ])", re.I)),
    ("esord", re.compile(r"art[íi]culo\s+(primero|segundo|tercero|cuarto|quinto|sexto|s[ée]ptimo|octavo|noveno|"
                         r"d[ée]cimo|[uú]nico)\b", re.I)),
    ("trans", re.compile(r"(?:transitorio|disposici[oó]n\s+transitoria)\s+([ivxlc]+|\d+|[uú]nic[oa])\b", re.I)),
    ("lvart", re.compile(r"(\d+)(?:\.(\d+))?\.\s*pants\b", re.I)),
    ("lvpunkts", re.compile(r"(\d{1,4})\.\s*punkts\b", re.I)),
    ("lvann", re.compile(r"(\d{1,3})\.\s*pielikums\b", re.I)),
    # a section number may be dotted (Texas codes: "Sec. 1101.652."): every part is kept
    ("sec", re.compile(r"(?:SEC|Sec)\.\s+(\d+[A-Za-z]?(?:\.\d+[A-Za-z]?)*)\.")),
    # Turkish article line (Madde 7- ..., MADDE 12 – ...): the designation closed by a dash, stop or colon
    ("tr", re.compile(r"madde\s+(\d+)\s*[-–—.:]", re.I | re.ASCII)),
    # the same designation alone on its line ("Madde 1", the text after a blank line): the whole line, in
    # the two printed capitalisations only, so a designation inside a sentence is never a label
    ("tr", re.compile(r"(?:MADDE|Madde)[ \t]+(\d+)[ \t]*$", re.ASCII)),
    ("pt", re.compile(r"(\d{1,4}(?:\.\d{1,3})*)\.?(?=\s+[A-ZĀČĒĢĪĶĻŅŠŪŽ(„\"“«])")),
]
CONT = {"章": "chap", "节": "div", "節": "div", "编": "part", "編": "part"}


def _below_wan(s):
    """A group below 10,000: (digit unit)* with units strictly falling (千 > 百 > 十), 零/〇 only between
    groups, an optional final digit; a bare leading 十 means 10. Repeated or rising units return None."""
    if not s:
        return 0
    total, i, last_unit, n = 0, 0, 10 ** 4, len(s)
    while i < n:
        ch = s[i]
        if ch in KD0:
            if i == 0 or i == n - 1 or s[i + 1] in KD0 or s[i + 1] in KU:
                return None
            i += 1
            continue
        if ch in KU:
            if i != 0 or ch != "十":
                return None
            d = 1
        elif ch in KD:
            d = KD[ch]
            i += 1
            if i == n:
                return total + d
            ch = s[i]
            if ch not in KU:
                return None
        else:
            return None
        u = KU[ch]
        if u >= last_unit:
            return None
        total += d * u
        last_unit = u
        i += 1
    return total


def kan(s):
    """Printed article numbers: ASCII or full-width digits; a run of CJK digits alone (一〇二 = 102) read by
    position; otherwise the unit grammar with an optional 万 group (一万零五 = 10005, 一万二千 = 12000)."""
    s = s.translate(FW)
    if not s:
        return None
    if s.isdigit():
        return int(s) if s.isascii() else None
    if all(c in KD for c in s):
        return int("".join(str(KD[c]) for c in s)) if len(s) > 1 or s not in KD0 else None
    if s.count("万") > 1:
        return None
    if "万" in s:
        hi, lo = s.split("万")
        h = _below_wan(hi) if hi else None
        if not h:
            return None
        if lo and lo[0] in KD0:
            lo = lo[1:]
            if not lo or lo[0] in KU:
                return None
        l = _below_wan(lo)
        return None if l is None else h * 10000 + l
    v = _below_wan(s)
    return v if v else None


def roman(s):
    """Integer of a lower- or upper-case numeral of i v x l c (shared common/label_numbers)."""
    return roman_value(s, letters=ROMAN_SMALL)


# a heading line that cites its own section in reporter form ("# 1 Tex. Admin. Code § 3.11 - Title"): a
# number, up to five capitalised words, then the section sign and a dotted number closed by a dash or the
# line end. The designation is the section ("§ 3.11"), never the leading title number. Heading lines only.
CITED_SEC_HEAD = re.compile(r"\d+[A-Za-z]?\s+(?:[A-Z][A-Za-z.]*\s+){1,5}(§\s*(\d+[A-Za-z]?(?:\.\d+[A-Za-z]?)*))"
                            r"(?=\s+[-–—]\s|\s*$)")
# a heading line that opens with the section sign ("# § 1.1 Definitions.", "# § 1.0-1 ...", "# §§ 102.104-102.109
# [Reserved]"): read as the printed label of a provision whose address gave none (text_label only)
SIGN_HEAD = re.compile(r"§§?\s*(\d+[A-Za-z]?(?:\.\d+[A-Za-z]?)*)(?:[.\-–]\d+[A-Za-z]?|\([A-Za-z0-9]+\))*(?=\s|$)")


def _sec_core(g):
    """Key part of a dotted section number: parts as numbers; a letter after the last part is a suffix."""
    parts = [re.match(r"(\d+)([A-Za-z]?)$", x).groups() for x in g.split(".")]
    core = ".".join(str(int(n)) + (l.lower() if i < len(parts) - 1 else "") for i, (n, l) in enumerate(parts))
    return core + ("-" + parts[-1][1].lower() if parts[-1][1] else "")


def line_label(line: str):
    lead = LEAD.match(line).end()
    t = line[lead:]
    if not t.strip():
        return None
    if line.lstrip().startswith("#"):
        m = CITED_SEC_HEAD.match(t)
        if m:
            return ("sec:" + _sec_core(m.group(2)), m.group(1))
    for name, p in PATS:
        m = p.match(t)
        if not m:
            continue
        raw = m.group(0).rstrip()
        g = m.group(1)
        if name == "cjk":
            n = kan(g)
            if n is None:
                continue
            sub = kan(m.group(3)) if m.group(3) else None
            return ("art:%d" % n + ("-%d" % sub if sub is not None else ""), raw)
        if name == "cjkc":
            n = kan(g)
            return ("%s:%d" % (CONT[m.group(2)], n), raw) if n is not None else None
        if name == "es":
            return ("art:%d" % int(g) + ("-" + m.group(2).lower() if m.group(2) else ""), raw)
        if name == "tr":
            return ("art:%d" % int(g), raw)
        if name == "esord":
            return ("art:%d" % ORD.get(g.lower(), 0), raw)
        if name == "trans":
            gl = g.lower()
            n = roman(gl) if re.fullmatch("[ivxlc]+", gl) else (1 if gl[0] in "uú" else int(gl))
            return ("trans:%d" % n, raw)
        if name == "lvart":
            return ("art:%s" % g + (".%s" % m.group(2) if m.group(2) else ""), raw)
        if name in ("lvpunkts",):
            return ("pt:%d" % int(g), raw)
        if name == "lvann":
            return ("ann:%d" % int(g), raw)
        if name == "sec":
            # parts as numbers; a letter after the last part is a suffix ("-a", as for articles)
            parts = [re.match(r"(\d+)([A-Za-z]?)$", x).groups() for x in g.split(".")]
            core = ".".join(str(int(n)) + (l.lower() if i < len(parts) - 1 else "") for i, (n, l) in enumerate(parts))
            return ("sec:" + core + ("-" + parts[-1][1].lower() if parts[-1][1] else ""), raw)
        return ("pt:%s" % ".".join(str(int(x)) for x in g.split(".")), raw)
    return None


SEC_ANY = re.compile(r"(?:SECTION|Section|SEC\.|Sec\.)\s*(\d+)[A-Za-z]*\.")


def text_label(line: str):
    """The label a provision prints on its own first line, for a provision whose address gave none:
    line_label first, then 'SECTION n.' / 'Section n.' / 'SEC. n.' / 'Sec. n.' -> ('sec:n', raw) or None.
    Kept apart from line_label so the split of an act into provisions is unchanged."""
    lab = line_label(line)
    if lab:
        return lab
    t = line[LEAD.match(line).end():]
    m = SEC_ANY.match(t)
    if m:
        return ("sec:%d" % int(m.group(1)), m.group(0).rstrip())
    if line.lstrip().startswith("#"):
        m = SIGN_HEAD.match(t)
        if m:
            return ("sec:" + _sec_core(m.group(1)), m.group(0).rstrip())
    return None


CJK_POINT = re.compile(r"([一二三四五六七八九十百]+)、")


def point_label(line: str):
    """A numbered point printed as 一、 二、 (Taiwan 要點 and the like) -> ('pt:N', raw) or None. Kept apart
    from line_label: inside an article such lines are items, so only a caller that found no article
    designations reads them as provisions."""
    t = line[LEAD.match(line).end():]
    m = CJK_POINT.match(t)
    if not m:
        return None
    n = kan(m.group(1))
    return ("pt:%d" % n, m.group(0)) if n else None


def unit_of(key):
    return key.split(":", 1)[0] if key else None


def depth(key):
    return key.split(":", 1)[1].count(".") if key and ":" in key else 0
