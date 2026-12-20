"""Designation grammar, copied verbatim from the lint engine (lawlint/adapters/core.py, sha256
2a6f44d8b879f9686d1b356c2ece2a8e94c0c8bc1020629b25677046ad8bda4b, lines 246-316), so the trees and
the legacy index read designations the same way. Do not edit here; re-copy and re-pin."""
import re

# ---------------------------------------------------------------- splitting a whole text
PROV_UNITS = {"art", "sec", "par", "reg", "rule", "cl"}
STRUCT_UNITS = {"part", "chap", "title", "div", "subdiv", "book", "sect-group"}
_STRUCT_WORDS = {
    "část": "part", "cast": "part", "part": "part", "partie": "part", "parte": "part", "teil": "part", "pjesa": "part",
    "hlava": "chap", "chapter": "chap", "chapitre": "chap", "capitulo": "chap", "capítulo": "chap", "kapitel": "chap",
    "kreu": "chap", "glava": "chap", "глава": "chap", "luku": "chap", "fejezet": "chap", "rozdział": "chap",
    "díl": "div", "dil": "div", "oddíl": "subdiv", "oddil": "subdiv", "pododdíl": "subdiv", "titre": "title",
    "title": "title", "título": "title", "titulo": "title", "titel": "title", "book": "book", "livre": "book",
    "libro": "book", "kniha": "book", "section": "sect-group", "abschnitt": "sect-group", "seksioni": "sect-group",
}
_PROV_WORDS = {"§": "par", "čl": "art", "článek": "art", "clanek": "art", "art": "art", "article": "art", "artikel": "art",
               "artículo": "art", "articulo": "art", "artigo": "art", "articolo": "art", "neni": "art", "nenit": "art",
               "članak": "art", "clanak": "art", "član": "art", "člen": "art", "член": "art", "статья": "art",
               "стаття": "art", "madde": "art", "pasal": "art", "άρθρο": "art", "artykuł": "art", "cikk": "art",
               "straipsnis": "art", "ماده": "art", "مادة": "art", "المادة": "art", "sec": "sec", "section": "sec",
               "s": "sec", "rule": "rule", "regulation": "reg", "reg": "reg", "paragraf": "par", "paragraph": "par",
               "příloha": "ann", "priloha": "ann", "annex": "ann", "annexe": "ann", "anexo": "ann", "schedule": "sch",
               "anlage": "ann", "shtojca": "ann", "prilog": "ann"}
AR_ORD = {w: str(i + 1) for i, ws in enumerate([
    "الأولى الأول", "الثانية الثاني", "الثالثة الثالث", "الرابعة الرابع", "الخامسة الخامس", "السادسة السادس",
    "السابعة السابع", "الثامنة الثامن", "التاسعة التاسع", "العاشرة العاشر"]) for w in ws.split()}
_AR_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")
_DESIG = re.compile(r"^\s*(?:#{1,6}\s*)?(?:\*\*)?\s*(?P<w>§|[^\W\d_]{1,14}\.?)\s{0,3}(?:(?:č|no|nr|n°|nº|núm|num|br|бр|№|رقم)\.?\s{0,2})?\(?(?P<n>\d+[a-z]{0,2}(?:[.\-]\d+[a-z]?)*"
                    r"(?:\s?(?:bis|ter|quater|quinquies|sexies))?|[IVXLCDM]{1,7}\b|první|druhá|třetí|čtvrtá|pátá|"
                    r"premier|première|1er|1re|1ère|ier|unique|único|unico|" + "|".join(sorted(AR_ORD, key=len, reverse=True)) +
                    r")(?:\b|(?=[\s):.\-]))\)?\.?(?:\*\*)?(?P<rest>.*)$", re.U | re.I)


_NUM_FIRST = re.compile(r"^\s*(?:#{1,6}\s*)?(?:\*\*)?\s*(?P<n>\d+[a-z]?)\s?\.?\s?(?P<w>§|luku|kap\.?|kapitel|kapittel|osa|"
                        r"fejezet|rész|cikk)(?=[\s.*]|$)\.?(?:\*\*)?(?P<rest>.*)$", re.U | re.I)
_NUM_FIRST_UNIT = {"§": "par", "luku": "chap", "kap": "chap", "kap.": "chap", "kapitel": "chap", "kapittel": "chap",
                   "osa": "part", "fejezet": "chap", "rész": "part", "cikk": "art"}


