"""UN treaty PDF -> AST rows (source, acquisition, text, rendition, tree, node, notread).

The text is the PDF's text layer (extract.py). Pages whose text layer holds only running heads and page
numbers carry no text of the instrument (the page is an image): each is a node `unparsed` (quality unread)
with a not-read row `no_text_layer`. Each page of text is given a language stream from its common words
(a page with too few words keeps the stream of the page before). Article headings at line starts
("Article 8. ...", "ARTICLE II", "Article premier") that number on from the previous heading OF THE SAME
STREAM give provision nodes; a run that starts again at 1 is a new division. Facing-page parallel texts
(English and French pages alternating) so give one division per language; an article continued on a later
page of its language has several segments. A heading word or numeral misread by the text layer
("ARTlCLE", "H" for II) is taken only where it equals the expected next number (label_raw keeps the
printed text, ext.number_repaired). A run that does not start at 1 or skips too often is not taken.
A line that starts an annex, schedule, appendix or protocol ends the article before it; so does a
testimonium or a place-and-date-of-signature line ("IN WITNESS WHEREOF", "EN FOI DE QUOI", "DONE at",
"FAIT à"), after which the signatures of that language text stay unparsed (reason "closing"). A suffixed
heading ("Article 10bis") is a provision of its own (ext.number_suffix), and a heading line whose numeral
is unreadable is taken only where it fills a gap of exactly one number. Text before the
first heading is a note; text after a page without text or after an annex line until the next heading is
`unparsed` (parse_partial). A provision whose text still holds a standalone heading-like line is marked
parse_partial (ext.heading_lines_inside). A file with neither a heading run nor detected column interleaving is a shallow tree
(tree.ext.shallow = True): one `paragraph` per page of text. Every node is print_derived (or weaker) and
carries its first and last page in ext."""
import bisect, hashlib, os, re, unicodedata
from . import ADAPTER_VERSION
from . import extract as X
try:
    from ..pdffam import adapter as PDF
    from ..common import label_numbers as LN
    from ..common import furniture as FM
    from ..common import page_furniture as PFN
    from ..common import heading_sets as HS
    from ..common import span_close as SC
    from ..common import marker_screen as MS
    from ..common import marker_sets as MK
except ImportError:  # un_pdf imported as a top-level package (compiler/frontends on the path)
    from pdffam import adapter as PDF
    from common import label_numbers as LN
    from common import furniture as FM
    from common import page_furniture as PFN
    from common import heading_sets as HS
    from common import span_close as SC
    from common import marker_screen as MS
    from common import marker_sets as MK

PARSER = "un-pdf-" + ADAPTER_VERSION
# why a span of an article tree stays unparsed (ext.reason_code); counted per code in the tree statistics
UNPARSED_REASONS = {
    "missing_number": "displayed article without a legible number before a caption",
    "column_interleave": "competing article headings in interleaved columns; reading order unresolved",
    "annex": "annex, schedule or protocol text after the last article heading",
    "after_unread": "text after pages without a text layer, before the next article heading",
    "stream_unresolved": "text of a language stream whose article run could not be resolved",
    "no_open_run": "text of a language stream before any article heading of that stream",
    "closing": "testimonium, place and date of signature and signatures after the last article",
    "after_list": "text after the last item of a declared list of articles",
    "unowned": "bytes the plan gave to no piece (self-check before emit)",
    "division_text": "text of a division heading's language stream on a later page, before the next article heading",
}
LICENCE = ("UN treaty text; public domain per UN rights guidance (shop.un.org/rights-permissions); "
           "credit: United Nations; internal_only; review UN terms before redistribution")
_TAIL = r"(?=$|[ \t]*[.:\-–—)]|[ \t]{2,}|[ \t]+[A-ZÀ-Ý])([^\n]{0,110})$"
# a numeral suffix ("Article 10bis", "Article 2 ter"): a provision of its own with the number before it
SFX = r"(?:[ \t]?(?:bis|ter|quater|quinquies|sexies|septies|octies|nonies|decies)(?![A-Za-z]))"
FIRST_PARA = re.compile(r"^[ \t]*(Article)[ \t]+([0-9]{1,3})( 1\. [A-ZÀ-Ý][^\n]{0,105})$")
HEAD = re.compile(r"^[ \t]*(ARTICLE|Article|ARTÍCULO|Artículo|ARTICULO|Articulo|ARTIGO|Artigo|ARTICOLO|Articolo|ARTIKEL|Artikel|Art\.)[ \t]+"
                  r"([0-9]{1,3}" + SFX + r"?|[IVXLC]{1,7}" + SFX + r"?|premier|PREMIER|Premier|first|FIRST|First|primero|PRIMERO|Primero|primeiro|PRIMEIRO|Primeiro|primo|PRIMO|Primo)"
                  + _TAIL, re.M)
# A Spanish or Portuguese heading line whose numeral carries an ordinal mark ("ARTICULO 2°",
# "Artículo 1º") or its damaged reading ("1*", "3 e"): the line holds nothing else.
_DEG_HEAD = re.compile(r"^[ \t]*(ARTÍCULO|Artículo|ARTICULO|Articulo|ARTIGO|Artigo)[ \t]+"
                       r"([0-9]{1,3})(?:[°º*]|[ \t]e|[ \t]o)()[ \t.]*$")
# Cyrillic labels: a standalone number or ". Title", not an amendment,
# an inline citation or text in the adjacent column.
_RU_HEAD = re.compile(r"^[ \t]*(Статья|СТАТЬЯ)[ \t]+([1-9][0-9]{0,2}|[IVXLC]{1,7}|первая|ПЕРВАЯ)"
                      r"(\.(?:[ \t]+[А-ЯЁ][^\n]{0,100})?[ \t]*|[ \t]*)$")
_RU_SIX = re.compile(r"[ \t]*((?:Статья|СТАТЬЯ)[ \t]+б)\.?[ \t]*")
_RU_ANNEX = re.compile(r"[ \t]*(?:ПРИЛОЖЕНИЕ(?:[ \t]+(?:[IVXLC]+|[А-Я]|[0-9]{1,3}))?|"
                       r"Приложение[ \t]+(?:[IVXLC]+|[А-Я]|[0-9]{1,3}))[ \t.]*")
_RU_PART = (r"(?:[IVXLC]{1,7}|[0-9]{1,3}|(?i:первая|вторая|третья|четвертая|четвёртая|пятая|"
            r"шестая|седьмая|восьмая|девятая|десятая|первый|второй|третий))")
_RU_DIV = re.compile(r"^[ \t]*(?:(?:ГЛАВА|РАЗДЕЛ|ЧАСТЬ)[ \t]+" + _RU_PART +
                     r"(?:\.[ \t]+[А-ЯЁ][^\na-zа-яё]{0,96})?|(?:Глава|Раздел|Часть)[ \t]+" + _RU_PART + r")[ \t.]*$")
# Explicit singleton: a line by itself or immediately followed by the first paragraph.
# FLAG-20186: the same singleton in German, Italian, Dutch, Spanish and Portuguese texts
SINGLE = re.compile(r"^[ \t]*((?:sole|single)[ \t]+article|article[ \t]+unique|einziger[ \t]+artikel|articolo[ \t]+unico|enig[ \t]+artikel|art[ií]culo[ \t]+[uú]nico|artigo[ \t]+[uú]nico)"
                    r"(?:\.?[ \t]*$|\.[ \t]+1\.[ \t]+[^\W\d_])", re.I)
# a heading word or numeral as a text layer may misread it (taken only as the expected next number)
FUZZ = re.compile(r"^[ \t]*([AÀ][A-Za-zÀ-ÿ!|1]{4,8})[ \t]+([0-9IVXLCHlO!|\]]{1,7}" + SFX + r"?)" + _TAIL, re.M)
# (0.6.5) a page whose common words leave its language undecided takes the language its printed plate names
# (0.6.4) roman numerals too, and an optional stop or ". Title" (capital first letter) after the numeral
INITIAL_GAP = re.compile(r"[ \t]*(A[ \t]+(?:rticle|rt[ií]culo|rtigo|rticolo|rtikel|RTICLE|RT[IÍ]CULO|RTIGO|RTICOLO|RTIKEL)"
                         r"[ \t]+([1-9][0-9]{0,3}|[IVXLC]{1,7}))(?:\.|\.[ \t]+[A-ZÀ-Ý][^\n]{0,105})?[ \t]*")
AMP_EIGHT = re.compile(r"^[ \t]*(Article[ \t]+&)(?=[ \t]|$)")
# FLAG-20226: a heading line alone whose numeral is glued to the word ("Articulo4"): taken only as the
# next number of its own stream, never as a first article and never where the line continues a sentence
GLUED = re.compile(r"^[ \t]*(ARTICLE|Article|ARTÍCULO|Artículo|ARTICULO|Articulo|ARTIGO|Artigo|ARTICOLO|Articolo|ARTIKEL|Artikel)"
                   r"([0-9]{1,3})([ \t]*[.:]?[ \t]*)$")
# a heading line alone whose numeral is unreadable ("Article lU •"): taken only where it fills a gap of
# exactly one number between two taken headings of the same stream
GARBLE = re.compile(r"^[ \t]*([AÀ][A-Za-zÀ-ÿ!|1]{4,8})[ \t]+([0-9A-Za-z\]\[|!]{1,4})[ \t.:•·*\-–—)]*$")
# the testimonium or the place and date of signature: the end of the last article of a text
# A diplomatic formula can open a closing even without a rule line. Use the
# shared vocabulary, but require date/place evidence for short ambiguous forms.
def _formulae():
    for phrase in FM.trailing_for('en', 'fr', 'es'):
        if phrase in ('A N N E X E', 'Par le Président', 'Promulguons'):
            continue  # not treaty execution formulae
        stem = r'(?i:' + r'[ \t]+'.join(map(re.escape, phrase.split())) + r')\b'
        if phrase == 'Fait le':
            stem += r'(?=[ \t]+[0-9])'
        elif phrase in ('Donné à', 'Dado en', 'Dada en'):
            stem += r'(?=[ \t]+[A-ZÀ-Ý])'
        yield stem


CLOSING = re.compile(r"^[ \t]*(?:" + '|'.join(_formulae()) +
                     r"|(?i:В[ \t]+УДОСТОВЕРЕНИЕ[ \t]+ЧЕГО)\b|(?:Совершено|СОВЕРШЕНО)[ \t]+[вВ][ \t]+[А-ЯЁ]"
                     r"|(?i:IN[ \t]+FAITH[ \t]+WHEREOF|EN[ \t]+FOI[ \t]+DE[ \t]+QUOI|"
                     r"EN[ \t]+FE[ \t]+DE[ \t]+LO[ \t]+CUAL|EN[ \t]+TESTIMONIO[ \t]+DE[ \t]+LO[ \t]+CUAL|"
                     r"ZU[ \t]+URKUND[ \t]+DESSEN|IN[ \t]+FEDE[ \t]+DI[ \t]+CHE|TEN[ \t]+BLIJKE[ \t]+WAARVAN)|"
                     # French formal adoption, including the text layer's I/É and 6/é.
                     r"ADOPT(?:IE|ÉE)[ \t]+par[ \t]+la[ \t]+[a-zà-ÿ~\-]{1,36}[ \t]+Conf[6é]rence\b|"
                     r"(?:DONE|Done|FAIT|Fait|HECHO|Hecho|FEITO|Feito|GESCHEHEN|Geschehen|FATTO|Fatto|GEDAAN|Gedaan)"
                     r"[ \t]+(?:at|in|à|a|en|em|zu|te)[ \t])")
WORDS = ("article", "articulo", "artículo", "artigo", "articolo", "artikel")
FIRST = {"premier", "first", "primero", "primeiro", "primo", "первая"}
RUNNING = re.compile(r"^\s*(Volume\s+\d+\s*,\s*[IA]+[\-‑–]\d+[A-Za-z]?|No\.\s*\d+|\[?\s*\d{1,5}\s*\]?|"
                     r"Vol\.\s*\d+.*|United Nations\s*[—–-]\s*Treaty Series.*|Nations Unies\s*[—–-]\s*Recueil.*|"
                     r"\[\s*[A-ZÀ-Ý][A-ZÀ-Ý \-]*\s+TEXT(?:O)?\s*[—–\-]\s*TEXTE\s+[A-ZÀ-Ý \-]+?\s*\])\s*$")
# a running head as OCR prints it ("Volume 2204. 1-39130", "1995 United Nations - Treaty Series 123"):
# a division line after it starts a page, as after a blank line
_RUN_OCR = re.compile(r"^\s*(?:Vol(?:ume)?\.?\s*\d+\s*[.,]?\s*[IAl1]+\s*[\-‑–]\s*\d+[A-Za-z]?|"
                      r"(?:\d{1,5}\s+)?(?:\d{4}\s+)?(?:United Nations|Nations Unies)\s*[—–\-~]*\s*"
                      r"(?:Treaty Series|Recueil des Trait[ée]s)\b.{0,40})\s*$")
# a standalone language plate, e.g. "[ ENGLISH TEXT – TEXTE ANGLAIS ]" (furniture; the language is kept)
PLATE = re.compile(r"^[ \t]*\[\s*([A-ZÀ-Ý][A-ZÀ-Ý \-]*?)\s+TEXT(?:O)?\s*[—–\-]\s*TEXTE\s+([A-ZÀ-Ý \-]+?)\s*\][ \t]*$", re.M)


def plates(page_bytes):
    """Language plates printed on a page, as [printed English name, printed French name]."""
    return [[m.group(1).strip(), m.group(2).strip()] for m in PLATE.finditer(page_bytes.decode("utf-8", "replace"))]


# the language named by a printed plate, bracketed or not ("SPANISH TEXT -- TEXTE ESPAGNOL")
PLATE_NAMES = {"ENGLISH": "en", "FRENCH": "fr", "SPANISH": "es", "PORTUGUESE": "pt", "ITALIAN": "it",
               "DUTCH": "nl", "GERMAN": "de", "DANISH": "da", "SWEDISH": "sv", "RUSSIAN": "ru",
               "CHINESE": "zh", "ARABIC": "ar"}
PLATE_LINE = re.compile(r"^[ \t]*\[?[ \t]*([A-Z]+)[ \t]+TEXT(?:O)?[ \t]*[—–\-]{1,3}[ \t]*TEXTE[ \t]+[A-ZÀ-Ý]+[ \t]*\]?[ \t]*$",
                        re.M)


