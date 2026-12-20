"""Belgian and Swiss provision labels and label keys (pilot P9, decision rule on duplicate labels).

Duplicate labels are told apart by language, then by quoted text, then by annex or
report scope, and only then by a counted suffix (~N). This module does the BE
per-act text (Justel / Moniteur text.md) and the per-article files (BE codes,
CH Fedlex art-*.md). Keys are language-free: the language sits in the expression.
"""
from __future__ import annotations
import re
import urllib.parse

from . import lang as L

LATIN = ("bis|ter|quater|quinquies|sexies|septies|octies|novies|nonies|decies|undecies|"
         "duodecies|terdecies|quaterdecies|quindecies|sexdecies|septdecies|octodecies|"
         "novodecies|vicies|semel|duodevicies|undevicies|septiesdecies|sexiesdecies|"
         "quinquiesdecies|duodetricies|tricies|undetricies|sedecies|viciessemel|"
         "viciesbis|viciester|octiesdecies|viciesquater|viciesquinquies|viciessexies|"
         "viciessepties|sepdecies|octadecies|triciesbis|duodequadragies|septiedecies")
# longest first: "ter" must not hide "terdecies" behind the trailing guard
LATIN = "|".join(sorted(LATIN.split("|"), key=lambda w: (-len(w), w)))
# "10BIS", "29 sexies", "4 BIS": a suffix in any case, joined or after one space; a spaced
# suffix followed by a number is a German range ("Art. 5 bis 7"), not a suffix
_NUM = (r"\d+(?:er|re|e|ste|de(?!(?i:cies)))?(?:(?i:%s)(?:\s?-\s?\d+(?![.\d]*\s?-\s)|\d+)?|\s(?i:%s)(?![a-zà-ÿA-Z])(?!\s*\d))?(?:\s?[a-z](?![a-zà-ÿ]))?" % (LATIN, LATIN))
_TOK = r"(?:\d*[A-Z]{1,2}\d+[a-z]?(?![a-zà-ÿ])|\d+[A-Z](?=\.|\s)|%s|[IVXLCDM]+(?:%s)(?![a-zà-ÿA-Z])(?=\s\d)|[IVXLCDM]+(?![a-zà-ÿA-Z])|[A-Z](?![a-zà-ÿA-Z]))" % (_NUM, LATIN)
_TOK2 = r"(?:%s|[A-Z]{2,4}\d*(?![a-zà-ÿA-Z]))" % _TOK
_LABEL = r"%s(?:(?:[./-]|:(?=\d))%s)*" % (_TOK, _TOK2)
# "Art. 3.", "Article 1er.", "Artikel 20/2.", "Art. II.210.", "Art. D.96.", "art. 1 Définitions"
HEAD = re.compile(r"^\s*(?:#{1,6}\s+)?(?:\*{1,2})?(?P<word>Art(?:\.|icle|ikel)s?|ARTICLE|ARTIKEL|Art(?=\s+(?:\d+(?:er)?\.(?:\s|$)|[IVXLC]+\.\d+-\d+\.-\s+[§A-ZÀ-Ý])))\s*(?P<lab>%s)(?P<rest>.*)$" % _LABEL,
                  re.S)
PARA = re.compile(r"^\s*§\s*(?P<lab>\d+(?:er|re)?(?:%s)?)\s*[.:]" % LATIN)
SECT = re.compile(r"^\s*(?P<w>Section|SECTION|Afdeling|AFDELING|Abschnitt|ABSCHNITT|Unterabschnitt|UNTERABSCHNITT|"
                  r"Sous-section|SOUS-SECTION|Onderafdeling|ONDERAFDELING)\s+"
                  r"(?P<lab>\d+(?i:er|re|e)?(?:/\d+)*|I(?i:er|re)(?i:bis)?|[IVXLC]+(?i:bis|ter|quater)?|[A-Z](?=\.\s*[-–—]))\b")
DIV = re.compile(r"^\s*(?P<w>LIVRE|Livre|BOEK|Boek|BUCH|Buch|TITRE|Titre|TITEL|Titel|"
                 r"CHAPITRE|Chapitre|HOOFDSTUK|Hoofdstuk|KAPITEL|Kapitel|Partie|Part|PART|DEEL|Deel|Teil)"
                 r"\s+(?P<lab>\d+(?i:er|re|e)?(?:/\d+)*|I(?i:er|re)(?i:bis)?|[IVXLC]+(?i:bis|ter|quater)?|[A-Z])\b")
VARIANT = re.compile(r"_([A-Z][A-Z_-]{3,40}?)(?=[.\s*]|$)"
                     r"|\.([A-Z]{2,}_[A-Z_]{2,40}?)(?=[.\s*]|$)")  # "_DROIT_FUTUR", ".COMMUNAUTE_GERMANOPHONE"
ANCHOR = re.compile(r'<a name="(?P<n>Art\.[^"]+)"')
TOC = re.compile(r"\.{3}\s+\.\s+|(?:\.\s){3,}|\.{4,}|…{2,}")
# a form blank: a dotted run after "le", "de", ":" ... with no page number after it
# ("La présente convention prend cours le . . . . . et se terminera le . . . . .")
BLANK = re.compile(r"(\b(?:le|la|les|du|de|des|au|à|aux|et|n°|van|het|te|op|den|der|dem)|:)"
                   r"\s*(?:(?:\.\s){3,}\.?|\.{4,}|…{2,})(?!\s*\d+\s*$)")


# a dotted run followed by a comma, a bracket or a lower-case word is also a blank to fill
# in ("Je soussigné, . . . . . (nom, prénom)"); a contents leader ends in a page number
BLANK_FOLLOW = re.compile(r"(?:(?:\.\s){3,}\.?|\.{4,}|…{2,})(?=\s*(?:[,;(]|[a-zà-ÿ]))")


def _toc_line(x: str) -> bool:
    """True when the line holds a contents leader ('Définitions . . . . 12'); dotted form
    blanks to be filled in do not count."""
    # A series of form fields can also end in a blank. Keep a final page
    # number (or a lone leader) as evidence of a contents row.
    if BLANK_FOLLOW.search(x):
        x = re.sub(r"\.{4,}\s*$", " _ ", x)
    return bool(TOC.search(BLANK_FOLLOW.sub(" _ ", BLANK.sub(lambda m: m.group(1) + " _ ", x))))


DIVK = {"livre": "book", "boek": "book", "buch": "book", "titre": "title", "titel": "title",
        "chapitre": "chap", "hoofdstuk": "chap", "kapitel": "chap", "partie": "part", "part": "part",
        "deel": "part", "teil": "part"}


def norm_label(lab: str) -> str:
    """Canonical label key part: 1er -> 1, lower case, '/' percent-encoded, spaces removed."""
    s = lab.strip().rstrip(".")
    # an ordinal before a Latin multiplier in any case and spacing ("1er bis", "1er BIS",
    # "1erBis") gives the same key as "1erbis": 1bis (the printed form stays in label_raw)
    s = re.sub(r"(\d+)(?i:er|re|ste|de|e)\s?(?i:(%s))(?![a-zà-ÿ])" % LATIN,
               lambda m: m.group(1) + m.group(2).lower(), s)
    s = re.sub(r"(\d+)(?:er|re|ste|de|e)(?=$|[./-]|%s)" % LATIN, r"\1", s)
    s = re.sub(r"\s+", "", s).lower()
    return s.replace("/", "%2F").replace(":", "%3A")


CODEX_SP = re.compile(r"^\.\s(?P<n>\d+(?:/\d+)?(?:%s)?)(?=\.)" % LATIN)


LSP = re.compile(r"^\.?\s(?P<n>\d+(?:/\d+)?(?:%s)?[a-z]?)(?=[.\s,:-]|$)" % LATIN)
CONC = re.compile(r"^\s+:\s*(?:Art\.|\(A\)|modif|abrog|L\.\s|AR\s|ins\.|rempl|vervangen|opgeheven)")
POINT = re.compile(r"^\.\s+(?P<p>\d+(?:[.-]\d+)+)\.?\s|^\.\s+(?P<q>\d+(?:[.-]\d+)*)\.?\s+-\s")
REGV = re.compile(r"^\.?\s*\*?\s*(?:§\s*\d+(?:er)?\.\s*)?\((?P<v>(?:AUTORIT[EÉ]|Région\b|Communauté\b|Autorité\b|Commission communautaire\b|REGION|RÉGION|COMMUNAUTE|COMMUNAUTÉ|VLAAMS|VLAAMSE|WAALS|WAALSE|BRUSSELS|DUITSTALIGE|FRANSE|GEMEENSCHAPPELIJKE|COMMISSION|DEUTSCHSPRACHIGE)[^)]{0,60})\)")
USCORE = re.compile(r"^(\s*(?:#{1,6}\s+)?(?:\*\*)?Art(?:\.|icle|ikel)\s*[A-Z])_([IVXLC]+\.)")
FUT = re.compile(r"\s+(DROIT FUTUR|TOEKOMSTIG RECHT|ZUKÜNFTIGES RECHT)(?=[.\s*]|$)")  # "Art. 94 DROIT FUTUR."
JOINED = re.compile(r"^(?P<n>\d+(?:er|re|e)?(?:%s)?(?:/\d+)?)\.(?P<w>[A-ZÀ])$" % LATIN)  # "1er.A" + " l'annexe", "72quater.A" + " l'article", "1.L" + "'article", "1er.M" + ". D. X": no space after the period
# "Art. 2. Pour l'année budgétaire 2009, les recettes ... courantes . . . . . 173.440 ... ci-annexé.": a sentence
# of at least eight words before the first period, and the line ends a sentence (letter, period)
PROSE_LEAD = re.compile(r"^[.:\s]*[A-ZÀ-Ý][^.\n]*?(?:[\s,'\u2019][^\s.]+){8}[^\n]*[a-zà-ÿ)]\.\s*$")
# Justel flattens grade/strength tables after the operative sentence,
# and uses leaders for blanks and for omitted provisions too. A genuine
# contents line or a concordance (Art. 31.........Art. 53) stays out.
_COLUMN = re.compile(r"\b(?:comme suit|als volgt|suivant[e]?|par|door)\s*[:：]", re.I)
_OMITTED = re.compile(r"^\.[ \t]*\(\.{3,}\)\s*<")
_FORM_FIELD = re.compile(r"^\.\s+[A-ZÀ-Ý](?:[^.\s]+\s+){7,}[^.\s]+\.{5,}\s*$")
_PIPE_PROSE = re.compile(r"^\.\s+[A-ZÀ-Ý][^|]*(?:[a-zà-ÿ]\.|[a-zà-ÿ0-9)]:)$")   # "..., uitgedrukt in mg/Nm3:" then the table


def _with_columns(rest):
    m = TOC.search(rest)
    if not m:
        return False
    first = rest[:m.start()]
    return (bool(_COLUMN.search(first)) and len(first.split()) >= 5
            or _OMITTED.match(rest) or _FORM_FIELD.match(rest))


SEQ1 = re.compile(r"^(?:[a-z]{1,2}\.)?1$")


_PAGE_LEADER = re.compile(r"(?:(?:\.\s){3,}\.?|\.{4,}|…{2,})\s*\d{1,4}(?![\d.,])")


def _dotted_prose(line: str) -> bool:
    """A long sentence whose dotted runs are not contents leaders (no page number after them)."""
    return len(line) >= 120 and len(line.split()) >= 12 and not _PAGE_LEADER.search(line[:300])


# a contents row ends with its leader and page number: "Art. 2. Définitions . . . . 4"
_ROW_PAGE = re.compile(r"(?:(?:\.[ \t]?){4,}|…{2,})[ \t]*\d{1,4}[ \t]*$")


def _dotted_successor(line: str, hd, prev_key) -> bool:
    """A dotted line (form blanks "le ........ 20 ....", an omitted text "( ..... )", an amount
    leader) that opens the exact next article after prev_key (n + 1, n bis, or the next decimal
    "5.43.3.15" after "5.43.3.14"), and is not a short contents row ending with a page number."""
    if prev_key is None or len(hd["rest"]) < 150 and _ROW_PAGE.search(line.rstrip()):
        return False
    if _nbsp_successor(hd, prev_key):
        return True
    a, b = str(hd["key"]).split("."), str(prev_key).split(".")
    return (len(a) == len(b) > 1 and a[:-1] == b[:-1] and all(x.isdigit() for x in a + b)
            and int(a[-1]) == int(b[-1]) + 1)


def heading(line: str, toc: bool = True):
    """Parse one line as an article heading; None if it is not one (contents lines excluded;
    toc=False: the caller has shown that the line's dotted runs are not contents leaders)."""
    original = line                          # raw designation is sliced from this
    line = USCORE.sub(r"\1.\2", line, 1)     # "Art. D_II.8." is "Art. D.II.8."
    m = HEAD.match(line)
    if not m:
        return None
    rest = m.group("rest")
    if rest[:1].isalpha():
        return None            # "Articles", "Art. 5bisx": not a label boundary
    r = rest.lstrip()                       # predicate view: any Unicode space (NBSP, thin)
    if r[:1] == ",":
        return None            # "Artikel 58, 1°, stelt ...": prose
    cut = JOINED.match(m.group("lab"))
    # Joined OCR forms of "Il est" at the beginning of a sentence,
    # not Roman or mixed-code sublabels (1er.II.).
    if rest.startswith(" est ") and not cut:
        cut = re.fullmatch(r"(?P<n>\d+(?:er|re|e)?)\.(?:II|I1)", m["lab"])
    elif cut and not (rest[:1] in "'\u2019" or (cut.group("w") in "AÀ" and rest[:1] in " \t\u00a0" and r[:1].islower())
                    or (cut.group("w") == "M" and re.match(r"\. [A-Z]", rest))):   # "1er.M. D. REYNDERS"
        cut = None             # "Art. 1.A." stays label 1.A
    if r[:1].islower() and not cut:
        return None            # "Art. 5 de la loi ...": a cross-reference in prose
    if toc and _toc_line(line[:300]) and not PROSE_LEAD.match(rest) and not _with_columns(rest):
        return None            # a contents line; an article whose sentence holds a dotted amount column stays
    if cut:                    # "Article 1er.A l'annexe": label 1er, the text starts "A l'annexe"
        stop = m.start("lab") + len(cut.group("n"))
        return {"label_raw": original[m.start("word"):stop], "key": norm_label(cut.group("n")),
                "rest": line[stop:].lstrip(". *")}
    lab = m.group("lab")
    stop = m.end("lab")                      # USCORE keeps lengths: offsets map 1:1
    key = norm_label(lab)
    c = CODEX_SP.match(rest) if re.fullmatch(r"[IVXLC]+", lab) else None
    if c:
        lab = lab + "." + c.group("n")
        key = norm_label(lab)
        stop += c.end()
        rest = rest[c.end():]
    if not c and (re.fullmatch(r"[A-Z]{1,2}|[IVXLC]+", lab) or re.fullmatch(r"[IVXLC]+(?:%s)" % LATIN, lab)):
        p = LSP.match(rest)                    # "Art. R. 2.", "Art. VI 30quater.": prefix + number
        if p:
            raw = lab + rest[:p.end()]
            lab = lab + "." + p.group("n")
            key = norm_label(lab)
            rest = rest[p.end():]
            if rest.lstrip()[:1].islower() or rest.lstrip()[:1] == ",":
                return None                    # "Artikel V 51 van hetzelfde besluit": prose
            v = VARIANT.match(rest) or FUT.match(rest)
            if v:
                key += "/alt:" + re.sub(r"[^a-z0-9]+", "-", (v.group(1) or v.group(2)).lower()).strip("-")
                stop += v.end()
                rest = rest[v.end():]
            return {"label_raw": original[m.start("word"):stop + p.end()].rstrip(" \t."), "key": key,
                    "rest": rest.lstrip(". *")}
    if CONC.match(rest):
        return None                            # "Art. 1 : Art. 250": a concordance row
    pt = POINT.match(rest)
    if pt:
        key += "/pt:" + (pt.group("p") or pt.group("q"))  # "Art. 2. 01.3", "Art. 2. 2-2. -": a numbered point
        end = pt.end('p') if pt['p'] else pt.end('q')
        stop += end
        rest = rest[end:]
    rv = REGV.match(rest) if not pt else None
    if rv:
        import unicodedata
        v = unicodedata.normalize("NFKD", rv.group("v")).encode("ascii", "ignore").decode()
        key += "/alt:" + re.sub(r"[^a-z0-9]+", "-", v.lower()).strip("-")
        return {"label_raw": original[m.start("word"):stop + rv.end()], "key": key,
                "rest": rest[rv.end():].lstrip(". *")}
    v = VARIANT.match(rest) or FUT.match(rest)
    if v:
        extra = FUT.match(rest[v.end():])
        end = v.end() + (extra.end() if extra else 0)
        key += "/alt:" + re.sub(r"[^a-z0-9]+", "-", rest[:end].lower()).strip("-")
        stop += end
        rest = rest[end:]
    return {"label_raw": original[m.start("word"):stop], "key": key,
            "rest": rest.lstrip(". *")}