def classify_line(line: str):
    if any("\u0660" <= ch <= "\u06f9" for ch in line[:40]):
        line = line[:40].translate(_AR_DIGITS) + line[40:]
    m = _NUM_FIRST.match(line)  # '1 §', '2 luku', '3. cikk': the number comes first
    if m:
        return _NUM_FIRST_UNIT[m.group("w").lower()], m.group("n").lower(), m.group("rest"), "."
    m = _DESIG.match(line)
    if not m:
        return None
    w = m.group("w").rstrip(".").lower()
    u = _PROV_WORDS.get(w) or _STRUCT_WORDS.get(w)
    if not u:
        return None
    n = m.group("n").lower().replace(" ", "")
    if n in ("1er", "1re", "1ère", "ier", "premier", "première", "první"):   # 'Chapitre Ier'
        n = "1"
    n = AR_ORD.get(n, n)
    return u, n, m.group("rest"), line[m.end("n"):m.start("rest")]


_TOC_LINE = re.compile(r"(?:\.\s?){5,}\s*[\dIVXivx]*\s*$|…{2,}\s*\d*\s*$")


def starts_provision(line: str, c) -> bool:
    """A plain-text line that names a unit starts a provision only if the designation stands apart: 'Art. 8. Les lots',
    'Article 5', 'Article 5 - Objet'; not 'regulation 2 of the principal regulations' (a reference that wraps onto a
    new line) and not a contents entry with dot leaders."""
    if _TOC_LINE.search(line):
        return False
    rest, sep = (c[2] or "").strip(), c[3] if len(c) > 3 else ""
    if line.lstrip().startswith(("#", "**")) or re.search(r"[.:\-–—)]", sep or "") or not rest:
        return True
    if len(line) > 400:
        return False
    return not rest[0].islower() and len(rest) <= 80 and not re.match(r"^[,;(]", rest)



# --- front-end guard (FLAG-10158). The two functions above stay verbatim (pinned common grammar);
# the gazette front end calls starts_heading(), which adds one rule for number-first designations.
_engine_starts_provision = starts_provision


def _num_first_rest(line: str):
    if any("\u0660" <= ch <= "\u06f9" for ch in line[:40]):
        return None
    m = _NUM_FIRST.match(line)
    return m.group("rest") if m else None


def starts_heading(line: str, c) -> bool:
    """1 §, 2 luku Yleiset säännökset, 3. cikk start a unit; 1 § i lagen and 3. cikk szerint are references
    that wrapped onto a new line. For number-first matches the separator is synthetic, so the words after the unit
    decide: a lower-case word right after the unit word (no punctuation between) is a continuation."""
    rest = _num_first_rest(line)
    if rest is not None:
        if _TOC_LINE.search(line):
            return False
        r = rest.lstrip()
        if line.lstrip().startswith(("#", "**")):
            return True
        if not r:
            return True
        if r[0] in ".:-–—)(":
            return True
        if r[0].islower() or r[0] in ",;":
            return False
        return len(r) <= 80 and len(line) <= 400
    return _engine_starts_provision(line, c)


def starts_provision(line: str, c) -> bool:  # public name used by callers and regression tests
    return starts_heading(line, c)


# --- front-end guard (b1r3). The engine grammar above stays verbatim; the gazette front end adds two
# designation forms it does not read: Thai 'มาตรา ๑' (Thai digits, suffixes ทวิ/ตรี/...) and Spanish
# ordinal article words ('Artículo Décimo Primero.-', 'ARTICULO DECIMO,-').
_engine_classify_line = classify_line
_TH_DIGITS = str.maketrans("๐๑๒๓๔๕๖๗๘๙", "0123456789")
_TH_SUF = {"ทวิ": "bis", "ตรี": "ter", "จัตวา": "quater", "เบญจ": "quinquies", "ฉ": "sexies", "สัตต": "septies",
           "อัฏฐ": "octies", "นว": "novies", "ทศ": "decies"}
_TH_ART = re.compile(r"^\s*(?:#{1,6}\s*)?(?:\*\*)?\s*มาตรา\s*(?P<n>[๐-๙0-9]+(?:/[๐-๙0-9]+)?)"
                     r"(?:\s*(?P<s>" + "|".join(sorted(_TH_SUF, key=len, reverse=True)) + r"))?(?:\*\*)?"
                     r"(?=\s|$)(?P<rest>.*)$")
# Thai clause designation of secondary instruments (ประกาศ, ระเบียบ, กฎกระทรวง): 'ข้อ ๑' (W3, B1.3)
_TH_CL = re.compile(r"^\s*(?:#{1,6}\s*)?(?:\*\*)?\s*ข้อ\s*(?P<n>[๐-๙0-9]+(?:/[๐-๙0-9]+)?)"
                    r"(?:\s*(?P<s>" + "|".join(sorted(_TH_SUF, key=len, reverse=True)) + r"))?(?:\*\*)?"
                    r"(?=\s|$)(?P<rest>.*)$")