def plate_lang(txt):
    """The language stream named by the language plates printed in txt, when they name exactly one
    known language (None otherwise)."""
    got = {PLATE_NAMES.get(m.group(1)) for m in PLATE_LINE.finditer(txt)}
    return got.pop() if len(got) == 1 and None not in got else None

# an upper-case line that starts an annex, schedule, appendix, protocol or exchange of notes
BREAK = re.compile(r"^[ \t]*(ANNEX|ANNEXE|ANNEXES|ANEXO|APPENDIX|APPENDICE|APÉNDICE|APENDICE|SCHEDULE|"
                   r"PROTOCOL|PROTOCOLE|PROTOCOLO|EXCHANGE OF (?:NOTES|LETTERS)|[ÉE]CHANGE DE (?:NOTES|LETTRES))"
                   r"(?![A-Za-z])[^\na-zà-ÿ]{0,60}$", re.M)
# Regulations attached to a treaty have their own numbering. Require a
# displayed title, a contents caption and the initial rule, not just a mention.
_RULE_TITLE = re.compile(r"[ \t]*(?:REGULATIONS|R[EÈ]P?GLEMENT|REGLAMENTO)"
                         r"(?:[ \t][^\na-zà-ÿ]{0,100})?")
_RULE_INDEX = re.compile(r"\s*(?:TABLE OF CONTENTS|TABLE DES MATI[EÈ]RES|[IÍ]NDICE)\s*\n"
                         r"\s*(?:Rule|R[èe~]?gle|Regla)[ \t]+1\b")
# an upper-case division heading line ("SECTION V. FRAIS", "CHAPITRE VI") or a mixed-case one alone on its line
# ("Capítulo I"): inside an article run it ends the open article and is a heading of its own
_DIVW = ("SECTION|CHAPTER|CHAPITRE|CAPÍTULO|CAPITULO|PART|PARTIE|PARTE|TITLE|TITRE|TÍTULO|TITULO|"
         "ABSCHNITT|KAPITEL|TEIL|AFDELING|HOOFDSTUK|SEZIONE|CAPO|TITOLO|SECCIÓN|SECCION")
DIVHEAD = re.compile(r"^[ \t]*(?:(?:" + _DIVW + r"|CAP[ií]TULO)[ \t]+(?:[IVXLC]{1,7}|1(?:er|re)|[0-9]{1,3}|PREMIER|PREMIÈRE|FIRST|ONE|PRIMERO)"
                     r"(?![A-Za-z0-9])[^\na-zà-ÿ]{0,80}|(?:" + _DIVW.title().replace("Í", "í") +
                     r")[ \t]+(?:[IVXLC]{1,7}|1(?:er|re)|[0-9]{1,3})[ \t.]*(?:[\-–—][ \t]*)?)$")
# A division line in any case with its caption on the same line ("Chapitre IV.   DISPOSITIONS FINALES",
# "Section I - La Conference", "CHAPITRE UNIQUE", "TITRE FINAL"). It ends an open article only when an
# article heading follows within a few caption lines (_div_before_head), never inside running text.
_DIV_NUM = (r"(?:[IVXLC]{1,7}|1(?:er|re)|[0-9]{1,3}|PREMIER|PREMIÈRE|FIRST|ONE|PRIMERO|UNIQUE|UNICO|ÚNICO|FINAL|"
            r"PR[EÉ]LIMINAIRE|PRELIMINARY|PRELIMINAR)")
_DIV_LOOSE = re.compile(r"[ \t]*(?:" + _DIVW + "|" + _DIVW.title() + r"|Cap[ií]tulo)[ \t]+" + _DIV_NUM +
                        r"(?![A-Za-z0-9])[ \t]*(?:(?:[.\-–—~:][ \t.\-–—~]*|[ \t]+)"
                        r"(?=[A-ZÀ-ÖØ-Þ\"«(])[^\n]{2,110}|[ \t]*[.\-–—~:][ \t.\-–—~]*)?[ \t]*")


def _div_case(ln):
    """An upper-case division word takes an upper-case caption (text in parentheses aside); a
    title-case word ("Chapitre", "Section") may take a mixed-case caption."""
    w = ln.split()[0]
    if not w.isupper():
        return True
    cap = re.sub(r"\([^)]*\)", "", _DIV_LOOSE.fullmatch(ln).group(0).split(None, 2)[-1] if len(ln.split()) > 2 else "")
    return cap == cap.upper()


def _div_before_head(A, e, hs, n=4, room=400):
    """True when the next article heading start after e follows within n non-blank lines and room bytes."""
    j = bisect.bisect_right(hs, e)
    if j == len(hs) or hs[j] - e > room:
        return False
    seg = A[e:hs[j]].decode("utf-8", "replace")
    return sum(1 for x in seg.split("\n") if x.strip()) <= n


# One lower-case OCR glyph inside a long display word, not a mixed-case sentence.
_OCR_DIV = re.compile(r"^[ \t]*(?:CHAPITRE|CHAPTER|CAP[IÍ]TULO)[ \t]+(?:[IVXLC]{1,7}|[0-9]{1,3})"
                      r"\.[ \t]+(?=[A-ZÀ-ÖØ-Þa-zà-öø-ÿ]{6,60}[ \t]*$)"
                      r"[A-ZÀ-ÖØ-Þ]+[a-zà-öø-ÿ][A-ZÀ-ÖØ-Þ]+[ \t]*$")
# a declared list of articles ("composed of ten articles", "en dix articles", "de diez artículos") whose items
# are numbered lines 1. to N.: the items are the provisions when exactly N follow in sequence
_NUMW = {}
for _ws in ("two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
            "seventeen eighteen nineteen twenty",
            "deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize dix-sept "
            "dix-huit dix-neuf vingt",
            "dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis "
            "diecisiete dieciocho diecinueve veinte"):
    for _i, _w in enumerate(_ws.split(), 2):
        _NUMW[_w] = _i
DECL = re.compile(rb"(?i)(?<![A-Za-z])(?:of|en|de)\s+(" + b"|".join(re.escape(w.encode()) for w in
                  sorted(_NUMW, key=len, reverse=True)) + rb"|[0-9]{1,2})\s+(?:articles|art(?:i|\xc3\xad)culos)(?![A-Za-z])")
ITEM = re.compile(rb"^([ \t]{0,3})([0-9]{1,2})\.[ \t]+\S", re.M)
DECL_REACH = 400        # the first item follows the declaration within this many bytes
DECL_SPAN = 20000       # the whole list lies within this many bytes of the declaration


def declared_lists(A, skip):
    """Lists of [(start, label, n)] of the items 1. to N. that follow a declared count of N articles."""
    for m in DECL.finditer(A):
        w = m.group(1).decode("utf-8", "replace").lower()
        N = int(w) if w.isdigit() else _NUMW.get(w, 0)
        if N < 2:
            continue
        pos, items = m.end(), []
        for it in ITEM.finditer(A, pos, min(len(A), pos + DECL_SPAN)):
            if not items and it.start() - pos > DECL_REACH or skip(it.start()):
                break
            if int(it.group(2)) != len(items) + 1:
                break
            items.append(it)
            if len(items) == N:
                break
        if len(items) != N or HEAD.search(A[pos:items[-1].start()].decode("utf-8", "replace")):
            continue
        yield [(it.start() + len(it.group(1)), it.group(2).decode() + ".", int(it.group(2))) for it in items]


def stated_count(A):
    """The number of articles the text itself declares, read apart from the parse: the sum of N over every
    declaration "of N articles" ("composed of ten articles", "en dix articles", "de diez artículos"), only
    when the text has no article heading line at all (so the declared lists are the whole article text).
    Returns (count or None, basis or None)."""
    ns = []
    for m in DECL.finditer(A):
        w = m.group(1).decode("utf-8", "replace").lower()
        n = int(w) if w.isdigit() else _NUMW.get(w, 0)
        if n >= 2:
            ns.append(n)
    if not ns:
        return None, None
    if any(heading_like(ln) for _a, _z, ln in lines(A)):
        return None, None
    return sum(ns), "declared number of articles; text without article heading lines"



def _sequence_head(ln):
    """(number or None, standalone) of a strict article heading line, or None when the line is none."""
    m = HEAD.match(ln) or _RU_HEAD.match(ln) or _DEG_HEAD.match(ln) or _FR_FIRST.match(ln)
    if not m:
        return None
    n = 1 if m.re is _FR_FIRST else number(m.group(2))
    return n, bool(STANDALONE.match(m.group(3) or ""))


def printed_sequence(A):
    """The number of articles the source prints, read apart from the parse: every strict article heading
    line (word and numeral at the start of a line, not a reference that goes on from the line before) is
    read in text order, and a new run opens at each article 1 (one run per language text of a parallel
    treaty). The source states a count only when every run is complete, 1 to N with no gap and no repeat,
    all runs have the same N, and no heading-shaped line is left that the strict reading cannot number
    (a damaged heading). Returns (count or None, basis or the reason no count is stated)."""
    seq, loose, pv = [], 0, ""
    # a contents list the parse reads as an index (article_indexes) is not counted as articles
    idx = sorted(article_indexes(A, set()))
    for _a, _z, ln in lines(A):
        if any(x <= _a < y for x, y in idx):
            continue
        h = None if continues(pv, ln) else _sequence_head(ln)
        if h is not None:
            if h[0]:
                seq.append(h[0])
            else:
                loose += 1
        elif heading_like(ln) and not continues(pv, ln):
            loose += 1
        if ln.strip():
            pv = ln
    if not seq:
        return None, "no article heading lines"
    if loose:
        return None, "damaged article heading lines"
    runs = []
    for n in seq:
        if n == 1 or not runs:
            runs.append([])
        runs[-1].append(n)
    if any(r != list(range(1, len(r) + 1)) for r in runs):
        return None, "gap or repeat in the printed article sequence"
    if len({len(r) for r in runs}) > 1:
        return None, "language texts of unequal length"
    return sum(map(len, runs)), "printed article sequence 1..%d in %d text(s)" % (len(runs[0]), len(runs))

REFW = set("under in of to by with and or see from per pursuant than "
           "de du des à au aux par en dans selon et ou le la les "
           "del por con y o al el los las según".split())


def continues(pv, ln):
    """A heading-shaped line that goes on with the running sentence of the line before it (a reference such
    as "provided under\nArticle 4."): the line before starts near the margin, is long and ends in a word
    that leads into a reference; the line holds only the label and a stop and is indented no more."""
    p = pv.rstrip()
    lead = len(pv) - len(pv.lstrip(" \t"))
    if len(p.strip()) < 40 or lead > 8 or p.split()[-1].lower() not in REFW:
        return False
    if not re.match(r"^[ \t]*\S+[ \t]+\S+[ \t]*[.,;:)]?[ \t]*$", ln):
        return False
    return len(ln) - len(ln.lstrip(" \t")) <= lead


MIN_WORDS = 3
FW = {"en": set("the and of shall to be by this with which".split()),
      "fr": set("les des est une du aux dans sont qui au et le la à".split()),
      "es": set("los las del el y por lo al su sus esta este dicho".split()),
      "pt": set("os da do com corn uma pelo pela dos das ao aos em ou não".split()),
      "it": set("il della che gli delle sono dello alla nel di dei degli ed".split()),
      "nl": set("het een van voor zijn wordt deze worden bij".split()),
      "de": set("der die und des den mit von für werden dem".split()),
      "da": set("og af til det som på skal denne eller ved fra hvis".split()),
      "sv": set("och att som för på av till ska skall eller detta från".split())}
LANG_MIN = 4


def sha(b):
    return hashlib.sha256(b).hexdigest()


def work_of(doc_id):
    return "w:un/" + doc_id


def roman(s):
    """Integer of an upper-case I V X L C numeral (common.label_numbers.roman_value)."""
    return LN.roman_value(s, fold_case=False)


def split_num(tok):
    """(numeral, suffix) of a heading numeral ("10bis" -> ("10", "bis"))."""
    m = re.search(SFX + "$", tok)
    return (tok[:m.start()], m.group(0).strip()) if m and m.start() > 0 else (tok, None)


def number(tok):
    tok = split_num(tok)[0]
    if tok.lower() in FIRST:
        return 1
    if tok.isdigit():
        return int(tok)
    return roman(tok)


def _dist(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        c = [i]
        for j, y in enumerate(b, 1):
            c.append(min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (x != y)))
        p = c
    return p[-1]


def fuzzy_word(w):
    """True for a misread heading word ("ARTlCLE", "AaTICLE"), never for a plural ("Articles")."""
    lw = w.lower()
    return 6 <= len(lw) <= 9 and not lw.endswith("s") and min(_dist(lw, x) for x in WORDS) <= 2


def repaired(tok):
    """Numbers a misread numeral may stand for."""
    out = []
    tok = split_num(tok)[0]
    d = tok.replace("]", "1").replace("l", "1").replace("I", "1").replace("O", "0").replace("|", "1").replace("!", "1")
    if d.isdigit():
        out.append(int(d))
    r = tok.replace("H", "II").replace("]", "I").replace("l", "I").replace("1", "I").replace("!", "I").replace("|", "I")
    if re.fullmatch(r"[IVXLC]{1,8}", r):
        out.append(roman(r))
    return out


def lang(txt):
    """Language stream of a page from its common words (None when undecided)."""
    letters = [c for c in txt if c.isalpha()]
    if len(letters) > 40:
        cy = sum(1 for c in letters if "\u0400" <= c <= "\u04ff")
        cj = sum(1 for c in letters if c >= "\u3000")
        ar = sum(1 for c in letters if "\u0600" <= c <= "\u06ff")
        for k, v in (("ru", cy), ("zh", cj), ("ar", ar)):
            if v > len(letters) / 2:
                return k
    cnt = {k: 0 for k in FW}
    for w in re.findall(r"[a-zà-ÿ]+", txt.lower()):
        for k, s in FW.items():
            if w in s:
                cnt[k] += 1
    best = sorted(cnt.items(), key=lambda x: -x[1])
    if best[0][1] >= LANG_MIN and best[0][1] >= 2 * best[1][1]:
        return best[0][0]
    return None


STANDALONE = re.compile(r"^[ \t]*[.:\-–—)]?[ \t]*$")


