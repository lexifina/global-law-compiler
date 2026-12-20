"""Court decisions adapter: one held decision file + its decisions.csv row -> rows of one decision tree.

Text: plain files are taken as received (NFC, line ends LF; C01 replays them from the source bytes);
XML/HTML files are markup-stripped. Structure: the family segmenter (families/jx.py) finds section
markers; sections map to decision kinds; each section's text is cut into paragraphs at blank lines
(long single lines at numbered markers or sentence ends). Citations from the family patterns are
recorded as references, never resolved here (ambiguous, with explanation)."""
from datetime import datetime
import bisect, collections, difflib, functools, hashlib, html, json, os, re, unicodedata
from ..common.furniture import PAGE_NO, _MONTHS, rule_line
from . import families
from .families import jx
from .families import fam_br as _fam_br
from . import inventory
from . import ident
from .ident import K

PARSER = "glc-courts-jx/1"
_HERE = os.path.dirname(os.path.abspath(__file__))


def sha(b):
    return hashlib.sha256(b).hexdigest()


def _impl():
    h = hashlib.sha256()
    shared = ["../common/" + mod + ".py" for mod in ("span_close", "heading_sets", "furniture", "boundaries")]
    shared.append("../../tests/shared/absorb.py")
    fams = sorted("families/" + f for f in os.listdir(os.path.join(_HERE, "families")) if f.startswith("fam_"))
    for p in ["adapter.py", "families/jx.py"] + fams + shared:
        with open(os.path.join(_HERE, p), "rb") as f:
            h.update(p.encode() + b"\0" + f.read())
    return h.hexdigest()


RULES = _impl()
IMPL = "sha256:" + RULES[:32]
RECIPE = "courts-jx@1"
UNCHECKED = "citation target uncertain: no holdings lookup or target disambiguation in this build"
KIND = {"header": "header", "headnote": "header", "procedure": "facts", "reasoning": "reasoning",
        "operative": "operative_part", "opinion": "opinion", "signature": "signature", "note": "note",
        "annex": "annex", "furniture": "furniture", "unparsed": "unparsed"}
THIRD = {"ch", "de", "cz-us", "in-sc"}
DTYPE = [(r"^(?:urteil|u|acórdão|acordao|rozsudek|nález|nalez|uitspraak|arrêt|arret|revista|judgment|sentença|sentenca|acórdãos?)\b", "judgment"),
         (r"^(?:beschluss|b|usnesení|usneseni|usn\.?|decisão|decisao|decisão sumária|ordonnance|order|despacho|decisão monocrática)\b", "order"),
         (r"^(?:stanovisko|advisory)\b", "advisory_opinion")]


def spec_digests():
    """The four build-specification digests (table 30): schema, adapter, rules (family modules,
    segmenter and adapter as held at the build commit) and labels (the section-to-kind table)."""
    return {"schema": sha(ident.SCHEMA_ID.encode()), "adapter": sha(PARSER.encode()), "rules": RULES,
            "labels": sha(json.dumps(sorted(KIND.items())).encode())}


BLOCK = re.compile(r"\n[ \t\u00a0]*\n")
LABEL = re.compile(r"^(?:\d{1,3}(?:\.\d{1,3}){0,4}\.?|[IVX]{1,6}\.|[a-z]\)|\(\d{1,3}\)|§\s?\d{1,3})(?=\s)")
# A reporter or docket number may start a typeset line or a block. Its first
# number is not a printed address. Permit a wrap within CZ dockets; keep punctuation
# significant (e.g. a DE margin number with a full stop is a separate label).
_CASE_REF = {
    'nl': re.compile(r"[ \t\xa0]*\d{2}[ \t\xa0]+\d{1,6}[ \t\xa0]+[A-Z]{2,6}\d{0,2}"
                     r"(?:-[A-Z]{1,6})?(?=[,; \t\xa0\n]|$)"),
    'ch': re.compile(r"[ \t\xa0]*\d{1,3}[ \t\xa0]+(?:I[ab]?|II|III|IV|V)[ \t\xa0]+\d{1,4}\b"),
    'cz': re.compile(r"[ \t\xa0]*(?:[IVX]{1,6}\.[ \t\xa0]+[ÚU]S|\d{1,3}(?:[ \t\xa0]+|[ \t\xa0]*\n[ \t\xa0]*)[A-ZÚ][A-Za-zČÚ]{0,5})"
                     r"[ \t\xa0]+\d+[ \t\xa0]*/[ \t\xa0]*\d{2,4}\b"),
    'de': re.compile(r"[ \t\xa0]*\d{1,3}[ \t\xa0]+(?:StR|ARs?|ZR|ZB|StB|BGs|AK|StE)"
                     r"[ \t\xa0]+\d+[ \t\xa0]*/[ \t\xa0]*\d{2,4}\b", re.I),
}


# A citation introducer may be on the previous line, even across a typeset
# paragraph gap. Require an undotted final number, not a fresh numbered point.
_INTRO = {k: re.compile(r"\b(?:" + expr + r")\s+\Z", re.I) for k, expr in {
    'cz': r'odst\.|čl\.', 'de': r'Abs\.|Ziff\.|Rn\.', 'ch': r'Abs\.|Ziff\.|Rn\.|al\.|par\.|ch\.',
    'pt': r'artigo|art\.', 'br': r'artigo|art\.?',
}.items()}
_REF_NUMBER = re.compile(r"[ \t\xa0]*\d{1,3}(?:\.\d{1,3})*(?=\s|$)")
# Dotted initials after an academic title or another single initial. Keep
# a new Roman heading after a line break unless an initial follows it.
_CZ_CAP = r'[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ]'
_INITIAL = re.compile(r"\b" + _CZ_CAP + r"\.\s+\Z")
_CZ_TITLE = re.compile(r"\b(?:Ing|JUDr|Mgr|MUDr|Bc|PhDr|RNDr|Dr)\.\s+\Z")
_CZ_INITIAL = re.compile(r"[ \t\xa0]*[IVX]\.(?=\s|$)")
_CZ_NEXT = re.compile(r"\s+" + _CZ_CAP + r"\b")
_DE_SECTION = re.compile(r"[ \t\xa0]*8\s+\d{1,3}\b")
_DE_LAW = re.compile(r"\b(?:StGB|BGB|Aufl\.)\s+\Z")


# An enumerated internal reference may straddle the typeset folio.
_DE_TO = re.compile(r"\bzu\s+(?:-\s*\d+\s*-\s+)?(?:[IVX]+\.\s+\d+\.\s+und\s+)?\Z")
_DE_ITEM = re.compile(r"[ \t]*[IVX]+\.\s+\d+\.(?=\s)")
_DE_STAMP = re.compile(r"\d{1,2}\s+[A-Z]{1,3}(?=\s+BUNDESGERICHTSHOF\b)")


def _wrapped_ref(t, x, b, court):
    locale = court[:2]
    if locale == 'cz' and (_CZ_MONTH.match(t, x, b) and t[max(0, x - 8):x].rstrip()[-1:] not in '.!?:;'
                           or _CZ_REF_NUM.match(t, x, b) and _CZ_REF_LEAD.search(t[max(0, x - 16):x].rstrip())):
        return True
    if locale == 'cz' and (m := _CZ_INITIAL.match(t, x, b)):
        before = t[max(0, x-32):x]
        if _CZ_TITLE.search(before):
            return True
        prev = _INITIAL.search(before)
        return bool(prev and ('\n' not in prev[0] or _CZ_NEXT.match(t, m.end(), b)))
    if locale == 'de' and _DE_SECTION.match(t, x, b) and _DE_LAW.search(t[max(0, x-48):x]):
        return True
    if locale == 'de' and _DE_ITEM.match(t, x, b) and _DE_TO.search(t[max(0, x-128):x]):
        return True
    # In statutory extracts the dot after an article number is printed
    # even within a sentence. Do not separate it from the introducer.
    if locale == 'br' and _BR_ART.match(t, x, b) and _BR_ART_LEAD.search(t[max(0, x-64):x]):
        return True
    intro = _INTRO.get(locale)
    return bool(intro and _REF_NUMBER.match(t, x, b) and intro.search(t[max(0, x-64):x]))


# Printed dates wrap like dockets. Require the whole date on one line,
# including the year and locale-specific punctuation. A paragraph ending
# at a newline before a month name keeps its number.
_GAP = r"[ \t\xa0]+"
_DAY = r"(?:0?[1-9]|[12]\d|3[01])"
_YEAR = r"\d{4}\b"


def _calendar(months, dotted=False, de=False):
    sep = _GAP + 'de' + _GAP if de else _GAP
    return _DAY + (r"\." if dotted else '') + sep + '(?:' + months + ')' + sep + _YEAR


_GERMAN = (_calendar(_MONTHS['de'], dotted=True)
           + r"|\d{1,3}\." + _GAP + r"(?:Aufl\.|Auflage\b)")
_FRENCH = _calendar(_MONTHS['fr'])
_ITALIAN = _calendar(_MONTHS['it'])
_PORTUGUESE = _calendar(_MONTHS['pt'], de=True)
_DATES = {
    'cz': _DAY + r"\." + _GAP + r"(?:0?[1-9]|1[012])\." + _GAP + _YEAR,
    # In older DE transcriptions the section sign can read as an 8.
    'de': _GERMAN + r"|8\s+\d{1,3}\s+(?:Abs\.\s+\d+|(?:f{1,2}\.\s+)?(?:BGB|StGB)\b)",
    'fr': _FRENCH,
    'ch': '|'.join((_GERMAN, _FRENCH, _ITALIAN,
                    r"[IVX]+\.\s+[a-zäöü-]+rechtliche\s+Abteilung\b")),
    'nl': _calendar(_MONTHS['nl']),
    'pt': _PORTUGUESE, 'br': _PORTUGUESE,
}
for _locale, _dates in _DATES.items():
    _old = _CASE_REF.get(_locale)
    _CASE_REF[_locale] = re.compile((_old.pattern + '|' if _old else '') + r"[ \t\xa0]*(?i:" + _dates + ')',
                                   _old.flags if _old else 0)