# an article heading after a division or section heading on the same line:
# "Abschnitt 2 - Das Verfahren Unterabschnitt 1 - Gemeinsame Bestimmungen Art. 25 - Jedes ..."
# Numbered division plus a printed title separator (not merely a cross-reference).
DIV_TITLE = re.compile(
    r"\b(?:Section|Afdeling|Abschnitt|Unterabschnitt|Sous-section|Onderafdeling|"
    r"Chapitre|Hoofdstuk|Kapitel|Titre|Titel|Livre|Boek|Buch|Partie|Part|Deel|Teil)"
    r"\s+(?:\d+(?:er|re|e|ste|de)?|I(?:er|re)|[IVXLC]+)\.?\s*[-–—:]\s+", re.I)
# A budget section may print its compound number after "Art" without
# a period. Require the section title and an unambiguous dotted number.
_BUDGET_AT = re.compile(r"(?<=\s)Art(?= \d+\.\d+\.\d+ [A-ZÀ-Ý§])")
MID_AT = re.compile(r"(?<=\s)Art(?:\.|icle|ikel)\s*(?:\d|[IVXLC]+\.\d+-\d+\.-|[IVXLC]+[ .]\d|[A-Z]\.\s?\d)")
MID_SEP = re.compile(r"\s*(?:[-\u2013\u2014]\s|\.(?:\s|$)|\.?[A-ZÀ-Ý])")


_ORD_PART = re.compile(r"^I(?:re|ère|ÈRE|RE) PARTIE\.\s*[-–—]\s+")
_ART_SP_AT = re.compile(r"(?<=\s)Art(?= \d+\. §\s*\d)")


_NUMBERED_EDITORIAL = re.compile(
    r'\(\d+\) (?P<art>Art\. (?P<n>\d+)\.\(\d+\) § 1er\. )')


def _after_numbered_title(lines, i, prev_key):
    """A section and the next article can each end in an editorial number.

    The caption may continue on the next physical line. Require both notes,
    a printed first paragraph and exact article succession.
    """
    line = lines[i]
    m = _NUMBERED_EDITORIAL.search(line, 0, 300)
    if not m or not re.fullmatch(r'\d{1,9}', prev_key) or int(m['n']) != int(prev_key) + 1:
        return None
    col = m.start('art')
    prefix = line[:m.start()]
    if DIV_TITLE.match(prefix):
        hcol = 0
    else:
        if not re.fullmatch(r'[a-zà-ÿ][^.;:|<>»]{1,160}', prefix):
            return None
        last = next((s for s in reversed(lines[max(0, i-2):i]) if s.strip()), '')
        if not any(last[:x.start()].endswith('. ') and not _open_quote(last)
                   for x in DIV_TITLE.finditer(last, max(0, len(last)-200))):
            return None
        hcol = col
    if not _open_quote(prefix) and (hd := heading(line[col:])):
        hd.update(col=col, hcol=hcol, how='text')
        return hd


def mid_heading(line: str):
    """The article heading inside a line that starts with a division or section heading;
    the row's col is the character offset of the article word. None if there is none."""
    s = line.lstrip("#* ")
    if not (SECT.match(s) or DIV.match(s) or _ORD_PART.match(s)) or TOC.search(line[:300]):
        return None
    for m in sorted((*MID_AT.finditer(line, 0, 400), *_BUDGET_AT.finditer(line, 0, 400),
                     *_ART_SP_AT.finditer(line, 0, 400)),
                    key=lambda hit: hit.start()):
        pre = line[:m.start()].rstrip()
        w = (pre.split() or [""])[-1]
        if w in ("in", "de", "du", "van", "des", "der", "dem", "den", "het", "la", "le", "à", "au",
                 "aux", "bij", "op", "zu", "gemäß", "nach", "vu", "et", "en", "und", "of", "oder",
                 "ou", "l'", "d'") or pre.endswith((",", "(", "'", "\u2019")):
            continue                           # a cross-reference in the heading's text
        body = line[m.start():]
        # Substitute a period for the space only while parsing the label;
        # publish the exact source spelling.
        hd = heading('Art.' + body[4:] if m.re is _BUDGET_AT else body)
        if hd and m.re is _BUDGET_AT:
            hd['label_raw'] = body[:len(hd['label_raw'])]
        if not hd:
            continue
        tail = line[m.start():][len(hd["label_raw"]):]
        compound = ("." in hd["key"] and re.match(r"(?:\.[-–—]\s|\s+§\s*\d)", tail))
        # "CHAPITRE VIII. - Disposition finale Art. 12." with the article's text on the next line
        bare_end = bool(re.fullmatch(r"\.?[ \t]*", tail)) and not hd["rest"].strip(" .")
        if not (MID_SEP.match(tail) or compound or bare_end) or not (hd["rest"].strip() or bare_end):
            continue
        hd["col"] = m.start()
        return hd
    return None


# an article that starts inside a line, after a sentence end, an enacting colon or a
# division heading that follows one: "... aus dem Dienst. Art. 6 - Der König ...",
# "... sanktionieren es: KAPITEL I - Allgemeine Bestimmung Artikel 1 - Vorliegendes ...".
# Only the next number in sequence (or article 1 after a colon and a heading) is taken,
# outside quotation marks, so cross-references and quoted articles stay in the text.
ABBR = re.compile(r"^(?:vgl|Nr|nr|Abs|Art|art|S|bzw|z\.B|d\.h|u\.a|al|cf|p|n°|lid|blz|zie|Buchst|"
                  r"Ziff|Kap|Bd|ff|f|vol|op|cit|resp|enz|etc|o\.a|bijv|blz|e\.a|c\.-à-d|art)\.$", re.I)
SENT_END = re.compile(r"[.;:]\s+")
DASH_SEP = re.compile(r"\s*[-\u2013\u2014]\s")
ELLIP = re.compile(r"(?:\s*\(\s*(?:\.\.\.|\u2026)\s*\))+\s*$")
LEAD_ELLIP = re.compile(r"^(?:\(\s*(?:\.\.\.|\u2026)\s*\)\s*)+")
# the enacting formula that opens the body of an act: any article number may follow it
ENACT = re.compile(r"(?:avons arr\u00eat\u00e9 et arr\u00eatons|arr\u00eatons|arr\u00eate|d\u00e9cr\u00e8te|"
                   r"sanctionnons ce qui suit|besluiten Wij|besluit|bekrachtigen hetgeen volgt|"
                   r"verordent|erlassen Wir|erl\u00e4(?:ss|\u00df)t|sanktionieren es|beschlie(?:\u00df|ss)t|"
                   r"verordnet|erlassen)\s*:$", re.I)


def _lead_int(key: str):
    m = re.match(r"(\d+)", key or "")
    return int(m.group(1)) if m else None


def _open_quote(seg: str) -> bool:
    d = seg.count("\u00ab") - seg.count("\u00bb")
    g = seg.count("\u201e")
    d += (g - seg.count("\u201c")) if g else (seg.count("\u201c") - seg.count("\u201d"))
    return d > 0


GLUED_NEXT = re.compile(r"Art\.\d+\.\s+(?:Le|La|Les|L['’]|Il|Elle|Dit|Deze|De|Het|Der|Die|Das)\s")


_FIRST_CLAUSE = re.compile(r"Art\. (\d{1,4})\. (?=\1\.1\. [A-ZÀ-Ý])")
_CLAUSE_RUBRIC = re.compile(r"[A-ZÀ-Ý][\w'’ -]{2,100} ")
# Justel paragraph separator in one-line texts: two no-break spaces after a finished
# sentence ("... par BSC.\xa0\xa0Art. 5. § 1er. ..."). Only the exact next article is read.
_NBSP_SEP = re.compile(r"[.;:)»][ \t]*\xa0\xa0[ \xa0]*$")


def _nbsp_successor(hd, prev_key) -> bool:
    n, p = _lead_int(hd["key"]), _lead_int(prev_key)
    if n is None or p is None:
        return False
    tail = hd["key"][len(str(n)):]
    return n == p + 1 and not tail or n == p and hd["key"] != prev_key and tail in LATIN.split("|")


def inline_heads(line: str, start: int, prev_key, capital=False, successor_only=False):
    """Article headings that begin inside the line after offset start (see above).
    Each hd carries col (the article word) and hcol (where the text before it ends:
    the heading run, if any, lies between hcol and col)."""
    found = []
    for m in MID_AT.finditer(line, max(start, 1)):
        a = m.start()
        if a <= start:
            continue
        pre = line[:a]
        hcol = None
        if not successor_only and _NBSP_SEP.search(pre) and not _open_quote(pre):
            hd = heading(line[a:])
            if hd and hd["rest"].strip() and MID_SEP.match(line[a:][len(hd["label_raw"]):]) \
                    and _nbsp_successor(hd, prev_key):
                hd["col"], hd["hcol"], hd["_jump"] = a, a, False
                found.append(hd)
                prev_key, start = hd["key"], a + len(hd["label_raw"])
                continue
        e = ELLIP.sub("", pre).rstrip()
        # In an agreement the first clause echoes the article number.
        # The short rubric starts on its own line or after a full stop.
        clause = _FIRST_CLAUSE.match(line, a)
        if clause and prev_key == str(int(clause[1]) - 1) and not _open_quote(pre):
            hc = pre.rfind('. ') + 2 if '. ' in pre else 0
            if hc >= start and _CLAUSE_RUBRIC.fullmatch(line, hc, a):
                found.append(dict(col=a, hcol=hc, label_raw=clause[0].rstrip(),
                                  key=clause[1], rest=line[clause.end():]))
                prev_key, start = clause[1], clause.end()
                continue
        # Some codex articles are printed without a final sentence stop.
        # The exact book, part and successor check below still applies.
        if re.match(r"Art\. [IVXLC]+\.\d+-\d+\.- [A-ZÀ-Ý§]", line[a:]) and not (
                DIV_TITLE.search(pre[start:]) or re.search(r"\bCHAPITRE [IVXLC]+ ", pre[start:])):
            hcol, run = a, False
        elif e[-1:] in ".;:":
            w = (e.split() or [""])[-1]
            if ABBR.match(w) or re.fullmatch(r"[^\W\d_]\.|\d{1,2}\.", w):
                continue
            hcol, run = a, False
        elif re.search(r"[.;:!?][ \t]*[»”]$", e):
            hcol, run = a, False             # "... ersetzt: « ... Karte. » Art. 6 - Artikel 8 ..."
        elif GLUED_NEXT.match(line, a) and _lead_int(prev_key) is not None and \
                _lead_int((heading(line[a:]) or {}).get("key")) == _lead_int(prev_key) + 1:
            hcol, run = a, True              # "... la période visée Art.6. Le présent arrêté":
                                             # the next article, glued to an unfinished sentence
        else:
            ends = [x for x in SENT_END.finditer(pre, start) if x.end() < a]
            if not ends:
                continue
            # In "... terminé. CHAPITRE IV. - Objet Art. 3." the period
            # after IV is part of the label, not the previous sentence end.
            x = next((z for z in reversed(ends) if DIV_TITLE.match(pre, z.end())), ends[-1])
            w = (pre[:x.start() + 1].split() or [""])[-1]
            if pre[x.start()] == "." and (ABBR.match(w) or re.fullmatch(r"[^\W\d_]\.", w)):
                continue
            hs = pre[x.end():]
            hs = hs[LEAD_ELLIP.match(hs).end():] if LEAD_ELLIP.match(hs) else hs
            if len(hs) > 300 or TOC.search(hs) or not (SECT.match(hs) or DIV.match(hs)):
                continue
            hcol, run = x.end(), True
        if _open_quote(line[:a]):
            continue
        hd = heading(line[a:])
        if hd and not hd["rest"].strip() and hd["key"] == "1" and prev_key is None and hcol == a \
                and _AGREED.search(ELLIP.sub("", pre).rstrip()) and not line[a + len(hd["label_raw"]):].strip(" ."):
            hd["col"], hd["hcol"], hd["_jump"] = a, hcol, False
            found.append(hd)                 # "... Conviennent de ce qui suit : Article 1er."
            prev_key, start = hd["key"], len(line)
            continue
        if not hd or not hd["rest"].strip():
            continue
        tail = line[a:][len(hd["label_raw"]):]
        n, p = _lead_int(hd["key"]), _lead_int(prev_key)
        b = ELLIP.sub("", pre[:hcol]).rstrip()
        enact = bool(ENACT.search(b[-80:]))
        colon1 = run and hd["key"] == "1" and b.endswith(":")
        # Roman-book numbering (Art. VI.1-14.-, Art. VI.1-15.-): require
        # exact succession in the same part and the printed dash terminator.
        if n is None:
            code = re.fullmatch(r"([ivxlc]+\.\d+-)(\d+)", hd["key"])
            if not (code and tail.startswith(".-") and
                    prev_key == code[1] + str(int(code[2]) - 1)):
                continue
            p, n = int(code[2]) - 1, int(code[2])
        elif not (DASH_SEP.match(tail) or run and (MID_SEP.match(tail) or tail.startswith(".-"))
                  or capital and p is not None and n == p + 1 and _capital_tail(tail)
                  or n == 1 and p is None and ENACT.search(b[-80:]) and MID_SEP.match(tail)):
            continue
        fwd = p is not None and (p < n <= p + 50 if run else p < n <= p + 5)
        if run and p is not None and p < n and re.search(r"\(\s*(?:\.\.\.|\u2026)\s*\)", pre[start:a]):
            fwd = True                       # an extract marks the omitted articles "(...)"
        if n is None or not (enact or colon1 or fwd or p is not None and n == p + 1):
            continue
        if successor_only and (run or p is None or n != p + 1 or not DASH_SEP.match(tail)):
            continue
        hd["col"], hd["hcol"] = a, hcol
        hd["_jump"] = not (enact or colon1 or p is not None and n == p + 1)
        found.append(hd)
        prev_key, start = hd["key"], a + len(hd["label_raw"])
    return found

# A designation followed by a capitalised word (optionally after the numbered
# paragraph of an opinion) opens a comment or an article: "Article 9 17. Pour se
# conformer", "Art. 7 La modification", "Artikel 7 In Artikel 7 zur". A reference
# continues with a subdivision word, a lower-case word, a comma or a period.
_CAP_TAIL = re.compile(r"[ \t]+(?:\d{1,3}(?:\.\d{1,3})*\.[ \t]+)?(?P<w>[A-ZÀ-Ý][\w'’]*)")
_NOT_HEAD_WORD = frozenset(("Absatz", "Abs", "Paragraph", "Paragraphe", "Paragraaf", "Satz", "Nummer", "Nr",
                            "Ziffer", "Buchstabe", "Unterabsatz", "Punkt", "Lid", "Alinéa", "Code", "Wetboek",
                            "Gesetzbuch", "Grondwet", "Constitution", "Verfassung", "EUR", "CE", "EG", "EEG", "CEE"))