def textless(page_bytes):
    """True when every non-blank line of the page is a running head or a page number (a printed
    article heading or annex line is text of the instrument)."""
    words = 0
    for ln in page_bytes.decode("utf-8", "replace").split("\n"):
        if not ln.strip() or RUNNING.match(ln):
            continue
        if (SINGLE.match(ln) or HEAD.match(ln) or _RU_HEAD.match(ln) or BREAK.match(ln)
                or _RU_ANNEX.fullmatch(ln) or _RU_DIV.match(ln)
                or _FR_FIRST.match(ln) or _SP_FIRST.match(ln)):
            return False
        words += len(ln.split())
    return words < MIN_WORDS


SHEET_HEAD = re.compile(r"^\s*DOCUMENT\s+INFORMATION\s*$")
SHEET_FILE = re.compile(r"^\s*(FILE\s+N[A-Z]{1,3}|VOLUME|CHAPTER)\s*:?(\s|$)")   # as printed or misread (FILE NME)


def cover_sheet(A, pm):
    """True when the first page of text is the depositary's document information sheet (a block that
    opens with DOCUMENT INFORMATION and then names the FILE NAME, VOLUME or CHAPTER, the colons sometimes
    missing): text of the
    publisher, not of the instrument."""
    if not pm or pm[0][0] != 1:
        return False
    ls = [ln for ln in A[pm[0][1]:pm[0][2]].decode("utf-8", "replace").split("\n") if ln.strip()]
    return bool(ls) and bool(SHEET_HEAD.match(ls[0])) and any(SHEET_FILE.match(x) for x in ls[1:8])


def lines(A):
    """(start, end, text) of each line of A (end excludes the LF)."""
    pos = 0
    for ln in A.split(b"\n"):
        yield pos, pos + len(ln), ln.decode("utf-8", "replace")
        pos += len(ln) + 1


# marker sets of the screen run before emission (coach 1038): the default set plus the European
# language sets of the UN texts (German, Dutch, Italian articles; French divisions and annexes;
# Spanish dispositions)
SCREEN_MARKERS = MK.markers_for("de", "nl", "it", "fr_div", "es_disp")


def collapsed_markers(A, pcs):
    """Number of line-initial provision markers inside the pieces of one article (its own first heading
    line excluded) when they hold two or more distinct numbers stepping upward, else 0."""
    mk = [t for i, (s, e) in enumerate(pcs) for ls, off, t in MS.markers_in(A[s:e], SCREEN_MARKERS)
          if not (i == 0 and ls == 0)]
    return len(mk) if MS.collapsed(mk) else 0


def heading_like(ln):
    """A line that is only an article heading (word and numeral, as printed or misread)."""
    if SINGLE.match(ln):
        return True
    m = HEAD.match(ln) or _RU_HEAD.match(ln) or _FR_FIRST.match(ln) or _SP_FIRST.match(ln)
    if m and STANDALONE.match(m.group(3)):
        return True
    m = FUZZ.match(ln)
    return bool(m and fuzzy_word(m.group(1)) and STANDALONE.match(m.group(3)) and repaired(m.group(2)))


MAX_JUMP = 2          # a heading in running text may skip at most one number
MAX_JUMP_ALONE = 10   # a heading alone on its line may skip more (pages the text layer lost)
SKIP_RATIO = 3        # a run is kept while it skips at most three numbers per heading it has; the
                      # article before a skip is marked parse_partial (ext.numbers_skipped)


# Standalone OCR shapes only. Never transliterate the evidence or infer a
# number from the shape of the Cyrillic glyph alone.
DAMAGED = re.compile(r"[ \t]*(A[ \t]*r[ \t]*t[ \t]*i[ \t]*[c\u0441][ \t]*[l1][ \t]*e)[ \t]+([0-9]{1,3}|\u041f)[ \t]*")


def title_key(text):
    return " ".join("".join(c for c in unicodedata.normalize("NFD", text.casefold())
                           if not unicodedata.combining(c)).split())


def listed_title(A, indexes, run_start, n, end):
    """Match complete lines after the label against the nearest compact list."""
    for a, z in reversed(indexes):
        if z > end:
            continue
        if z > run_start or z - a > 32768:
            return False
        title = []
        for _, _, text in lines(A[a:z]):
            m = HEAD.match(text)
            if m:
                if title:
                    break
                if m[1] == "Article" and m[2] == str(n):
                    title.append(m[3].strip(" .:-–—\t"))
            elif title and text.strip():
                title.append(text)
        expected = title_key(" ".join(title))
        if not expected:
            return False
        actual = []
        for text in A[end+1:end+1025].split(b"\n")[:-1][:6]:
            actual.append(text.decode("utf-8", "replace"))
            if title_key(" ".join(actual)) == expected:
                return True
        return False
    return False


# Some layers lose a stroke at 11 (e.g. 10, I, 12). Treating the middle
# display as a first article strands the remainder of that language stream.
# Only fill an exact hole between Arabic anchors, not a general OCR map.
_INNER = {10: {'/0'}, 11: {'1', 'I', 'I I', '1)', '//', '/1', '1/', 'li'},
          30: {'50'}, 31: {'51'}}
_DISPLAY = re.compile(r'^[ \t]*(Article|ARTICLE|Articulo|ARTICULO|Artículo|ARTÍCULO)[ \t]+'
                      r'(I I|1\)|[0-9]{1,3}|I|//|/1|1/|/0|li)'
                      r'([ \t]*(?:[.\-–—](?:[ \t]+[A-ZÀ-Ý0-9][^\n]{0,105})?)?[ \t]*)$')
_OTHER = re.compile(r'^[ \t]*(?:Art\.|Art(?:icle|ikel|igo|icolo|[ií]culo)\b[ \t]+[0-9IVXL/])', re.I)


def _witnessed(A, line, end, key, skip, stream, prev, run, out):
    m = _DISPLAY.fullmatch(line)
    if not m or m[2] not in _INNER[prev + 1]:
        return None
    last = next((h for h in reversed(out) if h[3] == run), None)
    if not last or last[2] != prev:
        return None
    expected = str(prev)
    if last[4]['repaired'] and prev in (10, 30):
        expected = '/0' if prev == 10 else '50'
    # 51 can only follow an already witnessed correction of 50.
    if last[1].split() != [m[1], expected] or (prev == 30 and expected != '50'):
        return None
    n, pv = prev + 2, line
    for a, b, t in lines(A[end + 1:end + 32769]):
        pos = a + end + 1
        if pos >= len(A) or (b == 32768 and end + 32769 < len(A)):
            break
        if (skip(pos) or (stream and stream(pos) != key) or BREAK.match(t)
                or CLOSING.match(t) or SINGLE.match(t) or CONTENTS.fullmatch(' '.join(t.split()))):
            break
        q = _DISPLAY.fullmatch(t)
        if q:
            if q[1] != m[1] or continues(pv, t):
                break
            if q[2] == str(n):
                return m
            if n not in (11, 31) or q[2] not in _INNER[n]:
                break
            n += 1
        elif HEAD.match(t) or _OTHER.match(t) or _RU_HEAD.match(t):
            break
        pv = t
    return None


# Ordinals on French title lines, including a detached suffix or a
# damaged initial. Do not accept a citation with a lowercase continuation.
_ORD_TAIL = r'([ \t]*(?:[.\-–—:]?[ \t]+[A-ZÀ-Ý0-9][^\n]{0,105}|[.\-–—:])?[ \t]*)$'
_FR_FIRST = re.compile(r'^[ \t]*(Article|ARTICLE)[ \t]+([1IljJ][ \t]?er|[1IL][ \t]?ER|i|'
                       r'pre[un]ier|ptemier|prem ier)' + _ORD_TAIL)
_SP_FIRST = re.compile(r'^[ \t]*(A *r *t *i *c *l *e)[ \t]+(premier)' + _ORD_TAIL)
_FR_SECOND = re.compile(r'^[ \t]*(Article|ARTICLE|Art\.)[ \t]+(2)' + _ORD_TAIL)


def _paired_first(A, line, end, skip, stream, key):
    pv = line
    for a, b, t in lines(A[end + 1:end + 32769]):
        pos = end + 1 + a
        if pos < len(A) and stream and t.strip() and stream(pos) != key and not skip(pos):
            # a facing page of another language stream: its headings do not end the search
            continue
        if (pos >= len(A) or (b == 32768 and pos < len(A)) or skip(pos) or BREAK.match(t)
                or CLOSING.match(t) or SINGLE.match(t) or CONTENTS.fullmatch(' '.join(t.split()))):
            break
        if _FR_SECOND.fullmatch(t):
            return (not stream or stream(pos) == key) and not continues(pv, t)
        if (HEAD.match(t) or _OTHER.match(t) or _RU_HEAD.match(t)
                or re.match(r'^[ \t]*(?:Article|ARTICLE|Art\.)[ \t]+[ljip]', t)):
            break
        pv = t
    return False