# PT subpoints: (iii) or c.ii), including the printed closing punctuation.
_PT_NUMERAL = r"(?:x{1,3}(?:ix|iv|v?i{0,3})?|ix|iv|vi{0,3}|i{1,3})"
_PT_POINT = re.compile(r"(?:(?:\(|[a-z]\.)" + _PT_NUMERAL + r"|\d{1,3}|[A-Z]|" + _PT_NUMERAL.upper() + r")\)(?=\s)")
# FX11: "4.Ustanovení" (cz-us), "1.Selon" (fr): a point number printed without the space before its sentence
_GLUED_POINT = re.compile(r"\d{1,3}\.(?=[A-ZÀ-ÖØ-ÞČĎĚŇŘŠŤŮŽ][a-zà-öø-ÿčďěňřšťůž])")
_NL_POINT = re.compile(r"(?:[a-z]\.(?=\s)|\d{1,3}(?:\.\d{1,3}){1,4}\.(?=[A-Z]))")
_PT_DASH = re.compile(_PT_NUMERAL.upper() + r"(?=[ \t\xa0]+[-–—][ \t\xa0]+\S)")
_PT_VALUES = {tens + ones: 10 * i + j
              for i, tens in enumerate(("", "X", "XX", "XXX"))
              for j, ones in enumerate(("", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"))}


_PT_DOT = re.compile(_PT_NUMERAL + r"\.(?=\s)")
_PT_ARABIC = re.compile(r"(\d{1,3})[ \t\xa0]*[-–—](?=[ \t\xa0]+\S)")
_PT_LINES = re.compile(r"^([ \t]*)(\d{1,3})[ \t\xa0]*[-–—][ \t\xa0]+\S", re.M)
_PT_ALPHA = re.compile(r"[A-Z][ \t\xa0]+[-–—](?=[ \t\xa0]+\S)")
_PT_REPEAT = re.compile(r"([A-Z])\1?\)(?=\s)")


def _pt_run(t, pieces):
    """Require a peer for ambiguous prefixes. Letter divisions can contain subpoints."""
    labels = {}
    prev = {}
    for a, b, kind in pieces:
        if kind == "furniture":
            prev.clear()
            continue
        for pattern in (_PT_DASH, _PT_DOT, _PT_ALPHA, _PT_REPEAT, _PT_ARABIC):
            m = pattern.match(t, a, b)
            if not m:
                if pattern != _PT_ALPHA:
                    prev.pop(pattern, None)
                continue
            if pattern == _PT_ARABIC:
                num = int(m[1])
            elif pattern in (_PT_DASH, _PT_DOT):
                num = _PT_VALUES[m[0].upper().rstrip(".")]
            else:
                num = ord(m[0][0]) + (26 if pattern == _PT_REPEAT and len(m[0]) == 3 else 0)
            last = prev.get(pattern)
            if last and num == last[0] + 1:
                labels[last[1].start()] = last[1]
                labels[a] = m
            prev[pattern] = num, m
    return labels


def _nl_tagged_titles(data, text, repeats=None):
    """Use only self-contained, unambiguous printed titles in the decision.
    A bridgehead may instead be a docket, subject code or signer's initials.
    Do not project RDF or move a boundary into the surrounding paragraph."""
    content = re.search(rb'<uitspraak\b[^>]*>(.*?)</uitspraak>', data, re.S)
    if not content:
        return set()
    from collections import Counter
    lines = Counter(x.strip() for x in text.split('\n'))
    titles = set()
    for m in re.finditer(rb'<(title|bridgehead)\b[^>]*>(.*?)</\1>', content[1], re.S):
        line = strip_markup(m[2]).strip()
        if (not 5 <= len(line) <= 300 or not line[0].isalpha() or '\n' in line
                or not re.search(r'[^\W\d_]{4}', line)):
            continue
        if lines[line] == 1:
            titles.add(line)
        elif lines[line] > 1 and repeats is not None:
            # Distinguish an identically worded para and title. Locate the
            # element in a throwaway projection and require a complete line
            # and exact restoration before using the interval in the real text.
            marker = '\ue000'
            if marker in text:
                continue
            x, y = (content.start(1) + z for z in m.span(2))
            probe = strip_markup(data[:x] + marker.encode() + data[y:])
            i = probe.find(marker)
            if (i >= 0 and (not i or probe[i - 1] == '\n') and probe[i + 1:i + 2] == '\n'
                    and probe[:i] + line + probe[i + 1:] == text):
                repeats.add((i, i + len(line)))
    return titles


# FX14 (ACC5 multi-census-miss-section-ground-captions, V38 NL #5 #24): a caption printed on its own line inside the
# facts or reasons ("Beoordeling onderzoeksrapport", "Maatregel (aangevallen uitspraak 2)", "Inleiding", "Proceskosten")
# is a heading: one short line without end punctuation, after a finished sentence (or at the section start), that
# does not end in a word that continues a sentence, and is followed by a numbered paragraph or a sentence.
_NL_CAP_NEXT = re.compile(r"[ \t\xa0]*(?:\d{1,3}(?:\.\d{1,3}){0,4}\.?[ \t\xa0\n]|[A-ZÀ-Þ\[„\"“‘])")
_NL_CAP_PREV_END = tuple(".:;!?\"”’)]")
# a docket caption over the reasons of joined cases ("09/6383 WAO", "22/6177 en 22/6178"); a dashed caption before a
# numbered paragraph ("- Belangenafweging"); never a place-and-date line ("Utrecht, 27 september 2006")
_NL_CAP_DOCKET = re.compile(r"\d{2}/\d{3,6}(?:[ \t\xa0]+[A-Z][A-Z-]{1,8})*"
                            r"(?:(?:,|[ \t\xa0]+en)[ \t\xa0]+\d{2}/\d{3,6}(?:[ \t\xa0]+[A-Z][A-Z-]{1,8})*)*")
_NL_CAP_NUM = re.compile(r"(?:\d{1,2}(?:\.\d{1,2}){0,3}\.?|[IVX]{1,6}\.)[ \t\xa0\n]+(?=\S)")
_NL_NOT_CAPTION = re.compile(r"(?:De (?:Centrale )?Raad|De Afdeling|De voorzieningenrechter|Recht doende|Uitspraak)\b")
_NL_CAP_DASH = re.compile(r"[-–][ \t\xa0]*(?=[^\W\d_])")
_NL_PLACE_DATE = re.compile(r"[^,]{2,40},[ \t\xa0]+\d{1,2}[ \t\xa0]+(?:januari|februari|maart|april|mei|juni|juli|"
                            r"augustus|september|oktober|november|december)[ \t\xa0]+\d{4}")


def _nl_captions(t, pieces, titles=(), marked=(), operative=False):
    """marked: texts of printed titles the markup places elsewhere (a paragraph worded the same stays a paragraph).
    A numbered caption ("5.2. Het hoger beroep tegen de aangevallen uitspraak", "III. De procedure bij de rechtbank",
    "2. De beoordeling.") is a heading too; a short numbered sentence ("4.7. Het betoog slaagt.") never is.
    operative: only the reasons word of a provisional decision ("Gronden") opens there."""
    got = set(titles)
    for j, (a, b, lk) in enumerate(pieces):
        if lk != "paragraph" or j + 1 >= len(pieces) or pieces[j + 1][2] != "paragraph":
            continue
        w = t[a:b].strip(" \t\xa0")
        x, y, _ = pieces[j + 1]
        if operative:
            if re.fullmatch(r"(?:Gronden|Overwegingen|Motivering)", w) and j and pieces[j - 1][2] == "paragraph" \
                    and t[pieces[j - 1][0]:pieces[j - 1][1]].rstrip().endswith((".", ";")):
                got.add(a)
                yield a
            continue
        nxt_label = re.match(r"\d{1,3}(?:\.\d{1,3}){0,4}\.?(?=[ \t\xa0\n])", t[x:y])
        num = _NL_CAP_NUM.match(w)
        if num:
            w = w[num.end():]
            if w.endswith(".") and 2 <= len(w.split()) <= 3 and not _NL_CLAUSE.search(w):
                w = w[:-1]
            if (not 3 <= len(w) <= 90 or "\n" in w or "\t" in w or len(w.split()) > 10
                    or not (w[:1].isupper() or re.match(r"artikel \d", w))
                    or w[-1] in ".:;,!?\"”’…" or _NL_CLAUSE.search(w) or _NL_OPEN_WORD.search(w)
                    or not re.search(r"[^\W\d_]{3}", w) or re.match(r"(?i)bijlage\b", w)
                    or _NL_NOT_CAPTION.match(w)):
                continue
        else:
            docket = _NL_CAP_DOCKET.fullmatch(w)
            dash = _NL_CAP_DASH.match(w) and nxt_label
            if not docket and (
                    not 3 <= len(w) <= 120 or "\n" in w or "\t" in w or "   " in w or w[-1] in ".:;,!?\"”’…"
                    or len(w.split()) > 14 or (w.count(",") > 1 and not nxt_label) or not re.search(r"[^\W\d_]{3}", w)
                    or LABEL.match(w + " ") or _NL_OPEN_WORD.search(w) or _NL_PLACE_DATE.fullmatch(w)
                    or re.match(r"(?i)bijlage\b", w) or w in marked
                    or (": " in w and w.split(": ", 1)[1].strip() in marked)
                    or (w[:1] in "(-–•*'" and not dash)):
                continue
            if not (docket or dash or w[:1].isupper() or w[:1] == "[" or (w[:1].islower() and nxt_label)):
                continue
            if _NL_CLAUSE.search(w) and not nxt_label:
                continue
        if not (_NL_CAP_NEXT.match(t, x) or re.match(r"[ \t\xa0]*[-–][ \t\xa0]*[A-Z(\[]", t[x:y])):
            continue
        if j:
            p0, p1, pk = pieces[j - 1]
            prev = t[p0:p1].rstrip(" \t\xa0")
            if pk == "paragraph" and p0 not in got and (not prev.endswith(_NL_CAP_PREV_END) or _label_only(prev)):
                continue
        got.add(a)
        yield a


def _nl_numbered_captions(t, pieces):
    """FX14 (label-only-node, NL): a printed number alone on its line, a caption line, then the first paragraph
    numbered under it ("4.1." / "Wet- en regelgeving zoals deze gold" / "4.1.1. ...") are one heading."""
    out, heads, i = [], set(), 0
    while i < len(pieces):
        a, b, lk = pieces[i]
        m = re.fullmatch(r"(\d{1,2}(?:\.\d{1,2}){0,3})\.?", t[a:b].strip(" \t\xa0")) if lk == "paragraph" else None
        if m and i + 2 < len(pieces) and pieces[i + 1][2] == pieces[i + 2][2] == "paragraph":
            x, y, _ = pieces[i + 1]
            p, q, _ = pieces[i + 2]
            w = t[x:y].strip(" \t\xa0")
            if (w and "\n" not in w and "\t" not in w and _title_like(w) and len(w.split()) <= 14
                    and not _NL_OPEN_WORD.search(w) and re.match(re.escape(m[1]) + r"\.\d", t[p:q])):
                out.append((a, y, "paragraph"))
                heads.add(a)
                i += 2
                continue
        out.append(pieces[i])
        i += 1
    return out, heads


def _nl_titles(t, pieces):
    """Standalone internal titles, not the court names in metadata."""
    for j, (a, b, _) in enumerate(pieces):
        if j + 1 < len(pieces) and (m := re.fullmatch(
                r"(\d{1,2})\.?[ \t]+(?:Inleiding|Het oordeel van de Raad|Conclusie en gevolgen|"
                r"Samenvatting|(?:De )?[Bb]eoordeling(?: van (?:het (?:hoger )?beroep|het geschil))?)", t[a:b])):
            x, y, _ = pieces[j + 1]
            if re.match(m[1] + r"\.\d+\b", t[x:y]):
                yield a
        elif t[a:b] == "Toetsingskader":
            yield a
        elif j + 1 < len(pieces) and b - a <= 100 and re.fullmatch(
                r"[A-Z][A-Z-]*(?: +[A-Z][A-Z-]*){1,8}", t[a:b]):
            x, y, _ = pieces[j + 1]
            if t[x:y] == "Toetsingskader" or re.match(r"\d+\.", t[x:y]):
                yield a



# a consideration number followed by a page reference ("2.1 S. 346") never opens a piece (FLAG-20254)
_PAGEREF = r"(?!\d[\d.]*[a-z]?\s(?:S\.|p\.)\s?\d)"
NUMSPLIT = re.compile(r"(?<=[.;:])\s+" + _PAGEREF + r"(?=(?:\d{1,2}(?:\.\d{1,2}){0,3}\.?|[a-z]\)|[IVX]{1,5}\.)\s+[A-ZÄÖÜÉÈÀÂÁÍÓÚ«\"„])")
SENT = re.compile(r"(?<=[.!?])\s+(?=[A-ZÄÖÜÉÈÀÂÁÍÓÚ«\"„])")
CIVIL_REPORTER = re.compile(r"^(?:BGE|ATF|DTF|BVerfGE|BGHZ|BGHSt|BAGE|BFHE|NJW|Sb\.|Sb\.n\.u\.|RTJ|RSTJ|Rec\.|Lebon|AJDA|AB\b|NJ\b|JB\b|RvdW)")
# Common-law citation forms (FLAG-30126): the grammar of compiler/tests/literature/test_reporter_cites.py
# (neutral citations per Practice Direction [2001] 1 WLR 194 and national equivalents; printed law reports).
NEUTRAL = re.compile(
    r"^\[(?:19|20)\d\d\]\s+(?!(?:AC|QB|KB|Ch|WLR|CLR|SCR|SLR|SCC|SA)\b)[A-Z]{2,8}(?:\s+(?:Civ|Crim|Admin|Fam|Ch|QB|KB|Comm|Pat|TCC|IPEC))?\s+\d+\b"
    r"|^(?:19|20)\d\d\s+(?:SCC|INSC|ONCA|BCCA|ABCA|QCCA|FCA|FC|SKCA|NSCA|CSC)\s+\d+\b"
    r"|^(?:19|20)\d\d:[A-Z]{2,8}(?:-[A-Z]+)?:\d+\b")
_CL_ABBR = (r"(?:U\.\s?S\.|S\.\s?Ct\.|L\.\s?Ed\.(?:\s?2d)?|F\.(?:\s?[234]d)?|CLR|S\.\s?C\.\s?R\.|SCR|SCC|SA|"
            r"WLR|AC|QB|KB|Ch|All\s+ER|SLR(?:\(R\))?|NWLR\s+\(Pt\.\s*\d+\))")
COMMON_REPORTER = re.compile(
    # the bracketed year is kept as printed (misprints such as "(2202) 4 SCC 566" occur)
    r"^(?:[\[(]\d{4}[\])]\s+)?(?:\d+\s+)?" + _CL_ABBR + r"\s+\d+\b"
    r"|^AIR\s+\d{4}\s+[A-Z][A-Za-z]*\s+\d+\b"
    r"|^(?:19|20)\d\d\s+\(\d+\)\s+SA\s+\d+"
    r"|^(?:19|20)\d\d\s+SCC\s+OnLine\s+[A-Z][A-Za-z]+\s+\d+\b")


class _Reporter:
    """REPORTER.match(raw): a civil-law reporter abbreviation or a common-law printed report."""
    def match(self, raw):
        return CIVIL_REPORTER.match(raw) or (None if NEUTRAL.match(raw.strip()) else COMMON_REPORTER.match(raw.strip()))


REPORTER = _Reporter()


def cited_as(raw):
    """reference.cited_as of a decision citation: ecli, neutral, reporter, docket (a number), else name_only."""
    t = (raw or "").strip()
    if t.upper().startswith("ECLI:"):
        return "ecli"
    if NEUTRAL.match(t):
        return "neutral"
    if REPORTER.match(t):
        return "reporter"
    return "docket" if re.search(r"\d", t) else "name_only"
CONTAINERS = {"header", "facts", "reasoning", "operative_part", "opinion", "annex"}
LONG = 4000
CHUNK = 1500


def decision_type(raw):
    r = (raw or "").strip().lower()
    for rx, t in DTYPE:
        if re.match(rx, r):
            return t
    return "other"


def strip_markup(data):
    """XML/HTML -> text: block ends become line breaks, tags dropped, entities decoded. For the
    Rechtspraak open-data XML only the summary and the decision body are text (the RDF block is metadata)."""
    s = data.decode("utf-8", errors="strict")
    parts = []
    for tag in ("inhoudsindicatie", "uitspraak", "conclusie"):
        for m in re.finditer(r"<%s\b[^>]*>(.*?)</%s>" % (tag, tag), s, re.S):
            parts.append(m.group(1))
    if not parts:
        m = re.search(r"<body\b[^>]*>(.*)</body>", s, re.S | re.I)
        parts = [m.group(1) if m else s]
    out = []
    for p in parts:
        p = re.sub(r"(?is)<(script|style)\b.*?</\1>", "", p)
        p = re.sub(r"(?i)<br\s*/?>", "\n", p)
        p = re.sub(r"(?i)</(?:para|p|title|parablock|div|li|tr|h\d|section|paragroup|listitem|row)\s*>", "\n\n", p)
        p = re.sub(r"<[^>]+>", "", p)
        p = html.unescape(p).replace("\r\n", "\n").replace("\r", "\n")
        p = "\n".join(l.strip(" \t") for l in p.split("\n"))
        p = re.sub(r"\n{3,}", "\n\n", p).strip("\n")
        if p.strip():
            out.append(p)
    t = "\n\n".join(out) + "\n"
    return unicodedata.normalize("NFC", t)


def text_of(data, path):
    """(text str, method). Raises UnicodeDecodeError when a plain file is not UTF-8 (recorded as an error)."""
    ext = os.path.splitext(path)[1].lower()
    if ext in (".xml", ".html", ".htm") or data.lstrip()[:1] == b"<":
        return strip_markup(data), "markup_stripped"
    s = data.decode("utf-8")
    return unicodedata.normalize("NFC", s.replace("\r\n", "\n").replace("\r", "\n")), "as_received"


def byte_offsets(t):
    """Byte offset of every char position (len(t)+1 entries), in one pass."""
    if t.isascii():
        return range(len(t) + 1)
    out, n = [0], 0
    for ch in t:
        n += len(ch.encode("utf-8"))
        out.append(n)
    return out


def trim(t, s, e):
    # Only Unicode White_Space separates nodes. OCR may contain C0 information separators.
    while s < e and t[s].isspace() and not "\x1c" <= t[s] <= "\x1f":
        s += 1
    while e > s and t[e - 1].isspace() and not "\x1c" <= t[e - 1] <= "\x1f":
        e -= 1
    return s, e


# Layout-only bytes (V4 controls, FLAG-20254): a printed page number standing alone ("-3-", "- 3 -", "– 12 –")
# and runs of line-break tags at the edge of a piece (br-stj plain texts print "<br>" as the line break) are
# furniture, a leaf without words of the decision: never a paragraph, never part of one, never counted.
# PAGE_NO alone would swallow numbered BGH paragraphs. Only consider
# isolated lines with dashes on both sides; never a bare ordinal or a date.
_DASH_LINES = re.compile(r'^[ \t\f\xa0]*[-–—][^\n]{1,22}[-–—][ \t\r\xa0]*$', re.M)


def _page(line):
    return (line and line[0] in '-–—' and line[-1] in '-–—'
            and line[1:-1].strip().isdigit() and PAGE_NO.fullmatch(line))


# A second OCR impression after the same printed page and form feed.
_DE_ECHO = re.compile(r"(?m)^-[ \t]*(\d{1,4})[ \t]*-[ \t\r\n]+\f[A-Z]{0,4}\s+\Z")
_DE_DOUBLE = re.compile(r"-[ \t]*(\d{1,4})[ \t]*--")
# A page number printed right after a form feed ('\f7': the page break itself) is furniture also where it is not a
# piece of its own: on the first or last line of a piece, e.g. inside a word hyphenated over the break ("Beweis-",
# "\f7", "aufnahme"; FLAG-20333). Without the form feed a bare number or 'Seite 7' stays text.
_FF_PAGE = r"[ \t]*\f[ \t]*\d{1,4}[ \t]*"
_FF_HEAD = re.compile(_FF_PAGE + r"(?=\n)")
_FF_TAIL = re.compile(r"(?<=\n)" + _FF_PAGE + r"\Z")
_LEAD_TAGS = re.compile(r"(?i)(?:[ \t\u00a0\n]*<br\s*/?>)+")
_TAIL_TAGS = re.compile(r"(?i)(?:<br\s*/?>[ \t\u00a0\n]*)+$")


def layout(t, a, b):
    """Split a trimmed piece t[a:b] into (start, end, kind) parts, kind "furniture" or "paragraph"."""
    if _page(t[a:b]) or rule_line(t[a:b]) or re.fullmatch(_FF_PAGE, t[a:b]):
        return [(a, b, "furniture")]
    out, tail = [], None
    m = _FF_HEAD.match(t, a, b)
    if m:
        out.append(trim(t, a, m.end()) + ("furniture",))
        a, b = trim(t, m.end(), b)
    m = _FF_TAIL.search(t[:b], a)
    if m:
        part = trim(t, m.start(), b) + ("furniture",)
        a, b = trim(t, a, m.start())
        if a < b:
            out += layout(t, a, b)
        return out + [part]
    m = _LEAD_TAGS.match(t, a, b)
    if m:
        x, y = trim(t, a, m.end())
        out.append((x, y, "furniture"))
        a, b = trim(t, m.end(), b)
    if a < b:
        m = _TAIL_TAGS.search(t, a, b)
        if m:
            tail = trim(t, m.start(), b) + ("furniture",)
            a, b = trim(t, a, m.start())
        if a < b:
            out.append((a, b, "paragraph"))
        if tail:
            out.append(tail)
    return out


def _spans(cits):
    """Citation spans merged into sorted disjoint (start, end) intervals."""
    out = []
    for x, y in sorted((c["start"], c["end"]) for c in cits):
        if out and x < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], y))
        else:
            out.append((x, y))
    return out


def _inside(keep, p):
    """True when position p falls strictly inside one of the merged spans in keep (FLAG-20214)."""
    i = bisect.bisect_right(keep, (p, float("inf"))) - 1
    return i >= 0 and keep[i][0] < p < keep[i][1]


_STOP = ".!?:;"
_ABBR = re.compile(r"[A-ZÀ-ÞČĆŠŽĐ]{2,8}(?:-[a-z]{1,2}|/\d{2})?")


# FLAG-40206: a case citation typeset across a blank line (PT "Acórdão\n\nn.º 318/2023", "Ac.\n\nn.º 509/2002",
# "processo\n\n701/2025"): the words before the gap are only the case word (and do/deste/desta), the words
# after it open with a case number (n.º 12, TC n.º 12, 701/2025), optionally after the court's full name
# (Tribunal Constitucional nº 98/2004) or an opening parenthesis ("(com o n.º 206/2026)")
_CASE_HEAD = re.compile(r"(?:Acórdãos?|acórdãos?|Ac\.|Acs\.|ac\.|[Pp]roc(?:esso|\.)|[Rr]ec(?:urso|\.))"
                        r"(?:\s+(?:do|deste|desta))?")
_CASE_TAIL = re.compile(r"(?:\((?:com\s+o\s+)?)?"
                        r"(?:(?:TC|STA|STJ|TCA[NS]?|Tribunal\s+Constitucional|Supremo\s+Tribunal\s+(?:de\s+Justiça|"
                        r"Administrativo)|Tribunal\s+Central\s+Administrativo(?:\s+(?:Norte|Sul))?)\s+)?"
                        r"(?:n\.?[º°o]\s?\d|\d{2,6}[\w.]*/\d{2,4}\b)")

# FLAG-20253: a reporter consideration word before the gap, its number and page after it ("E.\n\n2.1 S. 346")
_CONSID_HEAD = re.compile(r"(?:\bE\.|\bconsid\.)$")
_CONSID_TAIL = re.compile(r"\d[\d.]*[a-z]?\s(?:S\.|p\.)\s?\d")