def _capital_tail(tail: str) -> bool:
    m = _CAP_TAIL.match(tail)
    return bool(m) and m["w"].rstrip(".") not in _NOT_HEAD_WORD


# Opinions of the Council of State and reports to the King comment article by
# article inside long paragraphs: "... « jours ». Article 14 20. Le libellé ...",
# "Dispositif Article 1er Au 7°, ...", "EXAMEN DU TEXTE Article 2 4.1. Aux termes".
# In a report zone such a designation is the heading of the comment on that article
# when it follows a sentence end, a closing quotation mark or a rubric, carries no
# period of its own and is followed by a capitalised word or a paragraph number.
_QUOTE_CLOSED_ART = re.compile(r"[.;:!?][ \t]*[»”]?[ \t]+Art\.[ \t]*\d+[a-z]*[ \t]+[-–—][ \t]")
_AGREED = re.compile(r"(?:[Cc]onviennent|sont convenu(?:e?s)?|[Kk]omen overeen|zijn overeengekomen|"
                     r"vereinbaren|haben vereinbart|sind übereingekommen)[^.;:]{0,40}:$")
_ENACT_ART = re.compile(r":[ \t]+(?:Article|Artikel|Art\.)[ \t]*1(?:er)?\b")
# The dash form "Art. N - " followed by a capitalised word is how these texts print an
# article heading; a reference never takes the dash ("Artikel 5 Absatz 2", "Art. 5 - 7").
_DASH_ART = re.compile(r"(?<=\s)(?P<lab>Art\.[ \t]*(?P<n>\d{1,4})[a-z]*)(?=[ \t]+[-–—][ \t]+[A-ZÀ-ÝÄÖÜ])")


def _dash_run(line, col):
    """Start of the division title or lettered rubric printed before a dash-form article
    on the same line ("(...) KAPITEL XII - Abänderung des Gesetzes vom 24. Dezember 1993
    ... Art. 100 - ", "A. Kompetenzen, die ... haben muss Art. 3 - "), else col."""
    pre = line[:col]
    best = None
    for d in DIV_TITLE.finditer(pre, max(0, col - 400)):
        if not re.search(r"[a-zà-ÿäöüß)][.;:!?][ \t]|[»”«]", pre[d.end():]):
            best = d.start()
            break
    if best is None and (r := _LETTER_RUBRIC.search(pre.rstrip())) is not None:
        best = r.start()
    return col if best is None else best


_AFTER_QUOTE_ART = re.compile(r"[.;:!?][ \t]*[»”](?:[ \t]*\((?:\.\.\.|\u2026)\))?[ \t]+(?P<div>(?:KAPITEL|Kapitel|ABSCHNITT|Abschnitt|TITEL|Titel|"
                              r"CHAPITRE|Chapitre|TITRE|Titre|HOOFDSTUK|Hoofdstuk|AFDELING|Afdeling|Section|SECTION)"
                              r"[ \t]+(?:[IVXLC]+|\d+)(?:er|re)?\.?[ \t]+[-–—][ \t]+(?:[^.;:«»\"]|(?<=\d)\.){2,240}?[ \t]+)?"
                              r"(?P<lab>Art\.[ \t]*(?P<n>\d{1,4})[a-z]*)(?=[ \t]+[-–—][ \t]|\.[ \t]*[A-ZÀ-Ý])")


def _between(lines, a, b):
    """Text from (line, col) a to (line, col) b."""
    (i0, c0), (i1, c1) = a, b
    if i0 == i1:
        return lines[i0][c0:c1]
    return "\n".join([lines[i0][c0:]] + lines[i0 + 1:i1] + [lines[i1][:c1]])


def _after_quote_series(lines, zn, heads):
    """Amending acts packed into long lines print the next article right after the
    closing quotation mark of a replacement: "... Karte. » Art. 6 - Artikel 8 ...".
    The quotation depth may have been left open by a lost mark, so read the line
    itself: the mark must close every quotation opened on the line. Take a run of
    such articles only as exact successors of the unquoted article before, across a
    marked omission "(...)" in an extract, or as exact predecessors of the article
    after; a stray designation in the run is left in the text."""
    known = {(i, h.get("col", 0)) for i, h in heads}
    cands = []
    for i, line in enumerate(lines):
        if zn[i] == "tbl" or "Art" not in line:
            continue
        seen = set()
        for m in (*_AFTER_QUOTE_ART.finditer(line), *_DASH_ART.finditer(line)):
            col = m.start("lab")
            if (col in seen or (i, col) in known or _open_quote(line[:col])
                    or line.count('"', 0, col) % 2):
                continue
            hd = heading(line[col:])
            if not hd or hd["label_raw"].rstrip(".") != m["lab"] or not hd["rest"].strip():
                continue
            seen.add(col)
            hcol = m.start("div") if m.re is _AFTER_QUOTE_ART and m["div"] else _dash_run(line, col)
            hd.update(col=col, hcol=hcol, how="text", _q=0, _new=True)
            cands.append((i, hd))
        cands.sort(key=lambda e: (e[0], e[1]["col"]))
    if not cands:
        return heads
    merged = sorted(heads + cands, key=lambda e: (e[0], e[1].get("col", 0)))
    out = []
    j = 0
    while j < len(merged):
        i, hd = merged[j]
        if not hd.get("_new"):
            out.append((i, hd))
            j += 1
            continue
        end = j
        while end < len(merged) and merged[end][1].get("_new"):
            end += 1
        run = merged[j:end]
        left = next((_lead_int(h["key"]) for _, h in reversed(out) if not h["_q"]), None)
        right = next((_lead_int(h["key"]) for _, h in merged[end:] if not h["_q"]), None)
        if right is not None and left is not None and right <= left:
            right = None                     # numbering restarts after the run (next text)
        prev = next(((k, h) for k, h in reversed(out) if not h["_q"]), None)
        if left is None or prev is None:
            j = end
            continue
        # The exact successors of the article before; a jump only across a marked
        # omission "(...)"; then the exact predecessors of the article after.
        keep, last, at = [], left, (prev[0], prev[1].get("col", 0))
        for k, h in run:
            n = _lead_int(h["key"])
            gap = _between(lines, at, (k, h["col"]))
            if n == last + 1 or (n > last and (right is None or n < right)
                                 and re.search(r"\((?:\.\.\.|\u2026)\)", gap)):
                keep.append((k, h))
                last, at = n, (k, h["col"])
        if right is not None:
            nxt = right
            for k, h in reversed(run):
                n = _lead_int(h["key"])
                if (k, h) in keep or n <= last:
                    continue
                if n == nxt - 1:
                    keep.append((k, h))
                    nxt = n
        for k, h in sorted(keep, key=lambda e: (e[0], e[1]["col"])):
            h["_div"] = prev[1]["_div"]
            del h["_new"]
            out.append((k, h))
        j = end
    for _, h in out:
        h.pop("_new", None)
    return out


_RPT_AT = re.compile(r"(?<=\s)(?:Article|Artikel|Art\.)[ \t]+(?=\d)")
_RPT_LABEL = re.compile(r"(?:Article|Artikel|Art\.)[ \t]+\d{1,4}(?:er|re|bis|ter|quater|quinquies|sexies|"
                        r"septies|octies|novies|decies)?(?![\w.])")
_RPT_RUBRIC = re.compile(
    r"(?:\d{1,2}\.[ \t]+)?(?:Dispositif|DISPOSITIF|Dispositief|DISPOSITIEF|Examen du texte|EXAMEN DU TEXTE|"
    r"Examen des articles|EXAMEN DES ARTICLES|Commentaire des articles|COMMENTAIRE DES ARTICLES|"
    r"Contenu de l['’]arrêté|Observations particulières|OBSERVATIONS PARTICULI[EÈ]RES|"
    r"Onderzoek van de tekst|ONDERZOEK VAN DE TEKST|Bespreking van de artikelen|"
    r"Artikelsgewijze (?:bespreking|toelichting)|ARTIKELSGEWIJZE (?:BESPREKING|TOELICHTING)|"
    r"Bijzondere opmerkingen|BIJZONDERE OPMERKINGEN|Inhoud van het besluit|"
    r"Verfügender Teil|Prüfung des Textes|Besondere Bemerkungen)[ \t]*:?$")
_RPT_END = re.compile(r"(?:[.;:!?]|[.;:!?][ \t]*[»”\"]|[»”][ \t]*[.;:])$")


def _report_run(pe: str):
    """Start of the rubric run that ends pe ("Dispositif", "2. Contenu de l'arrêté",
    "CHAPITRE 1er. - Modification ..."), or None. The run must begin the line or
    follow a sentence end."""
    def opened(k):
        return not pe[:k].strip() or bool(_RPT_END.search(pe[:k].rstrip()))
    for m in _RPT_RUBRIC.finditer(pe, max(0, len(pe) - 60)):
        if m.end() == len(pe) and opened(m.start()):
            return m.start()
    for d in reversed(list(DIV_TITLE.finditer(pe, max(0, len(pe) - 300)))):
        if (re.search(r"[.;:][ \t]+[A-ZÀ-Ý]", pe[d.end():]) or _open_quote(pe[d.start():])
                or pe[d.start():d.start() + 1].islower()):
            continue
        k = d.start()
        head = pe[:k].rstrip()
        r = next((x for x in _RPT_RUBRIC.finditer(head, max(0, len(head) - 60))
                  if x.end() == len(head)), None)
        if r is not None and opened(r.start()):
            return r.start()
        if opened(k):
            return k
    return None


def report_heads(line: str, start: int):
    """Comment headings inside a report or opinion line after offset start (see above)."""
    found = []
    for m in _RPT_AT.finditer(line, max(start, 1)):
        a = m.start()
        if a < start:
            continue
        lab = _RPT_LABEL.match(line, a)
        if not lab or not _capital_tail(line[lab.end():]):
            continue
        pre = line[:a]
        if _open_quote(pre) or pre.count('"') % 2 or TOC.search(line, max(0, a - 40), a + 80):
            continue                         # quoted, or a contents line with dot leaders
        pe = pre.rstrip()
        w = (pe.split() or [""])[-1]
        hcol = _report_run(pe)
        if hcol is None:
            if not _RPT_END.search(pe):
                continue
            if pe.endswith(".") and (ABBR.match(w) or re.fullmatch(r"[^\W\d_]\.", w)):
                continue
            if (re.search(r"(?:^|[.;:»”\"])[ \t]*\d{1,3}\.$", pe)
                    and not re.match(r"[ \t]+\d", line[lab.end():])):
                continue                     # an enumeration number, not a sentence end
            hcol = a
        if hcol < start:
            hcol = a
        hd = heading(line[a:])
        if not hd or hd["label_raw"] != lab[0] or not hd["rest"].strip():
            continue
        hd["col"], hd["hcol"] = a, hcol
        found.append(hd)
        start = lab.end()
    return found


# A decimal article of an inserted chapter can follow its predecessor inside the
# same paragraph, after a sentence end or a lettered rubric ("B. Du conseil
# d'administration Art. 175.5. § 1er."). Only the exact successor is taken.
_DEC_AT = re.compile(r"(?<=\s)Art\.[ \t]*(?P<a>\d{1,4})\.[ \t]?(?P<b>\d{1,3})\.(?=[ \t]+(?:§[ \t]*\d|[A-ZÀ-Ý]))")
_DEC_KEY = re.compile(r"(?P<a>\d{1,4})\.(?P<b>\d{1,3})")
_LETTER_RUBRIC = re.compile(r"(?:^|(?<=[.;:][ \t]))[A-H]\.[ \t]+[A-ZÀ-Ý][^.;:«»]{2,120}$")


def decimal_heads(line: str, start: int, prev_key):
    """Exact decimal successors inside a line after offset start (see above)."""
    found = []
    for m in _DEC_AT.finditer(line, max(start, 1)):
        k = _DEC_KEY.fullmatch(prev_key or "")
        if not k or m["a"] != k["a"] or int(m["b"]) != int(k["b"]) + 1:
            continue
        a = m.start()
        pre = line[:a]
        if _open_quote(pre) or pre.count('"') % 2:
            continue
        pe = pre.rstrip()
        w = (pe.split() or [""])[-1]
        if (r := _LETTER_RUBRIC.search(pe)) is not None:
            hcol = r.start()
        elif pe[-1:] in ".;:" and not ABBR.match(w) and not re.fullmatch(r"[^\W\d_]\.", w):
            hcol = a
        else:
            continue
        hd = heading(line[a:])
        if not hd or hd["key"] != "%s.%s" % (m["a"], int(m["b"])) or not hd["rest"].strip():
            continue
        hd["col"], hd["hcol"] = a, max(hcol, start)
        found.append(hd)
        prev_key = hd["key"]
    return found


# Markdown codex headings without the word: "### II.210.", "### V.1/1." (Flemish codices)
# In a run of numbered articles the publisher also drops the article word
# before a space-separated Latin multiplier, e.g. “### 14ter decies.”
MDHEAD = re.compile(r"^#{2,6}\s+(?P<lab>[IVXLC]+\.\d+(?:/\d+)*[a-z]*|"
                    r"\d+(?i:ter|quater|quinquies|sexies|septies|octies|nove) +(?i:decies))\.?\s*$")


def md_heading(line: str):
    m = MDHEAD.match(line)
    if not m:
        return None
    return {"label_raw": m.group("lab"), "key": norm_label(m.group("lab")), "rest": ""}


# A full-word Justel link must carry the same word and number twice.
_LINK_ARTICLE = re.compile(r'<a name="(Article|Artikel)([0-9]+)" href="#[^"<>]+">\1</a>\s*'
                           r'<a href="#[^"<>]+">\s*\2</a>')
_LINK_ANNEX = re.compile(r'<a name="LNK(\d+)" href="#LNKR\1">(ANNEXES?|BIJLAGEN?|ANLAGEN?)\.?</a>')


_JUSTEL_LINK = re.compile(r'</?a(?: [^<>]*)?>|</?sup>')
# Address forms particular to linked headings. Restrict them to this
# context: e.g. "Commentaire" in ordinary prose is not an article.
_LINK_FORM = re.compile(
    r'(?:(?:Article|Art\.)\s+(?P<other>premier|Ier|unique|Commentaire|'
    r'\d+(?://\d+|/(?:bis|ter)|[a-zA-Z]+ et vicies))|'
    r'(?:rticle\s+|Article\.|Art\.\s+\.)(?P<num>\d+(?:er)?))(?=[.\s]|$)')
_LINK_AFFIX = re.compile(r'(?:Article|Art\.)\s+(\d+[A-Za-z]+)(?=[.\s]|$)')
_LINK_RUNON = re.compile(r'(?P<lead>Art\.\s*\d+(?:[a-z]+)?)(?=\.(?:\d+(?:er\.|°)|L\s))|'
                         r'(?P<letter>Article\s+[A-Z])(?=\. \d+ [A-ZÀ-ÖØ-Þ]{3,} \d{4}\.)')


def printed_anchor(line: str):
    """Read the visible designation; never take a number from link targets."""
    if not (anchor := ANCHOR.match(line)):
        return None
    visible = _JUSTEL_LINK.sub('', line).lstrip()
    # Some malformed links enclose the citation of a different publication
    # just before the actual label. Keep the link text out of the address.
    visible = re.sub(r"^(Art\.)\s+\d{4}-\d\d-\d\d/\d+'&gt;\s+", r'\1 ', visible)
    visible = re.sub(r"^\d{4}-\d\d-\d\d/\d+' [^<>]+&gt;(?=Art\.)", '', visible)
    if m := _LINK_FORM.match(visible):
        label = m['other'] or m['num']
        key = '1' if label in ('premier', 'Ier') else norm_label(label)
        return dict(label_raw=m[0], key=key, rest=visible[m.end():])
    # Glued punctuation: Art. 61.1er., 174.1°. (paragraph, list marker)
    # or M. followed by an act date. Require a matching fragment boundary.
    addr = urllib.parse.unquote(anchor['n'][4:]).rstrip('.')
    if m := _LINK_RUNON.match(visible):
        head = heading(m[0])
        if head and head['key'] == norm_label(addr):
            head['rest'] = visible[m.end():]
            return head
    if head := heading(visible):
        return head
    # Unusual printed suffixes are supported only with a second witness.
    if (m := _LINK_AFFIX.match(visible)) and addr == m[1]:
        return dict(label_raw=m[0], key=norm_label(addr), rest=visible[m.end():])
    return None