def headings(A, skip, stream=None, detail=False, sure=None, restarts=(), indexes=()):
    """(start, label, n, run) of the article headings at line starts that number on from the previous
    heading of the same stream (n == 1 starts a new run). skip(start) is True for bytes on a page without
    text of the instrument; stream(start) names the language stream of the bytes (one stream when None).
    A misread heading is taken only as the expected next number. A run is kept only when it has two
    headings or more (unless explicitly singular) and skips at most SKIP_RATIO numbers per heading. With detail the
    rows carry a fifth item {"repaired": bool, "skipped": int, "unsure": bool}. sure(start) is False where
    the stream of a line is only inherited from the pages around it: such a heading goes to the one
    stream whose number it continues; when several streams fit it is marked unsure, binds no stream and
    is left out of the rows without detail."""
    out, st, runs = [], {}, 0
    garbled = {}    # stream -> (start, label, n, run) of a heading line with an unreadable numeral
    dotted = {}  # stream -> unique right-edge or split heading, or None if repeated
    gaps = {}  # stream -> detached-initial lines numbering on from the last heading, or None if repeated
    amp = {}  # one candidate per stream between accepted headings, None if ambiguous
    singles = set()
    contents = False
    pv = ""
    for s, e, ln in lines(A):
        prev_ln, pv = pv, ln
        if skip(s):
            continue
        if CONTENTS.fullmatch(" ".join(ln.split())):
            contents = True
        single = SINGLE.match(ln)
        if single:
            if contents:
                contents = False
                continue
            if not ln[single.end(1):].strip(". \t") and not re.search(rb"[A-Za-z]", A[e:e+512]):
                continue
            runs += 1
            singles.add(runs)
            st.pop(stream(s) if stream else None, None)
            out.append((s + single.start(1), single[1], 1, runs,
                        {"repaired": False, "skipped": 0, "unsure": False, "single": True}))
            continue
        if s in restarts:
            # A damaged first label attested by the same title in the contents.
            runs += 1
            key = stream(s) if stream else None
            st[key] = (1, runs)
            lead = len(ln) - len(ln.lstrip(" \t"))
            raw = "Article /" if ln[lead:].startswith("Article /") else "Article]"
            out.append((s + lead, raw, 1, runs,
                        {"repaired": True, "skipped": 0, "unsure": False}))
            continue
        m = HEAD.match(ln) or _RU_HEAD.match(ln) or FIRST_PARA.match(ln) or _DEG_HEAD.match(ln)
        if not contents and not m:
            first = _FR_FIRST.match(ln) or _SP_FIRST.match(ln)
            if first and not continues(prev_ln, ln):
                key = stream(s) if stream else None
                if _paired_first(A, ln, e, skip, stream, key):
                    runs += 1
                    st[key] = (1, runs)
                    lab = ln[first.start(1):first.end(2)]
                    out.append((s + first.start(1), lab, 1, runs,
                                {"repaired": first[2].lower() not in ('1er', 'ier'),
                                 "skipped": 0, "unsure": False}))
                    continue
        inner = None
        if st and ln.lstrip(' \t').startswith(('Art', 'ART')) and not contents:
            key = stream(s) if stream else None
            prev, run = st.get(key, (None, 0))
            if (prev in (9, 10, 29, 30) and not (key in garbled or key in gaps or key in amp or key in dotted)
                    and (not sure or sure(s) or len(st) == 1)):
                inner = _witnessed(A, ln, e, key, skip, stream, prev, run, out)
                m = inner or m
        glued = None if m else GLUED.match(ln)
        m = m or glued
        if m:
            contents = False
        f = None if m else FUZZ.match(ln)
        if (m or f) and continues(prev_ln, ln):
            continue
        if not m and not f:
            d = indexes and DAMAGED.fullmatch(ln)
            if d and not continues(prev_ln, "Article " + d[2]):
                key = stream(s) if stream else None
                prev, run = st.get(key, (None, 0))
                if (prev is not None and d[2] in (str(prev + 1), "\u041f")
                        and (sure is None or len(st) == 1 or sure(s))
                        and listed_title(A, indexes, next(h[0] for h in out if h[3] == run),
                                         prev + 1, e)):
                    out.append((s + d.start(1), ln[d.start(1):d.end(2)], prev + 1, run,
                                {"repaired": True, "skipped": 0, "unsure": False}))
                    st[key] = (prev + 1, run)
                    dotted.pop(key, None)
                    gaps.pop(key, None)
                    garbled.pop(key, None)
                    amp.pop(key, None)
                    continue
            # A display head flattened onto the preceding sentence. Require
            # a gutter, a first paragraph and confirmation by both neighbours.
            if "Article." in ln:
                dot = re.search(r"\. {10,}(Article\.([1-9][0-9]{0,3})) *$", ln)
                if dot and re.match(rb"\n[ \t]*\(a\)[ \t]+\S", A[e:e+128]):
                    key = stream(s) if stream else None
                    prev, run = st.get(key, (None, 0))
                    if (prev is not None and int(dot[2]) == prev + 1
                            and (sure is None or len(st) == 1 or sure(s))):
                        pos = e - len(ln[dot.start(1):])  # ASCII suffix
                        dotted[key] = None if key in dotted else (pos, dot[1], prev + 1, run)
            # A detached initial on a display line: require the unique
            # missing number between two headings of this stream.
            # Consecutive such lines fill consecutive numbers; a number seen twice voids the stream's lines.
            gap = INITIAL_GAP.fullmatch(ln)
            g_n = number(gap[2]) if gap else None
            if g_n and not continues(prev_ln, ln):
                def g_next(k):
                    p0 = st[k][0]
                    if p0 is None or gaps.get(k, ()) is None:
                        return None
                    return gaps[k][-1][2] + 1 if gaps.get(k) else p0 + 1
                key = stream(s) if stream else None
                if sure is not None and len(st) > 1 and not sure(s):
                    fit = [k for k in st if g_next(k) == g_n]
                    key = fit[0] if len(fit) == 1 else None
                if key in st and st[key][0] is not None:
                    if gaps.get(key) is not None and any(c[2] == g_n for c in gaps[key]):
                        gaps[key] = None
                    elif g_next(key) == g_n:
                        gaps.setdefault(key, []).append((s + gap.start(1), gap[1], g_n, st[key][1]))
            # In a 7→9 gap the text layer can print 8 as & before an
            # inline title or paragraph. Do not map & as a general numeral.
            a = AMP_EIGHT.match(ln)
            if a and not continues(prev_ln, ln):
                key = stream(s) if stream else None
                if key in st and st[key][0] == 7 and (sure is None or len(st) == 1 or sure(s)):
                    amp[key] = None if key in amp else (s + a.start(1), a[1], 8, st[key][1])
            # б resembles 6 in a damaged layer. Both neighbours and a
            # unique candidate between them are required (see skipped below).
            six = _RU_SIX.fullmatch(ln)
            if six:
                key = stream(s) if stream else None
                if key in st and st[key][0] == 5:
                    garbled[key] = None if key in garbled else (s + six.start(1), six[1], 6, st[key][1])
            g = GARBLE.match(ln)
            if g and fuzzy_word(g.group(1)) and not repaired(g.group(2)):
                key = stream(s) if stream else None
                if key in st and st[key][0] is not None:
                    lead = len(ln) - len(ln.lstrip(" \t"))
                    garbled[key] = (s + len(ln[:lead].encode("utf-8")), ln[lead:g.end(2)], st[key][0] + 1, st[key][1])
            continue
        key = stream(s) if stream else None
        unsure = False
        if m and sure is not None and len(st) > 1 and not sure(s):
            n0 = number(m.group(2))
            fit = [k for k, (p0, r0) in st.items() if p0 is not None and n0 == p0 + 1]
            if len(fit) == 1:
                key = fit[0]
            elif len(fit) > 1:
                unsure = True
        prev, run = st.get(key, (None, 0))
        take = None
        if glued:
            if unsure or prev is None or number(glued.group(2)) != prev + 1:
                continue
        if unsure:
            lead = len(ln) - len(ln.lstrip(" \t"))
            out.append((s + len(ln[:lead].encode("utf-8")), ln[lead:m.end(2)], n0, None,
                        {"repaired": False, "skipped": 0, "unsure": True}))
            continue
        if inner:
            take = (prev + 1, run, True, 0)
        elif glued:
            n = prev + 1
            take = (n, run, False, 0)
        elif m:
            n = number(m.group(2))
            alone = STANDALONE.match(m.group(3))
            lim = MAX_JUMP_ALONE if alone else MAX_JUMP
            sfx = split_num(m.group(2))[1]
            if sfx and prev is not None and n == prev:
                take = (n, run, False, 0)            # "Article 10bis" after article 10
            elif n == 1 and not sfx:
                runs += 1
                take = (1, runs, False, 0)
            elif prev is not None and n != prev + 1 and prev + 1 in repaired(m.group(2)):
                take = (prev + 1, run, True, 0)      # "11" or "H" read for "II"
            elif prev is not None and prev < n <= prev + lim:
                take = (n, run, False, n - prev - 1)
        if take is None and prev is not None:
            f = f or FUZZ.match(ln)
            if f and fuzzy_word(f.group(1)) and (STANDALONE.match(f.group(3)) or f.group(3)[:1] in ".:-–—"):
                lo = prev - 1 if split_num(f.group(2))[1] else prev   # "Article lObis" after article 10
                c = [x for x in repaired(f.group(2)) if lo < x <= prev + MAX_JUMP]
                if c:
                    m, take = f, (min(c), run, True, min(c) - prev - 1)
        if take is None:
            continue
        n, run, rep, skipped = take
        dot = dotted.pop(key, None)
        g = garbled.pop(key, None) or amp.get(key)
        amp.pop(key, None)
        gp = gaps.pop(key, None)
        if gp and (dot or g):
            dot = g = None     # two readings of the missing number: neither is taken
        elif (gp and prev is not None and skipped == len(gp)
                and [c[2] for c in gp] == list(range(prev + 1, n)) and all(c[3] == run for c in gp)):
            out.extend((*c, {"repaired": False, "skipped": 0, "unsure": False}) for c in gp)
            skipped = 0
        if dot and not g and dot[3] == run and dot[2] == n - 1 and skipped == 1:
            out.append((*dot, {"repaired": False, "skipped": 0, "unsure": False}))
            skipped = 0
        if g and g[3] == run and g[2] == n - 1 and skipped == 1:
            # the unreadable heading line stands for the one number missing between its neighbours
            out.append((g[0], g[1], g[2], run, {"repaired": True, "skipped": 0, "unsure": False, "garbled": True}))
            skipped = 0
        lead = len(ln) - len(ln.lstrip(" \t"))
        lab = ln[lead:m.end(2)]
        out.append((s + len(ln[:lead].encode("utf-8")), lab, n, run, {"repaired": rep, "skipped": skipped, "unsure": False}))
        st[key] = (n, run)
    by = {}
    for h in out:
        by.setdefault(h[3], []).append(h)
    keep = {r for r, hs in by.items() if r is not None and len(hs) >= 2
            and sum(h[4]["skipped"] for h in hs) <= SKIP_RATIO * len(hs)}
    keep.update(singles)
    # A stranded display first followed by I, III can be a dropped stroke
    # in II. Keep the uncertain grant out of front matter without renumbering.
    for i, (a, b, c) in enumerate(zip(out, out[1:], out[2:])):
        if (a[3] is not None and a[3] not in keep and b[3] in keep and b[3] == c[3]
                and a[2] == b[2] == 1 and c[2] == 3
                and a[1].split()[-1].lower() in FIRST and b[1].split()[-1] == "I"
                and c[1].split()[-1] == "III"
                and (stream is None or stream(a[0]) == stream(b[0]))
                and all(A[h[0]:h[0]+128].split(b"\n", 1)[0].strip() == h[1].encode() for h in (a, b))):
            out[i] = (*a[:3], None, dict(a[4], unsure=True))
    out = [h for h in out if h[3] in keep or h[3] is None and keep]
    # the items of a declared list of articles, where no article heading lies in the list, are a run
    for items in declared_lists(A, skip):
        a0, a1 = items[0][0], items[-1][0]
        if any(a0 <= h[0] <= a1 for h in out):
            continue
        run = 1 + max([h[3] for h in out if h[3] is not None] + [0])
        out.extend((st_, lab, n, run, {"repaired": False, "skipped": 0, "unsure": False, "declared": len(items)})
                   for st_, lab, n in items)
    out.sort(key=lambda h: h[0])
    return out if detail else [h[:4] for h in out if h[3] is not None]


def _impl_digest(here=None):
    """sha256 over the source of every module that shapes the tree."""
    here = here or os.path.dirname(os.path.abspath(__file__))
    h = hashlib.sha256()
    for name in ("__init__.py", "extract.py", "adapter.py", "b1.py", "run.py", "shards.py",
                 "../common/heading_sets.py", "../common/label_numbers.py",
                 "../common/furniture.py", "../common/margin_captions.py", "../common/page_furniture.py", "../common/span_close.py",
                 "../common/marker_screen.py", "../common/marker_sets.py", "../common/enacted_spans.py",
                 "../pdffam/__init__.py", "../pdffam/adapter.py", "../pdffam/extract.py", "../pdffam/labels.py"):
        with open(os.path.join(here, name), "rb") as f:
            b = f.read()
        h.update(name.encode() + b"\0" + str(len(b)).encode() + b"\0" + b)
    return h.hexdigest()


IMPL = _impl_digest()


def page_span(pm, s, e):
    """(first, last) page of the byte range [s, e) from the page_map."""
    i = max(0, bisect.bisect_right([a for _, a, _ in pm], s) - 1)
    first = last = pm[i][0] if pm else None
    for p, a, z in pm[i:]:
        if a >= max(e, s + 1):
            break
        last = p
    return [first, last]


WINDOW = 2000


CONTENTS = re.compile(r"(?:table of )?contents|table des matières|sommaire", re.I)
PARALLEL_CONTENTS = re.compile(r"table des mati[~t]res|[ií]ndice", re.I)
INDEX_TITLE = re.compile(r"list of articles|liste des articles|lista de art[ií]culos", re.I)


# FLAG-20217: a bounded multilingual list may open with a chapter line or a misread preamble word
PARALLEL_LEAD = re.compile(r"(?:chapitre|chapter|cap[ií]tulo|partie|part|t[ií]tulo|titre)\b", re.I)
PREAMBLES = ("preamble", "préambule", "preámbulo", "preambulo")


def _fold(w):
    return unicodedata.normalize("NFKD", w).encode("ascii", "ignore").decode().casefold()


def _label_ok(word, parallel):
    """The list label; a parallel list accepts the same word without accents or slightly misread."""
    if not parallel:
        return word == "Article"
    return word == parallel or _fold(word) == _fold(parallel) or (fuzzy_word(word) and _dist(_fold(word), _fold(parallel)) <= 2)


def compact_contents(A, start, restarts, parallel=None):
    """Only a contiguous run of titled entries, never the intervening preamble."""
    count = 0
    end = start
    for _, e, ln in lines(A[start:start + 32768]):
        if e == 32768:
            return None  # not a bounded list
        text = ln.strip()
        if not text or (not count and text.casefold() in ("preamble", "préambule", "prrambule")):
            continue
        if parallel and not count and (PARALLEL_LEAD.match(text) or (
                len(text.split()) == 1 and min(_dist(text.casefold(), w) for w in PREAMBLES) <= 2)):
            continue  # a chapter heading or a misread preamble word before the first entry
        m = HEAD.match(ln)
        if parallel and not m:
            f = FUZZ.match(ln)
            if f and fuzzy_word(f[1]) and count + 1 in repaired(f[2]):
                m = f
        if (m and _label_ok(m[1], parallel) and (number(m[2]) == count + 1 or parallel and count + 1 in repaired(m[2]))
                and re.match(r"(?:[ \t]*[.:–—-]|[ \t]{2,})" if parallel else r"(?:[ \t]*[:–—-]|[ \t]{2,})", m[3])
                and m[3].strip(" .:-\t")):
            if not count:
                first = m[2]
                title = re.split(r"[ \t]{2,}", m[3].strip(" .:-\t"))[0]
            count += 1
            end = start + e + 1
        elif count and ln.startswith("          ") and text[0].islower():
            end = start + e + 1  # hanging continuation of a title
        else:
            break
    if count >= 3:
        if parallel:
            # An OCR title or an ambiguous index needs a matching body restart.
            # Stop at the first numbered heading; a preamble is not part of the list.
            tail = iter(lines(A[end:end + 16384]))
            for _, _, ln in tail:
                m = HEAD.match(ln)
                if m:
                    if not (_label_ok(m[1], parallel) and number(m[2]) == number(first)):
                        return None
                    text = m[3].strip(" .:-\t")
                    for _ in range(2):
                        if text:
                            break
                        text = next(tail, (0, 0, ""))[2].strip()
                    return end if title and text == title else None
            return None
        # The first body label may be read as Article]. instead of Article 1.
        # Require the exact first title again across blank/running lines only.
        if restarts is not None:
            for offset, _, ln in lines(A[end:end + 512]):
                if not ln.strip() or RUNNING.match(ln) or re.fullmatch(r"Volume +[0-9]+, *1-[0-9]+", ln.strip()):
                    continue
                if ln.strip() == "Article]. " + title:
                    restarts.add(end + offset)
                break
        return min(end, len(A))


ENTRY = re.compile(r"(?:^|[ \t]{2,})([AÀ][A-Za-zÀ-ÿ!|1]{4,8})[ \t]+([0-9IVXLCHlO!|\]]{1,7}|premier|first|primero)[ \t]*[.:]?[ \t]+([^\W\d_][^\n]*?)(?=[ \t]{2,}|$)", re.M)


def _entries(ln):
    """(word, number, title) of each article entry on a list line, columns included."""
    out = []
    for m in ENTRY.finditer(ln):
        if m[1].casefold() in WORDS or fuzzy_word(m[1]):
            n = number(m[2]) if m[2].lower() in FIRST or m[2].isdigit() or re.fullmatch(r"[IVXLC]+", m[2]) else None
            out.append((m[1], n if n is not None else (repaired(m[2]) or [None])[0], m[3].strip(" .:-\t")))
    return out