def glue_gaps(t, cits):
    """Blank-line gaps that are typesetting inside one legislation citation (FLAG-40201), as the set of
    BLOCK match starts that blocks() must not cut at. A gap counts only when the citation pattern matched
    across it and the words before it cannot end a paragraph: no stop (.!?:;) before the gap, or an
    ordinal dot followed by nothing but one act abbreviation (HR "toc. 1.\n\nKZH"). A case citation's gap counts
    only between a bare case word and a case-number tail (_CASE_HEAD, _CASE_TAIL). Other blank lines cut."""
    out = set()
    for c in cits:
        if c["type"] not in ("leg", "case"):
            continue
        seg = t[c["start"]:c["end"]]
        for m in BLOCK.finditer(seg):
            left, right = seg[:m.start()].rstrip(), seg[m.end():].strip()
            if not left or not right:
                continue
            if c["type"] == "case":   # FLAG-40206: only a case word, then a printed case-number tail
                if _CASE_HEAD.fullmatch(left) and _CASE_TAIL.match(right):
                    out.add(c["start"] + m.start())
                elif _CONSID_HEAD.search(left) and _CONSID_TAIL.match(right):   # FLAG-20253 (CH reporter)
                    out.add(c["start"] + m.start())
                continue
            if left[-1] not in _STOP or (left[-1] == "." and left[-2:-1].isdigit() and _ABBR.fullmatch(right)):
                out.add(c["start"] + m.start())
    return out


# A numeral can occupy a whole trimmed block in a typeset decision.
_STANDALONE = re.compile(r"\d{1,3}(?:\.\d{1,3}){0,4}\.")
_CH_PAIR = re.compile(r"(?<!\S)(\d{1,3})\.\s+(?=\1\.1\.(?:\s|$))")
# Older Federal Supreme Court decisions number considerations and Dispositiv items "1.-", "2.- a)" at a line start
# (FX5): such a line opens a paragraph labelled "2.-".
_CH_DASH = re.compile(r"\n(?=[ \t]*\d{1,3}\.-[ \t]*\S)")
_CH_DASH_LABEL = re.compile(r"\d{1,3}\.-(?=\s)|[A-H]\.-?(?=\s)")   # also the facts letters "A.", "C."
_CH_LINE = re.compile(r"\n(?=[ \t]*\d{1,3}(?:\.\d{1,3}){0,4}\.[ \t]*(?:\n|$))")
_DE_CONT = re.compile(r"\d+[ \t]*,\s*$")
# DE layout (FX6): a margin number is printed at column 0 and followed by a wide gap; a number that opens a line
# after a line which does not end a sentence continues it (a date, an amount, a page, a docket or a court body
# wrapped to the line start: "Höhe von\n    3.000 €", "Patents\n    1 746 444", "der\n    12. Zivilkammer").
_DE_RN = re.compile(r"\d{1,3}[ \t]{2,}\S")
_DE_NUMLINE = re.compile(r"[ \t]*(?:(\(\d{1,3}\))|(\d{1,3}(?:\.\d{3})+)(?![.\d])|(\d{1,3})(?![.\d])|(\d{1,3}(?:\.\d{1,3})*\.?)|([IVX]{1,6}\.))[ \t]+(\S)")
_DE_ABBR_END = re.compile(r"(?:^|[\s(/])(?:v|vgl|bzw|Abs|Art|S|Nr|Rn|Rdn|Ziff|ca|rd|Bl|Bd|Urt|Beschl|Aufl|Anm|f|ff|Tz|Sp|Hs|Halbs|Buchst|lit|Var|Alt|Az|aaO|BGBl|Slg|[A-ZÄÖÜ])\.$")


_DE_WORD = re.compile(r"[^\W\d_]{4}")


def _de_prev_line(t, lo, x):
    """(the last non-blank line before x, not before lo, skipping printed page-number lines and short lines opened
    by a form feed; whether such a page line was skipped)."""
    end, folio = x, False
    while end > lo:
        st = max(lo, t.rfind("\n", lo, end - 1) + 1) if end - 1 > lo else lo
        line = t[st:end].strip("\n")
        sl = line.strip()
        if sl:
            if not (_page(sl) or (line.lstrip(" \t").startswith("\f") and len(sl) <= 8 and not _DE_WORD.search(sl))):
                return line.rstrip(), folio
            folio = True
        if st <= lo:
            break
        end = st - 1
    return "", folio


def _de_open(prev, label):
    """True when prev does not end the sentence that a line opening with label (_DE_NUMLINE match) continues."""
    paren, thou, bare, dotted, roman, nxt = label.groups()
    e = prev[-1]
    if e in ".!?:;":
        # a bare number after an abbreviation ("bzw.\n21 Abs. 2", "S.\n133", "rd.\n2.500 Vertriebsmitarbeiter")
        return bool((bare or thou) and e == "." and _DE_ABBR_END.search(prev))
    if e in ")]\"“”'»«":
        return False
    if e == ",":
        return bool(bare or thou or ((dotted or roman) and nxt.isupper()))
    if e.isdigit():
        return bool(bare or thou)
    if (dotted or roman) and nxt.islower() and len(prev.strip()) <= 15:
        return False   # a list opened by a short introducer line ("gegen\n1. den ...")
    return True


def _de_continues(t, lo, x, page=False):
    """True when the line starting at x opens with a number that continues the sentence of the line before.
    page=True: only across a printed page break (a block start right after a folio line)."""
    if _DE_RN.match(t, x):
        # a margin number repeated beside the rest of a word hyphenated over the line ("übermit-\n3   telt.")
        rn = _DE_RN.match(t, x)
        prev, _ = _de_prev_line(t, lo, x)
        return bool(prev) and prev.endswith("-") and t[rn.end() - 1].islower()
    m = _DE_NUMLINE.match(t, x)
    if not m:
        return False
    prev, folio = _de_prev_line(t, lo, x)
    if not prev or (page and not (folio and (m.group(2) or m.group(3)))):
        return False   # across a page break only a bare number or amount continues; "III." or "2." stays a unit
    return _de_open(prev, m)


_DE_BARE = re.compile(r"\d{1,3}")


# FX12 (TRIAGE2 class A): a printed paragraph that runs over a page break is one paragraph: the folio between its two
# pieces is furniture beside it. The text before the break must not end a sentence; the text after it must not open a
# margin-numbered paragraph, a numbered/lettered unit or a Roman division.
_DE_SENT_END = re.compile(r"[.!?:;][\s\"'\u201c\u201d\u00bb\u00ab)\]]*\Z")
_DE_UNIT = re.compile(r"[ \t]*(?:\d{1,3}[ \t]{2,}\S|(?:[IVX]{1,6}\.|[A-H]\.|[a-z]{1,2}\)|\(\d{1,3}\))[ \t\n]|\d{1,3}(?:\.\d{1,3})*\.[ \t]+"
                      r"(?!(?:Januar|Jänner|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember|Aufl|Auflage|"
                      r"Senat|Zivilsenat|Strafsenat|Kammer|Zivilkammer|Strafkammer|Halbs|Alt|Var|Instanz|Lfg|Jahrhundert)\b|[a-zäöü]))")


def _de_carry(t, pa, pb, a, b):
    """True when the paragraph t[pa:pb] goes on in t[a:b] after a page break (FX12)."""
    prev = t[pa:pb].rstrip()
    if not prev or _DE_SENT_END.search(prev) or _DE_UNIT.match(t, a, b):
        return False
    if prev[-1] in ")]\"'\u201c\u201d\u00bb\u00ab":
        return t[a:a + 1].islower()
    return True


# FX12 (TRIAGE2 class B): a blank line inside a printed sentence. German opens no paragraph in lower case, so the gap
# is glued when the text after it opens in lower case (or goes on with a word hyphenated before it), when a date goes
# on after "vom"/"am" ("Urteil vom | 17. Dezember 1980"), or when the text before it ends in a word that never ends a
# sentence (article, preposition, conjunction). Never before a margin number, a numbered/lettered unit or a Roman
# division (_DE_UNIT); never at a sentence end; never after a short heading-like line.
_DE_FUNC = re.compile(r"(?i)(?<![^\W\d_])(?:der|die|das|des|dem|den|ein|eine|einer|eines|einem|einen|vom|von|zu|zum|zur|im|in|am|an|"
                      r"auf|aus|bei|beim|mit|nach|über|unter|vor|für|gegen|ohne|durch|wegen|gemäß|und|oder|sowie|bzw|daß|dass|ob|"
                      r"als|wie|weil|wenn|sofern|soweit|nicht|auch|noch|nur|sich|so|um|seit|bis|zwischen|hinsichtlich|"
                      r"bezüglich|einschließlich|sei|seien|ist|sind|war|waren|wird|werden|wurde|wurden|hat|haben|hatte|"
                      r"hatten|kann|können|muss|muß|müssen|dieser|diese|dieses|diesem|diesen|seine|seiner|seines|seinem|"
                      r"seinen|ihre|ihrer|ihres|ihrem|ihren|keine|keiner|keinen|keinem|keines)\Z")
_DE_DATE = re.compile(r"[ \t]*\d{1,2}[.,][ \t]*(?:Januar|Jänner|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|"
                      r"November|Dezember)\b")


_DE_MONTH_END = re.compile(r"(?:Januar|Jänner|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|"
                           r"Dezember)\Z")

# FX12b: a line that never runs on: the tenor formula Von Rechts wegen, or a row printed in columns (judges' names)
_DE_STOP_LINE = re.compile(r"(?i)^von\s+rechts\s+wegen\W*\Z|^[A-ZÄÖÜ][^\s,;:]*(?:[ \t][^\s,;:]+){0,3}"
                           r"(?:[ \t\xa0]{6,}[^\s,;:]+(?:[ \t][^\s,;:]+){0,3})+\Z")
_DE_FOLIO_LINE = re.compile(r"[-–—.\s]*\d{1,4}[-–—.\s]*")   # FX12b: a page folio line (- 4 -, - 4--, 7) is no sentence
_DE_SPECK = re.compile(r"(?:['‚‘’“”\"„»«\]][ \t]?){1,3}")


def _de_goes_on(t, line, x, e):
    """True when the sentence of line (the last line before a gap) goes on in t[x:e] (FX12)."""
    while x < e and t[x] in " \t\xa0\f\n":
        x += 1
    if (not line or x >= e or _DE_SENT_END.search(line) or _DE_UNIT.match(t, x, e) or _DE_STOP_LINE.search(line)
            or _DE_FOLIO_LINE.fullmatch(line)):
        return False
    nxt = t[x]
    if nxt.islower():
        return True
    if len(line) > 20 and (q := _DE_SPECK.match(t, x, e)) and q.end() < e and not _DE_UNIT.match(t, q.end(), e):
        nxt = t[q.end()]   # FX12b: OCR quote/bracket specks before the word ("Um- | 'ständen", "der | ‚Beihilfe")
        if nxt.islower():
            return True
    if line[-1] == "-" and line[-2:-1].isalpha():
        return False      # a dash or a hyphenated word before a capital: printed as such
    if _DE_DATE.match(t, x) and re.search(r"(?i)\b(?:vom|am|bis|seit|zum)\Z", line):
        return True
    if _DE_MONTH_END.search(line) and re.match(r"(?:19|20)\d\d\b", t[x:x + 5]):
        return True
    return (nxt.isalpha() or nxt in "§\"„") and len(line) > 24 and bool(_DE_FUNC.search(line))


def _de_midsent_gaps(t, spans):
    """BLOCK starts inside spans [(s, e)] where a printed sentence goes on after a blank line (FX12)."""
    out = set()
    for s0, e0 in spans:
        for m in BLOCK.finditer(t, s0, e0):
            ls = t.rfind("\n", s0, m.start()) + 1
            if _de_goes_on(t, t[max(ls, s0):m.start()].strip(" \t\xa0\f"), m.end(), e0):
                out.add(m.start())
    return out


_DE_JUNK = re.compile(r"(?s)(?!.*[^\W\d_]{3})(?![ \t]*(?:\d{1,3}|[IVX]{1,6}\.|[A-Ha-h][.)]|\(\d{1,3}\))[ \t]*\Z).{1,8}")


_DE_DIVNO = re.compile(r"(?:[IVX]{1,6}|[A-H]|[a-h]{1,2}|\d{1,2}(?:\.\d{1,2}){0,3})[.)]")


def _de_bare_page(t, a, b, last):
    """FX6: a number alone between blocks where the text before it breaks off mid-sentence and that is not the next
    margin number (last + 1) is a page number printed without dashes ("erlischt nicht das | 3 | Angebot")."""
    if not _DE_BARE.fullmatch(t, a, b) or int(t[a:b]) == last + 1:
        return False
    prev, _ = _de_prev_line(t, 0, a)
    return bool(prev) and prev[-1] not in ".!?:;)]\"\u201c\u201d'\u00bb\u00ab"


# IN (in-sc, FX6): the reported text keeps the printed page furniture. A page of the e-SCR text ends with its
# footnotes ("1\n (2017) 16 SCC 680") and the next opens with the running head: the case title in capitals and
# "[JUDGE, J.]"; older reports print "1 S.C.R. SUPREME COURT REPORTS 901", "X v. Y (Name, J.) 903", page
# numbers and margin letters A-H on their own lines. Running heads, page numbers, footnote numbers and lone
# margin letters are furniture; a footnote's text is its own piece; the sentence they interrupt is cut there.
_IN_JB = re.compile(r"\[[^\[\]\n]{3,90}?[,.]\s*(?:C\.\s*)?J\s*\.?\s*[\])\[|}]?\s*\d{0,4}[\s.,·]*$")
_IN_BARE = re.compile(r"[ \t]*\d{1,3}(?:,\d{3})*(?![.\d)])[ \t]+\S")


_IN_PAREN = re.compile(r"[ \t]*\(\d{1,3}\)[ \t]+[a-z]")
# a concluding or holding sentence that opens a line after a finished sentence opens a paragraph of the reported text
_IN_CLOSING = re.compile(r"\n(?=[ \t]*(?:[A-H][ \t]+)?(?:For (?:these|the above|the aforesaid|the foregoing|all these|the reasons) "
                         r"(?:reasons|stated)|FOR THESE REASONS|In the result|IT IS ORDERED|HELD\s*:|"
                         r"(?:(?:CIVIL|CRIMINAL|ORIGINAL|ADVISORY|SPECIAL|EXTRAORDINARY|APPELLATE) ?){1,3}JURISDICTION[ \t]*:))")


def _in_continues(t, a, x):
    """A bare number opening a line after a line that does not end a sentence continues it ("respondents I and\n2
    preferred an appeal"); a numbered paragraph prints its number with a full stop."""
    if _IN_IPC.match(t, x):
        return True
    if not (_IN_BARE.match(t, x) or _IN_PAREN.match(t, x)):
        return False
    prev = t[max(a, t.rfind("\n", a, x - 1) + 1):x].rstrip()
    return bool(prev) and prev[-1] not in ".:;!?)\"\u201d\u2019"
_IN_SCRH = re.compile(r"S\W?U\W?P\W?R\W?E\W?M\W?E\s+C\W?O\W?U\W?R\W?T\s+R\W?E\W?P\W?O\W?R\W?T\W?S|^\s*[\[(]?\d{4}[\])]?\s*\d{0,2}\s*S\.\s?C\.\s?R\.?\s*\d{0,4}\s*$")
_IN_JH = re.compile(r"\(?[A-Z][\w.'’ -]{1,60},\s*(?:C\.\s*)?J\.?\)?\s*\d{0,4}\s*$")
_IN_LETTER = re.compile(r"[A-Ha-h]")
_IN_FOOTNUM = re.compile(r"\d{1,3}[ \t]+\S")
# a footnote printed at the foot of a page as one line: its number, then a report citation or a short form
_IN_FOOTLINE = re.compile(r"[ \t]*\d{1,3}[ \t]+(?:(?:[(\[]?(?:18|19|20)\d{2}[)\]]?\s+(?:Supp\.?\s*)?(?:\(\d+\)\s*)?\d{0,3}\s*"
                          r"(?:SCC|S\.\s?C\.\s?R\.|SCR|AIR|SCALE|INSC)\b|(?:18|19|20)\d{2}\s+SCC\s+OnLine\b|AIR\s+(?:18|19|20)\d{2}\b)[^\n]{0,60}"
                          r"|(?:For short|In short|Hereinafter|hereinafter)\b[^\n]{0,80}"
                          r"|[“\"‘'][^\n“”]{1,60}[”\"’']{1,2}(?:\s*/\s*[“\"‘']{1,2}[^\n“”]{1,60}[”\"’']{1,2})?)[ \t]*$")
# an old report's running head: "SAWAL DAS v. BIHAR (Beg, J.) 609"
_IN_CASEHEAD = re.compile(r"\W{0,2}\S.{1,80}\s(?:[vVy]|l')\.\s.{2,80}\((?:[A-Z][\w.'’ -]{1,40},\s*)?(?:C\.\s*)?[J\]]\s*\.\s*\)\s*\d{1,4}\W{0,3}")
# "I. P. C." (the Indian Penal Code) wrapped to a line start is no Roman heading
_IN_IPC = re.compile(r"[ \t]*(?:I\.[ \t]*P\.[ \t]*C\.|Cr\.[ \t]*P\.[ \t]*C\.)")
_IN_NUM = re.compile(r"\d{1,4}")
_IN_LEAD = re.compile(r"[ \t]*([A-H])[ \t]+(?=The (?:following )?(?:Judgments?|Orders?|Opinions?) of the C)")
_IN_OPENER = re.compile(r"(?:[A-H][ \t]+)?(?:JUDGMENT|J U D G M E N T|ORDER|O R D E R|Judgment|Order|COMMON (?:JUDGMENT|ORDER))[ \t]*:?")
_IN_CITE = re.compile(r"[ \t]*\d{0,2}[(\[]?(?:18|19|20)\d{2}[)\]]?\s+(?:Supp\.?\s*)?(?:\(\d+\)\s*)?\d{0,3}\s*(?:SCC|S\.\s?C\.\s?R\.|SCR|SCALE|INSC|AIR)\b")
_IN_CONT = {"of", "no.", "nos.", "no", "nos", "dated", "and", "to", "in", "at", "by", "with", "section", "sections", "s.",
            "ss.", "rule", "rules", "article", "articles", "order", "para", "paragraph", "paras", "page", "pages", "year",
            "years", "rs.", "rs", "under", "from", "than", "about", "or", "the", "case", "appeal", "petition", "act"}