def anchor_label(line: str):
    """Justel anchor <a name="Art.35%20DROIT%20FUTUR">: label 35, variant 'droit-futur'."""
    if full := _LINK_ARTICLE.match(line):
        return {"label_raw": full[2], "key": full[2], "rest": line[full.end():].lstrip(". ")}
    m = ANCHOR.search(line)
    if not m:
        return None
    n = urllib.parse.unquote(m.group("n"))[4:]
    parts = re.split(r"[ _]", n, 1)
    var = parts[1] if len(parts) > 1 else None
    key = norm_label(parts[0])
    if printed := printed_anchor(line[m.start():]):
        # Variant anchors can distinguish two versions of one printed number.
        if '/alt:' not in printed['key'] and var and key == printed['key']:
            printed['key'] += '/alt:' + re.sub(r'[^a-z0-9]+', '-', var.lower()).strip('-')
        return printed
    if var:
        key += "/alt:" + re.sub(r"[^a-z0-9]+", "-", var.lower()).strip("-")
    # No visible number: cite the literal publisher fragment instead
    # of manufacturing a designation with spaces or decoding escapes.
    return {"label_raw": m["n"], "key": key, "rest": ""}


ANNEX = re.compile(r"\b(Annexe|ANNEXE|Bijlage|BIJLAGE|Anlage|ANLAGE)\b(?:\s+(?P<n>[IVXLC]+|\d+)\b)?")
REPORT = re.compile(r"\b(RAPPORT AU ROI|Rapport au Roi|VERSLAG AAN DE KONING|Verslag aan de Koning|"
                    r"CONSEIL D'ETAT|Conseil d'Etat, section de législation|RAAD VAN STATE|"
                    r"Avis \d+\.\d+|Advies \d+\.\d+|Exposé des motifs|Memorie van toelichting)")
QUOTE = re.compile(r"(?:remplacé|rédigé|complété|inséré|rétabli|ajouté)[^.]{0,80}(?:suit|suivant)"
                   r"\s*:|(?:vervangen|aangevuld|ingevoegd|hersteld|toegevoegd|luidt|luiden)[^.]{0,80}"
                   r"als volgt\s*:|wie folgt\s*:|ce qui suit\s*:|als volgt\s*:", re.I)


# Enacting formula: the act's own provisions start after it; numbered text before it
# (report to the King or Government, Council of State opinion) is report scope.
FORMULA = re.compile(r"(?:\b(?:Arr[êe]te|ARR[ÊE]TE|Besluit|BESLUIT|Décrète|DECRETE|Decreteert|DECRETEERT|"
                     r"arr[êe]tons|sanctionnons|bekrachtigen|ordonnons|verordnen|beschliesst|beschließt|Erlä(?:ss|ß)t)"
                     r"\s*:\s*(?:$|(?=(?:CHAPITRE|HOOFDSTUK|KAPITEL|TITRE|TITEL|PARTIE|DEEL|TEIL|LIVRE|BOEK|Article|Artikel|Art\.|Section|Afdeling)\b))"
                     r"|ce qui suit\s*:\s*$|wat volgt\s*:\s*$)")
REPORT_START = re.compile(r"^(?:#+\s*)?(?:RAPPORT AU|Rapport au|VERSLAG AAN|Verslag aan|AVIS\b|Avis \d|"
                          r"ADVIES\b|Advies \d|Advies (?:van de )?Raad van State|Avis du Conseil d'[EÉ]tat|EXPOSE DES MOTIFS|Exposé des motifs|MEMORIE VAN|"
                          r"Memorie van|BERICHT AN|Bericht an)")
MD_ANNEX = re.compile(r"^#{1,6}\s+(?:annexe|bijlage|anlage)\s+(?P<n>\d+)\.?(?:\s|$)")
ANNEX_START = re.compile(r"^(?:#+\s*)?(?:\*\*)?(?:(?:ANNEX(?:ES?)?|Annexes?|BIJLAGEN?|Bijlagen?|ANLAGEN?|Anlagen?)"
                         r"(?:\s+(?P<n>[IVXLC]+|\d+(?:/\d+)?|[A-Z])\b)?[.:\s*]*(?:$|\s)"
                         r"|(?:Statuts|Statuten|STATUTS|STATUTEN)(?:$|\s))")
TABLE_START = re.compile(r"^(?:#+\s*)?(?:\d+\.\s*)?(?:Inhoudstafel|Inhoudsopgave|Table des matières|"
                         r"TABLE DES MATIERES|Concordantietabel|Tableau de concordance|Inhaltsverzeichnis|"
                         r"Niet-opgenomen artikelen|Konkordanztabelle)", re.I)


# a long annex title after the act's body ("Annexe à l'arrêté royal ...", "Annexe IV auprès du
# Règlement ..."): the annex carries its own numbered articles
ANNEX_LONG = re.compile(r"^(?:#+\s*)?(?:Annexe|Bijlage|Anlage)(?:\s+(?:[IVXLC]+|\d+))?\s+"
                        r"(?:à l['’]arrêté|à la loi|au décret|auprès d[ue]|bij het besluit|bij de wet|bij het decreet|zum|zur)\b"
                        r"|^(?:#+\s*)?(?:ANNEXE|BIJLAGE|ANLAGE)(?:\s+(?:[IVXLC]+|\d+))?\s+"
                        r"(?:[AÀ] L['’]ARR[EÊ]T[EÉ]|[AÀ] LA LOI|AU D[EÉ]CRET|BIJ HET BESLUIT|BIJ DE WET|BIJ HET DECREET)\b")
ANNEX_NUMBERED = re.compile(r"^(?:#+\s*)?(?:\*\*)?(?:Annexe|ANNEXE?|Bijlage|BIJLAGE|Anlage|ANLAGE)\s+"
                             r"(?P<n>[IVXLC]+|\d+(?:/\d+)?|[A-Z])(?:re|er|ste|de|e)?\b")
ANNEX_INTRO = re.compile(r"(?:[«“„]|(?:comme suit|ce qui suit|als volgt|wie folgt)\s*:)\s*$", re.I)
# The title of a Council of State opinion opens a new report document at any length
# ("AVIS 53.175/1 DU 22 MAI 2013 DU CONSEIL D'ETAT, SECTION DE LEGISLATION, SUR ...").
OPINION_TITLE = re.compile(r"^(?:#+\s*)?(?:AVIS|Avis|ADVIES|Advies|GUTACHTEN|Gutachten)\s+(?:N[°º]\s*)?\d{1,3}\.\d{3}(?:/[\dA-Z.]+)?\b")
# The first line of an opinion: "Conseil d'Etat Section de législation".
OPINION_HEADER = re.compile(r"^\s*(?:Conseil d['’][EÉ]tat|CONSEIL D['’][EÉ]TAT|Raad van State|RAAD VAN STATE)[ ,.-]+"
                            r"(?:[Ss]ection de législation|SECTION DE LEGISLATION|[Aa]fdeling [Ww]etgeving|AFDELING WETGEVING)\s*\.?\s*$")
# The signature formula that ends a report to the King.
REPORT_CLOSING = re.compile(r"^\s*(?:J['’]ai l['’]honneur d['’]être|Nous avons l['’]honneur d['’]être|Ik heb de eer te zijn|"
                            r"Wij hebben de eer te zijn|Ich habe die Ehre|Wir haben die Ehre)\b")
REPORT_HEAD_LONG = re.compile(r"^(?:RAPPORT AU ROI|VERSLAG AAN DE KONING|BERICHT AN DEN K[ÖO]NIG)\b")
ART1_MD = re.compile(r"^#{1,6}\s+(?:\*\*)?Art(?:\.|icle|ikel)\s*1(?:er|ste)?\b")


def _after_head(lines, i) -> bool:
    """True when the previous non-empty line is a bare article heading: the line is that
    article's text ("Bijlage I bij het besluit ... wordt vervangen"), not an annex title."""
    for j in range(i - 1, -1, -1):
        if lines[j].strip():
            m = HEAD.match(lines[j])
            return bool(m) and not m.group("rest").strip(" .:*-\u2013")
    return False


def numbered_annex(lines, i) -> bool:
    """Numbered forms can be a single long paragraph. A bare article opening or an
    amendment introducing quoted material is not a boundary before the form."""
    if not ANNEX_NUMBERED.match(lines[i]) or _after_head(lines, i):
        return False
    prev = next((lines[k] for k in range(i - 1, -1, -1) if lines[k].strip()), "")
    return not ANNEX_INTRO.search(prev)


# "Bijlage 4.4.2 van hetzelfde besluit ... wordt vervangen door ...": the sentence of the bare
# article heading before it, not an annex title
_AMENDING_VERB = re.compile(r"\b(?:wordt|worden|est|sont|wird|werden)\b")


# The act's execution article ("De Vlaamse minister ... is belast met de uitvoering van dit
# besluit", "Le Ministre ... est chargé de l'exécution du présent arrêté"); a Markdown title
# printed after it (no article, division of the act, annex label, opinion or report) opens the
# annex the act cites: "### Deel 1", "### Tabel 1", "### Verklaring indelingslijst"
EXEC_SENT = re.compile(r"\b(?:est chargée?s?|sont chargée?s|is belast|zijn belast|wordt belast|worden belast|ist mit|sind mit|sind,? jeder)"
                       r"[^.\n]{0,200}\b(?:de l['’]exécution|met de uitvoering|der Durchführung|der Ausführung)\b")
_MD_LINE = re.compile(r"^#{1,6}[ \t]+\S")
_MD_NOT_ANNEX = re.compile(r"^#{1,6}[ \t]+(?:\*\*)?(?:section de\.? législation|afdeling wetgeving|Avis\b|Advies\b|"
                           r"Rapport\b|Verslag\b|Conseil d['’][EÉ]tat|Raad van State|Exposé|Memorie|"
                           r"Inhoud|Table des|Sommaire)", re.I)


def _exec_article(lines, i):
    """The number of the execution article whose sentence is line i (on its heading line or right
    after a bare heading), else None."""
    x = lines[i]
    if len(x) > 600 or not EXEC_SENT.search(x):
        return None
    hd = heading(x)
    if hd is None:
        if not _after_head(lines, i):
            return None
        j = next(k for k in range(i - 1, -1, -1) if lines[k].strip())
        hd = heading(lines[j])
    return _lead_int(hd["key"]) if hd is not None else None


# "Annexe FÖDERALER ÖFFENTLICHER DIENST ... 10. NOVEMBER 2005 - Königlicher Erlass ...": the annexed
# text (an official translation) printed on one line with its caption, right after the sign-off
_ANNEX_CAPS = re.compile(r"^(?:(?:Annexe|Bijlage|Anlage)[ \t]+(?=[A-ZÀ-ÝÄÖÜ]{3,}[ \t,]+[A-ZÀ-ÝÄÖÜ]{3,})|(?:Statuts|Statuten|STATUTS|STATUTEN)[ \t])")


def _after_closing(lines, i) -> bool:
    """True when one of the two previous non-empty lines is a sign-off or place-and-date line."""
    prev = [t for t in reversed(lines[max(0, i - 6):i]) if t.strip()][:2]
    return any(CLOSING.match(t) for t in prev)


def zones(lines) -> list[str]:
    """Scope step per line: '' (act body), 'rpt:N' (report or opinion before the enacting
    formula), 'ann:X' (annex), 'tbl' (contents or concordance table: no provisions)."""
    n = len(lines)
    # a long line counts only when the formula is followed by the act's first division or article
    form = [i for i, x in enumerate(lines) if (m := FORMULA.search(x)) and (len(x) < 600 or m.end() < len(x))]
    out = [""] * n
    rpt = 0
    cur = ""
    # inside a report, only a sovereign formula ("Besluit :", "arrêtons :") ends it: an
    # opinion quotes amendments with "wat volgt :" / "ce qui suit :"
    strong = {i for i in form if not re.search(r"(?:ce qui suit|wat volgt)\s*:\s*$", lines[i])
              or re.search(r"(?:arr[êe]tons|sanctionnons|bekrachtigen|ordonnons|Arr[êe]te|Besluit)\b", lines[i])}
    # the enacting formula is the first sovereign one; a bare "ce qui suit :" only if none
    first_form = min(strong) if strong else (form[0] if form else -1)
    body_seen = False
    ann = 0
    tbl_from, tbl_art = None, False
    exec_n = None                            # number of the act's execution article just read
    for i, x in enumerate(lines):
        if cur == "" and i > first_form and x[:1] in "A#*" and HEAD.match(x):
            exec_n = None
        if cur == "" and i > first_form and (n_ := _exec_article(lines, i)) is not None:
            exec_n = n_
        if x.rstrip().endswith("|") and not x.lstrip().startswith("|"):
            pass                             # a table row ("Bijlage 3, 3.3, zesde lid, 4° |",
                                             # "Bijlage XI |"): a cell, never an annex title
        elif i == first_form or cur.startswith("rpt:") and (i in strong or ART1_MD.match(x)):
            cur = ""                         # formula, or the act's own first article
        elif (len(x) < 600 or REPORT_HEAD_LONG.match(x) or OPINION_TITLE.match(x)) and REPORT_START.match(x) \
                and (i < first_form or not body_seen):
            rpt += 1
            cur = "rpt:%d" % rpt
        elif len(x) < 200 and (ANNEX_START.match(x) or MD_ANNEX.match(x) or _LINK_ANNEX.fullmatch(x)) and not x.lstrip("#* ").startswith(("Annexe à", "Bijlage bij")) \
                and not (_AMENDING_VERB.search(x) and _after_head(lines, i)) \
                or len(x) < 300 and re.match(r"^(?:#+\s*)?(?:Annexe à l|Bijlage bij h|Anlage zu)", x) \
                or len(x) >= 200 and i > first_form and not cur.startswith("rpt:") and numbered_annex(lines, i) \
                or len(x) < 3000 and i > first_form and ANNEX_LONG.match(x) and not _after_head(lines, i) \
                or len(x) < 3000 and i > first_form and _ANNEX_CAPS.match(x) and _after_closing(lines, i) \
                or re.match(r"^(?:#+\s*)?(?:Annexe - Bijlage|Bijlage - Annexe|Annexe - Anlage|Anlage - Annexe)\b", x):
            m = ANNEX_NUMBERED.match(x) or ANNEX_START.match(x) or MD_ANNEX.match(x)
            ann += 1
            cur = "ann:" + (norm_label(m.group("n")) if m and m.group("n") else "_%d" % ann)
        elif (cur == "" and exec_n is not None and len(x) < 200 and _MD_LINE.match(x) and not HEAD.match(x)
              and not _MD_NOT_ANNEX.match(x) and not REPORT_START.match(x.lstrip("#* "))
              and not any((m := TOP_ART.match(t)) and int(m.group("n")) == exec_n + 1 for t in lines[i:])):
            ann += 1                         # the annex printed after the execution article
            cur = "ann:_%d" % ann
        elif len(x) < 120 and TABLE_START.match(x):
            tbl_from = cur if cur.startswith("ann:") else None
            tbl_art = False
            cur = "tbl"
        elif cur == "tbl" and tbl_from and HEAD.match(x):
            # an annex's own contents list ("Table des matières" + part titles) lists no articles:
            # the next article heading of the annex ("Art. 1N. PARTIE I. ...") ends the list
            if not tbl_art and heading(x) is not None:
                cur = tbl_from
            else:
                tbl_art = True
        if cur == "" and i > first_form and HEAD.match(x):
            body_seen = True
        out[i] = cur
        # A linked annex rubric may be glued to the final publication line.
        # Its scope applies from the following line, not to the preceding article.
        if x.endswith('</a>') and (pos := x.rfind('<a name="LNK')) > 0 and _LINK_ANNEX.fullmatch(x[pos:]):
            ann += 1
            cur = 'ann:_%d' % ann
    return out


