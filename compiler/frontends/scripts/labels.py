"""Label grammars for collections in non-Latin scripts (family scripts/1, Rule 4 of the Decisions tab).

Two fields, never one: label_raw is the designation exactly as printed (or as the file name carries it);
the canonical step label is derived from it here. Each grammar id names one script and language
(jp-ja/1, kr-ko/1, ...); an owning adapter imports this module and names the grammar on its run.

Canonical form: NFC; decimal digits of any script and CJK numeral words become ASCII digits; a branch
number (Japanese no, Korean ui, Chinese zhi, Georgian superscript, Thai slash) is written with an
underscore; a hyphen or dot that is part of the printed number is kept; letters are lower case (in
scripts with case) and attached; Latin ordinal words are kept in full; local ordinal words are mapped
only through tables.py; letters of other scripts stay in their own script. Every character outside
[a-z0-9._-] is percent-escaped as UTF-8 octets, as in gb-clml/1. A designation that cannot be read
exactly gives None (unknown), never a guess."""
import re
import unicodedata
from typing import NamedTuple
from urllib.parse import unquote

from . import numerals, tables

FAMILY = "scripts/1"
KEEP = re.compile(r"[^a-z0-9._-]")
SUPMAP = {"\u2070": "0", "\u00b9": "1", "\u00b2": "2", "\u00b3": "3", "\u2074": "4", "\u2075": "5",
          "\u2076": "6", "\u2077": "7", "\u2078": "8", "\u2079": "9"}
SUP = "[" + "".join(SUPMAP) + "]"
BIDI = dict.fromkeys(map(ord, "\u200e\u200f\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069\u200b\ufeff"))


class Label(NamedTuple):
    kind: str          # node kind (one of the 31)
    step: str          # address step word
    label: str         # canonical step label (escaped)
    raw: str           # the printed designation, exactly as matched
    end: str = None    # canonical label of the range end (label_end), else None


def escape(s):
    """Lower-cased, NFC, escaped label from already-normalised characters."""
    s = unicodedata.normalize("NFC", s).lower()
    return KEEP.sub(lambda m: "".join("%%%02X" % b for b in m.group(0).encode("utf-8")), s)


def unescape(label):
    return unquote(label, encoding="utf-8", errors="strict")


def clean(s):
    """NFC, bidi controls and zero-width marks removed, NBSP and full-width space to space, trimmed."""
    s = unicodedata.normalize("NFC", s or "").translate(BIDI)
    return re.sub(r"[\u00a0\u3000\u2009\u202f\s]+", " ", s).strip()


def num(tok):
    """One number token (digits of any script, or CJK numeral word) -> ASCII digit string, or None."""
    v = numerals.number(tok)
    return None if v is None else str(v)


def _sup(s):
    return "".join(SUPMAP[c] for c in s)


# ---- grammar table ------------------------------------------------------------------------------
D = r"[0-9\uff10-\uff19\u0660-\u0669\u06f0-\u06f9\u0e50-\u0e59\u0966-\u096f\u09e6-\u09ef]+"
K = "[" + numerals.CJK_CHARS + "]+"
DK = "(?:" + D + "|" + K + ")"
END = r"(?=$|[\s.,:;()\[\]\uff08\uff09\u3001\u3002\u060c\u061b\u05be\-\u2013\u2014]|[^\w])"
GRAMMARS = {}



def _ord_word(w, table):
    w = clean(w)
    if table == "ar":
        return tables.AR_ORD.get(_ar_norm(w))
    if table == "dv":
        if not w.endswith(tables.DV_VANA):
            return None
        return tables.DV_NUM.get(w[: -len(tables.DV_VANA)])
    return None


def _ar_norm(s):
    """Arabic letter variants folded for table lookup only (never for the stored label)."""
    s = re.sub("[\u064b-\u0652\u0640]", "", s)
    return s.translate(str.maketrans("\u0623\u0625\u0622\u0649\u06a9\u06cc", "\u0627\u0627\u0627\u064a\u0643\u064a"))


def _bis(w):
    """Ordinal suffix word -> Latin ordinal word, or None."""
    w = clean(w)
    if w.lower() in tables.LATIN_ORD:
        return w.lower()
    if w in tables.TH_ORD:
        return tables.TH_ORD[w]
    if _ar_norm(w) in {_ar_norm(a) for a in tables.AR_BIS}:
        return "bis"
    return None


def gen(m, opt):
    """Build the canonical label from the named groups of a designation match. None when any part is
    not read exactly."""
    g = {k: v for k, v in m.groupdict().items() if v is not None}
    if opt.get("bare"):                 # an unnumbered unit (one per parent): empty label
        return ""
    if opt.get("date"):                 # a dated block with no number: the printed date, 2022-12-30
        return "%s-%02d-%02d" % (int(g["yr"]), int(g["mo"]), int(g["dy"]))
    if "era" in g:                      # Japanese era date and number: h11-160
        yr = "1" if g["yr"] == "\u5143" else num(g["yr"])
        n = num(g["n"])
        return None if yr is None or n is None else ERA[g["era"]] + yr + "-" + n
    if "w" in g:
        v = _ord_word(g["w"], opt.get("words"))
        if v is None:
            return None
        out = str(v)
    elif "r" in g:
        if not numerals.roman_ok(g["r"]):
            return None
        out = g["r"].lower()
    elif "l" in g:                      # a letter of the own script used as the number
        out = g["l"]
    else:
        out = num(g["n"])
        if out is None:
            return None
    if "d" in g:                        # printed dotted or hyphenated tail, kept
        parts = re.split(r"([.\-])", g["d"])
        for p in parts:
            if p in (".", "-"):
                out += p
            elif p:
                v = num(p)
                if v is None:
                    return None
                out += v
    if "s" in g:
        out += "_" + _sup(g["s"])
    if "b" in g:
        for tok in re.findall(DK, g["b"]):
            v = num(tok)
            if v is None:
                return None
            out += "_" + v
    if "x" in g:
        out += g["x"].lower()
    if "y" in g:                        # a letter of the own script attached to the number
        out += g["y"]
    if "o" in g:
        v = _bis(g["o"])
        if v is None:
            return None
        out += v
    return out


def rule(gid, kind, step, pattern, opt=None):
    GRAMMARS.setdefault(gid, []).append((kind, step, re.compile(pattern), opt or {}))