def parallel_list(A, start):
    """FLAG-20217: a list in columns, or with misread labels, ends where the body restarts at its first
    article with the same title; the list ends with its last entry line, so a preamble stays outside."""
    first_title = None
    count = 0
    last = None
    for s, e, ln in lines(A[start:start + 32768]):
        if e == 32768:
            return None
        ent = _entries(ln)
        if first_title is None:
            one = [t for _, n, t in ent if n == 1]
            if one:
                first_title = one[0]
                count, last = len(ent), e
            continue
        m = HEAD.match(ln) or FUZZ.match(ln)
        if (m and len(ent) <= 1 and (m[1].casefold() in WORDS or fuzzy_word(m[1])) and count >= 3
                and (m[2].lower() in FIRST or 1 in repaired(m[2]) or m[2].isdigit() and int(m[2]) == 1)):
            title = m[3].strip(" .:-\t")
            if not title:
                title = next((t.strip() for _, _, t in lines(A[start + e + 1:start + e + 400]) if t.strip()), "")
            a, b = _fold(title), _fold(first_title)
            if a and b and _dist(a, b) <= max(2, len(b) // 6):
                base = end = start + last + 1
                for _, e2, ln2 in lines(A[base:start + s]):
                    if not ln2.strip():
                        break  # hanging column text of the last entries, up to the first blank line
                    end = base + e2 + 1
                return min(end, start + s)
            return None
        if ent:
            count += len(ent)
            last = e
    return None


_COLUMN_ITEM = re.compile(r'(?:^[ \t]*|[ \t]{10,})Article[ \t]+(I|[0-9]{1,3})\b')


def _column_contents(A, start, restarts):
    """An explicit contents page with two numbered columns and a body restart.

    The body need not repeat the entry title. Require multiple paired rows
    instead; a damaged first numeral also needs a matching bracketed title.
    """
    first = last = None
    pairs = set()
    for s, e, ln in lines(A[start:start + 32768]):
        if e == 32768:
            return None
        items = list(_COLUMN_ITEM.finditer(ln))
        left = items and not ln[:items[0].start()].strip()
        one = left and items[0][1] in ('1', 'I')
        damaged = re.fullmatch(r'[ \t]*Article /\.\s+(.+)', ln)
        if first is not None and (one or damaged):
            if len(pairs) < 2 or len(items) > 1:
                return None
            if damaged:
                if not first or first.casefold() != damaged[1].strip().casefold() or restarts is None:
                    return None
                restarts.add(start + s)
            return start + last + 1
        if one:
            title = re.match(r'\.\s*\[([^\]]+)\]', ln[items[0].end():])
            first = title[1] if title else ''
        if first is None:
            continue
        if left and len(items) == 2:
            a, b = (1 if m[1] == 'I' else int(m[1]) for m in items)
            if a < b:
                pairs.add(a)
        if items:
            last = e
    return None


def article_indexes(A, restarts=None):
    """Explicit article lists end at the restart of numbering, not at a page turn."""
    start = None
    seen = False
    for s, e, ln in lines(A):
        title = " ".join(ln.split())
        if start is None and title.casefold() in ("содержание", "оглавление"):
            # Only adjacent, consecutively numbered title entries. Do
            # not skip the first heading of the substantive text.
            count = 0
            for _, end, row in lines(A[e+1:e+16385]):
                if not row.strip():
                    continue
                m = _RU_HEAD.match(row)
                if not m or not m[3].strip(". \t") or number(m[2]) != count + 1:
                    break
                count += 1
                stop = e + 1 + end
            if count >= 2:
                yield s, min(len(A), stop + 1)
        elif start is None and CONTENTS.fullmatch(title):
            end = compact_contents(A, e + 1, restarts) or _column_contents(A, e + 1, restarts)
            if end:
                yield s, end
        elif start is None and PARALLEL_CONTENTS.fullmatch(title):
            label = "Artículo" if title.casefold().endswith("ndice") else "Article"
            end = compact_contents(A, e + 1, restarts, label) or parallel_list(A, e + 1)
            if end:
                yield s, end
        elif INDEX_TITLE.fullmatch(title):
            if start is None:
                start = s
            seen = False
        elif start is not None:
            m = HEAD.match(ln)
            single = SINGLE.match(ln)
            if seen and (single or m and number(m.group(2)) == 1):
                yield start, s
                start = None
            elif m or single:
                seen = True
    if start is not None:
        yield start, len(A)


_LEFT_HEAD = re.compile(rb"(?m)^ +Article +([0-9]{1,4}) {16,}\S")
_RIGHT_HEAD = re.compile(rb"(?m)\S {16,}Article +([0-9]{1,4}) *\r?$")


_REVERSE_OPEN = re.compile(rb"(?m)^ {16,}Article +([0-9]{1,4}) *\r?\n {16,}1\. +\S")
_FORWARD_OPEN = re.compile(rb"\S {16,}Article +([0-9]{1,4}) *\r?\n[^\r\n]*? {16,}1\. +\S")
_LEFT_CONT = re.compile(rb" *Article +([0-9]{1,4}) {16,}\S[^\r\n]*\r?\n[^\r\n]*? {12,}2\. +\S")
_COLUMN_CLOSE = re.compile(rb"(?m)^ {16,}Article +([0-9]{1,4}) {12,}IN WITNESS\b")


def _interleaved(A, s, e, n):
    # A lower heading beside prose, followed by two consecutive higher
    # headings beside the opposite column. Do not infer a reading order
    # from the flattened lines or treat one aligned citation as a column.
    if not n or A.find(b"                Article ", s, e) < 0:
        return False
    # A lone competing head needs a second signal: the first numbered
    # paragraph below the display or a parallel closing formula.
    if any(0 < int(m[1]) < n for m in _REVERSE_OPEN.finditer(A, s, e)):
        return True
    for pattern in (_FORWARD_OPEN, _COLUMN_CLOSE):
        if any(int(m[1]) > n for m in pattern.finditer(A, s, e)):
            return True
    left = next((m for m in _LEFT_HEAD.finditer(A, s, e) if 0 < int(m[1]) < n), None)
    if left is None:
        return False
    expected = n + 1
    for m in _RIGHT_HEAD.finditer(A, left.end(), e):
        if int(m[1]) == expected:
            if expected == n + 2:
                return True
            expected += 1
    return False


# Confirm an independent series by matching every entry of its index to
# a second, consecutive run. Exclude paragraph citations like Regla 2.4).
_RULE_LINE = re.compile(r"(?m)^[ \t]*((Rule|Regla|R[èe~&bfikd]?gle)[ \t]+([1-9][0-9]{0,3}))"
                        r"(\.)?(?=[ \t]|\r?$)")
_STATEMENTS = re.compile(r"(?m)^[ \t]*(?:AGREED STATEMENTS BY|D[ÉEt]CLARATIONS COMMUNES DE|"
                         r"DECLARACIONES CONCERTADAS POR)\b")


def _indexed_rules(A, start, end, run, first):
    text = A[start:end].decode('utf-8', 'replace')
    closing = _STATEMENTS.search(text)
    if not closing:
        return
    heads = list(_RULE_LINE.finditer(text, 0, closing.start()))
    count = len(heads) // 2
    if count < 2 or [int(m[3]) for m in heads] != list(range(1, count + 1)) * 2:
        return
    def family(m):
        return m[2] if m[2] in ('Rule', 'Regla') else 'Règle'
    if any(family(m) != family(heads[0]) for m in heads):
        return
    body = heads[count:]
    if any(not m[4] and not re.match(r'[ \t]*\r?\n', text[m.end():m.end()+256]) for m in body):
        return
    # Convert character positions to layer bytes once, never normalising labels.
    if text.encode() != A[start:end]:
        return
    pos, prev = start, 0
    pieces = []
    for i, m in enumerate(body + [closing]):
        nxt = pos + len(text[prev:m.start()].encode())
        if not i:
            pieces.append(['unparsed', start, nxt, 'annex', run])
        else:
            pieces.append(['provision', pos, nxt, (body[i-1][1], i, run, first+i-1, False, 0), run])
        pos, prev = nxt, m.start()
    pieces.append(['unparsed', pos, end, 'annex', run])
    return pieces


def plan(A, pm):
    """Leaf pieces of the text in byte order, each [kind, s, e, info, run]:
    running    readable publication matter at a page edge;
    furniture  a run of pages whose text layer holds only running heads and page numbers (info: pages);
    provision  an article heading line to the next break, or the top of a later page of the same
               language stream that continues it (info: (label, n, run, heading index, repaired, numbers skipped before it));
    note       front matter: text before the first heading of a run that starts at article 1, and the
               depositary's document information sheet on page 1 (info: "publisher_sheet"), always a
               piece of its own;
    unparsed   other text: after pages without text, or from an annex, schedule or protocol line,
               to the next heading of the same stream.
    run: the article run (division) the piece belongs to (0: directly under the instrument)."""
    img = {a for p, a, z in pm if textless(A[a:z])}
    starts = [a for _, a, _ in pm]
    ends = {a: z for _, a, z in pm}
    def pidx(s):
        return max(0, bisect.bisect_right(starts, s) - 1) if starts else 0
    PL = [None if a in img else (lang(A[a:z].decode("utf-8", "replace"))
                                 or plate_lang(A[a:z].decode("utf-8", "replace"))) for _, a, z in pm]
    PL0 = list(PL)    # the language of each page by itself (None when undecided)
    last = None
    for i, v in enumerate(PL):
        last = PL[i] = v or last
    nxt = None
    for i in range(len(PL) - 1, -1, -1):
        nxt = PL[i] = PL[i] or nxt
    HL = [s for s, e, ln in lines(A) if heading_like(ln)]
    def upto(s):
        # the window of a heading ends at its page end, WINDOW bytes on, or the next heading line
        i = pidx(s)
        z = min(ends.get(starts[i], len(A)) if starts else len(A), s + WINDOW)
        j = bisect.bisect_right(HL, s)
        return min(z, HL[j]) if j < len(HL) else z
    def stream(s, z=None):
        i = pidx(s)
        if z is None:
            z = upto(s)
        return lang(A[s:z].decode("utf-8", "replace")) or (PL[i] if PL else None)
    restarts = set()
    indexes = list(article_indexes(A, restarts))
    def in_index(s):
        return any(a <= s < z for a, z in indexes)
    def skip(s):
        return (bool(starts) and starts[pidx(s)] in img) or in_index(s)
    def sure(s):
        z = upto(s)
        return lang(A[s:z].decode("utf-8", "replace")) is not None
    H = headings(A, skip, stream, detail=True, sure=sure, restarts=restarts, indexes=indexes)
    # the items of a declared list of articles, where no article heading lies in the list
    ends_of_lists = []
    for h in H:
        if h[4].get("declared") and h[2] == h[4]["declared"]:
            cut_ = A.find(b"\n\n", h[0])
            ends_of_lists.append(len(A) if cut_ < 0 else cut_ + 1)
    H.sort(key=lambda h: h[0])
    hs = [h[0] for h in H]
    hstream = [stream(h[0]) for h in H]
    cut = {0: ("page", None)}
    for p, a, z in pm:
        if a in img:
            cut[a] = ("furniture", [p])
            cut.setdefault(z, ("page", None))
        else:
            cut.setdefault(a, ("page", None))
    pv = ""
    rule_starts = set()
    for s, e, ln in lines(A):
        prev_ln, pv = pv, ln
        if prev_ln.strip() and (RUNNING.match(prev_ln) or FM.PAGE_NO.fullmatch(prev_ln) or _RUN_OCR.match(prev_ln)):
            prev_ln = ""
        if not skip(s) and (BREAK.match(ln) or _RU_ANNEX.fullmatch(ln) or (
                _RULE_TITLE.fullmatch(ln) and _RULE_INDEX.match(A[e:e+256].decode("utf-8", "replace")))):
            if _RULE_TITLE.fullmatch(ln):
                rule_starts.add(s)
            cut[s] = ("break", None)
        elif not skip(s) and CLOSING.match(ln):
            cut[s] = ("closing", None)
        elif not skip(s) and (DIVHEAD.match(ln) or _RU_DIV.match(ln) or _OCR_DIV.match(ln)) and (not prev_ln.strip() or s in ends):
            if cut.get(s, ("page",))[0] == "page":
                cut[s] = ("division", None)
        elif (not skip(s) and _DIV_LOOSE.fullmatch(ln) and len(ln.strip()) <= 125 and _div_case(ln)
              and (not prev_ln.strip() or s in ends)
              and _div_before_head(A, e, hs) and not _two_column_at(A, s)):
            if cut.get(s, ("page",))[0] == "page":
                cut[s] = ("division", None)
    for z in ends_of_lists:
        if z < len(A) and cut.get(z, ("page",))[0] == "page":
            cut[z] = ("list_end", None)
    for a, z in indexes:
        cut[a] = ("index", None)
        cut.setdefault(z, ("page", None))
    for i, st in enumerate(hs):
        cut[st] = ("provision", i)
    sheet_end = None
    if cover_sheet(A, pm) and pm[0][1] not in img and cut.get(pm[0][1], ("page",))[0] == "page":
        cut[pm[0][1]] = ("sheet", None)
        sheet_end = pm[0][2]
    ks = sorted(k for k in cut if k < len(A)) + [len(A)]
    res, open_, runof, cur, pend = [], {}, {}, None, {}
    why = {}    # stream -> why its article run was closed (the reason code of a loose piece after it)
    def after(k, c):
        for j in range(bisect.bisect_left(hs, k), len(hs)):
            if hstream[j] == c and H[j][3] is not None:
                return j
        return None
    def loose(kind0, k, c):
        j = after(k, c)
        # An explicit singleton can follow a separate instrument, not just front matter.
        if (j is not None and H[j][3] is not None and H[j][2] == 1 and not H[j][4].get("single")
                and (kind0 == "page" and k in (0, sheet_end) or not open_.get(c) and c not in runof)):
            return "note", H[j][3]
        return "unparsed", runof.get(c, 0)
    for i, k in enumerate(ks[:-1]):
        kind, info = cut[k]
        e = ks[i + 1]
        if kind == "furniture":
            if res and res[-1][0] == "furniture" and res[-1][2] == k:
                res[-1][2] = e
                res[-1][3] = res[-1][3] + info
            else:
                res.append(["furniture", k, e, info, runof.get(cur, 0)])
            # a page without text may have carried any of the streams: none goes on past it
            for o in list(open_):
                open_[o] = None
                why[o] = "after_unread"
            continue
        if kind == "sheet":
            res.append(["note", k, e, "publisher_sheet", 0])
            continue
        if kind == "index" or in_index(k):
            open_.clear()
            pend.clear()
            cur = None
            res.append(["note", k, e, None, 0])
            continue
        if kind == "provision" and H[info][3] is None:
            # a heading whose language stream is not settled: nothing is bound until the next heading
            res.append(["unparsed", k, e, "stream_unresolved", runof.get(cur, 0)])
            for o in list(open_):
                open_[o] = None
                why[o] = "stream_unresolved"
            pend.clear()
            continue
        if kind == "provision":
            h = H[info]
            cur = hstream[info]
            pend.pop(cur, None)
            open_[cur] = info
            runof[cur] = h[3]
            res.append(["provision", k, e, (h[1], h[2], h[3], info, h[4]["repaired"], h[4]["skipped"])
                        + ((h[4]["declared"],) if h[4].get("declared") else ()), h[3]])
            continue
        if kind == "closing":
            # the testimonium ends the article run of its own language text only; the place, date and
            # signatures after it, on this page and on later pages of that text, stay unparsed
            c = stream(k, ends.get(starts[pidx(k)]) if starts else None)
            c = c if c in open_ or c in runof else cur
            was = open_.get(c) is not None
            open_[c] = None
            why[c] = "closing"
            pend.pop(c, None)
            cur = c
            if was or res and res[-1][0] == "unparsed" and res[-1][3] == "closing":
                res.append(["unparsed", k, e, "closing", runof.get(c, 0)])
            else:
                kd, r = loose("break", k, c)
                res.append([kd, k, e, "closing" if kd == "unparsed" else None, r])
            continue
        if kind == "list_end":
            # the text after the last item of a declared list closes that list's run
            c = hstream[bisect.bisect_left(hs, k) - 1] if bisect.bisect_left(hs, k) else cur
            was = open_.get(c) is not None
            open_[c] = None
            why[c] = "after_list"
            pend.pop(c, None)
            cur = c
            if was:
                res.append(["unparsed", k, e, "after_list", runof.get(c, 0)])
                continue
            kind = "page" if k in ends else kind
            if kind != "page":
                res[-1][2] = e
                continue
        if kind == "division":
            c = stream(k, ends.get(starts[pidx(k)]) if starts else None)
            c = c if c in open_ else cur
            if open_.get(c) is not None:
                # a division heading inside an article run ends the open article; the next article
                # heading of the same stream goes on with the run
                open_[c] = None
                why[c] = "division_text"
                pend.pop(c, None)
                cur = c
                res.append(["heading", k, e, None, runof.get(c, 0)])
                continue
            if k not in ends and res:
                res[-1][2] = e      # outside an open article (front matter, annex): ordinary text
                continue
        if kind == "break":
            c = stream(k, ends.get(starts[pidx(k)]) if starts else None)
            c = c if c in open_ or c in runof else cur
            was = open_.get(c) is not None
            open_[c] = None
            why[c] = "annex"
            cur = c
            # the parallel texts end where this one does: a break at the top of a page closes the other
            # streams now; a break inside a page lets each go on over one more page of its own
            ps = starts[pidx(k)] if starts else 0
            top_ = all(not x.strip() or RUNNING.match(x) for x in A[ps:k].decode("utf-8", "replace").split("\n"))
            for o in list(open_):
                if o != c and open_.get(o) is not None:
                    if top_:
                        open_[o] = None
                        why[o] = "annex"
                    else:
                        pend[o] = 1
            if was:
                res.append(["unparsed", k, e, "annex", runof.get(c, 0)])
            else:
                kd, r = loose("break", k, c)
                res.append([kd, k, e, "annex" if kd == "unparsed" else None, r])
            continue
        # a page start (or the start of the text)
        z = hs[bisect.bisect_left(hs, k)] if bisect.bisect_left(hs, k) < len(hs) else e
        c = stream(k, max(min(z, e), k + 1)) if k < e else cur
        pi = pidx(k)
        if starts and starts[pi] == k and PL0[pi] is None and c == cur:
            # a page of undecided language (a title page) before the article run of another language
            # text belongs to that text, not to the piece before it
            nl = next((PL0[q] for q in range(pi + 1, len(PL0)) if PL0[q] is not None), None)
            j = after(k, nl) if nl is not None and nl != cur else None
            if (j is not None and H[j][2] == 1 and nl not in runof
                    and pidx(H[j][0]) == next(q for q in range(pi + 1, len(PL0)) if PL0[q] is not None)):
                c = nl
        if res and res[-1][0] != "furniture" and k != sheet_end and (c == cur or c is None):
            res[-1][2] = e     # same stream: the page goes on with the piece before it
            continue
        cur = c if c is not None else cur
        if open_.get(cur) is not None and cur in pend:
            if pend[cur] > 0:
                pend[cur] -= 1
            else:
                open_[cur] = None
                why[cur] = "annex"
                pend.pop(cur)
        if open_.get(cur) is not None:
            j = open_[cur]
            h = H[j]
            res.append(["provision", k, e, (h[1], h[2], h[3], j, h[4]["repaired"], 0), h[3]])
        else:
            kd, r = loose("page", k, cur)
            res.append([kd, k, e, why.get(cur, "no_open_run") if kd == "unparsed" else None, r])
    # Allocate new ordinals after the article runs so later languages keep
    # their existing ordinals. Leave incomplete or ambiguous annexes explicit.
    next_run = max((r or 0 for _, _, _, _, r in res), default=0) + 1
    first = len(H)
    expanded = []
    for piece in res:
        kind, s, e, info, _ = piece
        if kind == "unparsed" and info == "annex" and s in rule_starts:
            rules = _indexed_rules(A, s, e, next_run, first)
            if rules:
                expanded.extend(rules)
                next_run += 1
                first += len(rules) - 2
                continue
        expanded.append(piece)
    res = expanded
    # Keep continuations with their heading, never a headless provision.
    uncertain = {info[3] for kind, s, e, info, _ in res
                 if kind == "provision" and _interleaved(A, s, e, info[1])}
    # An intervening left head does not end the right column. Require
    # paragraph 2 opposite it and paragraph 1 opposite its predecessor.
    for prev, cur_piece in zip(res, res[1:]):
        if prev[0] != "provision" or cur_piece[0] != "provision" or prev[3][3] not in uncertain:
            continue
        _, s, e, info, r = cur_piece
        if prev[4] != r or prev[2] != s or info[1] != prev[3][1] + 1:
            continue
        cont = _LEFT_CONT.match(A, s, e)
        if cont and int(cont[1]) == info[1] and any(
                int(m[1]) > info[1] for m in _FORWARD_OPEN.finditer(A, prev[1], s)):
            uncertain.add(info[3])
    if uncertain:
        for piece in res:
            if piece[0] == "provision" and piece[3][3] in uncertain:
                piece[0], piece[3] = "unparsed", "column_interleave"
        res = _resumed_between_columns(res, lambda j: H[j][0])
    res = _close_provisions(A, res)
    # A division in the left column can coincide with a complete
    # article label at right. Keep flagging adjacent mixed left heads
    # until the first clean display; a single aligned title is not enough.
    parallel = None
    interrupted = set()
    out = []
    for part in res:
        kind, s, e, info, run = part
        if kind == "provision" and info[3] in interrupted:
            out.append(["unparsed", s, e, "column_interleave", run])
            continue
        # A parallel display may precede even the first accepted article run.
        candidate = kind in ("note", "heading", "provision") or (
            kind == "unparsed" and info == "no_open_run")
        display = _PARALLEL_DIV.search(A, s, e) if candidate else None
        # The right label can also be a line above a left caption, split
        # from the chapter by the existing provision boundary.
        if kind == "provision" and _RIGHT_CHAPTER.search(A, max(0, s - 160), s) and _RIGHT_CAPTION.match(A, s, e):
            parallel = (s, run)
        if display:
            if display.start() > s:
                out.append([kind, s, display.start(), info, run])
            s = display.start()
        elif parallel != (s, run) or kind != "provision" or not (
                _two_column_at(A, s) or _column_line(
                    A[A.rfind(b"\n", 0, s) + 1:min(e, s + 256)].split(b"\n", 1)[0].decode("utf8", "replace"))):
            parallel = None
            out.append(part)
            continue
        if kind == "provision":
            interrupted.add(info[3])
        parallel = (e, run)
        out.append(["unparsed", s, e, "column_interleave", run])
    pieces = list(_before_label(A, _without_page_lines(A, _without_running(A, _fill_unowned(A, out), _running(A, pm)))))
    # At a stream change the indentation before a numbered label at the head
    # of a page is not front matter or a resumption of the last article.
    for i in range(len(pieces) - 2, -1, -1):
        kind, a, b, _, _ = pieces[i]
        nxt = pieces[i + 1]
        if (kind in ("provision", "unparsed", "note") and nxt[0] == "provision"
                and not SINGLE.match(nxt[3][0]) and b == nxt[1] and not A[a:b].strip(b" \t")):
            nxt[1] = a
            del pieces[i]
    return pieces


# A provision ends before a division heading of a higher level (chapter, part, title) or a bare annex
# or reservations caption that its own extent ran into. Section headings are not used: in these
# instruments "Section 1.01" is most often a unit inside an article.
_CLOSE_HEADINGS = tuple(p for p in HS.headings_for() if "SECTION" not in p and "SECCIÓN" not in p
                        and "SECÇÃO" not in p) + (
    r"(?:PARTIE|Partie|PARTE|Parte)\s+(?:[0-9]+|[IVXLCDMivxlcdm]+|PREMI[EÈ]RE|premi[eè]re)\b",)
_BARE_TRAIL = re.compile(r"[ \t]*(?:ANNEXE?|Annexe?|ANEXO|Anexo|RESERVATIONS|R[ÉE]SERVES|RESERVAS)"
                         r"(?:[ \t]+[0-9A-Z]{1,4}(?:[ \t]?bis)?)?[ \t.]*")
_LEFT = re.compile(r"[ \t]{0,19}\S")


_RIGHT_CHAPTER = re.compile(rb"(?m)^[ \t]{0,30}(?:Chapitre|Chapter) [IVXLC0-9]+\r?\n[ \t]{45,}\Z")
_RIGHT_CAPTION = re.compile(rb"ARTICLE [0-9]+[ \t]*\r?\n[ \t]{0,20}[A-Z][A-Z ]{3,36}[A-Z][ \t]{15,}\S")
_PARALLEL_DIV = re.compile((
    r"(?m)^[ \t]{0,30}(?:(?:CHAPTER|Chapter|CHAPITRE|Chapitre|CAP(?:I|Í)TULO|Cap(?:i|í)tulo)[ \t]+[IVXLC0-9]+"
    r"|(?:CHAPITRE|Chapitre)[ \t]+(?:premier|Premier|PREMIER))"
    # A short display caption may occupy the next line opposite the right label.
    r"(?:(?:[ \t]{0,16}\r?\n){1,2}[ \t]{0,22}[A-Z](?:[A-Z '.-]|\xc3[\x80-\x96\x98-\x9e]){2,36}[A-Z])?[ \t]{20,}"
    r"(?:ARTICLE|ART(?:I|Í)CULO)[ \t]+[0-9]+[ \t]*\r?(?=\n|$)"
).encode("utf8"))
_TWO_COL = re.compile(r"[ \t]{0,25}\S.*?\S[ \t]{3,}(\S)")
_RIGHT_ONLY = re.compile(r"[ \t]{38,}\S")


def _column_line(ln):
    m = _TWO_COL.match(ln)
    return (m is not None and m.start(1) >= 38) or _RIGHT_ONLY.match(ln) is not None


def _two_column_at(A, k, n=6):
    """True when at least half of the n non-blank lines before k and of the n after its line are
    two-column lines (text at column 38 or beyond)."""
    pre = [x for x in A[max(0, k - 3000):k].decode("utf-8", "replace").split("\n") if x.strip()][-n:]
    post = [x for x in A[k:k + 3000].decode("utf-8", "replace").split("\n") if x.strip()][1:1 + n]
    return (sum(map(_column_line, pre)) * 2 >= max(len(pre), 1)
            and sum(map(_column_line, post)) * 2 >= max(len(post), 1))


_MIXED = re.compile(r"[ \t]{0,39}\S[^\n]*?\S[ \t]{3,}\S")


def _mixed_below(A, z, e, n=5):
    """True when one of the n non-blank lines from z has text left of column 40 and, after a gap of
    three or more blanks, text again at column 60 or beyond (two columns on one line), or when a
    left-column line stands between two right-column lines."""
    # Test the layout across the label only if a line starts in this span.
    if not A[z:min(e, z + 2000)].strip():
        return False
    seg = A[z:z + 2000].decode("utf-8", "replace").split("\n")
    nb = [x for x in seg if x.strip()][:n]
    for ln in nb:
        m = _MIXED.match(ln)
        if m is not None and m.end() - 1 >= 60:
            return True
    ind = [len(x) - len(x.lstrip()) for x in nb]
    # a left-column line between two right-column lines: the right column goes on beside the left
    return any(ind[i - 1] >= 40 and ind[i] < 38 and ind[i + 1] >= 40 for i in range(1, len(ind) - 1))


def _cut_at(A, s, e):
    """(cut, reason) for a provision piece [s, e): reason "heading" or "trailing" or "missing_number", else (e, None)."""
    cut, why = SC.close_span(A, s, e, headings=_CLOSE_HEADINGS, trailing=())
    if why is not None:
        z = A.find(b"\n", cut)
        z = e if z < 0 or z > e else z
        while z < e and A[z:z + 1] == b"\n":
            z += 1
        ln = A[cut:z].split(b"\n")
        first = next((x for x in ln if x.strip()), b"")
        nz = A.find(b"\n", z, e)
        nxt = A[z:e if nz < 0 else nz]
        # a heading in the right column with the left column going on below it is not a heading of
        # this text (two-column layout): keep the extent
        fs = first.decode("utf-8", "replace").rstrip()
        if len(first) - len(first.lstrip()) >= 40 and z < e and _LEFT.match(nxt.decode("utf-8", "replace")):
            why = None
        elif len(first) - len(first.lstrip()) >= 40 and _mixed_below(A, z, e):
            # right-column heading with a left-column line beside the lines under it
            why = None
        elif _two_column_at(A, cut):
            # two text columns side by side: a heading line belongs to either column, keep the extent
            why = None
        elif not (DIVHEAD.match(fs) or _RU_DIV.match(fs) or _OCR_DIV.match(fs)):
            # only an upper-case display heading or a bare "Chapter n" line closes the extent
            why = None
        else:
            return cut, "heading"
    prev = []
    L = list(lines(A[s:e]))
    for i, (a, z, ln) in enumerate(L):
        # The display word alone gives no address. Require separation and a caption,
        # not a wrapped reference with a number on the following line.
        if (a and re.fullmatch(r"[ \t]{6,}(?:Article|ARTICLE|Artículo|ARTÍCULO)[ \t]*", ln)
                and i + 2 < len(L) and not L[i + 1][2].strip()
                and _BARE_TRAIL.fullmatch(L[i + 2][2]) and not _two_column_at(A, s + a)):
            return s + a, "missing_number"
        if a and _BARE_TRAIL.fullmatch(ln) and ln.strip() and _caption_here(prev, L[i + 1:]):
            k = s + a
            while k > s and A[k - 1:k] == b"\n" and A[k - 2:k - 1] == b"\n":
                k -= 1
            return k, "trailing"
        if ln.strip():
            prev.append(ln)
    return e, None


_SENT_END = re.compile(r"[.;:)\]»”\"]\s*$")
_LABEL_LINE = re.compile(r"[ \t]*(?:ART|Art|ARTÍ|Artí)\S*[ \t]*[0-9IVXLC]")
_PAGE_HEAD = re.compile(r"[ \t]*(?:page|Page|PAGE|p\.)(?:[ \t]*[0-9A-Za-z]{1,4})?[ \t]*$")


def _caption_here(prev, after):
    """A bare annex or reservations line is a caption of its own only after body text that ended a sentence,
    and not when a page head ("page 2") follows it."""
    if len(prev) < 2 or not _SENT_END.search(prev[-1]) or _LABEL_LINE.match(prev[-1]):
        # right after the label the line is the title of the article; after an unfinished line it goes on
        return False
    nxt = next((x for _, _, x in after if x.strip()), "")
    return not _PAGE_HEAD.match(nxt)


def _close_provisions(A, res):
    """Split a provision piece at the first division heading or bare annex caption inside it; the rest
    of that piece and the later pieces of the same article become a heading piece or unparsed text."""
    out, closed = [], {}
    for piece in res:
        kind, s, e, info, r = piece
        if kind != "provision":
            out.append(piece)
            continue
        j = info[3]
        if j in closed:
            out.append(["unparsed", s, e, closed[j], r])
            continue
        cut, why = _cut_at(A, s, e)
        if why is None or cut <= s:
            out.append(piece)
            continue
        out.append([kind, s, cut, info, r])
        if why == "heading":
            out.append(["heading", cut, e, None, r])
            closed[j] = "division_text"
        else:
            closed[j] = "annex" if why == "trailing" else why
            out.append(["unparsed", cut, e, closed[j], r])
    return out


def _fill_unowned(A, res):
    """Self-check: every byte of the text is in exactly one piece; a byte in none is marked unparsed."""
    gaps = SC.unowned(0, len(A), [(p[1], p[2]) for p in res])
    if not gaps:
        return res
    res = res + [["unparsed", a, b, "unowned", 0] for a, b in gaps]
    return sorted(res, key=lambda p: p[1])


def _resumed_between_columns(res, head_at):
    """A page resumed without its own heading, with interleaved columns on both
    sides, has no reliable owner: mark it as interleaved too."""
    marks = [i for i in range(1, len(res) - 1)
             if res[i][0] == "provision" and head_at(res[i][3][3]) != res[i][1]
             and all(res[q][0] == "unparsed" and res[q][3] == "column_interleave" for q in (i - 1, i + 1))]
    for i in marks:
        res[i][0], res[i][3] = "unparsed", "column_interleave"
    return res
TOO_LARGE = 300 * 1024 * 1024
HOLDING = "/data/lint/intl/corpora/un-treaties"
# a read-only copy elsewhere may be named by GLC_UN_CORPUS (same files, same output; the recorded holding stays)
READ_ROOT = os.environ.get("GLC_UN_CORPUS", HOLDING)


PARENT_KEYS = ("url", "source_sha256", "sha256", "pdf_page_from", "pdf_page_to", "printed_page_from",
               "printed_page_to", "pages", "authentic_language_section_source_pages",
               "authentication_source_pages", "protocol_section_source_pages", "parent_document",
               "following_cover_page", "following_registration", "following_boundary", "terminal_boundary")


def utc_instant(v):
    """The held retrieval instant in one UTC spelling (YYYY-MM-DDTHH:MM:SS[.ffffff]Z), or None
    when nothing is held or the value has no explicit offset (a local time is not an instant)."""
    import datetime as dt
    if v in (None, "", "None"):
        return None
    t = str(v).strip()
    try:
        d = dt.datetime.fromisoformat(t[:-1] + "+00:00" if t.endswith(("Z", "z")) else t)
    except ValueError:
        return None
    if d.tzinfo is None or d.utcoffset() is None:
        return None
    d = d.astimezone(dt.timezone.utc).replace(tzinfo=None)
    return d.isoformat(timespec="microseconds" if d.microsecond else "seconds") + "Z"


def calendar_day(v):
    """The held value when it is a real calendar day (YYYY-MM-DD), else None."""
    import datetime as dt
    if not isinstance(v, str) or not v.isascii() or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
        return None
    try:
        dt.date.fromisoformat(v)
    except ValueError:
        return None
    return v


def _source(out, rec, data, add):
    """source + acquisition rows of one held file; the acquisition is bound to this path and
    retrieval, not to the bytes alone (two paths with the same bytes keep two acquisitions)."""
    h = sha(data)
    if h not in out.setdefault("_blobs", {}):
        out["_blobs"][h] = data
        add("source", dict(source_sha256=h, bytes=len(data)))
    ds = rec.get("document_source") or {}
    when = ds.get("retrieved_date_utc")
    at = utc_instant(ds.get("retrieved_at_utc"))
    # FLAG-20191: the receipt key carries the revision kind and the normalised UTC instant when
    # one is held; a day-only receipt is keyed as pending on that day (no instant is invented)
    rev = ["retrieved_at", at] if at else ["pending_day", when or ""]
    aid = "acq:" + sha(("|".join([h, rec["path"], ds.get("url") or ""] + rev)).encode())[:16]
    acq = dict(acquisition_id=aid, source_sha256=h, media_type="application/pdf", holding=HOLDING,
               path=rec["path"], robots_state="not_recorded", licence=LICENCE, authority="official_copy",
               retrieved_from=ds.get("url") or rec.get("official_url"))
    ext = {}
    if when:
        ext["retrieved_date"] = when   # a calendar day, not a UTC instant: kept apart
    held_at = ds.get("retrieved_at_utc")
    if at:
        # a held UTC instant only, never synthesised from a day; written in one UTC spelling
        # (Z), the held string kept beside it
        acq["retrieved_at"] = at
        ext["retrieved_at_as_held"] = str(held_at)
        if ds.get("retrieval_basis"):
            ext["retrieval_basis"] = ds["retrieval_basis"]   # e.g. the time is that of a later re-fetch
    elif held_at not in (None, ""):
        ext["retrieved_at_as_held"] = str(held_at)   # not a readable UTC instant: kept, not keyed
    elif calendar_day(when):
        # only the day of the fetch was recorded: stated as a day, with its precision, never as a time
        acq["retrieved_on"], acq["retrieved_precision"] = when, "day"
    # FLAG-20161: a file cut from a parent volume keeps the parent's witness (digest, address, page
    # bounds, section map) as linked provenance; the parent digest is not this file's digest
    pw = {k: ds[k] for k in PARENT_KEYS if ds.get(k) not in (None, "", "None")}
    if pw:
        ext["parent_witness"] = pw
    if ext:
        acq["ext"] = ext
    add("acquisition", acq)
    return h, aid


# A numbered series masthead, volume identifier or registration imprint is
# recognisable even on a short extract. Accept the held variants of «Recueil
# des Traités» but not text quoting the series in a footnote. The shared
# detector, not the imprint expressions, determines physical page edges.
_REGISTRATION = r"N(?:[o0°*.\-'’\",;]+)? *\d{1,6}[.,]?"
# The text layer often substitutes an accent glyph, breaks the final
# syllable or joins the two years with a dash. Keep the entire line anchored.
_DASH = r"(?: *[—–一-]{1,2} *| )"
_FRENCH = (r"Nations (?:Un[il]?es|linies)" + _DASH
           + r"Recu\w{1,5} des Tra[il][tldm][\w~'&’.,:!/()]{0,4}(?: s)?\.?")
_FOLIO = r"\.?\d{1,4}(?:-\d{1,4})?\.?"
_SERIES = (r"(?:United Nations|League of Nations)" + _DASH + r"Treaty\.? Series[.,]?")
_IMPRINT = re.compile(
    r"(?:(?:" + _FOLIO + r" +)?(?:" + _SERIES + r"(?: .{1,4} " + _FRENCH + r")?"
    r"|" + _FRENCH + r")(?: +" + _FOLIO + r")?"
    # Volume and registration number. A broken separator in this print
    # series may leave the registration prefix joined to the number.
    r"|Vol(?:u[mn]e|[.,]?) *\d+(?:[,.’]? *[I1A]* *[‑–.-] *\d+[a-z]?|(?:[,.’] *| +)[I1A] *\d{4,6})(?: +\d{1,4})?"
    r"|" + _REGISTRATION + r")", re.I)


# Evidence for degraded registration numbers comes only from intact
# imprints on other pages, never from another candidate in a schedule.
_FAINT = re.compile(r'(?:N(?: [*o]|[ae]|o\. \.|o\.?) *([0-9S]{2,6})|'
                    r'Treaty Series (?:19|20)\d\d|Volume \d{1,2} \d{2}, [1I]-\d{4,6})')


def _supported_tip(text, anchors):
    m = _FAINT.fullmatch(text)
    if not m:
        return False
    if m[1]:
        return any(re.fullmatch(_REGISTRATION, t, re.I)
                   and re.fullmatch(m[1].replace('S', '[358]'), re.sub(r'\D', '', t))
                   for t in anchors)
    if text.startswith('Volume'):
        return any(t.replace(' ', '') == text.replace(' ', '') for t in anchors)
    return any('Treaty Series' in t or re.search(_FRENCH, t, re.I) for t in anchors)


def _running(A, pm):
    def protect(t):
        text = ' '.join(t.split())
        return not (_IMPRINT.fullmatch(text) or _FAINT.fullmatch(text))

    if not pm:
        return []
    # Keep original line starts (including indentation), with the same
    # non-blank line indexing and stripped strings as the PDF family.
    L = [(s, e, t.strip()) for s, e, t in lines(A) if t.strip()]
    ends = [e for _, _, e in pm]
    page_of = lambda i: bisect.bisect_right(ends, L[i][0])
    indexes = FM.running_furniture([t for _, _, t in L], page_of, is_label=protect,
                                   max_len=180, min_pages=1, edge=1)
    tips = {i: ' '.join(L[i][2].split()) for i in indexes}
    clean = {i for i, t in tips.items() if _IMPRINT.fullmatch(t)}
    for i in indexes - clean:
        if not _supported_tip(tips[i], (tips[j] for j in clean if page_of(i) != page_of(j))):
            indexes.remove(i)
    # Use the PDF family classifier for folios only. Other repeated text
    # in treaty schedules is often a table cell or a parallel article title.
    # Do not accept isolated plain numbers at page tips: require at least
    # three distinct candidates and a displayed (indented) number.
    if any(FM.PAGE_NO.fullmatch(t) for _, _, t in L):
        folios = {i for i in PDF.furniture_lines(L, pm) if FM.PAGE_NO.fullmatch(L[i][2])}
        plain = {L[i][2] for i in folios if L[i][2].isdecimal()}
        for i in folios:
            s, e, t = L[i]
            # Only the outermost nonblank line here. Interior references
            # (e.g. "Annexe / page 2 / ...") stay in the enclosing article.
            if i and i + 1 < len(L) and page_of(i - 1) == page_of(i + 1):
                continue
            if not t.isdecimal() or (len(plain) >= PDF.RUN_HEAD_PAGES and A[s:e].startswith(b' ' * 8)):
                indexes.add(i)
    cuts = []
    for i in sorted(indexes):
        s, e, _ = L[i]
        _, a, b = pm[page_of(i)]
        # The raised mark in the registration footer sometimes extracts on its own line.
        if re.fullmatch(_REGISTRATION, L[i][2].strip(), re.I):
            j = i - 1
            if j >= 0 and L[j][0] >= a:
                pos, end, mark = L[j]
                above = (mark == '0' and A[s:e].startswith(b'    ')
                         and A[s:e].lstrip().startswith(b'N ')
                         and A[pos:end].find(b'0') == A[s:e].find(b'N') + 1)
                if above or mark in ('°', 'o', 'O'):
                    s = pos
        e = min(e + 1, b)
        # Retain blank lines between the imprint and its content, including
        # leading page whitespace, without making a blank continuation.
        if not A[max(a, s-256):s].strip() and not A[a:s].strip():
            s = a
        if not A[e:min(b, e+256)].strip() and not A[e:b].strip():
            e = b
        else:
            while e < b and A[e:e + 1] == b'\n':
                e += 1
        cuts.append((s, e))
    return cuts


_ANNEX_PAGE = re.compile(rb"^\s*(?:annex|annexe|anexo|anexe|appendix|appendice)\b", re.I)   # "Annex 7" / "page 2"


def _page_cuts(A):
    """The page numbers and running heads the page model left in the text (common/page_furniture.py:
    whole lines, evidence from the whole text layer), each with its indentation and newline."""
    cuts = []
    for s, e, _role in PFN.spans(A):
        if _role not in ("folio", "running_head"):
            continue
        ls = A.rfind(b"\n", 0, s) + 1
        if _ANNEX_PAGE.match(A[A.rfind(b"\n", 0, max(0, ls - 1)) + 1:max(0, ls - 1)]):
            continue          # "Annexe" / "page 2": a reference inside the article, as in _running
        le = A.find(b"\n", e)
        cuts.append((ls, len(A) if le < 0 else le + 1))
    return cuts


def _without_page_lines(A, pieces):
    """Inside an article only: those lines become running pieces of the same article group. Other pieces
    are left whole (a cut there would make a paragraph or a note two nodes)."""
    cuts = None
    for piece in pieces:
        if piece[0] != "provision":
            yield piece
            continue
        if cuts is None:
            cuts = _page_cuts(A)
        yield from _without_running(A, [piece], cuts)


def _without_running(A, pieces, cuts):
    """Partition in situ, preserving the article group of every continuation.

    An unread page already has a furniture node and a not-read row of its
    own. Never split that pair or conflate it with a readable imprint.
    """
    ends = [e for _, e in cuts]
    for piece in pieces:
        kind, s, e, info, r = piece
        if kind == 'furniture':
            yield piece
            continue
        i = bisect.bisect_right(ends, s)
        while i < len(cuts) and cuts[i][0] < e:
            a, b = cuts[i]
            a, b = max(a, s), min(b, e)
            if A[s:a].strip():
                yield [kind, s, a, info, r]
            else:
                a = s
            if not A[b:min(e, b+256)].strip() and not A[b:e].strip():
                b = e
            yield ['running', a, b, None, r]
            s = b
            i += 1
        if s < e:
            yield [kind, s, e, info, r]


# Some print layouts put the display title *above* its article or chapter
# number. The number already closes the article, but these lines precede it.
_ORDINAL_PART = re.compile(r"[A-ZÀ-Ž]+ +(?:PARTIE|PART|PARTE|TEIL)")


def _display_tail(A, s, e, previous):
    """Return a conservative split before a display caption, or e.

    previous is the preceding piece of this same article, separated only by
    running matter. Never consume a first label or lift an unfinished clause.
    """
    cut = e
    z = e
    for count in range(5):
        while z > s and A[z-1:z].isspace():
            z -= 1
        if z == s:
            if previous is None:
                return e
            a, b = previous
            prev = A[max(a, b - 1500):b].decode('utf-8', 'replace').rstrip().split('\n')[-1]
            break
        a = A.rfind(b'\n', s, z) + 1
        if a <= s:
            if previous is None and cut == e:
                return e
            a = s
        line = A[a:z].decode('utf-8')
        t = line.strip()
        words = ' '.join(t.split())
        if ((a == s and previous is None) or len(line) - len(t) < (1 if len(t.split()) >= 3 else 4)
                or len(t) > 125 or not t.isupper()
                or sum(map(str.isalpha, t)) < 6 or t[-1] in '.:,;!?'
                or t[0].isdigit() or heading_like(line) or _IMPRINT.fullmatch(words)
                or (re.search(r'\s{4,}', t) and not _ORDINAL_PART.fullmatch(words))):
            prev = line
            break
        cut = z = a
    else:
        return e
    if cut < e and A[cut:cut+40] == b" " * 40 and _mixed_below(A, cut, e):
        return e
    if cut == e or not prev.endswith(('.', '!', '?')) or heading_like(prev) or _two_column_at(A, cut):
        return e
    return cut


_DIV_CAPTION = re.compile(r"(?:" + _DIVW.title() + "|" + _DIVW +
                          r")[ \t]+(?:[IVXLC]{1,7}|[0-9]{1,3})\.?[ \t]{2,}(.{4,120})")


def _division_tail(A, s, e):
    z = e
    while z > s and A[z-1:z].isspace():
        z -= 1
    a = A.rfind(b'\n', s, z) + 1
    if a < s or z - a > 500:
        return e
    m = _DIV_CAPTION.fullmatch(A[a:z].decode('utf8').strip())
    return a if m and m[1].isupper() and not _two_column_at(A, a) else e


def _before_label(A, pieces):
    pieces = list(pieces)
    prior = None
    for i, piece in enumerate(pieces):
        kind, s, e, info, r = piece
        if kind != 'provision' and not (kind == 'note' and info != 'publisher_sheet'):
            if kind != 'running':
                prior = None
            yield piece
            continue
        j = i + 1
        while j < len(pieces) and pieces[j][0] == 'running':
            j += 1
        nxt = pieces[j] if j < len(pieces) else None
        if nxt and (nxt[0] == 'heading' or (nxt[0] == 'provision' and (kind == 'note' or nxt[3][3] != info[3]))):
            cut = _division_tail(A, s, e)
            if kind == 'provision' and cut == e:
                previous = prior[1:3] if prior and prior[3][3] == info[3] else None
                cut = _display_tail(A, s, e, previous)
            if cut < e:
                if A[s:cut].strip():
                    yield [kind, s, cut, info, r]
                else:
                    cut = s
                yield ['heading', cut, e, None, r]
                prior = None
                continue
        prior = piece if kind == 'provision' else None
        yield piece


def emit(out, rec, data, keys, run, ex=None, err=None):
    """Append the rows of one PDF to out (dict table -> rows; out["_blobs"] sha -> bytes).
    rec: metadata row with path (corpus_path). ex: extract.split() result (computed when None).
    Returns (tree_id or None, stat)."""
    add = lambda t, r: out.setdefault(t, []).append(r)
    h, aid = _source(out, rec, data, add)
    stat = dict(nodes=0, provisions=0, unparsed=0, references=0, stated=None, unread_pages=0)
    if len(data) > TOO_LARGE:
        add("notread", dict(document=h, reason="too_large", ext={"bytes": len(data)}))
        stat["notread"] = "too_large"
        return None, stat
    if err is not None:
        add("notread", dict(document=h, reason="layout_unrecognised", ext={"extract_error": err[:200]}))
        stat["notread"] = "extract_error"
        return None, stat
    if ex is None:
        try:
            ex = X.extract(os.path.join(READ_ROOT, rec["path"]))
        except X.ExtractError as e:
            add("notread", dict(document=h, reason="layout_unrecognised", ext={"extract_error": str(e)[:200]}))
            stat["notread"] = "extract_error"
            return None, stat
    A, pm = ex["text"], ex["page_map"]
    stat.update(pages=ex["pages"], blank_pages=len(ex["blank"]), replaced=ex["replaced"],
                stream_sha256=ex["raw_sha256"])
    stat["stated"], stat["stated_basis"] = stated_count(A)
    if stat["stated"] is None:
        n, why = printed_sequence(A)
        stat["stated"], stat["stated_basis"] = (n, why) if n is not None else (None, None)
        if n is None:
            stat["stated_none"] = why
    if not A.strip():
        add("notread", dict(document=h, reason="no_text_layer", ext={"pages": ex["pages"]}))
        stat["notread"] = "no_text_layer"
        return None, stat
    th = sha(A)
    out["_blobs"][th] = A
    add("text", dict(text_sha256=th, acquisition=aid, source_sha256=h, extractor=X.EXTRACTOR,
                     offset_unit="utf8-bytes", method="text_layer", page_map=pm,
                     ext={"stream_sha256": ex["raw_sha256"], "pages": ex["pages"],
                          "stream_pages": ex["stream_pages"], "blank_pages": ex["blank"],
                          "replacement_chars": ex["replaced"]}))
    for p in ex["blank"]:
        add("notread", dict(document=h, reason="no_text_layer", ext={"page": p}))
    ids = rec.get("identifiers") or {}
    work, expr = work_of(rec["id"]), ids.get("registered_on") or "printed"
    rend = "r:" + sha((work + "|" + expr + "|" + th).encode())[:24]
    add("rendition", dict(rendition_id=rend, work=work, expression=expr, text=th,
                          ext={"acquisition": aid}))
    digests = {"text": th, "parser": PARSER, "implementation": IMPL}
    tid = keys.tree_id(work, expr, rend, digests)
    tree = dict(tree_id=tid, rendition=rend, root_key=None, origin="built", first_run=run,
                build_spec={"expression": expr, "digests": digests})
    add("tree", tree)
    nodes, seen_pk = [], {}
    rk = keys.node_key(tid, [1])
    tree["root_key"] = rk
    nodes.append(dict(tree_id=tid, node_key=rk, parent_key=None, ord=1, ord_source="file_order",
                      kind="instrument", segments=[[th, 0, len(A), None]], basis="file_layout",
                      state_printed="text", quality="print_derived", ext={"page": page_span(pm, 0, len(A))}))
    P = plan(A, pm)
    # one node per article heading: the heading piece and its continuations on later pages of the same
    # language stream are the segments of that node, in byte order; every other piece is its own node
    groups, order = {}, []
    for kind, s, e, info, r in P:
        g = ("p", info[3]) if kind == "provision" else ("x", s)
        if g not in groups:
            groups[g] = [kind, [], info, r]
            order.append(g)
        groups[g][1].append([s, e])
    def merged(pcs):
        out_ = []
        for s, e in sorted(pcs):
            if out_ and out_[-1][1] == s:
                out_[-1][1] = e
            else:
                out_.append([s, e])
        return out_
    runpieces = {}
    for g in order:
        if groups[g][3] > 0:
            runpieces.setdefault(groups[g][3], []).extend(groups[g][1])
    top, div = 0, {}
    for g in order:
        kind, pcs, info, r = groups[g]
        pcs = merged(pcs)
        if r > 0:
            if r not in div:   # each article run (one language text) is a division of its own pieces
                top += 1
                dk = keys.node_key(tid, [1, top])
                div[r] = [dk, 0, [1, top]]
                dseg = merged(runpieces[r])
                nodes.append(dict(tree_id=tid, node_key=dk, parent_key=rk, ord=top, ord_source="file_order",
                                  kind="division", segments=[[th, s, e, None] for s, e in dseg], basis="rule",
                                  state_printed="text", quality="print_derived", label_source="counted",
                                  ext={"page": page_span(pm, dseg[0][0], dseg[-1][1]), "article_run": r}))
            d = div[r]
            d[1] += 1
            parent, path, o = d[0], d[2] + [d[1]], d[1]
        else:
            top += 1
            parent, path, o = rk, [1, top], top
        nk = keys.node_key(tid, path)
        n = dict(tree_id=tid, node_key=nk, parent_key=parent, ord=o, ord_source="file_order", kind=kind,
                 segments=[[th, s, e, None] for s, e in pcs], basis="file_layout", state_printed="text",
                 quality="print_derived", ext={"page": page_span(pm, pcs[0][0], pcs[-1][1])})
        if len(pcs) > 1:
            n["ext"]["pages_of_segments"] = [page_span(pm, s, e) for s, e in pcs]
        if kind == "provision":
            lab, num, run_, _idx, rep, gap = info[:6]
            if len(info) > 6 and info[6]:
                # an item of a list whose number of articles the text states before it
                n["ext"]["declared_count"] = info[6]
            n.update(label_raw=lab, label_source="text", basis="rule")
            n["ext"]["number"] = num
            sfx = re.search(SFX + r"[ \t.:]*$", lab)
            if sfx:
                n["ext"]["number_suffix"] = sfx.group(0).strip(" \t.:")
            if rep:
                n["ext"]["number_repaired"] = True
            if gap:
                # numbers between the previous heading of the run and this one were not found as headings
                n["ext"]["numbers_skipped_before"] = gap
                stat["gaps"] = stat.get("gaps", 0) + 1
            inside, first = 0, True
            for s, e in pcs:
                for a, z, ln in lines(A[s:e]):
                    if first:
                        first = False
                        continue
                    if heading_like(ln):
                        inside += 1
            # pre-emit marker screen (shared common.marker_screen): two or more line-initial provision
            # markers stepping upward inside one article are a collapse that the run did not split
            mk = collapsed_markers(A, pcs)
            if mk:
                n["ext"]["markers_inside"] = mk
            if inside or mk:
                n["quality"] = "parse_partial"
                if inside:
                    n["ext"]["heading_lines_inside"] = inside
                stat["partial"] = stat.get("partial", 0) + 1
            base = sha(("|".join([work, str(run_), lab])).encode())[:20]
            k = seen_pk.get(base, 0)
            seen_pk[base] = k + 1
            # FLAG-20158: provision keys are minted only by the resolver (compiler/IDENTITY.md); a key
            # derived from run ordinal, label and encounter order would rebind on resegmentation, so
            # the parser keeps it only as a draft hint under ext and leaves provision_key unset
            n["provision_key"] = None
            n["ext"]["key_hint"] = "draft:un-" + base + ("" if k == 0 else "-%d" % k)
            n["ext"]["stream_ordinal"] = run_
            n["ext"]["identity_pending"] = "resolver"
            stat["provisions"] += 1
        elif kind == "running":
            n.update(kind="furniture")
            n["ext"]["running"] = True
        elif kind == "furniture":
            n["quality"] = "unread"
            n["ext"]["pages"] = info
            pl = [x for a_, z_ in pcs for x in plates(A[a_:z_])]
            if pl:
                n["ext"]["language_plate"] = pl
            add("notread", dict(document=th, reason="no_text_layer", span=[th, pcs[0][0], pcs[-1][1]],
                                ext={"pages": info}))
            stat["unread_pages"] += len(info)
        elif kind == "unparsed":
            n["quality"] = "parse_partial"
            code = info if info in UNPARSED_REASONS else "unknown"
            n["ext"]["reason_code"] = code
            n["ext"]["reason"] = UNPARSED_REASONS.get(code, "text not segmented")
            stat["unparsed"] += 1
            stat["unparsed_" + code] = stat.get("unparsed_" + code, 0) + 1
        elif kind == "note":
            if info == "publisher_sheet":
                n["ext"]["publisher_sheet"] = True
            # front matter that holds article heading lines not taken (out of order or misread) is
            # marked, so that no heading is left silently inside unmarked text
            inside = sum(1 for s, e in pcs for a, z, ln in lines(A[s:e]) if heading_like(ln))
            if inside:
                n["quality"] = "parse_partial"
                n["ext"]["heading_lines_inside"] = inside
                stat["partial"] = stat.get("partial", 0) + 1
        nodes.append(n)
    # Keep explicit mixed-column spans even when no article survives the split.
    if not stat["provisions"] and not stat.get("unparsed_column_interleave"):
        # no article run: a shallow tree (tree.ext.shallow), one paragraph per page of text, and each page
        # without text of the instrument (running heads only) a furniture node with its not-read row
        nodes[1:] = []
        out["notread"] = [x for x in out.get("notread", []) if x.get("document") != th]
        for k in [k for k in stat if k.startswith("unparsed_")]:
            del stat[k]   # the shallow tree replaces every unparsed piece: no stale reason counts
        stat.update(unparsed=0, unread_pages=0, shallow=True)
        tree["ext"] = {"shallow": True, "reason": "no article heading run"}
        sheet = cover_sheet(A, pm)
        shallow = (("furniture" if textless(A[s:e]) else "paragraph", s, e, p, 0) for p, s, e in pm)
        for o, (kind, s, e, p, _) in enumerate(_without_running(A, shallow, _running(A, pm)), 1):
            n = dict(tree_id=tid, node_key=keys.node_key(tid, [1, o]), parent_key=rk, ord=o,
                     ord_source="file_order", kind="paragraph", segments=[[th, s, e, None]],
                     basis="file_layout", state_printed="text", quality="print_derived",
                     label_source="counted", ext={"page": [p, p], "shallow": True})
            if kind == "running":
                n.update(kind="furniture", ext={"page": [p, p], "running": True})
                n.pop("label_source")
            elif p == pm[0][0] and sheet and kind != "furniture":
                # the depositary's document information sheet: a note of the publisher, not a paragraph
                n.update(kind="note", ext={"page": [p, p], "publisher_sheet": True})
                n.pop("label_source")
            elif kind == "furniture":
                n.update(kind="furniture", quality="unread", ext={"page": [p, p], "pages": [p]})
                n.pop("label_source")
                if plates(A[s:e]):
                    n["ext"]["language_plate"] = plates(A[s:e])
                add("notread", dict(document=th, reason="no_text_layer", span=[th, s, e], ext={"pages": [p]}))
                stat["unread_pages"] += 1
            else:
                # a page holding heading lines that formed no article run (a lone annex article, for
                # example) is marked, so that no heading is left silently inside unmarked text
                inside = sum(1 for a, z, ln in lines(A[s:e]) if heading_like(ln))
                if inside:
                    n["quality"] = "parse_partial"
                    n["ext"]["heading_lines_inside"] = inside
                    stat["partial"] = stat.get("partial", 0) + 1
            nodes.append(n)
    stat["nodes"] = len(nodes)
    out.setdefault("node", []).extend(nodes)
    return tid, stat