OPENQ = ("«", "“", "„")
CLOSEQ = ("»", "”")


_STOP_OPEN = re.compile(r"[a-zà-ÿ0-9)][.;!?][ \t]*«[ \t]*$")


def _marks(x, stack, repair=True):
    """Advance the stack of open quotation marks over one line. Each opener waits for its own
    closer: « for », „ for “ or ”, “ for ” (or a straight " on the same line). A closer pops
    through to its own opener, so an unclosed inner mark ends with the outer pair; a closer
    with no opener on the stack ends every open quotation (unbalanced marks stop here)."""
    opened_here = len(stack)
    for i, c in enumerate(x):
        if c == "«":
            stack.append("»")
        elif c == "„":
            stack.append("“”")
        elif c == "“":
            if stack and stack[-1] == "“”":
                stack.pop()                  # „ ... “ (German pair)
            else:
                stack.append("”")
        elif c in "»”":
            k = next((j for j in range(len(stack) - 1, -1, -1) if c in stack[j]), None)
            if k is None:
                stack.clear()                # a closer without its opener: stop here
            else:
                del stack[k:]
        elif c == '"':
            if len(stack) > opened_here and stack[-1] == "”":
                stack.pop()                  # “Thomas More Kempen" closed by a straight mark
            elif len(stack) > opened_here and stack[-1] == "»" and "»" not in x[i:] and \
                    x[x.rfind("«", 0, i):].count('"') % 2 == 1:
                stack.pop()                  # « Gouvernement fédéral ..." : a single straight
                                             # mark, no » after it on the line, closes the «
    if repair and len(stack) > opened_here + 1 and stack[-1] == "»" and _STOP_OPEN.search(x):
        del stack[-1]                        # "... cette autre fonction est exercée.«": a mistyped
        k = max(j for j in range(len(stack)) if stack[j] == "»")    # closer after the sentence
        del stack[k:]                        # closes the « opened earlier on the line
    elif repair and x.rstrip().endswith("«") and len(stack) > opened_here + 1 and stack[opened_here:] == ["»"] * (len(stack) - opened_here):
        del stack[opened_here:-1]            # 'intitulé « Subventions «': an unclosed « before the
                                             # line-final opener is a mistyped closer
    return stack


def _closes(lines, zn, start, stack, target, limit, top=None) -> bool:
    """True when, reading literal pairs from line start on (same zone, at most limit lines),
    the stack of open marks falls to target entries: the open quotation is closed later.
    The look-ahead ends with the act's own next article (number top + 1): a closer in a
    later article of the act does not count."""
    if "S" in stack or limit <= 0:
        return False
    sim = list(stack)
    z = zn[start - 1] if start else zn[0]
    for j in range(start, min(len(lines), start + limit)):
        if zn[j] != z:
            return False
        sim = _marks(lines[j], sim, repair=False)[-3:]
        if len(sim) <= target:
            return True
        if j + 1 < len(lines) and (AMEND_NEXT.match(lines[j + 1]) or FINAL_ART.match(lines[j + 1])) \
                and _prev_ends(lines, j + 1):
            return False                     # the act's own next amending or closing article
        if top is not None:
            m = TOP_ART.match(lines[j])
            if m and int(m.group("n")) == top + 1:
                k = j + 1                    # a closer printed alone on the next line still
                if k < len(lines) and k < start + limit and zn[k] == z \
                        and CLOSER_LINE.match(lines[k]):   # belongs to the open quotation
                    return len(_marks(lines[k], sim, repair=False)[-3:]) <= target
                return False
    return False


# a line that holds only closing quotation marks (and end punctuation)
CLOSER_LINE = re.compile(r"^\s*[»”\"’]+(?:\s*[»”\"’])*\s*[.;,]?\s*$")


# An amending formula that ends its line with a straight mark opens the quoted text on the
# next lines; that quotation ends with the first line that ends with a straight mark ('".').
STRAIGHT_OPEN = re.compile(r'(?:suit|suivante?s?|volgt|folgt|luidt|luiden)(?:\s+\w+){0,2}\s*:\s*"\s*$')
# '... remplacée par les dispositions suivantes : "Section II. - Traducteurs et interprètes.': the
# mark opens the new text on the formula's line, with the replaced division's title
STRAIGHT_TITLE = re.compile(r'(?:suit|suivante?s?|volgt|folgt|luidt|luiden)(?:\s+\w+){0,2}\s*:\s*"\s*(?=(?:Section|Afdeling|'
                            r'Sous-section|Onderafdeling|CHAPITRE|Chapitre|HOOFDSTUK|Hoofdstuk|TITRE|Titre|TITEL|Titel|LIVRE|'
                            r'Livre|BOEK|Boek|Abschnitt|Kapitel)\b)[^"\n]{3,200}$')
STRAIGHT_OPEN_BY = re.compile(r'(?:\b(?:est|sont)(?: supprimée?s? et)? remplacée?s? par|\b(?:wordt|worden) vervangen door|'
                              r'\bwird ersetzt durch)\s*:\s*"\s*$')
STRAIGHT_LEAD = re.compile(r'(?:(?:suit|suivante?s?|volgt|folgt|luidt|luiden)(?:\s+\w+){0,2}|'
                           r'\b(?:wordt|worden) vervangen door|\b(?:est|sont) remplacée?s? par|\bwird ersetzt durch)\s*:\s*$')


def _names_first(lines, i, j) -> bool:
    """True when the first article heading in lines i..j-1 has a label that the amending formula
    just before line i names ("artikel 7/1")."""
    k = next((k for k in range(i, j) if lines[k][:1] in "A#*" and heading(lines[k]) is not None), None)
    if k is None:
        return False
    core = re.sub(r"^\W*(?:Art(?:\.|icle|ikel)?)\s*", "", heading(lines[k]).get("label_raw") or "").rstrip(". ")
    prev = next((t for t in reversed(lines[max(0, i - 4):i]) if t.strip()), "")
    return len(core) > 1 and not core.isdigit() and re.search(
        r"\b(?:artikel|article|Artikel)s? " + re.escape(core) + r"(?![\w/.-])", prev) is not None


def _lead_closes(lines, zn, i, top) -> bool:
    """True when the text opened by a straight mark at the start of line i closes (a line ending
    with an odd number of straight marks) before the act's own next article (top + 1) and within
    QMAX lines; a sole article (no next article) may run to the promulgation."""
    sole = any(_SOLE_ART.search(t) for t in lines[max(0, i - 6):i + 1])
    passed = False                       # the act's next number was met inside the quoted text
    for j in range(i + 1, len(lines)):
        if zn[j] != zn[i] or (j - i > QMAX and not sole) or EXECUTION.match(lines[j]):
            return False
        x = lines[j]
        if top is not None and not sole and ((m := TOP_ART.match(x)) and int(m.group("n")) == top + 1 or x.startswith(
                '<a name="Art') and (tag := anchor_label(x)) and tag['key'] == str(top + 1)):
            if not passed and MD_TOP.match(x) and _names_first(lines, i, j):
                return True              # '"HOOFDSTUK 2/4. - ...' then 'Art. 7/1.', which the formula
                                         # names ("dat uit artikel 7/1 wordt vervangen door:"), with no
                                         # closing mark: the act's next Markdown article ends it
            if passed or not (m and heading(x) is not None):
                return False
            passed = True                # "Art. 2." of the replaced articles 1 to 3: only if the
                                         # act's own "Art. 2." follows the closing mark
        if STRAIGHT_CLOSE.search(x) and x.count('"') % 2:
            if not passed:
                return True
            k = next((k for k in range(j + 1, min(j + 4, len(lines))) if lines[k].strip()), None)
            return k is not None and zn[k] == zn[i] and bool(m := TOP_ART.match(lines[k])) and \
                int(m.group("n")) == top + 1 and heading(lines[k]) is not None
    return False
_STRAIGHT_DIV = re.compile(r'"\. +(?=' + DIV_TITLE.pattern + r')', re.I)
STRAIGHT_CLOSE = re.compile(r'"\s*[.;,]?\s*$')


# A straight mark on the first line of the replacement rather than the
# amending formula. Only accept bounded passages introduced as amendments.
LINE_REPLACE = re.compile(r"(?:vervangen door wat volgt|remplacé[es]* par ce qui suit|"
                          r"rédigé[es]* comme suit|remplacé[es]* comme suit|vervangen als volgt|(?:dat|die) luidt als volgt)\s*:\s*$", re.I)


def _straight_next(lines, zn, i, top):
    first = next((j for j in range(i + 1, min(i + 5, len(lines))) if lines[j].strip()), None)
    if first is None or zn[first] != zn[i] or not lines[first].startswith('"'):
        return False
    # Allow a hierarchy of inserted divisions before the first article.
    for j in range(first, min(first + 16, len(lines))):
        if zn[j] != zn[first]:
            return False
        t = lines[j].lstrip('" ')
        if not t:
            continue
        if heading(t):
            break
        if not (DIV.match(t) or SECT.match(t)):
            return False
    else:
        return False
    if _md_next(lines, zn, i, top) is not None:
        return True
    for j in range(first, min(i + 1 + QMAX, len(lines))):
        if zn[j] != zn[i] or MD_TOP.match(lines[j]):
            break
        if STRAIGHT_CLOSE.search(lines[j]):
            return True
        if (m := TOP_ART.match(lines[j])) and int(m.group("n")) == top + 1:
            break
    return False


def _execution_quoted(lines, zn, i, stack):
    if "S" not in stack:
        return _closes(lines, zn, i, stack, 0, QMAX)
    for j in range(i, min(len(lines), i + QMAX)):
        if zn[j] != zn[i]:
            break
        if STRAIGHT_CLOSE.search(lines[j]):
            return True
    return False


_INSERT = re.compile(r"(?:est inséré[es]* dans (?:la|le) même (?:ordonnance|décret|arrêté|loi|Code))\s*:\s*$")


def _separate_insertions(lines, zn, i):
    """A quoted division, then articles each with their own pair of quotes."""
    j = i + 1
    end = min(i + QMAX, len(lines))
    start = last = None
    while j < end and zn[j] == zn[i]:
        x = lines[j]
        if not x.strip():
            j += 1
            continue
        if not x.startswith('"'):
            break
        body = x[1:].lstrip()
        if start is None:
            if not (DIV.match(body) or SECT.match(body)) or not STRAIGHT_CLOSE.search(body):
                break
            start = j
        elif heading(body) and not x.rstrip().endswith('|'):
            while j < end and zn[j] == zn[i] and not STRAIGHT_CLOSE.search(lines[j]):
                j += 1
                if j < end and (TOP_ART.match(lines[j]) or lines[j].startswith('" Art.')):
                    return start, last
            if j >= end or zn[j] != zn[i]:
                break
            last = j
        else:
            break
        j += 1
    return start, last


# A printed list can omit its terminating guillemet. Resume only a
# consecutive amendment after a differently numbered inserted article.
_LIST_AMEND = re.compile(r"(?:L['’]article|Le paragraphe \d+ de l['’]article) \d+"
                         r"(?:, \d+,)? est (?:remplacé|abrogé)\b")


def _list_resume(lines, first, i, top, x):
    m = TOP_ART.match(x)
    if not (m and int(m['n']) == top + 1 and _LIST_AMEND.match(x[m.end():].lstrip('. '))):
        return False
    opener = lines[first - 1] if first else ''
    inserted = next((line for line in lines[first:min(i, first + 3)] if line.strip()), '')
    entry = TOP_ART.match(inserted)
    return (entry and int(entry['n']) > top + 1 and _LIST_AMEND.search(opener)
            and opener.rstrip().endswith('«'))


_FORMULA_END = re.compile(r"(?:^|[,;.]\s+|^\S.{0,80}\s)(?:Arr[êe]te|ARR[ÊE]TE|arr[êe]tons|Besluit|BESLUIT|Décrète|DECRETE|Decreteert|DECRETEERT)\s*:\s*$")
_ART_ONE = re.compile(r"^\s*(?:#{1,6}\s+)?(?:\*\*)?(?:Article|Artikel|Art\.)\s*1(?:er|ste)?\b")


def _named_next(lines, i, top) -> bool:
    """True when the next non-empty line after i is an article heading (not the act's own next
    article) whose label the amending formula on line i - 1 names ("... comprenant l'article
    R.II.54/7-1 rédigée comme suit :")."""
    nx = next((t for t in lines[i + 1:i + 4] if t.strip()), "")
    h = heading(nx) if nx[:1] in "A#*" else None
    if h is None or h["key"] == str(top + 1):
        return False
    core = re.sub(r"^\W*(?:Art(?:\.|icle|ikel)?)\s*", "", h.get("label_raw") or "").rstrip(". ")
    prev = next((t for t in reversed(lines[max(0, i - 3):i]) if t.strip()), "")
    return len(core) > 1 and re.search(r"\barticles? " + re.escape(core) + r"(?![\w/.-])", prev) is not None


def _succ_key(a, b) -> bool:
    """True when key b is the next number after key a with the same prefix ("v.18" -> "v.19", "23" -> "24")."""
    ma, mb = re.fullmatch(r"(.*?)(\d+)", str(a)), re.fullmatch(r"(.*?)(\d+)", str(b))
    return bool(ma and mb) and ma.group(1) == mb.group(1) and int(mb.group(2)) == int(ma.group(2)) + 1