def _printed_prefix(text, match):
    """Map a cleaned prefix back to source boundaries. Count decomposed units so
    composition (including Hangul) and mark reordering need no guessed offsets."""
    if text.startswith(match):
        return match
    remaining = len(unicodedata.normalize("NFD", match))
    start = None
    space = False
    for i, char in enumerate(text):
        if ord(char) in BIDI:
            continue
        if char.isspace():
            if start is None or space:
                continue
            space = True
        else:
            if start is None:
                start = i
            space = False
        remaining -= len(unicodedata.normalize("NFD", char))
        if remaining <= 0:
            candidate = text[start:i + 1]
            return candidate if clean(candidate) == match else None
    return None


def parse(gid, text):
    """Read the designation at the start of text under grammar gid -> Label, or None (unknown)."""
    s = clean(text)
    for kind, step, rx, opt in GRAMMARS[gid]:
        m = rx.match(s)
        if not m:
            continue
        lab = gen(m, opt)
        if lab is None:
            return None
        end = None
        if m.groupdict().get("e") is not None:
            em = rx.match(clean(m.group("e")))
            if em is None:
                return None
            end = gen(em, opt)
            if end is None:
                return None
        raw = _printed_prefix(text, m.group(0).rstrip())
        if raw is None:
            return None
        return Label(kind, step, escape(lab) + (".." + escape(end) if end else ""), raw,
                     escape(end) if end else None)
    return None


def canon(gid, raw):
    """Printed designation -> canonical step label, or None."""
    r = parse(gid, raw)
    return None if r is None else r.label


# Raw replay: a designation whose rule needs the following words (dv "27. " before Thaana text) or
# that is read from a body line (bn lead "৪১৷") is replayed here on the isolated printed raw, matched
# whole. Used only by roundtrip_ok; parse() and heading detection are unchanged.
RAW = {
    "dv-Thaa/1": [re.compile(r"(?P<n>\d+)\.")],
    "bn-Beng/1": [re.compile("(?:\\[\\^\\d+\\])?\\[?\\s*(?P<n>[\u09e6-\u09ef]+)(?P<y>[\u0995-\u09b9])?\\s*[\u09f7\u0964]")],
}


def canon_raw(gid, raw):
    """Label of an isolated printed raw: canon() first, then the whole-match raw readers."""
    lab = canon(gid, raw)
    if lab is not None:
        return lab
    s = clean(raw)
    for rx in RAW.get(gid, ()):
        m = rx.fullmatch(s)
        if m:
            n = num(m.group("n"))
            if n is None:
                return None
            y = m.groupdict().get("y")
            return n + (escape(y) if y else "")
    return None


def roundtrip_ok(gid, raw, label):
    """The label is what the printed designation reads as (canon, or the raw replay of a designation
    read in context), and its escapes decode to characters that need exactly those escapes again
    (escapes are never escaped twice)."""
    try:
        return label is not None and canon_raw(gid, raw) == label and escape(unescape(label)) == label
    except UnicodeDecodeError:
        return False


def render(steps):
    """steps: [(word, label, counted)] -> address fragment (as gb-clml/1)."""
    out = []
    for word, label, counted in steps:
        out.append(word if label in (None, "") else "%s:%s%s" % (word, "_" if counted else "", label))
    return "/".join(out)


def to_ascii_digits(t):
    return numerals.to_ascii(t)


def sort_key(label):
    """Family comparison for ranges and order checks: numbers compare as numbers (18za after 18z,
    10 after 9), so string order is never used."""
    toks = re.findall(r"\d+|[^\d._-]+|[._-]", unescape(label.split("..")[0]))
    # a digit run compares by its length without leading zeros, then by its digits: numeric order
    # with no int() conversion, so a run of any length is safe
    return tuple((0, len(t.lstrip("0")), to_ascii_digits(t.lstrip("0"))) if t.isdigit() else (1, t) for t in toks)


# ---- the grammars (BCP 47 language-script tag / version) ------------------------------------------
N = r"(?P<n>" + DK + r")"
N9 = r"(?P<n>\d+)"
BR = lambda w: r"(?P<b>(?:" + w + DK + r")+)?"
TAIL = r"(?P<d>(?:[.\-]\d+)+)?"
LAT = r"(?P<x>[a-zA-Z]{1,2})?"
LATORD = r"(?:\s*(?P<o>" + "|".join(sorted(tables.LATIN_ORD, key=len, reverse=True)) + r"))?"
ROM = r"(?P<r>[IVXLCDM]+|[ivxlcdm]+)"


def _words(gid, word, kind, step, body, opt=None):
    rule(gid, kind, step, r"(?:" + word + r")\s*" + body + END, opt)


# Japanese: 第八百十七条の十 -> art:817_10; 第二章の二 -> chp:2_2; 別表第一 -> sch:1; 附則 -> suppl
for _w, _k, _s in (("[\u6761\u689d]", "provision", "art"), ("\u7de8", "division", "pt"), ("\u7ae0", "division", "chp"),
                   ("\u7bc0", "division", "sec"), ("\u6b3e", "division", "subsec"), ("\u76ee", "division", "div")):
    rule("ja-Jpan/1", _k, _s, r"\u7b2c\s*" + N + r"\s*" + _w + BR(r"\s*[\u306e\u30ce]\s*")
         + r"(?:\s*(?:\u304b\u3089|\u4e43\u81f3)\s*(?P<e>\u7b2c\s*"
         + DK + r"\s*" + _w + r"(?:\s*[\u306e\u30ce]\s*" + DK + r")*)(?:\u307e\u3067)?)?")
rule("ja-Jpan/1", "annex", "sch", r"\u5225\u8868(?:\u7b2c)?" + N + BR("\u306e") + r"(?![\u4e00-\u9fff])")
rule("ja-Jpan/1", "paragraph", "par", r"(?P<n>[\u2460-\u2473])")

# Korean: 제1조의2 -> art:1_2; 제3장 chp; 제2절 sec; 제1관 subsec; 제1편 pt; ① par:1; 별표 1 sch:1
for _w, _k, _s in (("\uc870", "provision", "art"), ("\ud3b8", "division", "pt"), ("\uc7a5", "division", "chp"),
                   ("\uc808", "division", "sec"), ("\uad00", "division", "subsec")):
    rule("ko-Kore/1", _k, _s, r"\uc81c\s*" + N9 + r"\s*" + _w + BR("\uc758") + r"(?![\uac00-\ud7a3])")