# the rest of a page catchword line ('ข้อ ๒๐ …', 'ข้อ ๒ ข้อกำหนด ...'): at most a few words, then an ellipsis
TH_CATCHWORD = re.compile(r"^[^\n]{0,60}?(?:\.\s*\.\s*\.|\u2026)\s*$")
_TH_REF_REST = ("แห่ง", "และ", "หรือ", "ถึง", "วรรค", "(", ",", "ถึงมาตรา", "มาตรา")   # b1r7 .7: a wrapped list of references
_ES_UNITS = ["primero", "segundo", "tercero", "cuarto", "quinto", "sexto", "septimo", "octavo", "noveno"]
_ES_TENS = {"decimo": 10, "vigesimo": 20, "trigesimo": 30, "cuadragesimo": 40, "quincuagesimo": 50}
_ES_U = r"(?:primero|segundo|tercero|cuarto|quinto|sexto|s[ée]ptimo|octavo|noveno)"
_ES_T = r"(?:d[ée]cimo|vig[ée]simo|trig[ée]simo|cuadrag[ée]simo|quincuag[ée]simo)"
_ES_ORD = re.compile(r"^\s*(?:#{1,6}\s*)?(?:\*\*)?\s*art[íi]culo\s+(?P<o>" + _ES_T + r"(?:\s?" + _ES_U + r")?|" + _ES_U +
                     r"|und[ée]cimo|duod[ée]cimo)(?=[\s.,:;\-–—*]|$)(?P<sep>(?:\*\*)?[ \t\xa0.,:;\-–—]*(?:\*\*)?)"
                     r"(?P<rest>.*)$", re.I | re.U)


def _es_value(o: str) -> str:
    import unicodedata
    f = unicodedata.normalize("NFKD", o).encode("ascii", "ignore").decode().lower()
    if f.startswith("undecimo"):
        return "11"
    if f.startswith("duodecimo"):
        return "12"
    v = 0
    for t, x in _ES_TENS.items():
        if f.startswith(t):
            v, f = x, f[len(t):].strip()
    if f:
        v += _ES_UNITS.index(f) + 1
    return str(v)


def classify_line(line: str):   # noqa: F811  (front-end wrapper over the engine grammar)
    if any("\u0e00" <= ch <= "\u0e7f" for ch in line[:60]):
        m = _TH_ART.match(line) or _TH_CL.match(line)
        if m:
            n = m.group("n").translate(_TH_DIGITS) + (_TH_SUF[m.group("s")] if m.group("s") else "")
            return "art", n, m.group("rest"), " "
    m = _ES_ORD.match(line)
    if m:
        if m.group("rest").lstrip().lower().startswith("transitori"):
            return None                     # 'Artículo Primero Transitorio.-': read by the transitional series
        return "art", _es_value(m.group("o")), m.group("rest"), m.group("sep")
    return _engine_classify_line(line)


_base_starts_heading = starts_heading


def starts_heading(line: str, c) -> bool:   # noqa: F811
    """Thai designations stand at the line start; the words after them carry no case, so a following
    connective ('แห่ง' of, 'วรรค' paragraph, 'และ' and) marks a reference that wrapped onto a new line."""
    if (_TH_ART.match(line) or _TH_CL.match(line)) and any("\u0e00" <= ch <= "\u0e7f" for ch in line[:60]):
        if _TOC_LINE.search(line):
            return False
        if TH_CATCHWORD.search(c[2] or ""):
            return False
        return not (c[2] or "").lstrip().startswith(_TH_REF_REST)
    return _base_starts_heading(line, c)


def starts_provision(line: str, c) -> bool:   # noqa: F811
    return starts_heading(line, c)


# --- front-end guard (b1r4, B1.3). Vietnamese designations: 'Điều 1.' / '## Điều 2. Hiệu lực' (articles),
# 'Chương II' (chapters), 'Mục 1' (sections in a chapter), 'Phần thứ' / 'Phần I' (parts), 'Phụ lục I' (annexes).
# Only the capitalised word at the line start counts; in-text references ('Điều 4 như sau', 'Điều 9 Nghị định
# này;', 'Chương II của Luật') carry no '.', ':' or dash after the number and are not headings.
_VN_UNIT = {"điều": "art", "chương": "chap", "mục": "div", "phần": "part", "phụ lục": "ann"}
_VN = re.compile(r"^\s*(?:#{1,6}\s*)?(?:\*\*)?\s*(?P<w>Điều|ĐIỀU|Chương|CHƯƠNG|Mục|MỤC|Phần|PHẦN|Phụ lục|PHỤ LỤC)"
                 r"\s+(?P<n>\d{1,4}[a-zđ]?|[IVXLC]{1,7})(?![^\W_])(?:\*\*)?(?P<sep>[ \t\xa0]*[.:\-–—]?(?!\d))"
                 r"(?:\*\*)?(?P<rest>.*)$", re.U)