def quote_depth(lines, zn) -> list[int]:
    """Quotation depth at the start of each line: an amending article quotes the new text
    between « » (or “ ”). Paired marks are tracked across lines, so a matched inner pair leaves
    the outer quotation open. Depth resets at a zone change, so an unclosed mark cannot run on."""
    out = [0] * len(lines)                   # 0 outside quotes, else the quotation's number
    stack = []
    qn = qstart = 0
    qlim, qmd = QMAX, False               # qmd: bounded by the act's next Markdown article
    top = None
    top_key = None                        # last article key of the act itself ("v.18", "23")
    rtop = None                           # last part title of the document itself ("III. TITLE")
    lead_open = False                     # the open quotation began with a mark at a line start
    for i, x in enumerate(lines):
        if i and zn[i] != zn[i - 1]:
            # A one-line end of a literal replacement can look like a
            # zone transition. Keep the closing guillemet in its scope.
            if (stack == ["»"] and zn[i].startswith("ann:") and "»" in x
                    and not _marks(x, list(stack), repair=False)):
                old = zn[i]
                for j in range(i, len(lines)):
                    if zn[j] != old:
                        break
                    zn[j] = zn[i - 1]
            else:
                stack = []
        elif stack and EXECUTION.match(x) and not _execution_quoted(lines, zn, i, stack):
            stack = []                       # an unmatched insertion ends before promulgation
        elif stack and "S" not in stack and len(x) < 600 and _FORMULA_END.search(x) and (
                nx := next((t for t in lines[i + 1:i + 4] if t.strip()), None)) is not None and \
                _ART_ONE.match(nx) and not _closes(lines, zn, i, stack, 0, QMAX):
            stack = []                       # "Après délibération, Arrête :" then "Article 1er.": a
                                             # quotation opened in the recitals whose marks never
                                             # close ends before the act's enacting formula
        elif stack and AMEND_NEXT.match(x) and _prev_ends(lines, i) and \
                not _closes(lines, zn, i, stack, 0, QMAX - (i - qstart), top):
            stack = []                       # the next article of the amending act: an
                                             # unclosed mark in the previous one ends there
        elif stack == ['»'] and top is not None and _list_resume(lines, qstart, i, top, x) and \
                not _closes(lines, zn, i, stack, 0, QMAX - (i - qstart), top):
            stack = []
        elif stack and qmd and top is not None and (m := MD_TOP.match(x)) and int(m.group("n")) == top + 1:
            stack = []                       # the act's next article ends an unclosed quotation
        elif stack == ["U"] and top is not None and (m := TOP_ART.match(x)) and int(m.group("n")) == top + 1:
            stack = []                       # the act's own next article ends unmarked quoted text
        elif stack and top is not None and (_prev_ends(lines, i) or (
                FINAL_ART.match(x) and _TABLE_END.fullmatch(
                    next((t for t in reversed(lines[max(0, i-3):i]) if t.strip()), "")))):
            # Parallel corrigenda may omit the outer guillemet after
            # a nested quotation. Require the act's consecutive number,
            # the same correction formula and no matching literal closer.
            m = FINAL_ART.match(x)
            if not m and qstart > 0 and CORRIGENDUM.match(lines[qstart - 1]):
                m = CORRIGENDUM.match(x)
            if m and int(m.group("n")) == top + 1 and \
                    not _closes(lines, zn, i, stack, 0, QMAX - (i - qstart), top):
                stack = []                   # the act's own next, closing article
                                             # (entry into force, execution), not quoted text
        if (stack and top is not None and not ({"S", "U"} & set(stack)) and not _OPENS_TEXT.search(
                next((t for t in reversed(lines[max(0, i - 4):i]) if t.strip()), ":"))
                and (m := TOP_ART.match(x)) and int(m.group("n")) == top + 1
                and not (qstart > 0 and CORRIGENDUM.match(lines[qstart - 1]))
                and heading(x, toc=False) is not None
                and not _closes(lines, zn, i, stack, 0, QMAX - (i - qstart), None)):
            stack = []                       # a quotation whose marks never close (a lost »,
                                             # "particulier«res") ends before the act's own next
                                             # article: "Art. 8." after "Art. 7. ... : « Pour ..."
            k = i - 1                        # the act's own division titles just before it
            while k >= qstart and (not lines[k].strip() or len(lines[k]) < 300 and (
                    DIV.match(lines[k].lstrip("#* ")) or SECT.match(lines[k].lstrip("#* ")))):
                out[k] = 0                   # ("TITRE 2. - Dispositions finales") are outside it
                k -= 1
        if (stack and stack[-1] == "S" and top_key is not None and x[:1] in "A#*" and (hs := heading(x)) is not None
                and _succ_key(top_key, hs["key"]) and (_prev_ends(lines, i) or DIV.match(
                    next((t for t in reversed(lines[max(0, i - 4):i]) if t.strip()), "").lstrip("#* ")))
                and not any(lines[k][:1] in "A#*" and zn[k] == zn[i] and (h2 := heading(lines[k])) is not None
                            and h2["key"] == hs["key"] for k in range(i + 1, len(lines)))):
            stack = []                       # "Article V.19." after "Article V.18. ... remplacé par ce qui
                                             # suit :" and a straight-quoted article that never closes: the
                                             # act's own next article (its label is not repeated later)
            k = i - 1
            while k >= qstart and (not lines[k].strip() or len(lines[k]) < 300 and (
                    DIV.match(lines[k].lstrip("#* ")) or SECT.match(lines[k].lstrip("#* ")))):
                out[k] = 0
                k -= 1
        if (stack and rtop and not ({"S", "U"} & set(stack)) and (m := ROMAN_PART.match(x))
                and roman_int(m.group(1)) == rtop + 1 and not _OPENS_TEXT.search(
                    next((t for t in reversed(lines[max(0, i - 4):i]) if t.strip()), ":"))
                and not _closes(lines, zn, i, stack, 0, QMAX - (i - qstart), None)):
            stack = []                       # the document's own next part title in capitals
                                             # ("IV. PARLEMENTAIRE CONTROLE ..." after "III. ...")
                                             # ends a quotation whose marks never close
        d = len(stack)
        out[i] = qn if d > 0 else 0
        if d == 0:
            if (m := ROMAN_PART.match(x)) and zn[i] == "":
                rtop = roman_int(m.group(1))
            if x[:1] in "A#*" and (hk := heading(x)) is not None:
                top_key = hk["key"]          # last article label of the act itself
            m = TOP_ART.match(x)
            if m and (not LINE_REPLACE.search(x) or heading(x)):
                top = int(m.group("n"))      # last article number of the act itself
            elif x.startswith('<a name="Art') and (tag := anchor_label(x)) and tag['key'].isdigit():
                top = int(tag['key'])
        s_close = bool(stack) and stack[-1] == "S" and (
            STRAIGHT_CLOSE.search(x) or _STRAIGHT_DIV.search(x) and x.count('"') % 2)
        if s_close and lead_open and not x.count('"') % 2:
            s_close = False                  # a pair inside ('"X".') does not close a quotation
                                             # opened at a line start
        if s_close and i == qstart and qstart > 0 and top is not None and x.lstrip().startswith('"') \
                and not x.count('"') % 2 and _named_next(lines, i, top):
            s_close = False                  # '" Sous-section 3. Introduction ... ".' closes only the
                                             # quoted title: the article the formula names follows
        d0 = len(stack)
        lit = _marks(x, list(stack), repair=False)[-3:]
        stack = _marks(x, stack)[-3:]        # depth cap 3
        if lit != stack and _closes(lines, zn, i + 1, lit, d0, QMAX, top):
            stack = lit                      # both openers are closed later: real nesting
        if s_close and stack and stack[-1] == "S":
            stack.pop()                      # '...".' closes a quotation opened by a straight mark
        if not stack and not d and top is not None and LINE_REPLACE.search(x) and \
                _straight_next(lines, zn, i, top):
            stack.append("S")
        if (not stack and x.count('"') % 2 and STRAIGHT_OPEN_BY.search(x) and top is not None
                and _lead_closes(lines, zn, i, top)):
            stack.append("S")                # "L'article 9 de l'arrêté est supprimé et remplacé par : \""
        if not stack and (so := STRAIGHT_OPEN.search(x) or x.count('"') % 2 and STRAIGHT_TITLE.search(x)) and (
                not so.group(0).startswith(("suivants", "suivantes")) and so.re is STRAIGHT_OPEN
                or _lead_closes(lines, zn, i, top)):
            stack.append("S")                # 'remplacé par ce qui suit : "' opens the new text ("les
                                             # dispositions suivantes : \"" if it closes before the
                                             # act's own next article)
        if (not stack and d == 0 and x.startswith('"') and x.count('"') % 2 == 1 and STRAIGHT_LEAD.search(
                next((t for t in reversed(lines[max(0, i - 4):i]) if t.strip()), ""))
                and _lead_closes(lines, zn, i, top)):
            stack.append("S")                # '... dispositions suivantes :' then '" LIVRE V. - ...'
            lead_open = True
        if not stack and d == 0 and top is not None and zn[i] == "" and _unmarked_open(lines, i, top):
            stack.append("U")                # "complété par l'article suivant :" then "Art. 57ter."
                                             # with no opening mark: the inserted text is quoted
        if d == 0 and stack:
            qn += 1
            qstart = i + 1
            if lead_open and not out[i]:
                out[i] = qn              # the line that opens with the mark is quoted text
            qlim, qmd = QMAX, False
            if top is not None and stack[-1] != "U" and \
                    not _closes(lines, zn, i + 1, stack, 0, QMAX, top):
                j = _md_next(lines, zn, i, top)
                if j is not None and not any(
                                             MD_TOP.match(lines[k]) for k in range(i + 1, j)):
                    qlim, qmd = j - qstart + 1, True
            if stack[-1] != "U" and not zn[i] and any(_SOLE_ART.search(t) for t in lines[max(0, i - 6):i + 1]):
                # the act's sole article quotes the new text ("Article unique. Les articles 1er
                # à 34 ... sont remplacés par les dispositions suivantes : \""): it runs up to the
                # promulgation, however long, when its closing mark is missing
                j = next((k for k in range(i + 1, len(lines)) if zn[k] or EXECUTION.match(lines[k])), None)
                if j is not None and not zn[j] and j - qstart + 1 > qlim:
                    qlim = j - qstart + 1
        if stack and i + 1 - qstart > qlim:
            for j in range(qstart, i + 1):   # never closed within QMAX lines: not a quotation
                out[j] = 0
            stack = []
        if not stack:
            qmd = lead_open = False
    for i, x in enumerate(lines):
        if not out[i] and _INSERT.search(x):
            first, last = _separate_insertions(lines, zn, i)
            if last and not any(out[first:last + 1]):
                qn += 1
                out[first:last + 1] = [qn] * (last + 1 - first)
    return out


QMAX = 400
QMAX_MD = 5000
_SOLE_ART = re.compile(r"\b(?:Article unique|Enig artikel|Einziger Artikel)\b")
# a part title of the document in capitals, alone on its line: "IV. PARLEMENTAIRE CONTROLE VAN DE ..."
ROMAN_PART = re.compile(r"^(?:#{1,6}\s+)?([IVXLC]{1,7})\.[ \t]+[A-ZÀ-ÝÄÖÜ][A-ZÀ-ÝÄÖÜ '’,()-]{2,150}$")
_ROMAN_VAL = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}


def roman_int(s: str) -> int:
    v = [_ROMAN_VAL[c] for c in s]
    return sum(-x if k + 1 < len(v) and x < v[k + 1] else x for k, x in enumerate(v))

# the line before an article that introduces it as quoted text: an amending formula's colon, an
# opening mark or a comma ("... rédigé comme suit :", "... suit : «"); a sentence end, a title
# ("Section III. - ... abandonnés") or a Justel note "<AR ...>" does not
_OPENS_TEXT = re.compile(r"[:«“„\",]\s*$")
# the act's own article as a bare Markdown heading ("### Artikel 2."): the quoted text of an
# inserted part runs up to it even when its closing mark is missing from the source
MD_TOP = re.compile(r"^#{1,6}\s+(?:\*\*)?Art(?:\.|icle|ikel)\s*(?P<n>\d+)(?:er|re|e|ste)?\.?(?:\*\*)?\s*$")


def _md_next(lines, zn, i, top):
    """Line of the act's next article as a bare Markdown heading after line i, or None."""
    for j in range(i + 1, min(len(lines), i + 1 + QMAX_MD)):
        if zn[j] != zn[i]:
            return None
        m = MD_TOP.match(lines[j])
        if m:
            return j if int(m.group("n")) == top + 1 else None
    return None
# an article of the amending act itself: "Art. 15. Dans l'article 19, § 4, du même arrêté"
CORRIGENDUM = re.compile(r"^Art(?:\.|icle)\s*(?P<n>\d+)\.?\s+[AÀ] l['’]article \d+[^.]{0,100}"
                         r"\bil y a lieu de lire\s*:")
AMEND_NEXT = re.compile(r"^\s*(?:#{1,6}\s+)?(?:\*\*)?Art(?:\.|ikel)\s*\d+[a-z]*\.?(?:\*\*)?\s+"
                        r"(?:Dans (?:le même (?:Code|décret)|la même loi), l['’]annexe \d+ est (?:remplacée|modifiée)"
                        r"|(?:[AÀ] l['’]article|Dans l['’]article|L['’]article|In artikel|Aan artikel|Artikel)\s+"
                        r"\d+[a-z]*[^.]{0,200}?\b(?:du même|de la même|van hetzelfde|van dezelfde)\b)")


# A monetary table can end in a digit, with no sentence-ending punctuation.
_TABLE_END = re.compile(r"\s*(?:TOTAL|TOTAAL|GESAMT)(?: (?:TOTAL|TOTAAL|GESAMT))?\s+[\d., ]+\s*", re.I)
# an article of the act itself that closes it: entry into force, effect, execution
TOP_ART = re.compile(r"^\s*(?:#{1,6}\s+)?(?:\*{1,2})?Art(?:\.|icle|ikel)\s*(?P<n>\d+)(?:er|re|e)?(?![\d/a-z])")
FINAL_ART = re.compile(r"^\s*(?:#{1,6}\s+)?(?:\*\*)?Art(?:\.|ikel)\s*(?P<n>\d+)\.?(?:\*\*)?\s+"
                       r"(?:Le présent (?:arrêté|décret)|La présente (?:loi|ordonnance)|Dit (?:besluit|decreet)|"
                       r"Deze (?:wet|ordonnantie)|Dieser? (?:Erlass|Dekret|Gesetz)|"
                       r"(?:Notre|Nos|Le|La|Onze|De|Unser|Der|Die) (?:Vice-Premier )?(?:Ministres?|Ministers?|ministres?|ministers?|Ministerin)\b"
                       r"[^.]{0,250}\b(?:est chargée?|sont chargés|is belast|zijn belast|ist mit|sind mit|wordt belast))")


# an amending formula at line end with no opening mark ("est complété par l'article suivant :")
UNMARKED = re.compile(r"(?:(?:remplacé|rédigé|complété|inséré|rétabli|ajouté)[^.«»“”\"]{0,120}(?:suit|suivante?s?)"
                      r"|(?:vervangen|aangevuld|ingevoegd|hersteld|toegevoegd)[^.«»“”\"]{0,120}als volgt"
                      r"|(?:ersetzt|ergänzt|eingefügt)[^.«»“”\"]{0,120}wie folgt)\s*:\s*$")


def _unmarked_open(lines, i, top) -> bool:
    """True when line i ends with an amending formula and no mark opens the new text, and the
    next non-empty line is an article heading that is not the act's own next article (top + 1)."""
    x = lines[i]
    if not UNMARKED.search(x) or FORMULA.search(x):
        return False
    nxt = next((y for y in lines[i + 1:i + 4] if y.strip()), "")
    h = heading(nxt) if nxt[:1] in "A#*" else None
    if h is None:
        return False
    return h["key"] != str(top + 1)


# a closing formula or place-and-date line that ends the act's last article
# Article boundaries, not mentions in running prose. The dateline may start with the
# place itself, or a prefixed formula. Require a colon after generic signatory roles.
EXECUTION = re.compile(
    r"^\s*(?:Promulguons\s*,?\s*(?:par )?l[ae]\.?\s*pr[ée]s\w+\b|Mandons et ordonnons|Kondigen (?:deze|dit|de)\b[^.]{0,40}\baf\b|"
    r"Wir (?:verkünden|fertigen)|(?:Donné|Fait) à [^,\n]{1,40},? le \d|"
    r"Gegeven te [^,\n]{1,40},? (?:den? )?\d|Gegeben zu [^,\n]{1,40},? (?:den |am )?\d)")
CLOSING = re.compile(
    EXECUTION.pattern + r"|^\s*(?:"
    r"[A-ZÀ-Ý](?:(?!\d)[\w'’ -]){1,40}, (?:le |den )?\d{1,2}(?:er|\.)? [a-zA-ZÀ-ÿ]+ \d{4}\b|"
    r"Vu pour être annexé|Gezien om te worden gevoegd|"
    r"(?:[A-ZÀ-Ý]{3,20}(?: [IVX]+)?[,.]?\s+)?(?:Par le (?:Roi|Gouvernement|Collège)|"
    r"Pour le (?:Gouvernement|Collège)|Van Koningswege|Namens de (?:Regering|Koning))[^:,.;\n]{0,70}\s*:)")
def _prev_ends(lines, i) -> bool:
    """True when the previous non-empty line ends a sentence (the quoted text ended there)."""
    for j in range(i - 1, -1, -1):
        if lines[j].strip():
            return bool(re.search(r"[.;»”\"]\s*$", lines[j]))
    return False


def segment(text: str, expression_lang: str = "und", langs=("fr", "nl", "de")) -> list[dict]:
    """Rows of segment_ex (see there)."""
    return segment_ex(text, expression_lang, langs)[0]


# The last consideration, promulgation and first article can run together.
GERMAN_RECITAL = re.compile(
    r"^In (?:der )?Erwägung\b[^\n]*?,\s+(?P<form>Erlä(?:ss|ß)t\s*:)\s*(?=Artikel 1 [-–] |$)")