rule("ko-Kore/1", "annex", "sch", r"\ubcc4\ud45c\s*" + N9 + BR("\uc758") + END)
rule("ko-Kore/1", "paragraph", "par", r"(?P<n>[\u2460-\u2473])")

# Chinese (both scripts): 第二十三条 art:23; 第十条之一 art:10_1; 第 15-1 條 art:15-1 (printed tail kept); 第N章 chp; 第N节 sec; 第N编 pt; 附件N ann
for _g in ("zh-Hans/1", "zh-Hant/1"):
    for _w, _k, _s in (("[\u6761\u689d]", "provision", "art"), ("[\u7f16\u7de8]", "division", "pt"),
                       ("\u7ae0", "division", "chp"), ("[\u8282\u7bc0]", "division", "sec"),
                       ("\u6b3e", "division", "subsec")):
        rule(_g, _k, _s, r"\u7b2c\s*" + N + TAIL + r"\s*" + _w + BR("\u4e4b") + r"(?=$|[\s\u3000\uff08(\u3001\u3002\uff1a:])")
    rule(_g, "annex", "ann", r"\u9644[\u4ef6\u8868]\s*" + N + END)

# Portuguese headings in a Traditional-Chinese collection (Macao): Artigo 7.\u00ba art:7; CAP\u00cdTULO IV chp:4
_words("zh-Hant/1", "Artigo|ARTIGO", "provision", "art", N9 + TAIL)
for _w, _s in (("CAP\u00cdTULO|Cap\u00edtulo", "chp"), ("SEC\u00c7\u00c3O|Sec\u00e7\u00e3o", "sec"), ("T\u00cdTULO|T\u00edtulo", "pt")):
    _words("zh-Hant/1", _w, "division", _s, ROM)
    _words("zh-Hant/1", _w, "division", _s, N9)

# Greek: Άρθρο 103 art:103; Άρθρο 5Α art:5α (own-script letter kept; after a space only at line end,
# so Άρθρο 22 Μη διακριτική / Άρθρο 4 Η επιτροπή stay art:22 / art:4); Κεφάλαιο Α chp (letter kept)
_words("el-Grek/1", "\u0386\u03c1\u03b8\u03c1\u03bf(?:\u03bd)?|\u03ac\u03c1\u03b8\u03c1\u03bf(?:\u03bd)?|\u0391\u03a1\u0398\u03a1\u039f|A\u03a1\u0398\u03a1[\u039fO]|\u0391\u03a1\u0398\u03a1O",
       "provision", "art", N9 + r"(?:(?:(?<=\d)|\s(?=[\u0391-\u03a9\u03b1-\u03c9]{1,2}\s*$))(?P<y>[\u0391-\u03a9\u03b1-\u03c9]{1,2}(?![\u0370-\u03ff])))?" + LATORD)
_words("el-Grek/1", "\u039a\u03b5\u03c6\u03ac\u03bb\u03b1\u03b9\u03bf|\u039a\u0395\u03a6\u0391\u039b\u0391\u0399\u039f",
       "division", "chp", r"(?:" + N9 + r"|(?P<l>[\u0391-\u03a9]{1,2})\u0384?)")

# Arabic: مادة 12 / المادة (12) art:12; مادة 5 مكرر art:5bis; المادة الأولى art:1 (ordinal word);
# الفصل N / الفصل الثاني chp; الباب N pt
AR_L = "[\u0621-\u064a\u064b-\u0652]"
AR_W = r"(?P<w>\u0627\u0644" + AR_L + r"+(?:\s+(?:\u0639\u0634\u0631\u0629?|\u0648\u0627\u0644" + AR_L + r"+))?)"
AR_O = r"(?:\s*(?P<o>\u0645\u0643\u0631\u0631[\u0627\u0629\u064b]*))?"
_words("ar-Arab/1", "(?:\u0627\u0644)?\u0645\u0627\u062f\u0629", "provision", "art", r"\(?" + N9 + r"\)?" + TAIL + AR_O)
_words("ar-Arab/1", "(?:\u0627\u0644)?\u0645\u0627\u062f\u0629", "provision", "art", AR_W + AR_O, {"words": "ar"})
for _w, _k, _s in (("(?:\u0627\u0644)?\u0641\u0635\u0644", "division", "chp"), ("(?:\u0627\u0644)?\u0628\u0627\u0628", "division", "pt")):
    _words("ar-Arab/1", _w, _k, _s, N9)
    _words("ar-Arab/1", _w, _k, _s, AR_W, {"words": "ar"})

# Arabic-group collection printed in French: Art. 1 art:1
_words("ar-Arab/1", r"Art\.|ART\.|Article|ARTICLE|Art", "provision", "art", N9 + TAIL)

# Persian: ماده ۱۲ art:12; ماده ۱۲ مکرر art:12bis; تبصره ۱ note:1; فصل N chp; باب N pt
FA_O = r"(?:\s*(?P<o>\u0645[\u06a9\u0643]\u0631\u0631))?"
_words("fa-Arab/1", "\u0645\u0627\u062f\u0647", "provision", "art", N9 + TAIL + FA_O)
_words("fa-Arab/1", "\u062a\u0628\u0635\u0631\u0647", "note", "note", N9)
_words("fa-Arab/1", "\u0641\u0635\u0644", "division", "chp", N9)
_words("fa-Arab/1", "\u0628\u0627\u0628", "division", "pt", N9)

# Hebrew: סעיף 5א sec:5א (letter kept, escaped); פרק 3 / פרק ג׳ chp; תוספת 2 sch
HE_L = "[\u05d0-\u05ea]"
_words("he-Hebr/1", "\u05e1\u05e2\u05d9\u05e3", "provision", "sec", N9 + r"(?P<y>" + HE_L + r"{1,2})?")
_words("he-Hebr/1", "\u05e4\u05e8\u05e7", "division", "chp", r"(?:" + N9 + r"|(?P<l>" + HE_L + r"{1,2})[\u05f3\u0027]?)")
_words("he-Hebr/1", "\u05ea\u05d5\u05e1\u05e4\u05ea", "annex", "sch", N9)