def _in_scr_head(st):
    """An OCR'd head of the Supreme Court Reports ("1198 Sl!PREME COURT REPORTS [1953]", "S.C.R. SUPREME COUitT
    REPOitTS 1203"): a short line whose letters read SUPREME COURT REPORTS within OCR noise."""
    if len(st) > 50 or sum(c.isupper() for c in st) < 12:
        return False
    letters = re.sub(r"[^A-Za-z]", "", st).upper()
    letters = letters[3:] if letters.startswith("SCR") else letters
    if len(letters) > 30:
        return False
    sm = difflib.SequenceMatcher(None, "SUPREMECOURTREPORTS", letters)
    return sm.ratio() >= 0.75 or sum(m.size for m in sm.get_matching_blocks()) >= 15


def _in_caps(x):
    letters = [c for c in x if c.isalpha()]
    return len(letters) >= 4 and sum(c.isupper() for c in letters) >= 0.8 * len(letters)


# FX10: words the article "A" cannot precede ("A to the State Government", "A that since ..."): there "A" is the margin letter
_IN_LETTER_POINT = re.compile(r"[ \t]*([A-H])[ \t]+(?=\d{1,3}\.[ \t]+(?!AIR\b|SCC\b|SCR\b|\(?(?:18|19|20)\d\d\b)[A-Z\u201c\"(])")
# FX10: the margin letter printed at the end of a text line ("... received by the D" / "company formed ...")
_IN_GLUED_END = re.compile(r"(.*\S)[ \t]+([A-H])[ \t]*$")
_IN_DESIGNATORS = frozenset("part parts schedule schedules form forms annexure annexures annex appendix category categories "
                            "grade grades class classes group groups list item items type types exhibit exhibits column "
                            "columns clause clauses para paragraph section sections chapter table series block zone sector "
                            "plot ward wing unit division batch lot vitamin justice mr mrs ms dr shri smt no nos".split())
_IN_NOT_AFTER_A = frozenset("to that of the and in is was which by for with as on at from or be been has have had it this these "
                            "those such his her their its an a are were not shall would could should may if but".split())
_IN_GLUED = re.compile(r"[ \t]*([A-H])[ \t]+(?=[(\"'\u201c\u2018]?([a-z][a-z'\u2019-]*))")


@functools.lru_cache(maxsize=4)
def _in_glued_letters(t):
    """Spans of the margin letters (A-H) of the Supreme Court Reports printed at the start of a text line and glued to
    it: the letter, then a word in lower case ("G filed their willingness ..."). B-H are never English words before
    a lower-case word; "A" counts when the line before is an unfinished sentence or when the next word cannot follow
    the article ("A to", "A that"). Lines read as page furniture or headings are left to _in_page_furniture."""
    furn = _in_page_furniture(t)
    out, prev, pos = [], "", 0
    for ln in t.split("\n"):
        e = _IN_GLUED_END.match(ln)
        if e and len(e.group(1)) >= 15 and (pos, pos + len(ln.rstrip())) not in furn:
            word = re.sub(r"[^\w]", "", e.group(1).split()[-1]).lower()
            if word not in _IN_DESIGNATORS:     # "Schedule B", "Part D", "Form A" are text
                out.append((pos + e.start(2), pos + e.end(2)))
        m = _IN_GLUED.match(ln)
        if m and (pos + m.start(1), pos + len(ln.rstrip())) not in furn:
            letter, word = m.group(1), m.group(2)
            tail = prev.rstrip().rstrip("\"'\u201d\u2019)]")
            unfinished = bool(tail) and tail[-1] not in ".:;!?"
            if letter != "A" or unfinished or word in _IN_NOT_AFTER_A:
                out.append((pos + m.start(1), pos + m.end(1)))
        prev = ln
        pos += len(ln) + 1
    return sorted(out)


@functools.lru_cache(maxsize=4)
def _in_page_furniture(t):
    """{(start, end): kind} of trimmed line spans: "furniture" (running heads, page and footnote numbers, lone margin
    letters) or "footnote" (the text of a footnote at the foot of a page, before a running head)."""
    lines, pos = [], 0
    for ln in t.split("\n"):
        lines.append((pos, pos + len(ln), ln))
        pos += len(ln) + 1
    count = collections.Counter(ln.strip() for _, _, ln in lines if ln.strip())
    out = {}

    def mark(i, kind):
        a, b = trim(t, lines[i][0], lines[i][1])
        if a < b:
            out[(a, b)] = kind

    for i, (a, b, ln) in enumerate(lines):
        st = ln.strip()
        if not st:
            continue
        head = False
        lead = _IN_LEAD.match(ln)
        if lead:                            # a margin letter printed before "The Judgment of the Court was delivered"
            out[(a + lead.start(1), a + lead.end(1))] = "furniture"
        point = _IN_LETTER_POINT.match(ln)
        if point and i:                     # FX10: a margin letter before a numbered paragraph ("D 5. The actual value")
            pv = lines[i - 1][2].rstrip().rstrip("\"'\u201d\u2019)]")
            word = pv.split()[-1].lower() if pv.split() else ""
            if not pv or pv[-1] in ".:;!?" or word not in _IN_CONT:
                out[(a + point.start(1), a + point.end(1))] = "furniture"
        if _IN_FOOTLINE.fullmatch(ln):
            mark(i, "footnote")             # "9 (2009) 4 SCC 94", "4 For short, “PWD”"
        elif _IN_OPENER.fullmatch(st):
            mark(i, "heading")              # a judgment or order heading on its own line is a heading, not text
        elif _IN_JB.search(st) and sum(c.islower() for c in st.split("[")[0]) <= 2:
            head = True
            mark(i, "furniture")
            j = i - 1                       # the capitals title lines of the running head above "[JUDGE, J.]"
            while j >= 0 and i - j <= 3 and lines[j][2].strip() and _in_caps(lines[j][2]) and \
                    not _IN_JB.search(lines[j][2].strip()):
                mark(j, "furniture")
                j -= 1
            k = j                           # the footnotes at the foot of the page above the running head
            while k >= 1:
                txt, num = lines[k][2], lines[k - 1][2].strip()
                if txt[:1] in " \t" and txt.strip() and _IN_NUM.fullmatch(num):
                    mark(k - 1, "furniture")
                    mark(k, "footnote")
                    k -= 2
                elif txt[:1] in " \t" and txt.strip() and k - 1 >= 0 and lines[k - 1][2][:1] in " \t":
                    mark(k, "footnote")     # a footnote printed without its number, below a numbered one
                    k -= 1
                elif _IN_FOOTNUM.match(txt) and len(txt.strip()) <= 120 and i - k <= 8:
                    mark(k, "footnote")     # a one-line footnote: "8 “IBC’’", "2 In ITA No.129/Mum/2014, decided ..."
                    k -= 1
                else:
                    break
        elif (_IN_SCRH.search(st) and len(st) <= 80) or _in_scr_head(st):
            head = True
            mark(i, "furniture")
        elif count[st] >= 2 and len(st) <= 120 and (" v. " in st or " V. " in st) and (_in_caps(st) or _IN_JH.search(st)):
            head = True
            mark(i, "furniture")
            nx = lines[i + 1][2].strip() if i + 1 < len(lines) else ""
            if nx and len(nx) <= 60 and _in_caps(nx) and count[nx] >= 2:
                mark(i + 1, "furniture")    # the capitals title's second line ("MARATHE .")
        elif len(st) <= 120 and _in_caps(st) and re.search(r"\s[vV]\.\s.*\s\d{1,4}$|\s[vV]\.\s*\d{1,4}$", st):
            head = True                     # "UNION TERRITORY OF LAKSHADWEEP & ORS. v. 1113"
            mark(i, "furniture")
            nx = lines[i + 1][2].strip() if i + 1 < len(lines) else ""
            if nx and len(nx) <= 60 and _in_caps(nx) and not _IN_JB.search(nx):
                mark(i + 1, "furniture")    # the title's second line ("APPLIANCES")
        elif _IN_CASEHEAD.fullmatch(st):
            head = True
            mark(i, "furniture")
        elif count[st] >= 2 and _IN_JH.fullmatch(st):
            head = True
            mark(i, "furniture")
        elif _IN_LETTER.fullmatch(st) or (len(st) <= 6 and not re.search(r"\w", st)):
            mark(i, "furniture")
        elif _IN_NUM.fullmatch(st) and i + 1 < len(lines) and i >= 1:
            prev = lines[i - 1][2].rstrip()
            nxt = lines[i + 1][2]
            last = prev.split()[-1].lower() if prev.split() else ""
            if nxt[:1] in " \t" and nxt.strip():
                mark(i, "furniture")        # a footnote number; its text follows, indented
                mark(i + 1, "footnote")
            elif _IN_CITE.match(nxt):
                mark(i, "furniture")        # a footnote number; its citations follow
                k = i + 1
                while k < len(lines) and _IN_CITE.match(lines[k][2]):
                    mark(k, "footnote")
                    k += 1
            elif prev.strip() and last not in _IN_CONT and prev[-1] not in ",-/&(":
                mark(i, "furniture")        # a page number between two lines of text
    # the other lines of a running head in capitals: next to a furniture line, short, printed on more pages
    for _ in range(2):
        for i, (a, b, ln) in enumerate(lines):
            st = ln.strip()
            if not st or len(st) > 70 or count[st] < 2 or not _in_caps(st) or trim(t, a, b) in out:
                continue
            near = [trim(t, *lines[j][:2]) for j in (i - 1, i + 1) if 0 <= j < len(lines)]
            if any(out.get(x) == "furniture" and not _IN_NUM.fullmatch(t[x[0]:x[1]]) for x in near):
                mark(i, "furniture")
    # e-SCR from 2023: the running head is the case title in ordinary case after a blank line ("Laxmi Das v. The
    # State of West Bengal & Ors."), its wrapped second line too; the page's footnotes ("2 (2012) 3 SCC 329") end
    # just above the blank line
    heads = {st for st, c in count.items() if c >= 2 and len(st) <= 120 and re.search(r"\s[vV](?:s)?\.\s", st)}
    after = collections.defaultdict(set)
    for i, (a, b, ln) in enumerate(lines):
        if ln.strip() in heads and i + 1 < len(lines):
            after[ln.strip()].add(lines[i + 1][2].strip())
    for i, (a, b, ln) in enumerate(lines):
        st = ln.strip()
        if i == 0 or lines[i - 1][2].strip() or not st:
            continue
        nx = lines[i + 1][2].strip() if i + 1 < len(lines) else ""
        if st not in heads and not (count[st] >= 2 and len(st) <= 120 and nx in heads):
            continue                        # (a title whose "v." is on its second line)
        mark(i, "furniture")
        nx = lines[i + 1][2].strip() if i + 1 < len(lines) else ""
        if nx and count[nx] >= 2 and len(after[st]) == 1 and not _IN_FOOTNUM.match(nx) and len(nx) <= 80 \
                and not re.search(r"[.;:]$", nx) or nx in heads:
            mark(i + 1, "furniture")        # the title's second line
        j = i - 2
        while j >= 0 and i - j <= 7 and lines[j][2].strip():
            if _IN_FOOTNUM.match(lines[j][2]):
                for k in range(j, i - 1):
                    if (lines[k][0], lines[k][1]) not in out:
                        mark(k, "footnote")
                break
            j -= 1
    return out


def _de_page_head(t, a, b):
    """FX6, FLAG-20333: a short piece without a word that sits in the page head after a form feed (the OCR of a
    folio or running head: '73', '3 —', '{3', 'tt nu tu', '>}') is page furniture, not a paragraph."""
    if b - a > 20 or _DE_WORD.search(t, a, b):
        return False
    lo = t.rfind("\f", max(0, a - 48), a)
    if lo < 0:
        return False
    between = t[lo + 1:a]
    return all(len(x.strip()) <= 20 and not _DE_WORD.search(x) for x in between.split("\n"))


_BR_ART_LEAD = re.compile(r'(?i)\b(?:artigo|art\.?)(?:\s|<br\s*/?>)+\Z')
_BR_ART = re.compile(r'[ \t\xa0]*\d{1,3}\.(?=\s)')
_BR_MARK = re.compile(
    r'(?:^\s*|(?<=[.;:])\s+|(?<!\d)[.;:]|(?i:<br\s*/?>)\s*|'
    r'\b(?:CASO EM EXAME|QUEST(?:ÃO|ÕES) EM DISCUSSÃO|RAZÕES DE DECIDIR|DISPOSITIVO(?: E TESE)?)\s*)'
    r'((?:(?i:art\.)\s+)?(\d{1,3}))[.)](?=\s+[A-ZÀ-ÖØ-Þ«"“])')


_BR_SUBHEAD = re.compile(
    r"(?i)(?<!\w)(IV|I{1,3})[. \t\xa0:–—-]+(?:CASO EM EXAME|QUEST(?:ÃO|ÕES|AO|OES) EM DISCUSS(?:ÃO|AO)|"
    r"RAZ(?:ÕES|OES|ÃO|AO) (?:DE|PARA) DECIDIR|DISPOSITIVO(?: E TESE(?: DE JULGAMENTO)?)?)(?![^\W\d_])[.:]?")


def _br_titles(t, s, e, keep):
    """Printed summary rubrics, including in quotations. They belong to
    the enclosing section, not a fresh order. Where breaks disappear we
    require a numbered point at line start or corroborating Roman peers."""
    pending = []
    for m in _BR_SUBHEAD.finditer(t, s, e):
        a, b = m.span()
        if _inside(keep, a) or _inside(keep, b):
            continue
        left = t[max(s, a - 60):a].rstrip(' \t\xa0')
        right = t[b:min(b + 60, e)].lstrip(' \t\xa0')
        starts = not left or left.endswith('\n') or re.search(r'(?i)<br\s*/?>$', left)
        ends = not right or right.startswith('\n') or re.match(r'(?i)<br\s*/?>', right)
        point = re.match(r'\d{1,3}[.)](?!\d)', right)
        if ((starts or left.endswith(('.', ':', ';'))) and
                (ends or point or right[0].isupper())):
            num = ('I', 'II', 'III', 'IV').index(m[1].upper())
            pending.append((a, b, num, starts and (ends or point)))
    for j, (a, b, num, strong) in enumerate(pending):
        if (strong or (j and pending[j - 1][2] + 1 == num) or
                (j + 1 < len(pending) and pending[j + 1][2] == num + 1)):
            yield a, b


def _br_series(piece):
    """Brazilian reports can concatenate sections, stops and even line-break tags.
    Split corroborated runs, including a resumed series in a quotation, not
    isolated numbers, decimal suffixes or nonconsecutive references."""
    prev, active = None, False
    for m in _BR_MARK.finditer(piece):
        if prev and int(m[2]) == int(prev[2]) + 1:
            if not active and prev.start(1):
                yield prev.start(1)
            yield m.start(1)
            active = True
        else:
            active = False
        prev = m


# br-stj, fr-ce and cz-ns print each paragraph of a decision on one line (br-stj ends it with a line feed or a
# "<br>" tag; fr-ce considérants and visas, cz-ns reasons): a line break opens a new paragraph, also without a
# blank line (FX5; courts class "printed paragraphs on their own lines joined in one paragraph node"). A
# hard-wrapped line continues the same paragraph: the line before the break has no stop and the next line opens
# in lower case and is no list item, or the line before ends with a comma or a hyphen.
# French decisions (review ruling 18 Dec 12:00Z): the cue words "Vu", "Attendu", "Considérant" (also
# "Considérant ce qui suit") belong to the text of the visa or recital they open; never a heading of their own.
_FR_CUE = re.compile(r"(?:Vu|VU|Attendu|ATTENDU|Considérant|CONSIDERANT|CONSIDÉRANT)(?:[ \t\xa0]+ce qui suit)?,?")
# French captions on a line of their own ("Sur la légalité externe :", "En ce qui concerne les conclusions ... :",
# "I. Sur ...", "1) Sur ...") are headings, not body paragraphs (ACC5 class multi-census-miss-section-ground-captions).
_FR_CAPTION = re.compile(r"(?:(?:[IVX]{1,5}|\d{1,2}|[A-H])[ \t\xa0]*[.)°/-]+[ \t\xa0]*(?:[-–][ \t\xa0]*)?)?"
                         r"(?:Sur|SUR|En ce qui concerne|EN CE QUI CONCERNE|Quant (?:à|aux?)|QUANT (?:A|À|AUX?)"
                         r"|Sans qu['’]il (?:soit|y ait) (?:besoin|lieu)|SANS QU['’]IL (?:SOIT|Y AIT) (?:BESOIN|LIEU))"
                         r"[ \t\xa0][^\n:;]{1,300}[:;]")