# A translated publication can follow the signature on the preceding
# line, with the title, royal greeting, division and article all joined.
GERMAN_OPEN = re.compile(
    r'^(?:FÖDERALER ÖFFENTLICHER DIENST|MINISTERIUM) .{1,480}Unser Gru(?:ss|ß)! '
    r'(?=KAPITEL (?:I|1)\.? [-–] )')

# Justel prints this registered agreement title in the same paragraph as
# its first article; the registration number itself is not an article.
REGISTERED = re.compile(
    r"\bKollektives [Aa]rbeitsabkommen vom [^\n]{1,400}\(Abkommen eingetragen am [^)]{1,180}\) "
    r"(?P<art>Artikel 1(?: [-–]|\.) [A-ZÄÖÜ])")
TRANSLATION = re.compile(
    r"^(?:Traduction )?(?:Sous-commission|Commission) paritaire\b.{0,180}\bConvention collective de travail du \d")


def _publication_order(rows, lines):
    """A two-article order publishes a *different* instrument in this record.

    Even when no annex rubric survives, number the second text separately
    from its publisher. Do not infer that two languages alone mean two acts.
    """
    if (len(rows) < 3 or [r["key"] for r in rows[:2]] != ["1", "2"]
            or rows[2]["key"] not in ("1", "2") or any(r["zone"] or r["_q"] for r in rows[:3])):
        return False
    first, last, following = rows[:3]
    closing = lines[last["line"]:following["line"] - 1]
    if not any(CLOSING.match(t) for t in closing):
        return False
    if REGISTERED.search(lines[following["line"] - 1]):
        return True
    if "exécution" not in lines[last["line"] - 1]:
        return False
    text = first["text"].lower()
    return ("traduction officielle en langue allemande" in text or
            ("obligatoire la convention collective de travail" in text and
             ("Paritätische" in last["text"] or following["lang"] == "de")))


# Between an enacting formula and Art. 2 the publisher joins the first
# sentence to "Article 1er.". Its initial quantity or acronym is text,
# and a dotted amount column in that sentence is not a contents entry.
_FIRST_AMOUNT = re.compile(r"(?:\d{1,3}(?:\.\d{3})* [a-zà-ÿ]|[A-Z][A-Z0-9]{1,7},? [A-Za-zà-ÿ])")


def _first_article(lines, i, hd):
    before = next((x for x in reversed(lines[max(0, i - 4):i]) if x.strip()), "")
    if not FORMULA.search(before):
        return hd
    following = next((x for x in lines[i + 1:i + 5] if x.strip()), "")
    body = lines[i][len("Article 1er."):]
    if (not following.startswith("Art. 2. ") or len(body.split(None, 5)) < 6
            or not (_FIRST_AMOUNT.match(body) or hd is None and _toc_line(body[:300])
                    and re.match(r"(?:§ 1er\. |[A-ZÀ-Ý][a-zà-ÿ ]|[AÀ] )", body))):
        return hd
    return {"label_raw": "Article 1er", "key": "1", "rest": body}


_DECIMAL = re.compile(r"(?:Art\.|Article|Artikel)\s*(\d{1,8})\.([ \t]*)(\d{1,8})(?=\.(?:\s|$))")


def _decimal_series(rows):
    """Within one increasing same-base series, a compact label disambiguates
    its spaced neighbours. A numbered paragraph by itself is not evidence."""
    def apply(run):
        if len(run) < 2 or not any(not m[2] and r["key"] == m[1] + "." + m[3] for r, m in run):
            return
        for r, m in run:
            if m[2] and r["key"] == m[1]:
                r.update(label_raw=m[0], key=m[1] + "." + m[3],
                         rest=r["text"][m.end():].split("\n", 1)[0].lstrip(". *"))

    run, group, last = [], None, 0
    for r in rows:
        m = _DECIMAL.match(r["text"]) if r["how"] == "text" else None
        here = (r["zone"], r["_q"], r["_div"], m[1]) if m else None
        if run and (group != here or int(m[3]) <= last):
            apply(run)
            run = []
        if m:
            run.append((r, m))
            group, last = here, int(m[3])
    apply(run)


# Parliamentary appropriations are numbered chapter.section.article. Spacing
# after the first dot varies even within one section. Require the matching
# budget rubric and an unbroken sequence, not merely three printed integers.
_ALLOCATION = re.compile(r"(?<!\S)Art\.? (\d{1,2})\. *(\d\d)\. *(\d{1,4})(?= [A-ZÀ-Ý§])")
_BUDGET_DIV = re.compile(r"(?<!\S)(?:(?:CHAPITRE|HOOFDSTUK) (\d+)(?:er)? - |(?:Section|Sectie) (\d\d) )")


def _appropriations(text, lines, zn, qd):
    if not ("Art " in text or "Art." in text) or not _ALLOCATION.search(text):
        return {}
    heads = {}
    section = None
    last = 0
    for i, line in enumerate(lines):
        if zn[i] or qd[i] or '|' in line or 'Art' not in line:
            continue
        for m in _ALLOCATION.finditer(line):
            col = hc = m.start()
            if _open_quote(line[:col]):
                continue
            group = m[1], m[2]
            if m[3] == '1':
                rubrics = list(_BUDGET_DIV.finditer(line, max(0, col - 300), col))
                if not rubrics:
                    continue
                title = rubrics[-1]
                if title[2] == m[2] and len(rubrics) > 1 and rubrics[-2][1] == m[1]:
                    title = rubrics[-2]
                if title[1] != m[1] and title[2] != m[2]:
                    continue
                hc = title.start()
                if hc and not heads and not line[:hc].rstrip().endswith(':'):
                    continue
                section, last = group, 0
            if section != group or int(m[3]) != last + 1:
                continue
            last += 1
            hd = dict(label_raw=m[0], key='.'.join(m.groups()), how='text',
                      rest=line[m.end():].lstrip(), _q=0, _div=())
            if col:
                hd.update(col=col, hcol=hc)
            heads.setdefault(i, []).append(hd)
    return heads if sum(map(len, heads.values())) >= 2 else {}


# Justel also flattens agreements and budget chapters into single lines
# of undotted article numbers. A capital alone is weak evidence: require
# a complete gap in a printed series or an explicitly rubricated restart.
_RUN_ART = re.compile(r'(?<= )Article ([1-9]\d{0,3})(?:er)?(?= [A-ZÀ-Ý](?:[a-zà-ÿ]+\b| ))')
_RUN_TITLE = re.compile(
    r'(?<!\S)(?:(?:PARTIE|Partie|Part) [IVXL]+|[IVXL]+(?:re|e) PARTIE)\. [-–] '
    r'|(?<!\S)Chapitre [IVXL]+(?:er)? (?=[A-ZÀ-Ý])'
    r'|(?<!\S)§ \d+(?:er)?\. [-–] (?=[A-ZÀ-Ý])'
    r'|^Annexe [IVXL]+ auprès du Règlement ')


def _packed_start(line, hit):
    """Return the start of any preceding rubric; otherwise the label offset."""
    col = hit.start()
    titles = list(_RUN_TITLE.finditer(line, max(0, col - 320), col))
    if titles:
        start = titles[-1].start()
        if (len(titles) >= 2 and line.startswith('§ ', start)
                and line.startswith('Chapitre ', titles[-2].start())):
            start = titles[-2].start()
        rubric = line[start:col].rstrip()
        if (not start or line[start-2:start] in ('. ', ': ')) and not re.search(
                r' Article |[.;:] [A-ZÀ-Ý]|\b(?:de|du|des|voir|in|of|to|the)$', rubric):
            return start
    if line[col-2:col] == '. ' or re.search(r'\d EUR $', line[max(0, col-6):col]):
        return col
    return None


def _packed_series(lines, zn, qd, heads):
    """Merge a missing run into the already observed boundaries, never replace one."""
    known = {(i, h.get('col', 0)): h for i, h in heads}
    events = [(i, col, h, True) for (i, col), h in known.items()]
    for i, line in enumerate(lines):
        if (qd[i] or (zn[i] and not zn[i].startswith('ann:')) or ' Article ' not in line
                or '|' in line or TOC.search(line)):
            continue
        for m in _RUN_ART.finditer(line):
            col = m.start()
            if (i, col) in known:
                continue
            hc = _packed_start(line, m)
            if hc is None and m[1] == '1' and line[:col].rstrip().endswith(':') \
                    and not FORMULA.search(line[:col].rstrip()) and not ENACT.search(line[:col].rstrip()):
                hc = 0                       # an attached instrument: "... 1997 : Article 1er A compter"
            elif hc is None and re.search(r'[.;!?][ \t]*[»”][ \t]$', line[max(0, col - 8):col]):
                hc = col                     # "... de l'Organisation. » Article 2 Deux exemplaires"
            if hc is None or _open_quote(line[:col]) or line.count('"', 0, col) % 2:
                continue
            h = heading(line[col:])
            if h and h['label_raw'] == m[0]:
                h.update(how='text', col=col, _q=0, _div=())
                if hc:
                    h['hcol'] = hc
                events.append((i, col, h, False))
    if len(events) == len(known):
        return heads
    events.sort(key=lambda e: e[:2])

    def number(event, zone):
        if event is not None:
            i, col, h, _ = event
            if (not h['_q'] and zn[i] == zone and h['key'].isdigit()
                    and re.fullmatch(r'Article \d{1,4}(?:er)?', h['label_raw'] or '')
                    and lines[i].startswith(h['label_raw'] + ' ', col)):
                return int(h['key'])
        return None

    result = []
    j = 0
    while j < len(events):
        i, col, h, existing = events[j]
        if existing:
            result.append((i, h))
            j += 1
            continue
        end = j + 1
        while end < len(events) and not events[end][3] and zn[events[end][0]] == zn[i]:
            end += 1
        run = events[j:end]
        nums = [int(r['key']) for _, _, r, _ in run]
        left = number(events[j-1] if j else None, zn[i])
        right = number(events[end] if end < len(events) else None, zn[i])
        first = nums[0]
        rubric = any(r.get('hcol', 0) < c for _, c, r, _ in run)
        restart = first == 1 and h.get('hcol', 0) < col and (not h.get('hcol') or not j)
        # At the end of a translation there may be no following number.
        # Demand two or more labels and a division heading in that case.
        closed = right == nums[-1] + 1 or (right in (None, 1) and rubric and len(run) >= 2)
        if ((restart or left == first - 1) and closed
                and nums == list(range(first, first + len(run)))):
            for k, _, r, _ in run:
                if result and zn[result[-1][0]] == zn[k] and r['key'] != '1':
                    r['_div'] = result[-1][1]['_div']
                result.append((k, r))
        j = end
    return result


_JUSTEL_ANNEX_KEY = re.compile(r"\d*n\d+")


def _bare_in_sequence(out, k, e) -> bool:
    """Bare labels out[k:e] ("Art. 12.", "Art. 13.", ... printed without text) that continue the
    act's own numbering: the article before them is their exact predecessor and the article after
    them their exact successor, all outside quotation and in one zone. Such articles are kept (an
    empty article is not a contents list)."""
    if k == 0 or e >= len(out):
        return False
    run = out[k - 1:e + 1]
    if any(r.get("_q") or r.get("zone") != run[0].get("zone") or not str(r["key"]).isdigit() for r in run):
        return False
    if all(int(b["key"]) == int(a["key"]) + 1 for a, b in zip(run, run[1:])):
        return True
    # articles left out before the run ("Article 14." with text, then bare "Article 17." to
    # "Article 20.", then "Article 21."): the run and the article after it still count on
    return (int(run[0]["key"]) < int(run[1]["key"])
            and all(int(b["key"]) == int(a["key"]) + 1 for a, b in zip(run[1:], run[2:])))


_DELIB_ITEM = re.compile(r"(?:Article|Artikel|Art\.)[ \t]*\d{1,2}(?:er)?[ \t]*:[ \t]")
_DELIB_FORMULA = re.compile(r"^\s*(?:D[ée]cide|DECIDE|Beslist|BESLIST)[ \t]*:\s*$")
RECITAL_START = ("Vu ", "Considérant", "Gelet op", "Overwegende", "Après délibération", "Na beraadslaging",
                 "Sur la proposition", "Op voorstel")