# Armenian: Հոդված 12.1 art:12.1; Հոդված 7¹ art:7_1 (superscript); Հավելված 17.83 ann:17.83; Գլուխ 3 chp; Բաժին 2 pt; Հավելված 1 ann
_words("hy-Armn/1", "\u0540\u0578\u0564\u057e\u0561\u056e|\u0540\u0548\u0534\u054e\u0531\u053e", "provision", "art", N9 + TAIL + r"(?P<s>" + SUP + r"+)?")
_words("hy-Armn/1", "\u0533\u056c\u0578\u0582\u056d|\u0533\u053c\u0548\u0552\u053d", "division", "chp", N9)
_words("hy-Armn/1", "\u0532\u0561\u056a\u056b\u0576|\u0532\u0531\u053a\u053b\u0546", "division", "pt", N9)
_words("hy-Armn/1", "\u0540\u0561\u057e\u0565\u056c\u057e\u0561\u056e", "annex", "ann", N9 + TAIL)

# Georgian: მუხლი 21² art:21_2 (superscript branch); თავი IV chp:iv
_words("ka-Geor/1", "\u10db\u10e3\u10ee\u10da\u10d8", "provision", "art", N9 + r"(?P<s>" + SUP + r"+)?")
_words("ka-Geor/1", "\u10d7\u10d0\u10d5\u10d8", "division", "chp", ROM)
_words("ka-Geor/1", "\u10d7\u10d0\u10d5\u10d8", "division", "chp", N9)

# Cyrillic: Статья 225.2 art:225.2; Члан 12а art:12а (letter kept); Статья 5¹ art:5_1;
# 1-бап (kk) / 1-берене (ky) art:1; Моддаи 3 (tg) art:3; Глава N|Roman chp; Раздел/Розділ/Дел pt; § N par
CY_L = r"(?:(?P<y>[\u0430-\u044f\u0456\u0457\u0454\u0491\u0458])(?![\u0400-\u04ff]))?"
CY_ART = ("\u0421\u0442\u0430\u0442\u044c\u044f|\u0421\u0422\u0410\u0422\u042c\u042f|\u0421\u0442\u0430\u0442\u0442\u044f|"
          "\u0427\u043b\u0430\u043d|\u0427\u041b\u0410\u041d|\u0427\u043b\u0435\u043d|\u0427\u041b\u0415\u041d|"
          "\u0427\u043b\\.|\u041c\u043e\u0434\u0434\u0430\u0438")
CY_CHP = "\u0413\u043b\u0430\u0432\u0430|\u0413\u041b\u0410\u0412\u0410"
CY_PT = ("\u0420\u0430\u0437\u0434\u0435\u043b|\u0420\u0410\u0417\u0414\u0415\u041b|\u0420\u043e\u0437\u0434\u0456\u043b|"
         "\u0420\u041e\u0417\u0414\u0406\u041b|\u0414\u0435\u043b|\u0414\u0415\u041b")
for _g in ("ru-Cyrl/1", "uk-Cyrl/1", "kk-Cyrl/1", "sr-Cyrl/1", "bg-Cyrl/1", "mk-Cyrl/1", "ky-Cyrl/1", "tg-Cyrl/1"):
    _words(_g, CY_ART, "provision", "art", N9 + r"(?P<s>" + SUP + r"+)?" + TAIL + CY_L)
    rule(_g, "provision", "art", N9 + r"\s*-\s*(?:\u0431\u0430\u043f|\u0431\u0435\u0440\u0435\u043d\u0435)" + END)
    _words(_g, CY_CHP, "division", "chp", ROM)
    _words(_g, CY_CHP, "division", "chp", N9)
    _words(_g, CY_PT, "division", "pt", ROM)
    _words(_g, CY_PT, "division", "pt", N9)
    _words(_g, "\u00a7", "provision", "par", N9)
# Montenegrin/Serbian in Latin letters inside a Cyrillic-group collection: Član 77 art:77
_words("sr-Cyrl/1", "\u010clan|\u010cLAN|Clan|CLAN", "provision", "art", N9 + TAIL)

# Thai: มาตรา ๙๐/๑๔ ทวิ sec:90_14bis; มาตรา ๔ ฉ sec:4sexies; ภาค pt; หมวด chp; ส่วนที่ sec... (ส่วน is "div")
TH_O = r"(?:\s*(?P<o>" + "|".join(sorted(tables.TH_ORD, key=len, reverse=True)) + r"))?"
_words("th-Thai/1", "\u0e21\u0e32\u0e15\u0e23\u0e32", "provision", "sec", N + BR("/") + TH_O)
_words("th-Thai/1", "\u0e20\u0e32\u0e04(?:\u0e17\u0e35\u0e48)?", "division", "pt", N)
_words("th-Thai/1", "\u0e2b\u0e21\u0e27\u0e14(?:\u0e17\u0e35\u0e48)?", "division", "chp", N)
_words("th-Thai/1", "\u0e2a\u0e48\u0e27\u0e19(?:\u0e17\u0e35\u0e48)?", "division", "div", N)

# Dhivehi (Thaana): <ordinal>ވަނަ ބާބު chp; <ordinal>ވަނަ ބައި pt; (ހ) item:ހ (letter kept, escaped)
DV_W = r"(?P<w>[\u0780-\u07b1]+" + tables.DV_VANA + r")\s*"
rule("dv-Thaa/1", "division", "chp", DV_W + "\u0784\u07a7\u0784\u07aa" + END, {"words": "dv"})
rule("dv-Thaa/1", "division", "pt", DV_W + "\u0784\u07a6\u0787\u07a8" + END, {"words": "dv"})
# opposed brackets only: "(ހ)" or the mirrored right-to-left publisher order ")ހ("; "(ހ(" and ")ހ)" are not read
rule("dv-Thaa/1", "point", "item", r"(?=\(.\)|\).\()[()](?P<l>[" + tables.DV_LETTERS + r"])[()]")

# ---- additions (cycle 3): gaps seen in the read-rate measurement ----------------------------------
# Step words added: bk (book), suppl (supplementary provisions; Japan "suppl:r4-68" as in the Decisions
# tab), amdt (constitutional amendment), form, fig, subchp (numbered section of a chapter, "§ N").
ERA = {"\u660e\u6cbb": "m", "\u5927\u6b63": "t", "\u662d\u548c": "s", "\u5e73\u6210": "h", "\u4ee4\u548c": "r"}
_ERA = "(?P<era>" + "|".join(ERA) + ")"

# Hebrew: פסקה (1) / פסקה 1 par:1
_words("he-Hebr/1", "\u05e4\u05e1\u05e7\u05d4", "paragraph", "par", r"\(?" + N9 + r"\)?")