LINE_COURTS = {"br-stj", "fr-ce", "cz-ns", "cz-us"}
_FR_OCR_ONE = re.compile(r"l\.(?=[ \t\xa0]+(?:[A-ZÀ-Ý]|Considérant))")
# FX11 (V37 class 1): cz-us prints each paragraph on a line of its own like cz-ns, except the hard-wrapped scans of the
# 1990s (about 1 in 80: short lines, most not ending a sentence), whose paragraphs open at an indented line.
_WRAP_END = '.!?:;"\u201c\u201d)'
_INDENT_LINE = re.compile(r"\n(?=(?:[ \xa0]{3,}|\t)[ \t\xa0]*\S)")


@functools.lru_cache(maxsize=16)
def _hard_wrapped(t):
    long = [x for x in t.split("\n") if len(x.strip()) >= 40]
    if len(long) < 8:
        return False
    ends = sum(1 for x in long if x.rstrip()[-1:] in _WRAP_END) / len(long)
    lens = sorted(len(x) for x in long)
    return ends < 0.5 and lens[len(lens) // 2] < 110


def _indent_lines(t, a, b):
    for m in _INDENT_LINE.finditer(t, a, b):
        prev = t[a:m.start()].rstrip(" \t\xa0")
        if prev and prev[-1] in _WRAP_END:
            yield m.start() + 1
_BR_LINE = re.compile(r"(?i)\n|<br\s*/?>")
_BR_ITEM = re.compile(r"(?:[a-z]{1,4}[).]|\d{1,3}(?:\.\d{1,3}){0,3}[.)]|[IVX]{1,6}[.)]|[-–—•])[ \t\xa0]")
# FX11b (TRIAGE3 fr-enumerated-item-joined, visa-joined-after-comma): a French line opening with an ordinal item
# ("2° remette", "1°) annule") or a visa/recital cue opens a paragraph even after a line ending with a comma.
_FR_ITEM = re.compile(_BR_ITEM.pattern + r"|(?:\d{1,3}|[IVX]{1,5})[ \t\xa0]*[°º][ \t\xa0]*[)/\-–]?[ \t\xa0]*(?=[^\W\d_])"
                      r"|(?:Vu|VU|Considérant|CONSIDERANT|CONSIDÉRANT|Attendu|ATTENDU)\b")


# FX11: Czech list items are "a)" / "1." / "I."; a line opening with an abbreviation ("odst. 2", "sp. zn.", "s. 1591")
# is a wrapped continuation, not an item
_CZ_ITEM = re.compile(r"(?:[a-z]\)|\d{1,3}(?:\.\d{1,3}){0,3}[.)]|[IVX]{1,6}[.)]|[-–—•])[ \t\xa0]")


def _br_lines(t, a, b, comma=True, item=_BR_ITEM):
    for m in _BR_LINE.finditer(t, a, b):
        x = m.end()
        while x < b and t[x] in " \t\xa0":
            x += 1
        if x >= b or t[x] == "\n" or t.startswith("<", x):
            continue
        prev = t[a:m.start()].rstrip(" \t\xa0")
        if not item.match(t, x, b) and prev and (
                t[x].islower() and prev[-1] not in ".!?:;" or comma and prev[-1] in ",-\u00ad"):
            continue
        yield x


# br-stj section repairs (FX5): the title line DECISÃO of a single judge's decision ends the header; the report
# after it is the facts section when a later marker ends the report (É o relatório, Decido, VOTO), else the body.
# The ementa reprinted after the report of a judgment ("EMENTA" alone on its line inside RELATÓRIO) is a
# header section of its own, not paragraphs of the report.
_BR_DISPOSITION = re.compile(r"(?:\d{1,2}\.[ \t]*)?" + _fam_br.DISPOSITION)
_BR_TITLE = re.compile(r"(?m)(?:^|(?<=<br>))[ \t]*" + jx.sp("DECISÃO") + r"[ \t]*(?=$|<br>)")
_BR_EMENTA = re.compile(r"(?m)(?:^|(?<=<br>))[ \t]*" + jx.sp("EMENTA") + r"[ \t]*(?=$|<br>)")


def _br_line_end(t, x, e):
    m = re.compile(r"(?i)\n|<br\s*/?>").search(t, x, e)
    return m.start() if m else e


def _br_sections(t, secs):
    out = list(secs)
    for i, (k, s, e, mk) in enumerate(out):
        if k != "header":
            break
        m = _BR_TITLE.match(t, s) if mk and _BR_TITLE.match(t, s) else _BR_TITLE.search(t, s, e)
        if not (m and m.start() < e):
            continue
        x = m.start() + len(m[0]) - len(m[0].lstrip())
        y = _br_line_end(t, m.end(), e)
        rest = t[y:e]
        if re.sub(r"(?i)<br\s*/?>", "", rest).strip():
            later = [q[0] for q in out[i + 1:]]
            kind = "facts" if later[:1] == ["reasoning"] else "body"
            head = [("header", s, y, mk)] if x == s and mk else (
                [(k, s, x, mk), ("header", x, y, "DECISÃO")] if t[s:x].strip() else [("header", x, y, "DECISÃO")])
            out[i:i + 1] = head + [(kind, y, e, "")]
        break
    res, seen = [], False
    for k, s, e, mk in out:
        seen = seen or (k == "header" and _BR_EMENTA.match(t, s))
        if k in ("facts", "reasoning", "operative_part") and (mk or k == "facts") and seen:
            for m in _BR_EMENTA.finditer(t, _br_line_end(t, s, e) if mk else s, e):
                before = re.sub(r"(?i)(?:<br\s*/?>|\s)+\Z", "", t[max(s, m.start() - 400):m.start()])
                if before.endswith(":"):
                    continue
                x = m.start() + len(m[0]) - len(m[0].lstrip())
                res += [(k, s, x, mk), ("header", x, e, "EMENTA")]
                break
            else:
                res.append((k, s, e, mk))
            continue
        res.append((k, s, e, mk))
    # A disposition formula or publication order that is not the decision's own (an earlier one the segmenter
    # turned into reasoning: a quoted ruling, a precedent's order) opens no section: its lines stay paragraphs
    # of the section they stand in.
    merged = []
    for k, s, e, mk in res:
        if (k == "reasoning" and mk and merged and merged[-1][0] in ("facts", "reasoning", "body")
                and (_BR_DISPOSITION.match(mk) or mk.startswith("Publique-se"))):
            merged[-1] = merged[-1][:2] + (e,) + merged[-1][3:]
            continue
        merged.append((k, s, e, mk))
    return merged


# A printed topic of a single judge's or rapporteur's reasons standing on its own line: optionally numbered, it
# opens with a topic word (Da/Do/Das/Dos, Preliminar, Mérito ...), is short and ends without a stop.
_BR_TOPIC = re.compile(r"(?:(?:[IVX]{1,6}|\d{1,2}(?:\.\d{1,2}){0,2})[ \t\xa0]*[-–—.)][ \t\xa0]*)?"
                       r"(?:D[AO]S?|Da|Do|Das|Dos|DE|PRELIMINAR(?:MENTE)?|Preliminar(?:mente)?|M[ÉE]RITO|Mérito|"
                       r"CONCLUSÃO|Conclusão|SÍNTESE|Síntese|HIST[ÓO]RICO|Histórico|ADMISSIBILIDADE|Admissibilidade)"
                       r"(?![^\W\d_])")


_BR_TOPIC_LABEL = re.compile(r"(?:[IVX]{1,6}|\d{1,2}(?:\.\d{1,2}){0,2})[ \t\xa0]*[-–—.)][ \t\xa0]*")


def _br_topic(t, a, b, prev):
    w = re.sub(r"(?i)<br\s*/?>", "", t[a:b]).strip()
    lab = _BR_TOPIC_LABEL.match(w)
    body = w[lab.end():] if lab else w
    if not body or len(w) > 100 or w[-1] in ".;,)\"”" or re.search(r"[.!?][ \t\xa0\"”]", body):
        return False
    letters = [c for c in body if c.isalpha()]
    if len(letters) < 3:
        return False
    caps = sum(c.isupper() for c in letters) >= 0.8 * len(letters)
    topic = _BR_TOPIC.match(body) and not re.match(r"(?:Do|Da|DO) (?:exposto|EXPOSTO)", body)
    if caps:
        if not (lab or topic) or (w[-1] == ":" and not lab):
            return False
    elif not (topic and len(w) <= 80 and w[-1] != ":" and re.match(r"(?:Da|Do|Das|Dos|Preliminar|Mérito)\b", body)):
        return False
    p = re.sub(r"(?i)<br\s*/?>", "", prev).rstrip()
    return not p or p[-1] in ".:;!?)\"”" or _br_topic_prev_heading(p)


def _br_topic_prev_heading(p):
    letters = [c for c in p if c.isalpha()]
    return len(p) <= 100 and letters and sum(c.isupper() for c in letters) >= 0.8 * len(letters)


def blocks(t, s, e, keep=(), glue=(), court=""):
    """Paragraph pieces of t[s:e]: blank-line blocks; inside a block a new piece starts at a line that
    opens with a number label; a piece over LONG chars is cut at numbered markers, then sentence ends.
    keep: merged citation spans (_spans); a line or length cut never falls inside one (FLAG-20214: a citation
    wrapped onto a line that opens with a number stays in one paragraph). Blank-line blocks cut, except
    the typeset gaps in glue (glue_gaps, FLAG-40201)."""
    out, pos = [], s
    cuts = [m.start() + s for m in BLOCK.finditer(t[s:e]) if m.start() + s not in glue
            and not _wrapped_ref(t, s + m.end(), e, court)] + [e]
    # FX5: the line after a glued gap continues the sentence; it opens no numbered piece ("de\n\n23 de Dezembro")
    glued = {m.end() + s for m in BLOCK.finditer(t[s:e]) if m.start() + s in glue}
    for c in cuts:
        a, b = trim(t, pos, c)
        pos = c
        if a >= b:
            continue
        starts = [a] + [a + m.start() + 1 for m in re.finditer(r"\n" + _PAGEREF + r"(?=[ \t]*(?:\d{1,3}(?:\.\d{1,3}){0,4}\.?|[IVX]{1,6}\.|[a-z]\)|\(\d{1,3}\))[ \t]+\S)", t[a:b])]
        if court.startswith('de-'):
            # The next bare integer in a wrapped volume/page list is not a margin number.
            starts = [x for x in starts if x == a or not (
                re.match(r"[ \t]*\d{1,3}\s", t[x:min(b, x + 80)]) and
                _DE_CONT.search(t[max(a, x - 50):x]))]
            # A wrapped number continues the line before it (FX6); a margin number never does.
            starts = [x for x in starts if x == a or not _de_continues(t, a, x)]
            # A form feed is a page break: the line it opens starts a piece (FLAG-20333, OCR transcriptions).
            starts = sorted(set(starts).union(a + m.start() + 1 for m in re.finditer(r"\n(?=[ \t]*\f)", t[a:b])))
            # A complete page-number line can touch text on either side.
            folios = (a + p for m in _DASH_LINES.finditer(t[a:b])
                      if _page(m[0].strip()) for p in m.span())
            starts = sorted(set(starts).union(folios))
        elif court.startswith('ch-'):
            # A parent immediately followed by its first child can be
            # stranded on the end of the preceding typeset line.
            pairs = (a + o for m in _CH_PAIR.finditer(t[a:b]) for o in m.span())
            starts = sorted(set(starts).union(pairs, (a + m.end() for m in _CH_LINE.finditer(t[a:b])),
                                              (a + m.end() for m in _CH_DASH.finditer(t[a:b]))))
        elif court.startswith('pt-'):
            # Preserve one-line lists too, but never split on an isolated
            # range, a hyphenated date, or an unordered pair.
            nums = [(a + m.start(), int(m[2])) for m in _PT_LINES.finditer(t[a:b])]
            pairs = (p for (x, n), (y, j) in zip(nums, nums[1:]) if j == n + 1 for p in (x, y))
            starts = sorted(set(starts).union(pairs))
        elif court.startswith('br-'):
            inline = [x + off for x, y in zip(starts, starts[1:] + [b]) for off in _br_series(t[x:y])]
            starts = sorted(set(starts).union(inline))
        elif court == 'in-sc':
            # page furniture and footnotes open a piece and the text after them another (FX6)
            starts = [x for x in starts if x == a or not _in_continues(t, a, x)]
            for m in _IN_CLOSING.finditer(t, a, b):
                prev = t[max(a, t.rfind("\n", a, m.start()) + 1):m.start()].rstrip()
                if prev and prev[-1] in ".:;":
                    starts.append(m.start() + 1)
            spans = [(x, y) for x, y in _in_page_furniture(t) if a <= x < b]
            starts = sorted(set(starts).union(x for x, _ in spans).union(y for _, y in spans if y < b))
        if court in LINE_COURTS and court.startswith("cz-") and _hard_wrapped(t):
            starts = sorted(set(starts).union(_indent_lines(t, a, b)))
        elif court in LINE_COURTS:
            # br-stj does not hard-wrap: a line ending in a comma before a capital is a paragraph of its own there
            starts = sorted(set(starts).union(_br_lines(t, a, b, comma=court != "br-stj",
                                                        item=_CZ_ITEM if court.startswith("cz-") else _FR_ITEM if court.startswith("fr-") else _BR_ITEM)))
        if court.startswith("cz-"):
            starts = [x for x in starts if x == a or not _cz_goes_on(t, a, x)]
        ref = _CASE_REF.get(court[:2])
        starts = [x for x in starts if x == a or not (_inside(keep, x) or ref and ref.match(t, x, b)
                                                  or _wrapped_ref(t, x, b, court) or x in glued)]
        for i, x in enumerate(starts):
            y = starts[i + 1] if i + 1 < len(starts) else b
            x, y = trim(t, x, y)
            if x < y:
                out.extend(_cut_long(t, x, y, keep, ref, court))
    return out


# A printed paragraph number standing alone ("4.6.", "7.", "2.") and the text printed under it are one paragraph
# (FX5; courts class "printed paragraph number held alone in its own node"): the number opens the node that holds
# its text, unless the next piece is itself numbered or a short title line. Not for de- (margin numbers) or pt-.
LABEL_JOIN = {"br", "ch", "cz", "fr", "nl"}


# FX11 (V37 classes 1-2, ACC5 captions): Czech decisions number their sections with a Roman numeral on a line of its
# own, often with a caption under it ("I." / "Předmět řízení") or after it ("II. Argumentace stěžovatele"); the
# numeral and caption are the section heading, never a paragraph (a numeral alone with its first paragraph joined
# to it, or the caption typed as body text).
_CZ_ROMAN = re.compile(r"[ \t\xa0]*[IVX]{1,6}\.[ \t\xa0]*")
_CZ_ROMAN_CAPTION = re.compile(r"[ \t\xa0]*[IVX]{1,6}\.[ \t\xa0]*(?:\n[ \t\xa0]*)?(?P<cap>[^\n]{2,80})")


def _cz_caption(w):
    w = w.strip()
    return (_title_like(w) and not LABEL.match(w + " ") and not _CZ_NOT_LABEL.match(" " + w)
            and not re.search(r"\d+/\d{2,4}|§", w))


# FX13 (class cz-cz-running-head-case-number): old cz-us scans repeat the decision's own case number ("III. ÚS 174/98")
# on a line of its own at the top of each page, most often after the folio of the page before ("1", "2") and in the
# middle of a sentence. After the first body line (a line of 80 or more characters; the title block above it prints
# the case number as part of the header) such a line and the folio line just before it are page furniture: the
# paragraph they interrupt keeps its sentence in one node and holds them as furniture children.
_CZ_FOLIO = re.compile(r"[ \t\xa0]*[-–]?[ \t\xa0]*\d{1,3}[ \t\xa0]*[-–]?[ \t\xa0]*")
_CZ_CITE_END = re.compile(r"(?:sp\.[ \t\xa0]*zn\.|zn\.|č\.|srov\.|viz)[ \t\xa0]*\Z")


def _cz_norm(w):
    w = re.sub(r"[\s.\xa0]", "", w).replace("Ú", "U").replace("ú", "U").upper()
    m = re.match(r"[1lI|]{1,4}(?=US)", w)       # OCR "1. ÚS 525/01" for "I. ÚS 525/01"
    return "I" * m.end() + w[m.end():] if m else w


@functools.lru_cache(maxsize=16)
def _cz_running_heads(t, case_number):
    """Trimmed (start, end) spans of running-head lines (and the folio line before each) in t."""
    cn = _cz_norm(case_number or "")
    if not re.search(r"\d/\d", cn):
        return ()
    out, body, prev, pos = [], False, None, 0
    for line in t.split("\n"):
        s, e = pos, pos + len(line)
        pos = e + 1
        w = line.strip()
        if not w:
            continue
        if body and _cz_norm(w) == cn:
            head = [trim(t, s, e)]
            if prev and _CZ_FOLIO.fullmatch(t, prev[0], prev[1]):
                head.insert(0, trim(t, *prev))
            elif prev and _CZ_CITE_END.search(t[prev[0]:prev[1]].rstrip()):
                prev = (s, e)
                continue                  # "sp. zn." then the number: a citation of the case, not a running head
            out.extend(x for x in head if x not in out)
        elif len(w) >= 80:
            body = True
        prev = (s, e)
    return tuple(out)


def _cz_continues(t, a, b, x, y):
    """True when the text t[x:y] after a running head goes on with the paragraph t[a:b] before it."""
    prev = t[a:b].rstrip()
    ls = t.rfind("\n", 0, x) + 1
    nxt = t[x:y]
    if _CZ_ITEM.match(nxt) and not (_CZ_MONTH.match(nxt) or _CZ_REF_LEAD.search(prev)):
        return False
    if not prev or prev[-1] not in _WRAP_END or nxt[:1].islower() or _CZ_MONTH.match(nxt):
        return True
    if nxt[:1].isdigit():
        return True                     # "ze dne 27. 8." | "2001, je zjevné": a date or number goes on
    return _hard_wrapped(t) and not re.match(r"(?:[ \xa0]{3,}|\t)", t[ls:x])


def _cz_running(t, pieces, heads):
    """Pieces with the running heads cut out as furniture; a paragraph a running head interrupts mid-sentence is one
    piece again (its heads inside; the emitter gives it one segment per part)."""
    parts = []
    for a, b, lk in pieces:
        hs = sorted((x, y) for x, y in heads if a <= x and y <= b)
        if not hs or lk != "paragraph":
            parts.append((a, b, lk))
            continue
        cur = a
        for x, y in hs:
            p, q = trim(t, cur, x)
            if p < q:
                parts.append((p, q, lk))
            parts.append((x, y, "furniture"))
            cur = y
        p, q = trim(t, cur, b)
        if p < q:
            parts.append((p, q, lk))
    out = []
    for i, (a, b, lk) in enumerate(parts):
        if lk == "paragraph" and out and out[-1][2] == "furniture" and (out[-1][0], out[-1][1]) in heads:
            j = len(out) - 1
            while j >= 0 and out[j][2] == "furniture" and (out[j][0], out[j][1]) in heads:
                j -= 1
            if j >= 0 and out[j][2] == "paragraph" and _cz_continues(t, out[j][0], out[j][1], a, b):
                out[j:] = [(out[j][0], b, "paragraph")]
                continue
        out.append((a, b, lk))
    return out


# FX13 (R-CZ class cz-cz-sentence-broken-at-a and lead "paragraph opens mid-sentence"): in cz- decisions printed one
# paragraph per line, a line opening with a comma, semicolon or closing bracket goes on with the sentence before it
# (a cited case number printed on a line of its own: "sp. zn. III. ÚS 224/98" | ", Sbírka rozhodnutí ..."), and so does
# a line opening with "§" or "In:" after a line without a stop ("ve smyslu" | "§ 3 odst. 1 obč. zák."); neither opens
# a paragraph or a label.
def _cz_goes_on(t, a, x):
    y = x
    while y < len(t) and t[y] in " \t\xa0":
        y += 1
    if y >= len(t):
        return False
    if t[y] in ",;)]":
        return True
    if t[y] == "§" or t.startswith(("In:", "in:"), y):
        prev = t[a:x].rstrip(" \t\xa0\n")
        return bool(prev) and prev[-1] not in ".!?:;"
    return False


# FX13 (R-CZ class cz-cz-run-in-numbered-point): the next Roman point of an operative part printed on the line of the
# point before ("I. Ústavní stížnosti ... sp. zn. I. ÚS 3440/22. II. Ústavní stížnosti se odmítají.", also
# "se odmítá.II. Náhrada ...") opens its own paragraph: a piece labelled k is cut before k+1 that stands after a stop and
# before a capital word other than ÚS.
_CZ_ROMANS = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII")
_CZ_POINT = re.compile(r"[ \t\xa0]*([IVX]{1,4})\.")


def _cz_run_in(t, pieces):
    out = []
    for a, b, lk in pieces:
        m = _CZ_POINT.match(t, a, b) if lk == "paragraph" else None
        k = _CZ_ROMANS.index(m[1]) if m and m[1] in _CZ_ROMANS else -1
        while 0 <= k < len(_CZ_ROMANS) - 1:
            nx = re.compile(r"(?<=[.;:])[ \t\xa0]*(" + _CZ_ROMANS[k + 1] + r"\.)[ \t\xa0]*(?!(?:ÚS|US)\b)"
                            r"(?=[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ])")
            mm = nx.search(t, m.end(), b)
            if not mm:
                break
            p, q = trim(t, a, mm.start(1))
            if p < q:
                out.append((p, q, lk))
            a = mm.start(1)
            m = _CZ_POINT.match(t, a, b)
            k += 1
        out.append((a, b, lk))
    return out


# FX13: newer cz-us texts print the operative part without a cue word: after the line that names the court and the
# parties and ends its sentence ("Ústavního soudu - senátu složeného z ... jako účastníka řízení.", "pléna Ústavního soudu
# ve složení ..."), the lines up to the reasons ("Odůvodnění") are the operative part, not the header.
_CZ_INTRO = re.compile(r"(?m)^[ \t]*(?:pléna |plénem )?Ústavního soudu[ \t]*(?:-|ve složení|v(?:e)? senátu?)[^\n]{60,}$")


def _cz_sections(t, secs):
    # the caption "Výrok" glued to the first word of the operative part ("VýrokÚstavní stížnost ..."): the heading is
    # the caption only, the word stays in the paragraph
    secs = [(k, s, e, "Výrok") if k == "operative_part" and re.match(r"Výrok[^\W\d_]", mk or "") else (k, s, e, mk)
            for k, s, e, mk in secs]
    kinds = [k for k, *_ in secs]
    if "operative_part" in kinds or len(secs) < 2 or kinds[0] != "header" or kinds[1] != "reasoning":
        return secs
    k, s, e, mk = secs[0]
    m = None
    for m in _CZ_INTRO.finditer(t, s, e):
        pass
    if m is None or m[0].rstrip()[-1:] not in ".:":
        return secs                     # the intro sentence goes on (a hard-wrapped line): no split
    x = m.end() + 1
    while x < e and t[x] in " \t\xa0\n":
        x += 1
    if x >= e:
        return secs
    return [(k, s, x, mk), ("operative_part", x, e, "")] + list(secs[1:])


def _cz_headings(t, pieces):
    out, heads, i = [], set(), 0
    while i < len(pieces):
        a, b, lk = pieces[i]
        if lk == "paragraph" and _CZ_ROMAN.fullmatch(t, a, b):
            nxt = pieces[i + 1] if i + 1 < len(pieces) else None
            if nxt and nxt[2] == "paragraph" and "\n" not in t[nxt[0]:nxt[1]] and _cz_caption(t[nxt[0]:nxt[1]]):
                out.append((a, nxt[1], "heading"))
                heads.add(a)
                i += 2
                continue
            out.append((a, b, "heading"))
            heads.add(a)
            i += 1
            continue
        m = _CZ_ROMAN_CAPTION.fullmatch(t, a, b) if lk == "paragraph" else None
        if m and _cz_caption(m["cap"]):
            heads.add(a)
            lk = "heading"
        out.append((a, b, lk))
        i += 1
    return out, heads


def _label_only(w, court=""):
    m = LABEL.match(w + " ") or (court.startswith("ch-") and _CH_DASH_LABEL.match(w + " "))
    return bool(m) and m.end() == len(w)


def _title_like(w):
    return len(w) <= 80 and w[-1:] not in ".:;!?," and not w[:1].islower()


def _join_labels(t, pieces, court=""):
    out, i = [], 0
    while i < len(pieces):
        a, b, lk = pieces[i]
        if lk == "paragraph" and i + 1 < len(pieces) and pieces[i + 1][2] == "paragraph" and _label_only(t[a:b], court):
            x, y, _ = pieces[i + 1]
            w = t[x:y]
            title = _title_like(w) and not (court.startswith("nl-") and _NL_CLAUSE.search(w))
            if not (LABEL.match(w) or _label_only(w, court) or title or "\n" in t[b:x].replace("\n", "", 2)):
                out.append((a, y, "paragraph"))
                i += 2
                continue
        out.append(pieces[i])
        i += 1
    return out


# A blank line the held text puts inside a printed sentence (FX5; courts class "printed paragraph split
# mid-sentence at a blank line"): in nl- and ch- decisions a gap is glued when the text before it ends in a lower-case
# letter, a digit or a comma and the text after it opens in lower case or with a date ("21 april 2011").
MIDSENT_GLUE = {"nl", "ch", "pt"}
# pt also glues inside header sections (the Sumário points are sentences; V20 class 1 at 983d7166)
MIDSENT_HEADER = {"pt"}
# A section formula that ends in a comma and goes on in the same sentence ("Ante o exposto, nego provimento",
# "Em face do exposto,\n\nconsideramos que ...") opens its section without a heading node of its own: the sentence
# stays whole in the first paragraph (FX5; a heading would cut the sentence in two nodes).
SENTENCE_FORMULA = {"br", "pt"}
_GLUE_RIGHT = re.compile(r"[ \t\xa0]*(?:[a-zß-öø-ÿ]|\d{1,2}\s+[a-zß-öø-ÿ])")


_GLUE_ITEM = re.compile(r"[ \t\xa0]*(?:\(?(?:[a-z]|[ivxl]{1,5}|\d{1,3})(?:\.(?:[a-z]|[ivxl]{1,5}|\d{1,3}))*(?:\.\)|[.)])|[-–•*])[ \t\xa0]")   # list items open


# FX14 (nl-still-open-after-fx5-round, V31/V17 class 1): an NL sentence also runs on across a blank line when the
# text before it ends in a word that never ends a Dutch sentence or caption ("op grond van de" | "Algemene
# Ouderdomswet", "in opdracht van de" | "BWB", "ten bedrage van" | "f 285.738,00"), or when it ends in a name, an
# initial or an anonymised mark ("werkgever C", "[appellant]") and the next line opens in lower case ("en gedaagde.").
_NL_OPEN_WORD = re.compile(r"(?<![^\W\d_])(?:de|het|een|van|en|of|in|op|te|ter|ten|voor|met|aan|door|bij|dat|die|om|"
                           r"tot|naar|als|uit|over|onder|tegen|tussen|volgens|zoals|sinds|na|dit|deze|haar|hun|geen|"
                           r"maar|want|omdat|indien|waarbij|waarin|waarop|waarvan|alsmede|respectievelijk)\Z")
# a finite verb: the line is a clause, never a caption (unless a numbered paragraph follows)
_NL_CLAUSE = re.compile(r"(?<![^\W\d_])(?:heeft|hebben|had|is|zijn|was|waren|wordt|worden|werd|kan|kunnen|moet|"
                        r"moeten|zal|zullen|zou|stelt|voert|betoogt|overweegt|oordeelt|slaagt|slagen|faalt|falen|"
                        r"komt|gaat|volgt|blijkt|staat|ligt|geldt|luidt|bepaalt|wijst|verklaart|vernietigt|bevestigt|"
                        r"treft|houdt|neemt|ziet|acht|kent|leidt|maakt|doet|krijgt|valt|draagt|veroordeelt|beslist|"
                        r"verwijst|wijzigt|herroept|bestaat|behoeft|hoeft|mag|mogen)(?![^\W\d_])")
_NL_GLUE_UP = re.compile(r"[ \t\xa0]*(?:[A-ZÀ-Þ\[(„\"'\u2018\u2019\u201cƒ€$£]|\d+(?![\d.)]))")
_NL_COMPOUND = re.compile(r"[A-Z]{2,6}-[a-zß-ÿ]")
_NL_INITIALS = re.compile(r"(?:[A-Z]\.){1,4}[ \t\xa0]?[A-Z][a-zß-ÿ]+[ \t\xa0]+[a-zß-ÿ]")
_NL_RUN_ON = re.compile(r"d\.d\.[ \t\xa0]|['\u2019]s-[A-Z]")
_NL_MONEY = re.compile(r"(?:f|fl|ƒ|€)\.?[ \t\xa0]?\d")
_NL_PAREN = re.compile(r"\((?![a-zA-Z]\)|[ivx]{1,4}\)|\d{1,2}\.?\))[^\W_]")


# never across a list item of a quoted act ("2° de antenne", "3º. de soort") or an omission mark ("[…]", "(...)")
_NL_NO_GLUE = re.compile(r"\d{1,3}[ \t\xa0]?[°º]")
_NL_TAB_LABEL = re.compile(r"^[ \t\xa0]*(?:\d{1,3}(?:\.\d{1,3}){0,4}\.?|[IVX]{1,6}\.)\t+")
_NL_OMIT = re.compile(r"[\[(](?:…|\.\.\.)[\])]")
# a dash aside closed in the same line ("- uiterlijk in de bezwaarfase - het", "– van de gedingstukken deel uitmakende –")
_NL_DASH_ASIDE = re.compile(r"[ \t\xa0]*[-–][ \t\xa0]+[a-zß-ÿ(\[][^\n]{0,300}?[ \t\xa0][-–](?=[\s,;.]|\Z)")
_NL_CODE = re.compile(r"(?:EUR\b|Stb\.|Stcrt\.|\d|[A-Z][A-Za-z]*-[A-Za-z0-9]|[A-Z]{2,}(?![^\W\d_])|[A-Z]-?\d|Vo[ \t\xa0]\d)")


def nl_midsent_gaps(t):
    out = set()
    for m in BLOCK.finditer(t):
        left = t[max(0, m.start() - 120):m.start()].rstrip(" \t\xa0")
        line = left.rsplit("\n", 1)[-1]
        right = t[m.end():m.end() + 24].lstrip(" \t\xa0")
        if not line or "\t" in _NL_TAB_LABEL.sub("", line) or line[-1] in ".:;!?" or _NL_NO_GLUE.match(right):
            continue
        if _NL_OMIT.match(right):                                       # "uitgeoefend" | "(…)" (the quote goes on)
            if line[-1].isalpha() and line[-1].islower():
                out.add(m.start())
            continue
        if _NL_OMIT.search(line[-6:]):                                  # definition lists after "[...]"
            continue
        if _NL_MONEY.match(right) and (line[-1].isalnum() or line[-1] in ",-("):   # "in totaal" | "€ 1.840,-."
            out.add(m.start())
            continue
        if _NL_RUN_ON.match(right):                                     # "van H.P. Braam" | "d.d. 4 juli 2000"
            out.add(m.start())
            continue
        if _NL_DASH_ASIDE.match(t, m.end()) and not re.search(r"(?<![^\W\d_])(?:en|of)\Z", line):
            out.add(m.start())                                          # "noch haar gemachtigde" | "- met bericht - zijn"
            continue
        lab = LABEL.match(right)
        if _GLUE_ITEM.match(t, m.end()) or (lab and not re.match(r"\d+[ \t\xa0]+[a-zß-ÿ]", right)):
            continue
        if _NL_OPEN_WORD.search(line) and _NL_GLUE_UP.match(t, m.end()):
            out.add(m.start())
        elif len(line) >= 60 and line[-1].isalpha() and line[-1].islower() and (
                _NL_CODE.match(right) or _NL_INITIALS.match(right)):
            out.add(m.start())                                          # "de rechtbank" | "Midden-Nederland het beroep"
        elif ((line[-1].islower() or line[-1].isdigit() or line[-1] in ",-%" or (len(line) >= 40 and line[-1].isupper()))
              and _NL_PAREN.match(right)):
            out.add(m.start())                                          # "geen terugwerkende kracht" | "(zie 4.3.3), met"
        elif (len(line) >= 40 and (line[-1] in "])" or line[-1].isupper())
              and right[:1].isalpha() and right[:1].islower()):
            out.add(m.start())
    return out


def midsent_gaps(t):
    out = set()
    for m in BLOCK.finditer(t):
        left = t[max(0, m.start() - 40):m.start()].rstrip(" \t\xa0")
        if not left or not (left[-1].islower() or left[-1].isdigit() or left[-1] in ",-%"):
            continue
        if _GLUE_RIGHT.match(t, m.end()) and not _GLUE_ITEM.match(t, m.end()):
            out.add(m.start())
    return out


# FX5: "II. senát", "sp. zn. III. ÚS 12/04", "čl. I. Ústavního zákona" (CZ) are no designations, and a sentence
# never ends at an anonymised name "X..." / "SIEUR Y..." (FR): no length cut there.
_CZ_NOT_LABEL = re.compile(r"[ \t\xa0]*(?:senát|senátu|senátem|(?:ÚS|US)[ \t\xa0]+\d+/\d{2,4}|[Úú]stavního zákona)")
_CZ_ROMAN_REF = re.compile(r"[IVX]{1,6}\.(?=" + _CZ_NOT_LABEL.pattern + r")")
_CZ_REF_LEAD = re.compile(r"(?:sp\.[ \t\xa0]*zn\.|čl\.|článku|zn\.|(?<![^\W\d_])(?:str|s|odst|písm|č|pol)\.|\bbod[uě]?|§|\bdne)[ \t\xa0]*\Z")
# FX11 (V37 class 3): a day before a month name ("22. srpna 1996") or a number after a reference word ("na str. 9.",
# "písm. c)") at a line start continues the sentence; it is never a paragraph label.
_CZ_MONTH = re.compile(r"[ \t\xa0]*\d{1,2}\.[ \t\xa0]*(?:ledna|února|března|dubna|května|června|července|srpna|září"
                       r"|října|listopadu|prosince)\b")
_CZ_REF_NUM = re.compile(r"[ \t\xa0]*(?:\d{1,3}\.?|[a-z]\))(?=\s|$)")
_FR_ANON = re.compile(r"\b[A-Z]\.\.\.\Z")


def _fr_in_quote(t, a, p):
    """True when p lies inside a quotation opened in t[a:p] (straight double quotes or guillemets)."""
    w = t[a:p]
    return w.count('"') % 2 == 1 or w.count("\u00ab") > w.count("\u00bb") or w.count("\u201c") > w.count("\u201d")


def _cut_long(t, a, b, keep=(), ref=None, court=""):
    if b - a <= LONG:
        return [(a, b)]
    pts = [a + m.end() for m in NUMSPLIT.finditer(t[a:b])]
    if court.startswith("cz-"):
        pts = [p for p in pts if not (_CZ_ROMAN_REF.match(t, p) or _CZ_REF_LEAD.search(t[max(a, p - 16):p].rstrip()))]
    if not pts:
        pts = [a + m.end() for m in SENT.finditer(t[a:b])]
        if court.startswith("fr-"):
            pts = [p for p in pts if not _FR_ANON.search(t[max(a, p - 12):p].rstrip())]
    if court.startswith("fr-"):
        # FX11b (TRIAGE3 all-long-single-line-cut-at): never cut inside a quotation ("... que : " (...) 1. Les droits")
        pts = [p for p in pts if not _fr_in_quote(t, a, p)]
    pts = [p for p in pts if not (_inside(keep, p) or ref and ref.match(t, p, b)
                                 or _wrapped_ref(t, p, b, court))]
    res, cur = [], a
    for p in pts + [b]:
        if p - cur >= CHUNK or p == b:
            x, y = trim(t, cur, p)
            if x < y:
                res.append((x, y))
            cur = p
    out = []
    for x, y in res:             # a piece still over the limit with no cut point stays whole
        out.append((x, y))
    return out


# At the end of the last body block before a dated signature only. Tolerate
# typesetting spaces and direction marks, but require complete imperatives.
_BR_SERVICE = re.compile(r"(?im)^Publique\s*-\s*se(?:\s*\.)?"
                         r"(?:\s+(?:e\s+)?(?:intimem?|comunique|cumpra|registre|oficie)\s*-\s*se(?:\s*\.)?){0,4}\s*\Z")


def _service_extent(t, secs, keep, glue):
    """An existing dated signature can have a service instruction immediately
    before it. Give the common detector only the final body block;
    never extend across an intervening block or a citation."""
    from compiler.frontends.common.boundaries import split_points
    if len(secs) < 2 or secs[-1][0] != "signature":
        return
    k, a, b, marker = secs[-2]
    sk, start, end, sm = secs[-1]
    if b != start or not t[start:end].lstrip().startswith("Brasília"):
        return
    # Work on complete paragraphs. A blank before the date is conventional.
    _, stop = trim(t, a, b)
    pos = a
    for gap in BLOCK.finditer(t, a, stop):
        pos = gap.end()
    excerpt = t[pos:stop]
    # Match at original character offsets: one space per bidi mark.
    if m := _BR_SERVICE.search(re.sub(r'[\u200e\u200f]', ' ', excerpt)):
        x = pos + m.start()
        if a < x < stop and not _inside(keep, x) and x not in glue:
            secs[-2:] = [(k, a, x, marker), (sk, x, end, sm)]
            return
    for pt in split_points(excerpt, "pt", "BR", last=True, host="judgment"):
        if pt.kind != "signature":
            continue
        x = pos + len(excerpt.encode()[:pt.offset].decode())
        if a < x < stop and not _inside(keep, x) and x not in glue:
            secs[-2:] = [(k, a, x, marker), (sk, x, end, sm)]
        break


def _endnotes(t, blocks_, keep):
    """Printed footnote sequence after the signers, not a single parenthesis."""
    for i, (a, _) in enumerate(blocks_):
        if i and t.startswith("(1)", a) and not _inside(keep, a):
            if any(t.startswith("(2)", b) for b, _ in blocks_[i+1:]):
                return i
            break
    return len(blocks_)


def sections(t, fam):
    """[(kind, s, e, marker)] covering t, from the family segmenter or the fallback (no family)."""
    if fam is None:
        segs = [{"kind": "unparsed", "start": 0, "end": len(t), "marker": ""}]
        cits = []
    else:
        x = jx.extract(t, fam)
        segs, cits = x["nodes"], x["citations"]
    out = []
    for g in segs:
        k = KIND.get(g["kind"], "unparsed")
        if out and k == "header" and out[-1][0] == "header" and not g.get("marker"):
            out[-1] = ("header", out[-1][1], g["end"], out[-1][3]); continue
        out.append((k, g["start"], g["end"], g.get("marker", "")))
    ops = [i for i, x in enumerate(out) if x[0] == "operative_part"]
    for i in ops[:-1]:                    # only the last operative marker opens the operative part
        out[i] = ("reasoning",) + out[i][1:]
    if out and out[0][0] == "unparsed":    # no marker: first block is the header, the rest numbered paragraphs
        k, s, e, m = out[0]
        bl = blocks(t, s, e, _spans(cits), glue_gaps(t, cits))
        if (fam and fam.get("name") == "PT" and len(bl) >= 2 and
                bl[0][0] in _pt_run(t, [(a, b, "paragraph") for a, b in bl])):
            out[0:1] = [("body", s, e, "")]
        elif len(bl) >= 2:
            out[0:1] = [("header", s, bl[1][0], ""), ("body", bl[1][0], e, "")]
        elif bl:
            out[0:1] = [("body", s, e, "")]
    return out, cits


def _whole(hay, v, regions):
    i = 0
    while True:
        i = hay.find(v, i)
        if i < 0:
            return False
        j = i + len(v)
        pre, post, post2 = hay[i - 1:i] if i else b"", hay[j:j + 1], hay[j + 1:j + 2]
        idc = lambda c: bool(c) and (c.isalnum() or c == b":")
        if not (pre and (idc(pre) or pre == b".")) and not idc(post) and not (post == b"." and idc(post2)) \
                and any(s <= i and j <= e for s, e in regions):
            return True
        i += 1


_IDFIELD = re.compile(r"(?i)<[\w:-]*(?:ecli|identifier)[\w:-]*(?:\s[^<>]*)?>\s*$")


def _markup_id(src, v):
    s = src.decode("utf-8", errors="replace")
    i = s.find(v)
    while i >= 0:
        if _IDFIELD.search(s[max(0, i - 200):i]) and s[i + len(v):i + len(v) + 1] == "<":
            return True
        i = s.find(v, i + 1)
    return False


_COMMIT = re.compile(r"\b[0-9a-f]{40}\b")
# a DOI value, written "DOI 10.x/y" or as an address at the DOI resolver itself (https://doi.org/10.x/y);
# the same path under any other host is not a DOI
_DOI = re.compile(r"(?i)(?:\bDOI:?\s*|(?<![\w./:-])(?:https?://)?(?:dx\.)?doi\.org/)(10\.\d{4,9}/[^\s,;()]+)")
_DATE = re.compile(r"\b(?:19|20)\d\d-[01]\d-[0-3]\d\b")
_VER = re.compile(r"(?i)\b(?:version|v)\s?(\d+(?:[.-]\d+)*)\b")
_DATED_ARCHIVE = re.compile(r"(?<!\d)((?:19|20)\d{6}(?:-\d{6})?)\.(?:zip|tar\.gz|tgz)$")
_NEG = re.compile(r"(?i)\b(?:no|not|none|unavailable|unknown|without|missing|absent|rejected|withdrawn)\b")
_MANIFESTS = {}


def release_manifest(court):
    """Pin (path and SHA-256) of a release manifest held in the court folder, or None."""
    if court not in _MANIFESTS:
        p = os.path.join(inventory.ROOT, court, "RELEASES.csv") if court else None
        if p and os.path.isfile(p):
            with open(p, "rb") as f:
                _MANIFESTS[court] = "%s/RELEASES.csv sha256:%s" % (court, hashlib.sha256(f.read()).hexdigest())
        else:
            _MANIFESTS[court] = None
    return _MANIFESTS[court]


def release_evidence(src, url, court=None):
    """A concrete release named by the source record, or None. A kind of source ("dataset", "DOI",
    "open data") is not a release: the record must carry a DOI value, a dated or versioned release name,
    a dated official archive address, or point to a release manifest held in the court folder."""
    if _NEG.search(src):
        return None
    dt = _DATE.search(src)
    if dt:
        try:
            datetime.strptime(dt.group(), "%Y-%m-%d")
        except ValueError:
            return None
    d = _DOI.search(src)
    if d:
        v = _VER.search(src)
        return "doi:%s%s%s" % (d.group(1), " v" + v.group(1) if v else "", " " + dt.group(0) if dt else "")
    if re.search(r"(?i)release manifest in court folder", src):
        return release_manifest(court)
    archive = _DATED_ARCHIVE.search(url or "")
    if archive and re.search(r"(?i)\bexact (?:official|text) ZIP\b", src):
        stamp = archive.group(1)
        try:
            datetime.strptime(stamp, "%Y%m%d-%H%M%S" if "-" in stamp else "%Y%m%d")
        except ValueError:
            return None
        return url
    if dt and re.search(r"(?i)\bdataset\b|\bsnapshot\b|\bdata set\b", src):
        return src[:300]
    return None


GAP = "no commit, release or retrieval time in the held source record"


def provenance(row, fetched_at=None, court=None):
    """How the holding came by the file, from the row's own source record (table 31).
    A repository snapshot names its commit, affirmatively (a record that negates its own receipt, e.g. "not
    retrieved from commit <sha>", is no commit); a published data set names a concrete release. Any other
    file was fetched one by one, and its retrieval time is taken only from the source record itself
    (fetched_at is a recorded time, never a filesystem date); when none is present the row carries an
    explicit gap. A keyword alone ("dataset", "DOI", "open data") is never a release."""
    src = (row.get("source") or "").strip()
    url = (row.get("official_url") or "").strip()
    m = _COMMIT.search(src)
    if m and not _NEG.search(src) and re.search(r"(?i)snapshot|swiss-caselaw|repository|checkout|commit|/resolve/", src):
        return dict(commit=m.group(0), robots_state="bulk_release", release=None, retrieved_at=None)
    rel = release_evidence(src, url, court)
    if rel:
        return dict(release=rel, robots_state="bulk_release", commit=None, retrieved_at=None)
    rec = (row.get("fetched_at") or row.get("retrieved_at") or fetched_at or "").strip() or None
    if rec:
        return dict(retrieved_at=rec, robots_state="not_recorded", commit=None, release=None)
    return dict(retrieved_at=None, robots_state="not_recorded", commit=None, release=None, retrieval_gap=GAP)


def licence_of(row):
    return (row.get("upstream_license") or "").strip() or (row.get("source") or "").strip()


def authority_of(court):
    return "third_party" if court.split("-")[0] in THIRD or court in THIRD else "official_copy"


BODY = {"facts", "reasoning", "operative_part", "opinion", "annex"}
SUMMARY_HEAD = re.compile(r"(?im)^[#*\s]*(?:sumário|sumario|leitsatz|leitsätze|regeste|headnote|samenvatting|právní věta|ementa)\b")


def held_form(t, nodes):
    """full_text when the file holds any part of the decision itself; summary when it holds only the
    metadata and a printed summary; metadata_only otherwise."""
    if any(n["kind"] in BODY for n in nodes):
        return "full_text"
    if SUMMARY_HEAD.search(t):
        return "summary"
    # paragraphs but no section marker found: held as text, kept full_text (segmentation, not holding)
    return "full_text" if any(n["kind"] == "paragraph" for n in nodes) else "metadata_only"


def emit(out, court, row, relpath, data, minter, run, seen=None, fetched_at=None, ambiguous=None):
    """Append the rows of one decision to out (table -> rows; out["_blobs"] sha -> bytes).
    row: the decisions.csv row; relpath: file path relative to the corpora root. Returns (tree_id, stats)."""
    seen = out.setdefault("_seen", set()) if seen is None else seen
    add = lambda tb, r: out.setdefault(tb, []).append(r)
    blobs = out.setdefault("_blobs", {})
    t, method = text_of(data, relpath)
    A = t.encode("utf-8")
    h, th = K.source_key(data), K.text_key(A)
    if ("s", h) not in seen:
        seen.add(("s", h)); blobs[h] = data
        add("source", dict(source_sha256=h, bytes=len(data)))
    url = (row.get("official_url") or "").strip() or None
    prov = provenance(row, fetched_at, court)
    rk = next((f for f in K.REVISION_KINDS if prov.get(f)), None)
    if rk is None:
        raise K.IdentityError("bad_revision", GAP)
    aid = K.acquisition_key(h, "jud/corpora/" + court, relpath, rk, prov[rk])
    if ("a", aid) not in seen:
        seen.add(("a", aid))
        mt = "application/xml" if relpath.endswith(".xml") else "text/html" if relpath.endswith((".html", ".htm")) \
            else "text/markdown" if relpath.endswith(".md") else "text/plain"
        lic = licence_of(row)
        add("acquisition", dict(acquisition_id=aid, source_sha256=h, media_type=mt, holding="jud/corpora/" + court,
                                path=relpath, licence=lic, authority=authority_of(court), revision_kind=rk,
                                retrieved_from=url, **{k: v for k, v in prov.items() if v is not None}))
    if ("t", th, aid) not in seen:        # one text row per receipt: equal layers keep each witness
        seen.add(("t", th, aid)); blobs[th] = A
        add("text", dict(text_sha256=th, acquisition=aid, source_sha256=h, extractor=PARSER,
                         offset_unit="utf8-bytes", method=method))
    key = (row.get("decision_id") or "").strip()
    work, expr = minter.work_expr("%s/%s" % (court, key))
    fmt = "plain_text" if method == "as_received" else "web_page"
    rend = K.rendition_key(expr, fmt, [(th, RECIPE)])
    add("rendition", dict(rendition_id=rend, work=work, expression=expr, format=fmt, text=th,
                          components=[[th, RECIPE]]))
    digests = spec_digests()
    tid = K.tree_key(work, expr, rend, digests)
    tree = dict(tree_id=tid, rendition=rend, work=work, root_key=None, origin="built", first_run=run,
                build_spec=dict(digests, expression=expr))
    add("tree", tree)
    fam = families.family(court)
    secs, cits = sections(t, fam)
    keep, glue = _spans(cits), glue_gaps(t, cits)
    if court[:2] in MIDSENT_GLUE:      # inside body sections only: header and signature lines stay as printed
        body = [(s0, e0) for k0, s0, e0, _ in secs if k0 in BODY or k0 == "body"
                or (k0 == "header" and court[:2] in MIDSENT_HEADER)]
        glue = glue | {g for g in midsent_gaps(t) if any(s0 <= g < e0 for s0, e0 in body)}
        if court.startswith("nl-"):
            glue = glue | {g for g in nl_midsent_gaps(t) if any(s0 <= g < e0 for s0, e0 in body)}
    if court.startswith("de-"):         # FX12: inside body sections only (header lines stay as printed)
        glue = glue | _de_midsent_gaps(t, [(s0, e0) for k0, s0, e0, _ in secs if k0 in BODY or k0 == "body"])
    repeats = set()
    tagged = (_nl_tagged_titles(data, t, repeats) if method == "markup_stripped" and court.startswith("nl-")
              else set())
    if court == "br-stj":
        secs = _br_sections(t, secs)
        _service_extent(t, secs, keep, glue)
    if court.startswith("cz-"):
        secs = _cz_sections(t, secs)
    bo = byte_offsets(t)
    nodes, leaves, seen_pk = [], [], {}
    st = {"unparsed": 0, "provisions": 0}

    def node(kind, s, e, path, parent, ordn, **kw):
        n = dict(tree_id=tid, node_key=K.node_key(tid, path), parent_key=parent, ord=ordn,
                 ord_source="file_order", kind=kind, segments=[[th, bo[s], bo[e], None]], basis="rule",
                 state_printed="text", quality="ok")
        n.update(kw)
        nodes.append(n)
        return n

    root = node("decision", 0, len(t), [], None, 1)
    root["segments"] = [[th, 0, len(A), None]]
    tree["root_key"] = root["node_key"]
    top = [0]

    run_labels = {}
    de_rn = [0]   # the last bare margin number labelled in this decision (DE page numbers, FX6)

    def para(s, e, path, parent, ordn, sec, kind="paragraph"):
        m = LABEL.match(t[s:e]) or _STANDALONE.fullmatch(t, s, e)
        ref = _CASE_REF.get(court[:2])
        if not m and court == "br-stj":
            m = re.match(r"\d{1,3}\)(?=\s)", t[s:e])
        if not m and court.startswith("de-"):
            m = re.fullmatch(r"\d{1,3}", t[s:e])
        if m and court.startswith("de-") and _de_continues(t, 0, s, page=True):
            m = None   # FX6: a number wrapped to the start of a block after a page break
        if m and court == "in-sc" and _in_page_furniture(t).get((s, e)) == "footnote":
            m = None
        if m and court.startswith("de-") and m.group(0).isdigit():
            de_rn[0] = int(m.group(0))
        if not m and court.startswith("ch-"):
            m = _CH_DASH_LABEL.match(t, s, e)
        if m and court.startswith("cz-") and _CZ_NOT_LABEL.match(t, s + m.end(), e):
            m = None
        if not m and court.startswith("pt-"):
            m = _PT_POINT.match(t[s:e])
        if not m and court.startswith("nl-"):
            m = _NL_POINT.match(t[s:e])
        if not m and court[:2] in ("cz", "fr"):
            m = _GLUED_POINT.match(t, s, e)
        if not m and court.startswith("fr-"):
            m = _FR_OCR_ONE.match(t, s, e)    # FX11b (TRIAGE3 fr-ocr-l-recital-label): "l. Aux termes" = OCR of "1."
        m = m or run_labels.get(s)
        if m and ((ref and ref.match(t, s, e)) or _wrapped_ref(t, s, e, court)):
            m = None
        kw = {"label_raw": m.group(0), "label_source": "text"} if m and kind == "paragraph" else \
            ({"label_source": "counted"} if kind == "paragraph" else {})
        n = node(kind, s, e, path, parent, ordn, **kw)
        leaves.append((s, e, n))
        if kind == "paragraph" and sec != "header":
            st["provisions"] += 1
            base = sha(("|".join([work, sec, m.group(0) if m else "#%d" % ordn])).encode())[:20]
            k = seen_pk.get(base, 0); seen_pk[base] = k + 1
            n.setdefault("ext", {})["provision_candidate"] = base + ("" if k == 0 else "-%d" % k)
        return n

    def add_top(kind, s, e, **kw):
        top[0] += 1
        return node(kind, s, e, [top[0]], root["node_key"], top[0], **kw)

    for kind, s, e, marker in secs:
        s, e = trim(t, s, e)
        if s >= e:
            continue
        if kind == "unparsed":
            add_top("unparsed", s, e, quality="parse_partial", ext={"reason": "no section marker and one block"})
            st["unparsed"] += 1
            continue
        if kind == "furniture":
            leaves.append((s, e, add_top(kind, s, e)))
            continue
        if kind in ("signature", "note"):
            bl = blocks(t, s, e, keep, glue, court)
            limit = _endnotes(t, bl, keep) if kind == "signature" and court.startswith("pt-") else len(bl)
            head = [b for b in bl[:limit] if b[1] - bl[0][0] <= 800] or bl[:1]
            n = add_top(kind, head[0][0], head[-1][1])
            leaves.append((head[0][0], head[-1][1], n))
            for a0, b0 in bl[len(head):]:
                for a, b, lk in layout(t, a0, b0):
                    top[0] += 1
                    if lk == "paragraph" and court.startswith("de-") and _de_page_head(t, a, b):
                        lk = "furniture"
                    if lk == "paragraph" and court == "in-sc" and _in_page_furniture(t).get((a, b)) == "furniture":
                        lk = "furniture"
                    if lk == "furniture":
                        leaves.append((a, b, node("furniture", a, b, [top[0]], root["node_key"], top[0])))
                    else:
                        para(a, b, [top[0]], root["node_key"], top[0], kind)
            continue
        ck = "reasoning" if kind == "body" else kind
        c = add_top(ck, s, e)
        cp, i, pos = [top[0]], 0, s
        if marker and kind != "body":
            le = t.find("\n", s, e)
            le = e if le < 0 else le
            a, b = trim(t, s, le)
            mk = marker.strip()
            # The French-language federal formula can name the deciding
            # court on a second line. The numbered ruling follows the comma.
            if (court.startswith("ch-") and kind == "operative_part" and t.startswith(mk, a)
                    and re.fullmatch(r"[Pp]ar ces motifs,\s+le Tribunal fédéral,", mk)):
                b = a + len(mk)
            elif court.startswith("fr-") and _FR_CUE.fullmatch(mk):
                b = a                  # FX11 (ruling 12:00Z): the cue word opens the visa or recital, no heading
            elif court.startswith("cz-") and "\n" in mk and t.startswith(mk, a):
                b = a + len(mk)        # FX13: "Stručné odůvodnění" + "(§ 243f odst. 3 o.s.ř.):" on two lines, one heading
            elif mk and t.startswith(mk, a) and b - a > len(mk) + 1 and t[a + len(mk):b].strip():
                b = a + len(mk)        # marker and text on one line: the heading is the marker only
            elif court[:2] in MIDSENT_GLUE:
                # a heading line continued after a glued gap ("Acordam, em conferência, na 3ª Secção" |
                # "do Tribunal Constitucional:") is one heading
                x = le
                while x < e and x in glue and (g := BLOCK.match(t, x)) and g.end() < e:
                    nl = t.find("\n", g.end(), e)
                    x = e if nl < 0 else nl
                if x != le:
                    b = trim(t, s, x)[1]
            if (court[:2] in SENTENCE_FORMULA and mk.endswith(",") and t.startswith(mk, a)
                    and re.match(r"(?:\s|<br\s*/?>)*[^\W\d_]", t[a + len(mk):min(e, a + len(mk) + 40)])):
                b = a                  # the formula begins the first paragraph's sentence: no heading
            limit = 470 if court.startswith("fr-") and mk.startswith(("Sur le moyen", "Sur les moyens")) else 300
            if a < b and b - a <= limit and not _inside(keep, b):   # FLAG-40200: never split a citation
                i += 1
                hn = node("heading", a, b, cp + [i], c["node_key"], i)
                leaves.append((a, b, hn))
                pos = b
        run_labels = {}
        starts = []
        if kind == "operative_part" and fam.get("order_run"):
            run_labels = fam["order_run"](t, pos, e)
            starts = list(run_labels)
        elif kind == "annex" and fam.get("annex_articles"):
            starts = [m.start() for m in fam["annex_articles"].finditer(t, pos, e)]
        subheads = dict(_br_titles(t, pos, e, keep)) if court == "br-stj" else {}
        if subheads:
            for end in subheads.values():
                m = re.match(r'[ \t\xa0]*(?=\d{1,3}\.[A-ZÀ-ÖØ-Þ])', t[end:min(e, end + 32)])
                if m:
                    at = end + m.end()
                    run_labels[at] = re.match(r'\d{1,3}\.', t[at:at + 4])
            breaks = re.finditer(r'(?i)(?:<br\s*/?>|\n)[ \t\xa0]*(\d{1,3}[.)])(?=\s)', t[pos:e])
            points = (x for x in (pos + m.start(1) for m in breaks) if not _wrapped_ref(t, x, e, court))
            starts = sorted(set(starts).union(subheads, subheads.values(), points))
        cuts = [pos] + [x for x in starts if pos < x < e and not _inside(keep, x)] + [e]
        pieces = [piece for x, y in zip(cuts, cuts[1:]) for a0, b0 in blocks(t, x, y, keep, glue, court)
                  for piece in layout(t, a0, b0)]
        cz_titles, cz_heads = set(), ()
        if court.startswith("cz-"):
            cz_heads = _cz_running_heads(t, row.get("case_number") or "")
            if cz_heads:
                pieces = _cz_running(t, pieces, set(cz_heads))
        if court.startswith("cz-") and ck == "operative_part":
            pieces = _cz_run_in(t, pieces)
        if court.startswith("cz-") and ck in ("facts", "reasoning"):
            pieces, cz_titles = _cz_headings(t, pieces)
        if court[:2] in LABEL_JOIN:
            pieces = _join_labels(t, pieces, court)
        if court.startswith("pt-"):
            run_labels = _pt_run(t, pieces)
        titles = set(_nl_titles(t, pieces)) if court.startswith("nl-") and ck == "reasoning" else set()
        if court.startswith("nl-") and ck == "operative_part":
            titles.update(_nl_captions(t, pieces, titles, operative=True))
        if court.startswith("nl-") and ck in ("facts", "reasoning"):
            pieces, nl_heads = _nl_numbered_captions(t, pieces)
            titles.update(nl_heads)
            # a line quoting a printed title after a lead-in ("Citaat: Inleiding") stays a paragraph
            titles.update(_nl_captions(t, pieces, titles, {t[x:y] for x, y in repeats} | set(tagged or ())))
        if subheads:
            titles.update(a for a, b, _ in pieces if subheads.get(a) == b)
        if court == "in-sc":
            heads = {x for x, k in _in_page_furniture(t).items() if k == "heading"}
            titles.update(a for a, b, _ in pieces if (a, b) in heads)
        if court == "br-stj" and ck in ("facts", "reasoning", "operative_part", "opinion"):
            titles.update(a for j, (a, b, lk) in enumerate(pieces) if lk == "paragraph" and _br_topic(
                t, a, b, next((t[x:y] for x, y, k2 in reversed(pieces[:j]) if k2 == "paragraph"), "")))
        if tagged or repeats:
            titles.update(a for a, b, _ in pieces if t[a:b] in tagged or (a, b) in repeats)
        titles.update(cz_titles)
        if court.startswith("fr-") and ck in ("facts", "reasoning"):
            titles.update(a for j, (a, b, lk) in enumerate(pieces) if lk == "paragraph" and j + 1 < len(pieces)
                          and "\n" not in t[a:b] and _FR_CAPTION.fullmatch(t, a, b))
        de_last, de_furn = None, False   # FX12: the last paragraph of this section and whether a page break follows it
        for a, b, lk in pieces:
            i += 1
            if (court.startswith("de-") and (echo := _DE_DOUBLE.fullmatch(t, a, b))
                    and (page := _DE_ECHO.search(t[max(0, a - 48):a])) and page[1] == echo[1]):
                lk = "furniture"
            if not a and court.startswith("de-") and (stamp := _DE_STAMP.match(t)) and stamp.end() == b:
                lk = "furniture"
            if lk == "paragraph" and court.startswith("de-") and (_de_page_head(t, a, b) or _de_bare_page(t, a, b, de_rn[0])):
                lk = "furniture"
            if (lk == "paragraph" and court.startswith("de-") and "\f" in t and _DE_JUNK.fullmatch(t, a, b)
                    and de_last and not _DE_SENT_END.search(t[de_last[1]:de_last[2]].rstrip())):
                lk = "furniture"   # FX12: OCR noise of a transcription ("SF", "yi Ws", "- 3.") inside a sentence
            if lk == "paragraph" and court == "in-sc" and _in_page_furniture(t).get((a, b)) == "furniture":
                lk = "furniture"
            if court.startswith("de-") and lk == "paragraph" and a not in titles and _DE_DIVNO.fullmatch(t, a, b):
                # FX12: the number of a division printed alone heads that division
                leaves.append((a, b, node("heading", a, b, cp + [i], c["node_key"], i, label_raw=t[a:b],
                                          label_source="text")))
                de_last, de_furn = None, False
                continue
            if court.startswith("de-"):
                if lk == "furniture" and a not in titles:
                    de_furn = de_last is not None
                elif lk == "paragraph" and a not in titles and de_last and (
                        (de_furn and _de_carry(t, de_last[1], de_last[2], a, b)) or
                        ("\f" in t[de_last[2]:a] and _de_goes_on(
                            t, t[max(de_last[1], t.rfind("\n", de_last[1], de_last[2]) + 1):de_last[2]].strip(" \t\xa0\f"),
                            a, b))):
                    # FX12: the paragraph goes on after the page break: one node, one segment per piece
                    de_last[0]["segments"].append([th, bo[a], bo[b], None])
                    leaves.append((a, b, de_last[0]))
                    de_last = (de_last[0], a, b); de_furn = False
                    i -= 1
                    continue
                else:
                    de_last, de_furn = None, False
            if lk == "furniture" or a in titles:
                leaf_kind = "heading" if a in titles else "furniture"
                leaves.append((a, b, node(leaf_kind, a, b, cp + [i], c["node_key"], i)))
            elif court == "in-sc" and (gl := [(x, y) for x, y in _in_glued_letters(t)
                                              if a <= x < b and not _inside(keep, x) and not _inside(keep, y)]):
                # FX10 (review ruling 12:16Z): a margin letter printed at the start of a line of the reported
                # text is furniture; the paragraph keeps its sentence and holds one segment per piece around it
                if gl[0][0] == a:
                    x, y = gl.pop(0)
                    leaves.append((x, y, node("furniture", x, y, cp + [i], c["node_key"], i)))
                    i += 1
                    a = trim(t, y, b)[0]
                n = para(a, b, cp + [i], c["node_key"], i, ck)
                if gl:
                    cut, pos = [], a
                    for x, y in gl:
                        cut.append((pos, x)); pos = y
                    cut.append((pos, b))
                    cut = [(p, q) for p, q in cut if t[p:q].strip()]
                    n["segments"] = [[th, bo[p], bo[q], None] for p, q in cut]
                    for x, y in gl:
                        i += 1
                        leaves.append((x, y, node("furniture", x, y, cp + [i], c["node_key"], i)))
            elif cz_heads and (rh := [(x, y) for x, y in cz_heads if a < x and y < b]):
                # FX13: a running head inside a paragraph is that paragraph's furniture child (as a page pair inside a
                # gazette provision): the paragraph keeps its sentence, its own text is the text around the head
                n = para(a, b, cp + [i], c["node_key"], i, ck)
                for j, (x, y) in enumerate(rh, 1):
                    leaves.append((x, y, node("furniture", x, y, cp + [i, j], n["node_key"], j)))
            else:
                n = para(a, b, cp + [i], c["node_key"], i, ck)
                if court.startswith("de-"):
                    de_last = (n, a, b)
        if ck == "opinion":
            add("opinion", dict(node=c["node_key"], opinion_type="unspecified"))
    st["nodes"] = len(nodes)
    out.setdefault("node", []).extend(nodes)
    # decision row; official ids only when printed whole in the header (identity region) or in a markup id field
    hdr = [(n["segments"][0][1], n["segments"][0][2]) for n in nodes if n["kind"] == "header"]
    if not hdr:
        body = [n["segments"][0][1] for n in nodes if n["kind"] in ("facts", "reasoning", "operative_part", "opinion")]
        hdr = [(0, min(body))] if body else []
    ids, cands, src_markup = [], [], data.lstrip()[:1] == b"<" and method == "markup_stripped"
    for col, val in (("official_identifier", row.get("official_identifier")), ("case_number", row.get("case_number"))):
        v = (val or "").strip()
        if not v:
            continue
        sch = "ecli" if v.startswith("ECLI:") else "docket" if col == "case_number" else "official_id"
        if sch == "ecli" and not re.fullmatch(r"ECLI:[A-Z]{2}:[A-Z0-9.]{1,7}:\d{4}:[A-Za-z0-9.]{1,25}", v):
            continue
        if _whole(A, v.encode(), hdr) or (src_markup and _markup_id(data, v)):
            if ambiguous is not None and v in ambiguous:      # FLAG-70163: not one-to-one in this court
                cands.append([sch, v]) if [sch, v] not in cands else None
            elif [sch, v] not in ids:
                ids.append([sch, v])
    dec = dict(decision_id="%s/%s" % (court, key), court_id=court, decision_type=decision_type(row.get("decision_type")),
               held_form=held_form(t, nodes), tree_id=tid, work=work, expression=expr, official_ids=ids)
    if (row.get("date") or "").strip():
        dec["decision_date"] = row["date"].strip()
    ext = {k: (row.get(k) or "").strip() for k in ("decision_type", "case_number", "official_identifier", "language")
           if (row.get(k) or "").strip()}
    if ext:
        dec["ext"] = {"row": ext}
    # FLAG-70305: the receipt this decision's tree was built from, bound at build. Identical bytes held
    # under several receipts (other paths, terms) give one text row each; the binding names this one.
    dec.setdefault("ext", {})["acquisition"] = aid
    if cands:   # identifiers shared by several decisions of this court: candidate set, never an alias
        dec.setdefault("ext", {})["official_id_candidates"] = cands
    v = (row.get("official_identifier") or "").strip()
    if v:       # FLAG-70269: the table value resolves as an official id only when printed whole (above)
        typed = [x for x in ids + cands if x[1] == v]
        dec["ext"]["official_identifier_type"] = typed[0][0] if typed else "source_record_id"
    add("decision", dec)
    st["held_form"] = dec["held_form"]
    # references: family citation patterns; each kept only inside one leaf or paragraph
    leaves.sort(key=lambda x: (x[0], -x[1]))
    nref, drop, rseen = 0, 0, set()
    for c in cits:
        s, e = c["start"], c["end"]
        owner = None
        for a, b, n in leaves:
            if a <= s and e <= b:
                owner = n
            elif a > s:
                break
        bs, be = bo[s], bo[e]
        if owner is None or (c["type"] == "case" and not _ecli_whole(A, bs, be)):
            drop += 1; continue
        rid = "ref:" + sha(("%s|%d|%d" % (tid, bs, be)).encode())[:20]
        if rid in rseen:
            continue
        rseen.add(rid)
        r = dict(ref_id=rid, from_key=owner["node_key"], span=[th, bs, be], role="citation", temporal_mode="unstated",
                 resolution="ambiguous", basis="rule", explanation=UNCHECKED,
                 ext={"type": c["type"], "holdings_checked": False})
        if c["type"] == "case":
            raw = c["raw"]
            r["cited_as"] = cited_as(raw)
        add("reference", r)
        nref += 1
    st.update(references=nref, references_dropped=drop, stated=None, method=method)
    return tid, st


_ECLI_MAX = re.compile(rb"(?<![A-Za-z0-9.:])ECLI:[A-Z]{2}:[A-Za-z0-9.]{1,7}:[0-9]{4}:[A-Za-z0-9.\-]+")


def _ecli_whole(data, s, e):
    """Every printed ECLI that meets the span lies wholly inside it (terminal full stop outside)."""
    for m in _ECLI_MAX.finditer(data, max(0, s - 80), min(len(data), e + 80)):
        a, z = m.start(), m.end()
        while z > a and data[z - 1:z] == b".":
            z -= 1
        if a < e and s < z and not (s <= a and z <= e):
            return False
    return True