_vn_prev_classify = classify_line
_vn_prev_heading = starts_heading


def classify_line(line: str):   # noqa: F811
    m = _VN.match(line)
    if m:
        u = _VN_UNIT[m.group("w").lower()]
        return u, m.group("n").lower(), m.group("rest"), m.group("sep")
    return _vn_prev_classify(line)


def _vn_heading(line: str, m) -> bool:
    if _TOC_LINE.search(line):
        return False
    rest = m.group("rest").strip().strip("*").strip()
    if re.search(r"[.:\-–—]", m.group("sep")) or not rest:
        return True
    if line.lstrip().startswith("#"):
        return True
    # 'Chương I QUY ĐỊNH CHUNG': a title in capitals; 'Điều 9 Nghị định này;' is a wrapped reference
    return m.group("w") not in ("Điều", "ĐIỀU") and rest == rest.upper() and len(rest) <= 120


def starts_heading(line: str, c) -> bool:   # noqa: F811
    m = _VN.match(line)
    if m:
        return _vn_heading(line, m)
    return _vn_prev_heading(line, c)


def starts_provision(line: str, c) -> bool:   # noqa: F811
    return starts_heading(line, c)


# A bare 'Phụ lục' / 'PHỤ LỤC' line (no number) opens the annex: the forms in it ('Mẫu số 01' with sample
# decisions 'Điều 1. Phê duyệt ...') stay inside the annex and are not provisions of the act.
_VN_BARE_ANN = re.compile(r"^\s*(?:#{1,6}\s*)?(?:\*\*)?\s*(?:Phụ lục|PHỤ LỤC)\s*(?:\*\*)?\s*[.:]?\s*(?:\*\*)?\s*$", re.U)
_vn_prev_classify2 = classify_line


def classify_line(line: str):   # noqa: F811
    if _VN_BARE_ANN.match(line):
        return "ann", "", "", ""
    return _vn_prev_classify2(line)


def vn_annex_line(line: str) -> bool:
    """A Vietnamese annex head set as a plain line ('Phụ lục', 'PHỤ LỤC II'): in a text whose articles are '#'
    headings it still opens the annex (the Công báo copies set it without '#')."""
    if _VN_BARE_ANN.match(line):
        return True
    m = _VN.match(line)
    return bool(m and _VN_UNIT[m.group("w").lower()] == "ann" and _vn_heading(line, m))


def vn_division_line(line: str) -> bool:
    """A Vietnamese division head set as a plain line ('Chương IV', 'Mục 2', 'Phần I' with at most a title in
    capitals): in a text whose articles are '#' headings it still closes the article before it and opens the
    division (B1.7 #22, 120/2026/VBHN-NHNN 'Chương IV' inside Điều 12). 'Chương II của Luật' stays text."""
    m = _VN.match(line)
    return bool(m and len(line) <= 130 and _VN_UNIT[m.group("w").lower()] in ("chap", "div", "part")
                and _vn_heading(line, m))


# --- front-end guard (marker screen, cg order-1279-fr). 'Article 2 : Les programmes ... sont' with a long first
# sentence: the engine grammar leaves the ' : ' in the rest (empty separator) and rejects the line as longer than
# 80 characters. A capitalised designation word followed by ':' or a dash set apart by spaces and a capitalised
# word ('Article 2 : Les', 'Article 3 - Le') is a provision head at any length; a lower-case word after the
# separator ('article 2 : de la loi') or a lower-case designation word stays a reference.
_SEP_REST = re.compile(r"^\s+[:\-\u2013\u2014]\s+[A-ZÀ-ÖØ-Þ]")
_sep_prev_heading = starts_heading


def starts_heading(line: str, c) -> bool:   # noqa: F811
    if _sep_prev_heading(line, c):
        return True
    if not c or _TOC_LINE.search(line) or len(line) > 400:
        return False
    head = line.lstrip().lstrip("#* ")
    if not head[:1].isupper():
        return False
    sep = c[3] if len(c) > 3 else ""
    return not (sep or "").strip() and bool(_SEP_REST.match(c[2] or ""))


def starts_provision(line: str, c) -> bool:   # noqa: F811
    return starts_heading(line, c)