# Armenian letter-spaced capitals (Գ Լ ՈՒ Խ 4 chp:4; Բ Ա Ժ Ի Ն 8 pt:8), as printed in armenia-law headings
for _w, _s in (("\u0533 \u053c \u0548\u0552 \u053d", "chp"), ("\u0532 \u0531 \u053a \u053b \u0546", "pt")):
    _words("hy-Armn/1", _w, "division", _s, N9)
    _words("hy-Armn/1", _w, "division", _s, ROM)
# Armenian: ՀԱՏՎԱԾ II / Հատված 2 pt; § 1.2 subchp:1.2
for _w in ("\u0540\u0531\u054f\u054e\u0531\u053e", "\u0540\u0561\u057f\u057e\u0561\u056e"):
    _words("hy-Armn/1", _w, "division", "pt", ROM)
    _words("hy-Armn/1", _w, "division", "pt", N9)
_words("hy-Armn/1", "\u00a7", "division", "subchp", N9 + TAIL)

# Thai: บรรพ ๑ bk:1; ๔. item:4 and (๔) item:4 (Thai digits only, at the start of the line)
_words("th-Thai/1", "\u0e1a\u0e23\u0e23\u0e1e", "division", "bk", N)
rule("th-Thai/1", "point", "item", r"(?P<n>[\u0e50-\u0e59]+)\.(?=\s)")
rule("th-Thai/1", "point", "item", r"\((?P<n>[\u0e50-\u0e59]+)\)")

# Bulgarian: Част първа is not read (ordinal word, no table yet); Част 2 / ЧАСТ II pt
for _w in ("\u0427\u0430\u0441\u0442", "\u0427\u0410\u0421\u0422"):
    _words("bg-Cyrl/1", _w, "division", "pt", ROM)
    _words("bg-Cyrl/1", _w, "division", "pt", N9)

# Macedonian: Амандман XXXVI amdt:xxxvi
_words("mk-Cyrl/1", "\u0410\u043c\u0430\u043d\u0434\u043c\u0430\u043d|\u0410\u041c\u0410\u041d\u0414\u041c\u0410\u041d",
       "provision", "amdt", ROM)

# Russian and Ukrainian, lower case at the start of a line: статья 5 / стаття 5 art:5
for _g, _w in (("ru-Cyrl/1", "\u0441\u0442\u0430\u0442\u044c\u044f"), ("uk-Cyrl/1", "\u0441\u0442\u0430\u0442\u0442\u044f")):
    _words(_g, _w, "provision", "art", N9 + r"(?P<s>" + SUP + r"+)?" + TAIL + CY_L)

# Korean: 부칙 <법률 제12345호, 2014. 1. 1.> suppl:12345; a bare 부칙 line suppl (unnumbered)
rule("ko-Kore/1", "carried", "suppl", r"\ubd80\s*\uce59\s*[<\uff1c\u3008][^>\uff1e\u3009]*?\uc81c\s*(?P<n>\d+)\s*\ud638[^>\uff1e\u3009]*[>\uff1e\u3009]")
# 부 칙 (2009. 12. 28. 조례 제1034호) / 부 칙 (조례 제2406호, 2026. 6. 29.): the dated form in round brackets, suppl:1034
rule("ko-Kore/1", "carried", "suppl", r"\ubd80\s*\uce59\s*[(\uff08][^)\uff09\uc81c]*\uc81c\s*(?P<n>\d+)\s*\ud638[^)\uff09]*[)\uff09]")
# 부 칙 (일부개정 2011. 3. 16.조례356): the number after 조례 with no 제 or 호, suppl:356
rule("ko-Kore/1", "carried", "suppl", r"\ubd80\s*\uce59\s*[(\uff08][^)\uff09]*?\uc870\ub840\s*(?P<n>\d+)\s*[)\uff09]")
# 부 칙 (조례 2022. 12. 30.): a dated block with no number, suppl:2022-12-30
rule("ko-Kore/1", "carried", "suppl", r"\ubd80\s*\uce59\s*[(\uff08]\s*(?:\uc870\ub840\s*)?(?P<yr>\d{4})\.\s*(?P<mo>\d{1,2})\.\s*"
     r"(?P<dy>\d{1,2})\.?\s*[)\uff09]", {"date": True})
# Further printed forms of the block heading (B1.3 KO): 부 칙 (2023. 6. 2. ... 제정 제2226호) where a word with 제
# comes before the number; 부 칙 <2000. 10. 16. 조례1487> / <2021. 8. 17. 조례 2567> with no 제 or 호;
# 부 칙 <2000. 11. 21.> / <개정 2022. 12. 20.> dated in angle brackets with no number.
rule("ko-Kore/1", "carried", "suppl", r"\ubd80\s*\uce59\s*[(\uff08<\uff1c\u3008][^)\uff09>\uff1e\u3009]*?\uc81c\s*(?P<n>\d+)\s*\ud638[^)\uff09>\uff1e\u3009]*[)\uff09>\uff1e\u3009]")
rule("ko-Kore/1", "carried", "suppl", r"\ubd80\s*\uce59\s*[(\uff08<\uff1c\u3008][^)\uff09>\uff1e\u3009]*?\uc870\ub840\s*(?P<n>\d+)(?:\s*\ud638)?[^)\uff09>\uff1e\u3009\d]*[)\uff09>\uff1e\u3009]")
rule("ko-Kore/1", "carried", "suppl", r"\ubd80\s*\uce59\s*[(\uff08<\uff1c\u3008]\s*(?:[\uac00-\ud7a3]+\s*)?(?P<yr>\d{4})\.\s*(?P<mo>\d{1,2})\.\s*"
     r"(?P<dy>\d{1,2})\.?\s*[)\uff09>\uff1e\u3009]", {"date": True})
# Block headings with a bracketed title before the numbered group, a number with 호 but no 제, the
# printed misspelling 재 for 제, or a date in square brackets (B1 sample i569/570/592/619):
# 부 칙 <title>(2008. 1. 4. 조례 제693호) suppl:693; 부 칙 (title) <제2098호, 2024. 7. 10.> suppl:2098;
# 부 칙 <조례 2336호, 2026. 11. 24.> suppl:2336; 부 칙 <조례 재805호, 2015. 12. 7.> suppl:805;
# 부 칙 [2023. 12. 20.] suppl:2023-12-20
_KO_O, _KO_C = "(\uff08<\uff1c\u3008\\[", ")\uff09>\uff1e\u3009\\]"
rule("ko-Kore/1", "carried", "suppl", r"\ubd80\s*\uce59\s*(?:[" + _KO_O + r"][^" + _KO_C + r"]*[" + _KO_C + r"]\s*)*?[" + _KO_O
     + r"][^" + _KO_C + r"]*?(?:[\uc81c\uc7ac]\s*)?(?P<n>\d+)\s*\ud638[^" + _KO_C + r"]*[" + _KO_C + r"]")