def segment_ex(text: str, expression_lang: str = "und", langs=("fr", "nl", "de")):
    """Split one BE per-act text into provisions with label keys.

    Row: line (1-based), label_raw, key (key path under the act, no ~N), scope (list of
    steps), how (text/anchor/codex/paragraph), suffix (counted suffix, 0 if none), lang
    (effective), block_lang, text. A repeated key is told apart, in order, by language
    block, quotation/annex/report scope, a division that restarts numbering, and only then
    by a counted suffix.
    """
    lines = text.split("\n")
    zn = zones(lines)
    qd = quote_depth(lines, zn)
    heads = []                               # (line index, hd)
    div: list[str] = []
    divs = []
    allocations = _appropriations(text, lines, zn, qd)
    last_anchor = (-10, None)
    for i, line in enumerate(lines):
        if i in allocations:
            heads.extend((i, h) for h in allocations[i])
            continue
        hd = None
        if '<a name="Art' in line:
            hd = anchor_label(line)
            if hd:
                hd["how"] = "anchor"
                if (anchor := ANCHOR.search(line)) and anchor.start():
                    col = anchor.start()
                    before = line[:col].lstrip()
                    division = before.startswith('<a name="LNK') or ANNEX.match(before)
                    hd.update(col=col, hcol=0 if division or not heads else col)
                last_anchor = (i, hd["key"])
        if (hd is None and qd[i] and line.startswith('"') and not line.rstrip().endswith("|")
                and (i and qd[i - 1] == qd[i] or LINE_REPLACE.search(
                    next((x for x in reversed(lines[max(0, i-4):i]) if x.strip()), "")))):
            hd = heading(line[1:].lstrip())
            if hd:
                hd["how"] = "text"
        if hd is None and line[:1] in "A#*":
            hd = heading(line)
            if hd is None and zn[i] != "tbl" and (cand := heading(line, toc=False)) is not None:
                # "Art. 22. Lors de ses travaux ..., etc....": dots in a sentence, a form blank
                # ("Madame/Monsieur . . . . .") or an amount leader, not a contents row; only the
                # exact next article is read so: of the act, or of the same quotation
                prev = next((h["key"] for _, h in reversed(heads) if (h.get("_q") or 0) == qd[i]), None)
                if prev is not None and (_dotted_prose(line) and _nbsp_successor(cand, prev)
                                         or _dotted_successor(line, cand, prev)):
                    hd = cand
            if (not hd and line == 'Article premier' and not qd[i]
                    and any(t.startswith(('Article 1bis', 'Article 2.')) for t in lines[i+1:i+25])
                    and any(t.startswith('§ 1') for t in lines[i+1:i+5])):
                hd = dict(key='1', label_raw=line, rest='')
            if not qd[i] and line.startswith("Article 1er.") and (not hd or hd["key"] != "1"):
                hd = _first_article(lines, i, hd)
            if hd and (line.rstrip().endswith("|") or (
                    next((x.strip() for x in lines[i + 1:i + 4] if x.strip()), "") == "|" and not (
                        len(line.split()) >= 8 and _PIPE_PROSE.match(line[len(hd["label_raw"]):])))):
                hd = None                    # a cell of a pipe table, not a heading
            if hd:
                hd["how"] = "text"
                if last_anchor[1] == hd["key"] and i - last_anchor[0] <= 3:
                    hd = None                # the anchor already opened this provision
            if hd is None and line[:1] == "#":
                hd = md_heading(line)
                if hd:
                    hd["how"] = "codex"
        if hd is None and not heads and not qd[i] and (prefix := GERMAN_RECITAL.match(line)):
            col = prefix.end()
            if col < len(line) and not _open_quote(line[:col]):
                hd = heading(line[col:])
                if hd:
                    hd.update(how="text", col=col, hcol=0)
        if hd is None and not qd[i] and (opened := GERMAN_OPEN.match(line)):
            first = mid_heading(line[opened.end():])
            if first and first['key'] == '1' and not _open_quote(line[:opened.end()]):
                hd = first
                hd.update(how='text', col=hd['col'] + opened.end())
        if hd is None:
            hd = mid_heading(line)           # "Abschnitt 2 - Das Verfahren Art. 25 - Jedes ..."
            if hd:
                hd["how"] = "text"
        if (hd is None and heads and not qd[i] and '.(' in line and ') Art. ' in line
                and not heads[-1][1]['_q'] and zn[heads[-1][0]] == zn[i]):
            hd = _after_numbered_title(lines, i, heads[-1][1]['key'])
        if (hd is None and heads and not qd[i] and "rbeitsabkommen vom" in line
                and (registered := REGISTERED.search(line))
                and (any(CLOSING.match(t) for t in lines[max(0, i - 4):i])
                     or line.startswith("Beilage Paritätische Kommission"))
                and any(t.startswith(("Art. 2 - ", "Art. 2 – ", "Art. 2. ")) for t in lines[i + 1:i + 6])):
            col = registered.start("art")
            hd = heading(line[col:])
            if hd:
                hd.update(how="text", col=col, hcol=col)
        if hd is None or hd.get("col"):
            dm = DIV.match(line.lstrip("#* "))
            if dm and len(line) < 400:
                k = DIVK[dm.group("w").lower()]
                order = ["part", "book", "title", "chap"]
                div = [x for x in div if order.index(x.split(":")[0]) < order.index(k)]
                div.append(k + ":" + norm_label(dm.group("lab")))
        if zn[i] == "tbl":
            continue
        if hd is not None:
            hd["_div"] = tuple(div)
            hd["_q"] = qd[i]
            heads.append((i, hd))
        if qd[i] == 0 and (heads or _ENACT_ART.search(line)):   # "... aus dem Dienst. Art. 6 - Der König ..."
            st = hd.get("col", 0) + len(hd["label_raw"] or "") if hd is not None else 0
            prev = next((h["key"] for _, h in reversed(heads) if not h["_q"]), None)
            if (prev is not None or not heads) and MID_AT.search(line, max(st, 1)):
                for h2 in inline_heads(line, st, prev, capital=bool(zn[i])):
                    dm = DIV.match(line[h2["hcol"]:h2["col"]])
                    if dm:
                        k = DIVK[dm.group("w").lower()]
                        order = ["part", "book", "title", "chap"]
                        div = [x for x in div if order.index(x.split(":")[0]) < order.index(k)]
                        div.append(k + ":" + norm_label(dm.group("lab")))
                    h2["how"] = "text"
                    h2["_div"] = tuple(div)
                    h2["_q"] = 0
                    heads.append((i, h2))
        elif (qd[i] and heads and not zn[i] and _QUOTE_CLOSED_ART.search(line)
              and not (hd is not None and hd.get("col"))):
            # A lost closing mark can leave the quotation depth open over the
            # amending act's own next articles: "... Karte. » Art. 6 - Artikel 8
            # desselben Erlasses ...". Take only the exact successor of the last
            # unquoted article, printed with a dash after a sentence end.
            st = len(hd["label_raw"] or "") if hd is not None else 0
            prev = next((h["key"] for _, h in reversed(heads) if not h["_q"]), None)
            if prev is not None:
                for h2 in inline_heads(line, st, prev, successor_only=True):
                    h2.update(how="text", _div=tuple(div), _q=0)
                    heads.append((i, h2))
        if zn[i].startswith("rpt:") and " Art" in line:
            st = max([0] + [h.get("col", 0) + len(h["label_raw"] or "") for k, h in heads if k == i])
            for h2 in report_heads(line, st):
                h2.update(how="text", _div=tuple(div), _q=qd[i])
                heads.append((i, h2))
        if heads and " Art." in line:
            last = next(((k, h) for k, h in reversed(heads) if h["_q"] == qd[i]), None)
            pq = last and last[1]["key"]
            if last and (spaced := _DECIMAL.match(lines[last[0]], last[1].get("col", 0))):
                pq = "%s.%d" % (spaced[1], int(spaced[3]))   # "Art. 175. 6." before the series is read
            if pq and _DEC_KEY.fullmatch(pq):
                st = max([0] + [h.get("col", 0) + len(h["label_raw"] or "") for k, h in heads if k == i])
                for h2 in decimal_heads(line, st, pq):
                    h2.update(how="text", _div=tuple(div), _q=qd[i])
                    heads.append((i, h2))
    # an inline head that jumps ahead must stay in sequence with the head after it
    keep = []
    for j, (i, hd) in enumerate(heads):
        if hd.get("hcol") is not None and hd.get("_jump"):
            nx = next((_lead_int(h["key"]) for _, h in heads[j + 1:] if not h["_q"]), None)
            if nx is not None and nx != 1 and nx <= _lead_int(hd["key"]):
                continue
        keep.append((i, hd))
    keep = _after_quote_series(lines, zn, keep) if "Art" in text else keep
    heads = _packed_series(lines, zn, qd, keep) if " Article " in text else keep
    out = []
    for j, (i, hd) in enumerate(heads):
        end = heads[j + 1][0] if j + 1 < len(heads) else len(lines)
        ec = heads[j + 1][1].get("hcol") if j + 1 < len(heads) else None
        c = hd.get("col", 0)
        if ec is not None and end == i:      # the next article starts on this line
            body = lines[i][c:ec]
        else:
            body = "\n".join([lines[i][c:]] + lines[i + 1:end] + ([lines[end][:ec]] if ec else []))
        out.append(dict(line=i + 1, col=c, hcol=hd.get("hcol"), label_raw=hd["label_raw"], key=hd["key"],
                        how=hd["how"], rest=hd["rest"], zone=zn[i], _div=hd["_div"], _q=hd["_q"], suffix=0,
                        text=body.rstrip()))
    # a run of three or more bare headings with nothing between them is a contents list
    # inside the text (no provisions of its own); the provisions follow in full later
    def _bare(r):
        return r["how"] == "text" and not r["rest"].strip(" .") and "\n" not in r["text"].strip()
    k = 0
    drop = set()
    while k < len(out):
        e = k
        while e < len(out) and _bare(out[e]):
            e += 1
        if e - k >= 3 and not _bare_in_sequence(out, k, e):
            drop.update(range(k, e))
        k = max(e, k + 1)
    out = [r for k, r in enumerate(out) if k not in drop]
    # Justel prints the annexes after the act's last article as "Art. N1", "Art. 2N1": after the
    # first of them, a plain label at a line start with no stop or dash after its number, that
    # repeats a number the act already used ("Art. 42", "Art. 11 : abr. ...", "Art. 14 Art. 105"
    # in a concordance table), is a cell of that annex, not an article of the act
    first_n = next((k for k, r in enumerate(out) if not r["_q"] and r["how"] == "text"
                    and _JUSTEL_ANNEX_KEY.fullmatch(str(r["key"]))), None)
    if first_n is not None:
        own = [int(r["key"]) for r in out[:first_n] if not r["_q"] and str(r["key"]).isdigit()]
        if own:
            hi, zone = max(own), out[first_n]["zone"]

            def _cell(r):
                lab = (r["label_raw"] or "").strip()
                ln = lines[r["line"] - 1].lstrip()
                return (not r["_q"] and r["how"] == "text" and r["zone"] == zone and not r.get("col")
                        and str(r["key"]).isdigit() and int(r["key"]) <= hi and lab and ln.startswith(lab)
                        and not lab.endswith(".") and not re.match(r"\s*[.\-–—]", ln[len(lab):]))
            out = [r for k, r in enumerate(out) if k <= first_n or not _cell(r)]
    # "Décide : Article 1 : D'envoyer cet avis ... Article 2 : La présente délibération ...": the
    # items of a deliberation quoted in the preamble, read before the act's own enacting formula
    # ("Après délibération, Arrête :") and first article, are recitals, not articles of the act
    forms = [i for i, x in enumerate(lines) if not qd[i] and not zn[i] and len(x) < 600 and FORMULA.search(x)]
    drop = set()
    for f in forms:
        nxt = next((k for k, r in enumerate(out) if r["line"] - 1 > f), None)
        if nxt is None or str(out[nxt]["key"]) != "1":
            continue
        pf = max([g for g in forms if g < f], default=-1)
        run = [k for k in range(nxt) if pf < out[k]["line"] - 1 < f]
        if not run or str(out[run[0]]["key"]) != "1":
            continue
        last = out[run[-1]]["line"] - 1
        if all(not out[k]["zone"] and out[k]["how"] == "text" and _DELIB_ITEM.match(
                lines[out[k]["line"] - 1][out[k]["col"]:]) for k in run) and _DELIB_FORMULA.match(
                next((x for x in reversed(lines[max(0, out[run[0]]["line"] - 6):out[run[0]]["line"] - 1]) if x.strip()), "")) \
                and any(x.startswith(RECITAL_START) for x in lines[last + 1:f]):
            drop.update(run)
    if drop:
        out = [r for k, r in enumerate(out) if k not in drop]
    # In the markdown edition the rubric is a separate line. Require
    # another compact budget number and its printed chapter before joining.
    if any(re.fullmatch(r"Article \d+\.\d\d\.\d+", r["label_raw"] or "") for r in out):
        for r in out:
            parts = re.fullmatch(r"Article (\d+)\. (\d\d)\.(\d+)", r["label_raw"] or "")
            if parts and not r["zone"] and not r["_q"] and any(
                    t.startswith("### CHAPITRE " + parts[1] + ". - ")
                    for t in lines[max(0, r["line"] - 4):r["line"] - 1]):
                r["key"] = '.'.join(parts.groups())
    _decimal_series(out)
    # bare "Art. 3." then "Art. 3. 1. ...": numbered paragraphs of article 3
    bare = None
    for k, r in enumerate(out):
        if r["how"] == "text" and not r["rest"].strip() and "\n" not in r["text"].strip():
            bare = r["key"]
            continue
        if bare and r["key"] == bare and re.match(r"\d+\.\s", r["rest"]):
            p = r["rest"].split(".", 1)[0]
            r["key"] = bare + "/par:" + p
            r["how"] = "paragraph"
            continue
        if r["key"] != bare:
            bare = None
    # languages, then keys
    seen: dict[tuple, int] = {}
    last_div: dict[tuple, tuple] = {}
    block = expression_lang
    restart: dict[str, str] = {}
    nseq: dict[tuple, int] = {}
    host = None
    prev = None
    prev_k = prev_row = None
    pair = None
    qord: dict[int, int] = {}
    for r in out:
        t = r["text"]
        r["lang"] = (L.effective(t, expression_lang, langs) if expression_lang != "und"
                     else L.detect(t, langs)[0])
    published = _publication_order(out, lines)
    for idx, r in enumerate(out):
        t = r["text"]
        if not r["_q"]:
            host, qord = r["key"], {}
        else:
            qord.setdefault(r["_q"], len(qord) + 1)
        scope = [r["zone"]] if r["zone"] else []
        if published and idx >= 2 and not scope:
            # A registered agreement can itself have two parallel texts.
            if idx == 2:
                block = "de"
                prev = prev_k = pair = None
            elif block == "de" and not r["_q"] and any(
                    TRANSLATION.match(t) for t in lines[out[idx - 1]["line"]:r["line"] - 1]):
                block = "fr"
            scope = ["seq:2"]
        if r["_q"] and host is not None:
            scope = scope + ["art:" + host, "quote:_%d" % qord[r["_q"]]]  # (2) quoted text
        k = (block, tuple(scope), r["key"])
        if k in seen and r["lang"] not in ("und", block):
            block = r["lang"]                                 # (1) language block
            if (pair is None and prev is not None and prev["key"] == r["key"] and not r["_q"]
                    and not prev["q"] and prev["lang"] not in ("und", block)):
                pair = (prev["lang"], block)                  # a version and its translation
                if prev_k is not None and prev_k[0] != pair[0] and prev_k[2] == r["key"]:
                    seen[prev_k] -= 1
                    if not seen[prev_k]:
                        del seen[prev_k]
                    pk = (pair[0],) + prev_k[1:]
                    seen[pk] = seen.get(pk, 0) + 1
                    prev_row["block_lang"] = pair[0]
                    prev_row["suffix"] = seen[pk] if seen[pk] > 1 else 0
                    prev_k = pk
        elif (k in seen and prev is not None and prev["key"] == r["key"] and not r["_q"]
              and not prev["q"]):
            a, b = L.lean(prev["text"], langs), L.lean(t, langs)   # (1b) an article and its
            w0 = prev["label_raw"].split()[0].lower()
            w1 = r["label_raw"].split()[0].lower()
            pa = None
            if a != "und" and b != "und" and a != b:              # translation side by side
                pa, block = a, b
            elif {w0, w1} == {"article", "artikel"}:            # "Article 5." then "Artikel 5."
                pa = a if a != "und" else "und-x-" + w0
                block = b if b != "und" else "und-x-" + w1     # BCP 47 private use: language not read
            elif pair is not None:                              # the text has shown side-by-side
                pa, block = pair                                # versions: same order again
                if a == pair[1] or b == pair[0]:
                    pa, block = pair[1], pair[0]
            if pa is not None and pair is None and not pa.startswith("und") \
                    and not block.startswith("und"):
                pair = (pa, block)
            if pa is not None and prev_k is not None and prev_k[0] != pa and prev_k[2] == r["key"]:
                seen[prev_k] -= 1                               # the article before is the other
                if not seen[prev_k]:                            # language's version: move it to
                    del seen[prev_k]                            # its own language block
                pk = (pa,) + prev_k[1:]
                seen[pk] = seen.get(pk, 0) + 1
                prev_row["block_lang"] = pa
                prev_row["suffix"] = seen[pk] if seen[pk] > 1 else 0
                prev_k = pk
            k = (block, tuple(scope), r["key"])
        prev = dict(key=r["key"], text=t, q=r["_q"], label_raw=r["label_raw"], lang=r["lang"])
        k = (block, tuple(scope), r["key"])
        z = r["zone"] or ("seq:2" if published and idx >= 2 else "_")
        if k in seen and r["_div"] and r["_div"] != last_div.get(k):
            restart[z] = r["_div"][-1]                       # (4) division restarts numbering
        if z in restart and r["_div"] and restart[z] in r["_div"]:
            scope = scope + [restart[z]]
        if (block, z) in nseq and not r["_q"]:
            scope = [x for x in scope if not x.startswith("seq:")] + ["seq:%d" % nseq[(block, z)]]
        k = (block, tuple(scope), r["key"])
        if k in seen and not r["_q"] and SEQ1.match(r["key"]):
            nseq[(block, z)] = nseq.get((block, z), 2 if z == "seq:2" else 1) + 1   # (4b) a second numbering sequence
            scope = [x for x in scope if not x.startswith("seq:")] + ["seq:%d" % nseq[(block, z)]]
            k = (block, tuple(scope), r["key"])
        seen[k] = seen.get(k, 0) + 1
        last_div[k] = r["_div"]
        prev_k, prev_row = (k if not r["_q"] else None), r
        if seen[k] > 1:
            r["suffix"] = seen[k]                            # (5) counted
        r["scope"] = scope
        r["block_lang"] = block
        del r["_div"], r["zone"], r["rest"], r["_q"]
    # literal keys (also any literal "~n") are reserved before counted suffixes are allocated
    taken = {(r["block_lang"], tuple(r["scope"]), r["key"]) for r in out if not r.get("suffix")}
    for r in out:
        if r.get("suffix"):
            i = r["suffix"]
            while (r["block_lang"], tuple(r["scope"]), "%s~%d" % (r["key"], i)) in taken:
                i += 1
            r["suffix"] = i
            taken.add((r["block_lang"], tuple(r["scope"]), "%s~%d" % (r["key"], i)))
    return out, zn, qd