rule("ko-Kore/1", "carried", "suppl", r"\ubd80\s*\uce59\s*\[\s*(?P<yr>\d{4})\.\s*(?P<mo>\d{1,2})\.\s*(?P<dy>\d{1,2})\.?\s*\]",
     {"date": True})
# Dated blocks with the date parts joined by a middle dot (부 칙 (2003·01·15) suppl:2003-01-15) or a
# two-digit year as printed (부 칙 < 96. 11. 26.> suppl:96-11-26; the century is not printed, so not added)
_KO_SEP = r"\s*[.\u00b7\u318d\u30fb]\s*"
rule("ko-Kore/1", "carried", "suppl", r"\ubd80\s*\uce59\s*[(\uff08<\uff1c\u3008\[]\s*(?P<yr>\d{4}|\d{2})" + _KO_SEP + r"(?P<mo>\d{1,2})"
     + _KO_SEP + r"(?P<dy>\d{1,2})\.?\s*[)\uff09>\uff1e\u3009\]]", {"date": True})
rule("ko-Kore/1", "carried", "suppl", r"\ubd80\s*\uce59\s*$", {"bare": True})

# Japanese: 附則（平成一一年一二月二二日法律第一六〇号）抄 suppl:h11-160; 附則 / 附則 抄 suppl (unnumbered);
# 附則別表第一 sch:1 (the adapter nests it under the suppl); 様式第三 form:3; 別図第二 / 別図2 / 図2 fig:2
rule("ja-Jpan/1", "carried", "suppl", r"\u9644\s*\u5247\s*[\uff08(]\s*" + _ERA + r"(?P<yr>" + DK + r"|\u5143)\u5e74[^\uff09)]*?\u7b2c(?P<n>"
     + DK + r")\u53f7\s*[\uff09)]")
rule("ja-Jpan/1", "carried", "suppl", r"\u9644\s*\u5247(?:\s*\u6284)?\s*$", {"bare": True})
rule("ja-Jpan/1", "annex", "sch", r"\u9644\u5247\u5225\u8868(?:\u7b2c)?" + N + BR("\u306e") + r"(?![\u4e00-\u9fff])")
rule("ja-Jpan/1", "annex", "form", r"\u69d8\u5f0f(?:\u7b2c)?" + N + BR("\u306e") + r"(?![\u4e00-\u9fff])")
rule("ja-Jpan/1", "figure", "fig", r"(?:\u5225)?\u56f3(?:\u7b2c)?" + N + BR("\u306e") + r"(?![\u4e00-\u9fff])")

# Dhivehi: މާއްދާ 27 art:27; a numbered heading "27. <Thaana>" art:27
_words("dv-Thaa/1", "\u0789\u07a7\u0787\u07b0\u078b\u07a7", "provision", "art", N9)
rule("dv-Thaa/1", "provision", "art", r"(?P<n>\d+)\.\s+(?=[\u0780-\u07b1])")

# ---- cycle 12: Myanmar, Lao, Khmer, Devanagari (ne, hi), Bengali, Mongolian, Ethiopic ------------
# Number words of these scripts are read exactly by _num_word (tables LO_*, MN_*, ET_*); anything
# that does not compose exactly is unknown (None), never guessed.
def _lo_int(w):
    for a, b in tables.LO_FOLD:
        w = w.replace(a, b)
    toks = re.findall("|".join(sorted(list(tables.LO_UNITS) + [tables.LO_TEN, tables.LO_TWENTY, tables.LO_HUNDRED,
                                                              tables.LO_ONE_AFTER_TEN], key=len, reverse=True)), w)
    if "".join(toks) != w or not toks:
        return None
    v, i = 0, 0
    if len(toks) >= 2 and toks[1] == tables.LO_HUNDRED and toks[0] in tables.LO_UNITS:
        v, i = 100 * tables.LO_UNITS[toks[0]], 2
    elif toks[0] == tables.LO_HUNDRED:
        v, i = 100, 1
    rest = toks[i:]
    if not rest:
        return v or None
    tens, j = 0, 0
    if rest[0] == tables.LO_TWENTY:
        tens, j = 20, 1
    elif rest[0] == tables.LO_TEN:
        tens, j = 10, 1
    elif len(rest) >= 2 and rest[0] in tables.LO_UNITS and rest[1] == tables.LO_TEN and rest[0] not in ("\u0edc\u0eb6\u0ec8\u0e87", "\u0eaa\u0ead\u0e87"):
        tens, j = 10 * tables.LO_UNITS[rest[0]], 2          # 30..90 (20 is always \u0e8a\u0eb2\u0ea7; 10 is a bare \u0eaa\u0eb4\u0e9a)
    rest = rest[j:]
    if len(rest) > 1:
        return None
    if rest:
        t = rest[0]
        if t == tables.LO_ONE_AFTER_TEN:
            if not tens:
                return None
            unit = 1
        elif t in tables.LO_UNITS and t != "\u0edc\u0eb6\u0ec8\u0e87":
            unit = tables.LO_UNITS[t]
        elif t == "\u0edc\u0eb6\u0ec8\u0e87" and not tens and not v:
            unit = 1
        else:
            return None
    else:
        unit = 0
    return v + tens + unit or None


def _mn_int(w):
    p = clean(w).upper().split(" ")
    if len(p) == 1:
        return tables.MN_ORD.get(p[0])
    if len(p) == 2 and p[0] in tables.MN_TENS and p[1] in tables.MN_ORD and tables.MN_ORD[p[1]] < 10:
        return tables.MN_TENS[p[0]] + tables.MN_ORD[p[1]]
    return None


def _et_int(w):
    v, last = 0, 0
    for i, ch in enumerate(w):
        if ch == tables.ET_HUNDRED:
            if v or i:                       # only a leading \u137b (100..199) is read
                return None
            v, last = 100, 3
        elif ch in tables.ET_TENS:
            if last in (1, 2):
                return None
            v, last = v + tables.ET_TENS[ch], 2
        elif ch in tables.ET_UNITS:
            if last == 1:
                return None
            v, last = v + tables.ET_UNITS[ch], 1
        else:
            return None
    return v or None


_NUM_WORDS = {"lo": _lo_int, "mn": _mn_int, "et": _et_int}
_ord_word_base = _ord_word


def _ord_word(w, table):                       # noqa: F811 (extends the table readers above)
    f = _NUM_WORDS.get(table)
    return f(w) if f else _ord_word_base(w, table)


D = r"[0-9\uff10-\uff19\u0660-\u0669\u06f0-\u06f9\u0e50-\u0e59\u0966-\u096f\u09e6-\u09ef\u1040-\u1049\u0ed0-\u0ed9\u17e0-\u17e9]+"
DK = "(?:" + D + "|" + K + ")"
N = r"(?P<n>" + DK + r")"
END_LO = r"(?=$|[\s.,:;()\[\]\-\u2013\u2014]|[^\w]|[\u0e80-\u0eff])"   # Lao: a heading may run on into the title
END_KM = r"(?=$|[\s.,:;()\[\]\-\u2013\u2014]|[^\w]|[\u1780-\u17b3])"   # Khmer: likewise
SUP_O = r"(?P<s>" + SUP + r"+)?"


def _wordsx(gid, word, kind, step, body, end, opt=None):
    rule(gid, kind, step, r"(?:" + word + r")\s*" + body + end, opt)


# Myanmar: \u1015\u102f\u1012\u103a\u1019 \u1042\u1048 sec:28; \u1015\u102f\u1012\u103a\u1019\u1001\u103d\u1032 (\u1000) subsec:\u1000; \u1021\u1001\u1014\u103a\u1038 (\u1043) chp:3; \u1021\u1015\u102d\u102f\u1004\u103a\u1038 (\u1042) pt:2. \u101d (a letter)
# printed for the digit zero is not folded: such a number is unknown.
_words("my-Mymr/1", "\u1015\u102f\u1012\u103a\u1019(?!\u1001\u103d\u1032)", "provision", "sec", N)
_words("my-Mymr/1", "\u1015\u102f\u1012\u103a\u1019\u1001\u103d\u1032", "provision", "subsec", r"\((?P<l>[\u1000-\u1021])\)")
_words("my-Mymr/1", "\u1021\u1001\u1014\u103a\u1038", "division", "chp", r"\(?" + N + r"\)?")
_words("my-Mymr/1", "\u1021\u1015\u102d\u102f\u1004\u103a\u1038", "division", "pt", r"\(?" + N + r"\)?")

# Lao: \u0ea1\u0eb2\u0e94\u0e95\u0eb2 9. / \u0ea1\u0eb2\u0e94\u0e95\u0eb231. / \u0ea1\u0eb2\u0e94\u0e95\u0eb2 5 (\u0ec3\u0edd\u0ec8) art:5 (the status tail is not part of the label);
# \u0ea1\u0eb2\u0e94\u0e95\u0eb2\u0e8a\u0eb2\u0ea7\u0eaa\u0eb5\u0ec8 art:24 (number words, exact); \u0edd\u0ea7\u0e94\u0e97\u0eb5 1 / \u0edd\u0ea7\u0e94\u0e97\u0eb5 VII chp; \u0e9e\u0eb2\u0e81\u0e97\u0eb5 V pt (\u0e97\u0eb5 required).
LO_TOK = "|".join(sorted(list(tables.LO_UNITS) + ["\u0eab\u0e99\u0eb6\u0ec8\u0e87", tables.LO_TEN, tables.LO_TWENTY,
                                                  tables.LO_HUNDRED, tables.LO_ONE_AFTER_TEN], key=len, reverse=True))
LO_W = r"(?P<w>(?:" + LO_TOK + r")+)"
_wordsx("lo-Laoo/1", "\u0ea1\u0eb2\u0e94\u0e95\u0eb2", "provision", "art", N, END_LO)
# A number word must be followed by a space or punctuation: glued to the title it is unknown,
# since a title word may begin with a number word (\u0eaa\u0eb2\u0ea1\u0eb2\u0e94).
END_LOW = r"(?=$|[\s.,:;()\[\]\-\u2013\u2014])"
_wordsx("lo-Laoo/1", "\u0ea1\u0eb2\u0e94\u0e95\u0eb2", "provision", "art", LO_W, END_LOW, {"words": "lo"})
for _w, _s in (("(?:\u0edd|\u0eab\u0ea1)\u0ea7\u0e94\u0e97\u0eb5", "chp"), ("\u0e9e\u0eb2\u0e81\u0e97\u0eb5", "pt")):
    _wordsx("lo-Laoo/1", _w, "division", _s, N, END_LO)
    _wordsx("lo-Laoo/1", _w, "division", _s, ROM, END_LO)

# Khmer: \u1798\u17b6\u178f\u17d2\u179a\u17b6 \u17e4\u17e4. / \u1798\u17b6\u178f\u17d2\u179a\u17b6 \u17e3\u17e7\u17e3.- title art:373 (a following old number is not read); \u1787\u17c6\u1796\u17bc\u1780\u1791\u17b8 \u17e4 chp;
# \u1795\u17d2\u1793\u17c2\u1780\u1791\u17b8 \u17e5 div (as Thai \u0e2a\u0e48\u0e27\u0e19); \u1782\u1793\u17d2\u1790\u17b8 \u17e2 bk. The misprint \u1787\u17c6\u1796\u17bc\u1780\u1791\u17c6 stays unread.
_wordsx("km-Khmr/1", "\u1798\u17b6\u178f\u17d2\u179a\u17b6", "provision", "art", N, END_KM)
_wordsx("km-Khmr/1", "\u1787\u17c6\u1796\u17bc\u1780(?:\u1791\u17b8)?", "division", "chp", N, END_KM)
_wordsx("km-Khmr/1", "\u1787\u17c6\u1796\u17bc\u1780(?:\u1791\u17b8)?", "division", "chp", ROM, END_KM)
_wordsx("km-Khmr/1", "\u1795\u17d2\u1793\u17c2\u1780(?:\u1791\u17b8)?", "division", "div", N, END_KM)
_wordsx("km-Khmr/1", "\u1782\u1793\u17d2\u1790\u17b8(?:\u1791\u17b8)?", "division", "bk", N, END_KM)

# Devanagari. Nepali: \u0926\u092b\u093e \u0967\u0966\u0915. sec:10\u0915 (letter kept); \u0927\u093e\u0930\u093e \u0968\u096d\u0968 art (the constitution); \u0909\u092a\u0926\u092b\u093e (\u0968)
# subsec; \u092a\u0930\u093f\u091a\u094d\u091b\u0947\u0926 chp; \u092d\u093e\u0917 pt; \u0905\u0928\u0941\u0938\u0942\u091a\u0940 sch. Hindi (Indian acts): \u0927\u093e\u0930\u093e sec; \u0905\u0927\u094d\u092f\u093e\u092f chp; \u092d\u093e\u0917 pt; \u0905\u0928\u0941\u0938\u0942\u091a\u0940 sch.
DEV_Y = r"(?:(?P<y>[\u0915-\u0939])(?![\u0900-\u097f]))?"
_words("ne-Deva/1", "\u0926\u092b\u093e", "provision", "sec", N + DEV_Y)
_words("ne-Deva/1", "\u0927\u093e\u0930\u093e", "provision", "art", N + DEV_Y)
_words("ne-Deva/1", "\u0909\u092a\u0926\u092b\u093e", "provision", "subsec", r"\(" + N + r"\)")
_words("hi-Deva/1", "\u0927\u093e\u0930\u093e", "provision", "sec", N + DEV_Y)
_words("hi-Deva/1", "\u0909\u092a\u0927\u093e\u0930\u093e", "provision", "subsec", r"\(" + N + r"\)")
for _g, _c in (("ne-Deva/1", "\u092a\u0930\u093f\u091a\u094d\u091b\u0947\u0926"), ("hi-Deva/1", "\u0905\u0927\u094d\u092f\u093e\u092f")):
    _words(_g, _c, "division", "chp", N)
    _words(_g, "\u092d\u093e\u0917", "division", "pt", N)
    _words(_g, "\u0905\u0928\u0941\u0938\u0942\u091a\u0940", "annex", "sch", N)

# Bengali: \u09a7\u09be\u09b0\u09be \u09e7\u09e8 sec; \u0985\u09a7\u09cd\u09af\u09be\u09af\u09bc \u09e9 chp; \u09ad\u09be\u0997 \u09e8 pt; \u09a4\u09ab\u09b8\u09bf\u09b2 \u09e7 sch.
# Bengali: a heading that goes on into words after the number is a title citing the section
# ("\u09a7\u09be\u09b0\u09be \u09ec\u09ed \u09b2\u0999\u09cd\u0998\u09a8\u09c7\u09b0 \u09a6\u09a3\u09cd\u09a1", penalty for breach of section 67): only a bare number, or a number
# closed by a danda, colon, dot or dash, reads.
END_BN = r"(?=\s*(?:$|[\u0964\u09f7.:\-\u2013\u2014]))"
_wordsx("bn-Beng/1", "\u09a7\u09be\u09b0\u09be", "provision", "sec", N, END_BN)
_words("bn-Beng/1", "\u0985\u09a7\u09cd\u09af\u09be\u09df|\u0985\u09a7\u09cd\u09af\u09be\u09af\u09bc", "division", "chp", N)
_words("bn-Beng/1", "\u09ad\u09be\u0997", "division", "pt", N)
_words("bn-Beng/1", "\u09a4\u09ab\u09b8\u09bf\u09b2", "annex", "sch", N)

# Mongolian (Cyrillic, its own grammar): 136 \u0434\u0443\u0433\u0430\u0430\u0440 \u0437\u04af\u0439\u043b art:136; 65\u00b2 \u0434\u04af\u0433\u044d\u044d\u0440 \u0437\u04af\u0439\u043b art:65_2;
# 1.14 \u0434\u04af\u0433\u044d\u044d\u0440 \u0437\u04af\u0439\u043b art:1.14; \u0414\u041e\u041b\u0414\u0423\u0413\u0410\u0410\u0420 \u0411\u04ae\u041b\u042d\u0413 chp:7; \u0410\u0420\u0412\u0410\u041d \u0414\u04e8\u0420\u04e8\u0412\u0414\u04ae\u0413\u042d\u042d\u0420 \u0411\u04ae\u041b\u042d\u0413 chp:14; ... \u0425\u042d\u0421\u042d\u0413 pt.
MN_SUF = r"\s*(?:\u0434\u0443\u0433\u0430\u0430\u0440|\u0434\u04af\u0433\u044d\u044d\u0440)\s+"
rule("mn-Cyrl/1", "provision", "art", N9 + SUP_O + TAIL + MN_SUF + "\u0437\u04af\u0439\u043b" + END)
MN_W = (r"(?P<w>(?:(?:" + "|".join(tables.MN_TENS) + r")\s+)?(?:" + "|".join(sorted(tables.MN_ORD, key=len, reverse=True))
        + r"))\s+")
rule("mn-Cyrl/1", "division", "chp", MN_W + "\u0411\u04ae\u041b\u042d\u0413" + END, {"words": "mn"})
rule("mn-Cyrl/1", "division", "pt", MN_W + "\u0425\u042d\u0421\u042d\u0413" + END, {"words": "mn"})
# Mongolian paragraphs and points print the article number first: 10.1. par:1 (inside art:10); 10.1.2. item:2
# (inside par:1). The label is the last segment; the printed prefix stays in the raw designation for the parent check.
rule("mn-Cyrl/1", "point", "item", r"(?P<q>\d+\.\d+)\.(?P<n>\d+)\.(?!\d)")
rule("mn-Cyrl/1", "paragraph", "par", r"(?P<q>\d+)\.(?P<n>\d+)\.(?!\d)")

# Ethiopic (Amharic): \u12a0\u1295\u1240\u133d 6\u1363 art:6 (Ethiopic punctuation ends the number); \u12a0\u1295\u1240\u133d \u1379 art:80 (Ethiopic
# numerals, exact); \u12ad\u134d\u120d pt; \u121d\u12d5\u122b\u134d chp.
ET_N = r"(?P<w>[\u1369-\u137c]+)"
for _w in ("\u12a0\u1295\u1240\u133d", "\u12a0\u1295\u1240\u133e"):
    _words("am-Ethi/1", _w, "provision", "art", N9)
    _words("am-Ethi/1", _w, "provision", "art", ET_N, {"words": "et"})
_words("am-Ethi/1", "\u12ad\u134d\u120d", "division", "pt", N9)
_words("am-Ethi/1", "\u121d\u12d5\u122b\u134d", "division", "chp", N9)
_words("am-Ethi/1", "\u121d\u12d5\u122b\u134d", "division", "chp", ET_N, {"words": "et"})

SCRIPTS = sorted(GRAMMARS)
