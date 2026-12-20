"""Section rules for the Qatari court rulings held in qatar-law (actfile layout, folder الأحكام/, 3 courts).

Every file: a front matter block between "---" lines, then a one-line heading "# ...". Mode "line" for all
three (the Investment and Trade Court and QICDRC texts print one line per printed line with no blank lines;
in the Court of Cassation files every blank-line block is one line, so line mode gives the same units).
- Court of Cassation (محكمة التمييز): "## المبادئ" (the principles, a heading), the numbered principles
  (notes, the Technical Office extracts), in many files a "الوقائع" line (a heading: the facts, paragraphs),
  a "---" or "_____" separator (notes), "## الحكم" (a heading: the ruling text starts), "المحكمة" (heading),
  the reasoning (حيث ...), closed in a few files by "(ف)لهذه الأسباب". Some files print "المحكمة" and the
  reasoning with no "## الحكم"; files with neither print the principles only.
  Census at 7124657e (1,300 files): الوقائع in 559, before "## الحكم" in 338 and with no "## الحكم" in 217.
- Investment and Trade Court (محكمة الاستثمار والتجارة): an optional "## المبادئ" / "## الحكم" pair as
  above, else the text lines straight after the heading; "فلهذه الأسباب" on its own line, then
  "حكمت المحكمة ..." and the bench lines "برئاسة السيد القاضي / ..." and "... أمين السر / ..." (signature,
  names masked in the source as published).
- Qatar International Court (QICDRC, front matter court opens "Qatar International Court"): the heading
  "# [YYYY] QIC (X) N", the PDF text lines (English files and Arabic .ar.md files, the Arabic PDF text layer
  as published, in visual order). The header runs to the title line, which opens the reasoning. The title
  is read on a matching form of each line (NFKC; harakat, tatweel, bidi marks, whitespace, "_" and "-"
  removed; Latin upper case; "ا" followed by U+FFFD read as "ال"), within 150 lines after the heading:
  1. a whole line in TITLES (a heading), e.g. JUDGMENT, ORDER, "ال ُحكم", "الأمر القضائي", "تقييم التكاليف";
  2. else a line opening with a title word followed by ":", ".", a digit, "Before" or "القضائي"
     (e.g. "ال ُحكم :هيئة المحكمة", "ORDER 1. The ..."; a paragraph: the line carries text);
  3. else the first line opening with paragraph number 1 ("1." or ".1" in visual order; a paragraph);
  4. else right after the heading.
  PDF watermark lines ("QICDRC 2021...", repeated case numbers "CTFIC0059/2026...") and digit-only
  page-number lines are notes.
Header: the front matter lines (notes) and the heading; QICDRC also the lines before the title (notes: the
case caption, party names kept as published). Reasoning starts after the heading otherwise. Operative part:
from the first line "(ف)لهذه الأسباب" after the reasoning start. No party rows; no official ids."""
import re
import unicodedata
from courts_repo.rules_ae import appeal_titles
from courts2.common import sections_from_starts, units, text_of

MODE = "line"
OPERATIVE = re.compile(r"^ف?لهذه\s+الأسباب\s*[:.]?$")
SUBHEAD = re.compile(r"^## (المبادئ|الحكم)\s*$")
COURT_LINE = re.compile(r"^المحكمة\s*[:.]?$")
FACTS_LINE = re.compile(r"^الوقائع\s*[:.]?$")
RULE_LINE = re.compile(r"^_{5,}$")
BENCH = re.compile(r"^برئاسة\s+السيد\s+القاضي\s*/|أمين\s+السر\s*/")
WATERMARK = re.compile(r"^(QICDRC\s*\d{4}\s*)+\S{0,12}$|^(?:[CR]TFIC\d{4,7}/\d{4}[-\s]*){2,}$")
PAGE = re.compile(r"^\d{1,4}$")
# An attachment caption alone on its line ("Annex 1", "Schedule A", "الملحق 2"): a heading where it follows page
# furniture, a signature or a finished sentence, not where a wrapped sentence goes on (FLAG-20319)
ATTACH = re.compile(r"^(?:Annex|ANNEX|Schedule|SCHEDULE|Appendix|APPENDIX|Attachment|ATTACHMENT|الملحق|ملحق)"
                    r"(?:\s+(?:\d{1,3}|[A-Z]|[IVX]{1,5}|[\u0660-\u0669]{1,3}))?\s*[:.]?$")
QIC_WINDOW = 150
# matching form of a title -> decision type
TITLES = {"JUDGMENT": "judgment", "JUDGMENTONCOSTS": "judgment", "COSTSJUDGMENT": "judgment",
          "JUDGMENTINTRODUCTION": "judgment", "الحكم": "judgment", "الحكممقدمة": "judgment",
          "الحكمبخصوصالتكاليف": "judgment", "ORDER": "order", "الأمر": "order", "الأمرالقضائي": "order",
          "DECISION": "other", "القرار": "other", "NOTEONRULING": "other", "تقييمالتكاليف": "other",
          "تقديرالتكاليف": "other", "مذكرةعنالحكم": "other", "مذكرةبشأنالحكم": "other"}
QIC_SECTIONS = {"المحكمة", "الإجراءات", "الوقائع", "الأسباب", "الحكم",
                # standalone inner section labels counted in the QICDRC reasoning (census of b1-qa2)
                "الأمر", "الأمرالقضائي", "التحليل", "المناقشة", "التكاليف", "الخلاصة", "مقدمة", "المقدمة",
                "التمثيل", "التمثيلالقانوني", "المعلوماتالأساسية", "الحكممقدمة", "الحكمتمهيد", "الحكمالمعلوماتالأساسية",
                "الموضوع", "القرار", "التحليلوالقرار", "قرارالدائرةالابتدائية",
                "INTRODUCTION", "BACKGROUND", "FACTUALBACKGROUND", "ANALYSIS", "ANALYSISANDDECISION",
                "CONCLUSION", "OURCONCLUSION", "COSTS", "JURISDICTION", "DISCUSSION", "DECISION",
                "REPRESENTATION", "JUDGMENT", "ORDER", "JUDGMENTINTRODUCTION", "JUDGMENTBACKGROUND",
                "APPROACHTOCOSTSASSESSMENT"}
PANEL = {"هيئةالمحكمة", "BEFORE"}   # with the trailing ":" only
_LOWER = re.compile(r"[a-z\u0600-\u06ff]")

# A QICDRC paragraph number at the start of a line, in the left-to-right ("28. ") or the extracted
# right-to-left form (".6إن", "20نظرا").
NEXT_NUM = re.compile(r"^(\d{1,3}\.(\s|$)|\.\d{1,3}(?=\s|[\u0600-\u06ff]|$)|\d{1,3}\s?(?=[\u0600-\u06ff]))")
_ITEM = re.compile(r"^([\d(\[\).•…\-–—*]|[ivxlc]{1,5}\.|[a-z]\.|[A-Z]\.\s)")
_AMOUNT = re.compile(r"[$€£]|\bQAR\b|\bUSD\b|ريال|درهم|درھم")
_WORD = re.compile(r"(?<![\w\d])[^\W\d_]{2,}(?![\w\d])")
_END_OK = re.compile(r"[.:;!?\"”’)\]،؛]$")
CLOSING = re.compile(r"^[،,]?\s*(By the Court|By Order of the Court|(و?بھ?ذا|و?بهذا) أمرت المحكمة|صدر عن المحكمة|"
                     r"صادر عن (مقام )?(المحكمة|محكمة التنظيم)|أصدرته المحكمة)\s*[،,]?$")

# Lines that end a closing block: the representation section that follows the signatures in many
# QICDRC decisions ("التمثيل", "Representation", "ترافع", "مثّل", "represented", "لم يحضر"), and
# page lines in the Arabic renditions ("الصفحة 4", "صفحة  6من 7").
REP = re.compile(r"^[:.\s]*(التمثيل|Representation)|ترافع|مثّل|مثل ال|represented|appeared|لم (يحضر|تحضر|يكن)")
PAGE_AR = re.compile(r"^(ال)?صفحة\s*\d+(\s*من\s*\d+)?$")


def _short_title(t):
    if not t or len(t) > 90 or len(t.split()) > 12:
        return False
    if _ITEM.match(t) or _AMOUNT.search(t) or _END_OK.search(t) or t.endswith(("!", ",")):
        return False
    if not (t[0].isupper() or "\u0600" <= t[0] <= "\u06ff" or "\ufb50" <= t[0] <= "\ufeff"):
        return False
    if not _WORD.search(t):
        return False
    # a sentence inside the line (". " or " ." in the right-to-left extraction), a comma, or a lone
    # Arabic word of three letters or fewer ("تلك") is not a title
    if re.search(r"\S\.\s|\s\.\S|[،,]", t) or (" " not in t and "\u0600" <= t[0] <= "\u06ff" and len(t) < 4):
        return False
    return True


def _furniture(t):
    return WATERMARK.match(t) or PAGE.match(t) or PAGE_AR.match(t)


def qic_untitled_heading(us, i):
    """One or two short headings between a sentence end and a new numbered
    paragraph. A page break can precede, follow or interrupt the pair."""
    if not _short_title(us[i][2].strip()) or re.search(r"\d\.\d", us[i][2]):
        return False
    count = 1
    for step in (-1, 1):
        for j in range(i+step, i+step*7, step):
            if not 0 <= j < len(us):
                return False
            t = us[j][2].strip()
            if _furniture(t):
                continue
            if step == -1 and _END_OK.search(t) and not t.endswith(":"):
                break
            if step == 1 and NEXT_NUM.match(t):
                break
            if count == 2 or not _short_title(t):
                return False
            count += 1
        else:
            return False
    return True


# A short nominal group can occupy the gutter immediately before N.
# Unlike a generic short line it has no dependency on the previous stop.
_EN_SECTION = re.compile(
    r"(?:(?:the|our)\s+)?(?:(?:claimant|defendant|applicant|respondent|appellant)s?['’]s?\s+)?"
    r"(?:(?:other|background|procedural|factual|legal|costs)\s+)?"
    r"(?:arguments?|submissions?|facts|background|claims?|defence|applications?|issues?|"
    r"parties|assessment|analysis|decisions?|reasons?|conclusions?|orders?|discussion|costs)", re.I)


def _english_section(t):
    return t[0:1].isupper() and bool(_EN_SECTION.fullmatch(t))


def qic_section(t):
    """A standalone QICDRC section label. A trailing : is allowed; a trailing . only on an
    all-capital Latin line, because a wrapped sentence end (judgment., costs., المحكمة.)
    looks the same. Lone list labels (i., . ii) are items, not headings."""
    f = title_form(t).rstrip(":")
    if f in QIC_SECTIONS or _english_section(t) or f in (
            "الأمرالقضائيلإعطاءالإذنبالاستئناف", "الوقائعالأساسية"):
        return True
    if f in PANEL and title_form(t).endswith(":"):
        return True     # the panel title alone on its line, before the judges' lines
    return f.endswith(".") and not _LOWER.search(t) and f.rstrip(".:") in QIC_SECTIONS


PREFIX = re.compile(r"^(الحكم|الأمرالقضائي|JUDGMENT|ORDER)(?=[:.\d]|BEFORE|القضائي|$)")
PREFIX_TYPE = {"الحكم": "judgment", "JUDGMENT": "judgment", "الأمرالقضائي": "order", "ORDER": "order"}
PARA_ONE = re.compile(r"^(\.1|1\.)\D")
_STRIP = re.compile(r"[\u064B-\u0652\u0640\u0670\s_\-\u200e\u200f\u202a-\u202e\u2066-\u2069]")


def title_form(t):
    """Matching form of a QICDRC line (the text itself is never changed)."""
    m = _STRIP.sub("", unicodedata.normalize("NFKC", t)).upper()
    return re.sub("ا\ufffd+", "ال", m)


def _fm_end(us):
    """Index of the closing --- of the front matter (None when the file has none)."""
    if not us or us[0][2] != "---":
        return None
    for i in range(1, min(len(us), 40)):
        if us[i][2] == "---":
            return i
    return None


def _court(us, fe):
    for i in range(1, fe):
        t = us[i][2]
        if t.startswith("court:"):
            return t[6:].strip().strip('"')
    return ""


def _qic(us, fe):
    return _court(us, fe).startswith("Qatar International Court")


def qic_title(us, lo):
    """(index of the QICDRC reasoning start, rule 1-4, decision type). The first line in the window that
    matches rule 1, 2 or 3 opens the reasoning (a title precedes the numbered paragraphs)."""
    for i in range(lo, min(len(us), lo + QIC_WINDOW)):
        f = title_form(us[i][2])
        if f.rstrip(":") in TITLES:
            return i, 1, TITLES[f.rstrip(":")]
        m = PREFIX.match(f)
        if m:
            return i, 2, PREFIX_TYPE[m.group(1)]
        if PARA_ONE.match(us[i][2].strip()) or re.match(r"(?:ال)?مقدمة\s+\.1(?=[ء-ي])", us[i][2]):
            return i, 3, "other"
    return lo, 4, "other"


def _cassation(us, lo):
    """(facts start, second reasoning start) of a Court of Cassation file, None when absent. A "الوقائع"
    line opens the facts when "## الحكم" or "المحكمة" follows it (that line reopens the reasoning), or when
    the file has neither marker; after a marker it stays a heading inside the reasoning."""
    n = len(us)
    w = next((i for i in range(lo, n) if FACTS_LINE.match(us[i][2])), None)
    if w is None:
        return None, None
    r2 = next((i for i in range(w + 1, n) if us[i][2] == "## الحكم"), None)
    if r2 is None:
        r2 = next((i for i in range(w + 1, n) if COURT_LINE.match(us[i][2])), None)
    if r2 is None and any(us[i][2] == "## الحكم" or COURT_LINE.match(us[i][2]) for i in range(lo, w)):
        return None, None
    return w, r2


def decision_type(src):
    """Cassation: judgment with "## الحكم" or an "المحكمة" line, other for principles only. Investment and
    Trade: judgment. QICDRC: from the title (TITLES, PREFIX_TYPE), other without one."""
    us = units(text_of(src), MODE)
    fe = _fm_end(us)
    if fe is None:
        return "other"
    if _qic(us, fe):
        return starts(us)[5]
    if _court(us, fe) == "محكمة التمييز":
        return "judgment" if any(u[2] == "## الحكم" or COURT_LINE.match(u[2]) for u in us) else "other"
    return "judgment"


def starts(us):
    """(front matter end, heading index, reasoning start, operative start, facts (start, reasoning again)
    or None, QICDRC title (rule, type) or None)."""
    n, fe = len(us), _fm_end(us)
    hd = fe + 1 if fe + 1 < n and us[fe + 1][2].startswith("# ") else None
    lo = (hd if hd is not None else fe) + 1
    rs, fs, qt = lo, None, None
    if _qic(us, fe):
        rs, rule, typ = qic_title(us, lo)
        qt = (rule, typ)
        op = None
    else:
        if _court(us, fe) == "محكمة التمييز":
            w, r2 = _cassation(us, lo)
            fs = (w, r2) if w is not None else None
        last = max([x for x in (rs,) + (fs or ()) if x is not None])
        op = next((i for i in range(last, n) if OPERATIVE.match(us[i][2])), None)
    return fe, hd, (rs if rs < n else None), op, fs, (qt[1] if qt else None), (qt[0] if qt else None)


# A physical line can contain the tail of one item and the start of
# its successor. Read the whole number stream (including embedded starts)
# before choosing boundaries. A detached vowel may follow the full stop.
_MARK = re.compile(r"(?<!\S)(?:\.(\d{1,3})(?=\s*[^\W\d_]|$)|(\d{1,3})\.(?=\s+[^\W\d_]|$))")
_CLOSE = re.compile(r"(?:[.!?؛؟]|\.\d{4}|[)\]”»])(?:\s*[\u064B-\u0652])*$")
_RTL = re.compile(r"\)([ء-ي])\((?=\s)")
_REF = re.compile(r"(?:المادة|الفقرة|البند|رقم|[Aa]rticle|[Rr]ule|[Ss]ection|[Pp]aragraph)$")
_SIGN = re.compile(r"(?<=\.)\s+(?=By (?:Order of )?the Court)")


_NON_TITLE_END = re.compile(
    r"\b(?:art|no|under|clause|in|at|of|by|dated|to|on|year|and|with|p|para|page|rule|section|"
    r"regulation|from|number|fig|part|schedule|date|appendix|chapter|item|subsection|is|was|are|"
    r"were|for|as|or|during|between|equals|about|than|paid|paragraph|article|January|February|March|"
    r"April|May|June|July|August|September|October|November|December)$", re.I)


def _possible_gutter(t):
    return (_short_title(t) and not _NON_TITLE_END.search(t) and
            re.fullmatch(r"[A-Z][A-Za-z ’‘'()–—&:\-]{2,89}", t))


_RESTART_TITLE = re.compile(r"(?<=\.)\s+(?=Judgment$|JUDGMENT$|Order$)")
_RESTART = re.compile(r"(?:Introduction(?: and background)?|Background|Facts)(?:$|\s+(?=1\.\s))|1\.(?=\s+[A-Z]|[A-Z][a-z])")
_RTL_TITLE = re.compile(r"(?<=\.)\s+(?P<caption>[^.]{3,36})$")
_RTL_RESTART = re.compile(r"(?:[\u064B-\u0652]\s+)?(?:(?:ال)?مقدمة|الوقائع(?: الأساسية)?|المعلومات الأساسية)(?:$|\s+(?=\.1[ء-ي]))|(?:[\u064B-\u0652]\s+)?\.\d{1,3}(?=\s*[ء-ي])")
_NUMBERED_TITLE = re.compile(r"(?:Issue|Request) [1-9]\d?")
_COMPACT = re.compile(r"(?<!\S)(\d{1,3})\.(?=[A-Z])")


_EN_GUTTER = re.compile(r"(?<!\S)([1-9]\d{0,2})\.(?=\s+[A-Za-z“‘\"(]|[A-Z])")
_PANEL_TITLE = re.compile(r"[-_]{2,}\s*(?P<title>Judgment|JUDGMENT|ORDER|Order|الأمر القضائي)$")
_AFTER_STOP = re.compile(r"(?<=[.!?])\s+(?=Conclusion$|Background$)")
_SHORT_REF = re.compile(r'(?:\b(?:No|Art|Sec|para|cl|p|pp|vol|Ch|Fig)\.|\bQIC\s*\([A-Z]{1,4}\))$', re.I)
_CAPTION = re.compile(r"(?:[A-Z]|[1-9]\d?(?:st|nd|rd|th) )[\w ’‘'/()–—&,$:\-]{2,89}")
_END_REF = re.compile(r"(?:[$£€]|\b(?:USD|QAR|GBP|EUR|AED|vol|annex|exhibit|tab|figure))$", re.I)


def _compound_caption(text):
    return (_CAPTION.fullmatch(text) and not _NON_TITLE_END.search(text)
            and not _END_REF.search(text) and not _REF.search(text))


def _english_sequence(us, lo, cuts, headings):
    """Richer captions (dates, commas, ordinals...) and wrapped sentence
    endings need sequential witnesses on both sides, not any nearby digit.
    Permit several flattened transitions between line-leading anchors. The first
    point of a list can instead be confirmed by a line-leading second point.
    """
    stream = []
    for i in range(lo, len(us)):
        t = us[i][2]
        if _furniture(t):
            continue
        for m in _EN_GUTTER.finditer(t):
            a, value = m.start(), int(m[1])
            prefix = t[:a].rstrip()
            caption = None
            if value == 1 and (panel := _PANEL_TITLE.search(prefix)):
                caption = panel.start('title') if prefix[:panel.start()].strip() else 0
            elif a and (not _CLOSE.search(prefix) or (prefix.endswith(')') and _compound_caption(prefix))):
                last = prefix.rfind('. ') + 2 if '. ' in prefix else 0
                # An embedded caption can start after a previous numbered sentence.
                if last and (not stream or stream[-1][0] != i
                             or last <= stream[-1][1] + len(str(stream[-1][2])) + 2):
                    continue
                if not _compound_caption(prefix[last:]):
                    continue
                caption = last
            if a and _SHORT_REF.search(prefix):
                continue
            stream.append((i, a, value, caption))

    for j, (i, a, value, caption) in enumerate(stream):
        if not a:
            continue

        def anchor(direction):
            # A parenthetical case citation may intervene; it cannot
            # stand in for, or override, a line-leading number.
            depth = 1
            k = j + direction
            while 0 <= k < len(stream) and depth <= 6:
                line, off, n, _ = stream[k]
                if abs(line - i) > 25:
                    break
                if not off:
                    if n == value + direction * depth:
                        return True
                    # A quotation with its own numbering may interrupt a
                    # sentence; require both sides of the outer sequence.
                    if direction < 0 and n != 1 and line >= i - 5:
                        k += direction
                        continue
                    return False
                if n == 1 and direction < 0 and value == depth+1 and stream[k][3] is not None:
                    return True
                if n == value + direction * depth:
                    depth += 1
                k += direction
            # For a wrapped ending just before the signatures or EOF,
            # require a pair of consecutive sentence transitions and the
            # predecessor on the other side. An isolated page is not enough.
            if direction > 0 and k == len(stream) and j:
                start = min(j, len(stream)-2)
                return all(i <= line <= i+5 and pos and n == value + k - j and cap is None
                           and _CLOSE.search(us[line][2][:pos].rstrip())
                           for k, (line, pos, n, cap) in enumerate(stream[start:], start))
            return False

        if not ((anchor(-1) or (value == 1 and caption is not None)) and anchor(1)):
            continue
        cuts.setdefault(i, []).append(a)
        if caption is not None:
            if caption:
                cuts[i].append(caption)
            headings.add(us[i][0] + len(us[i][2][:caption].encode()))


def _rtl_caption(t):
    m = _RTL_TITLE.search(t)
    if m and title_form(m['caption']) in (
            'الحكم', 'الحكمتمهيد', 'الحكممقدمة', 'الحكمالمعلوماتالأساسية', 'الأمرالقضائي', 'مقدمة'):
        return m.start('caption')
    return None


def _rtl_title_start(us, i):
    # A short final caption after a full stop can include detached vocalisation
    # or a damaged article. Match on the same form as a standalone section,
    # but take offsets exclusively from the original line. A list can resume
    # after a byline or the two-line preamble of an order.
    start = _rtl_caption(us[i][2])
    if start is None:
        return None
    for j, (_, _, t) in enumerate(us[i+1:i+4]):
        if _RTL_RESTART.match(t) and (not j or PARA_ONE.match(title_form(t))):
            return start
        if not _furniture(t) and (len(t) > 240 or t.endswith('.')):
            break
    return None


def _cuts(us, lo):
    from courts_repo.extra import AR_LETTERS
    marks = [[], []]
    cuts, prior = {}, None
    candidates, by_line = [], {}
    for i in range(lo, len(us)):
        t = us[i][2]
        if _furniture(t):
            continue
        if (i + 1 < len(us) and _RESTART.match(us[i+1][2])
                and (m := _RESTART_TITLE.search(t))):
            cuts.setdefault(i, []).append(m.end())
        if (start := _rtl_title_start(us, i)) is not None:
            cuts.setdefault(i, []).append(start)
        if i + 1 < len(us):
            nxt = us[i+1][2]
            if (m := _AFTER_STOP.search(t)) and _EN_GUTTER.match(nxt):
                cuts.setdefault(i, []).append(m.end())
            if (m := _PANEL_TITLE.search(t)) and t[:m.start()].strip() and _RTL_RESTART.match(nxt):
                cuts.setdefault(i, []).append(m.start('title'))
        # For compact items require a known caption, not just short prose.
        for m in _COMPACT.finditer(t):
            prefix = t[:m.start()].rstrip()
            if not prefix:
                by_line[i] = int(m[1])
            elif qic_section(prefix) or _NUMBERED_TITLE.fullmatch(prefix):
                candidates.append((i, m.start(), int(m[1])))
        for m in _MARK.finditer(t):
            if _REF.search(t[:m.start()].rstrip()) or _SHORT_REF.search(t[:m.start()].rstrip()):
                continue
            marks[m.lastindex-1].append((i, m.start(), int(m[m.lastindex])))
        for m in _RTL.finditer(t):
            current = AR_LETTERS.find(m[1])
            if current > 0 and prior == current-1 and m.start() and t[:m.start()].rstrip().endswith(('،','؛','.')):
                cuts.setdefault(i, []).append(m.start())
            if not m.start() or m.start() in cuts.get(i, ()):
                prior = current
        if (m := _SIGN.search(t)) and CLOSING.fullmatch(t[m.end():].strip()):
            cuts.setdefault(i, []).append(m.end())
        elif (c := _inline_closing(t)):
            cuts.setdefault(i, []).extend(x for x in c if x is not None)
    # Only line-leading or title-prefixed numbers can corroborate a free
    # English heading. Nearby references and numerals in body text cannot.
    for i, a, value in marks[1]:
        if not a or _possible_gutter(us[i][2][:a].rstrip()):
            by_line.setdefault(i, value)
        elif _NUMBERED_TITLE.fullmatch(us[i][2][:a].rstrip()):
            candidates.append((i, a, value))
    headings = set()
    for i, a, v in candidates:
        by_line.setdefault(i, v)

    def neighbour(i, value):
        return any(by_line.get(i+d) == value + (1 if d > 0 else -1)
                   for d in (-5,-4,-3,-2,-1,1,2,3,4,5))

    for i, a, v in candidates:
        if v > 0 and neighbour(i, v):
            cuts.setdefault(i, []).append(a)
            headings.add(us[i][0])
    for stream in marks:
        for j, (i, a, value) in enumerate(stream):
            if not a:
                continue
            t = us[i][2]
            prefix = t[:a].rstrip()
            if not prefix:
                continue
            previous = j and stream[j-1][2] == value-1
            following = j+1 < len(stream) and stream[j+1][2] == value+1
            if (stream is marks[0] and value == 1 and (start := _rtl_caption(prefix)) is not None):
                cuts.setdefault(i, []).extend((start, a))
            elif (stream is marks[1] and value > 0 and _possible_gutter(prefix)
                    and neighbour(i, value)):
                cuts.setdefault(i, []).append(a)
                headings.add(us[i][0])
            elif qic_section(prefix) and (value == 1 or (previous and following) or (
                    stream is marks[1] and (previous or following) and _english_section(prefix))):
                cuts.setdefault(i, []).append(a)
            elif '«' not in prefix and '“' not in prefix:
                # Visual RTL extraction sometimes drops punctuation before the
                # wide gutter. Require consecutive numbers on BOTH sides.
                gutter = stream is marks[0] and t[:a].endswith('  ') and re.search('[ء-ي]', prefix)
                # A legal reference in the intervening prose is not an address.
                # When the previous address is missing, require both a stop and
                # a line-initial successor in the same visual stream.
                # In a wrapped Arabic sequence a quoted sublist or a group
                # of references can interrupt the outer stream. Accept across
                # them only at a stop with a confirmed successor and a nearby
                # outer address (line start or another sentence transition).
                if (following and stream is marks[0] and not previous and value > 1
                        and _CLOSE.search(prefix)):
                    previous = any(n == value-1 and i-line <= 8 and
                                   (not pos or _CLOSE.search(us[line][2][:pos].rstrip()))
                                   for line, pos, n in stream[max(0, j-6):j])
                next_line = following and not stream[j+1][1] and stream is marks[0]
                ellipsis = prefix == f"... .{value-1}" and following
                if gutter and previous and not following and _quoted_successor(stream, j, value, i):
                    following = True
                # The last number of a sequence has no successor to corroborate
                # it (".40 ... .41 For these reasons ..."). Accept it at a gutter
                # after its printed predecessor when no later address in the
                # stream continues or repeats the sequence.
                final = (gutter and previous and not following and stream is marks[0]
                         and not any(n >= value for _, _, n in stream[j+1:]))
                if final:
                    following = True
                    # A short section caption before the last number ("الخاتمة  .22",
                    # "... ريال قطري. النتيجة التي خلصت إليها المحكمة  .18") is a heading.
                    stops = [m.end() for m in re.finditer(r"[.!?؟]\s+", prefix)]
                    c = stops[-1] if stops else 0
                    caption = prefix[c:]
                    if (caption and len(caption.split()) <= 8
                            and re.fullmatch(r"[\u0621-\u065f\u066e-\u06d3 ]+", caption)):
                        if c:
                            cuts.setdefault(i, []).append(c)
                        headings.add(us[i][0] + len(t[:c].encode()))
                if (previous and following and (gutter or ellipsis)) or (
                        (previous or next_line) and _CLOSE.search(prefix)):
                    cuts.setdefault(i, []).append(a)
    _english_sequence(us, lo, cuts, headings)
    _rtl_section_onsets(us, marks[0], cuts, headings)
    _buried_onsets(us, lo, cuts, headings)
    return cuts, headings


# Section captions that a visual RTL line can carry before the first
# number of the section: "الخلاصة  .70فشلت ...".
_RTL_SECTION_ONSET = {'الخلاصة', 'التكاليف', 'تمهيد', 'الحكم', 'مذكرةعنالحكم', 'المقدمة', 'مقدمة',
                      'الوقائع', 'الحكمتمهيد', 'المعلوماتالأساسية'}


def _rtl_section_onsets(us, stream, cuts, headings):
    for j, (i, a, value) in enumerate(stream):
        if not a or title_form(us[i][2][:a].rstrip()) not in _RTL_SECTION_ONSET:
            continue
        near = any(abs(line - i) <= 25 and n in (value-1, value+1)
                   for line, _, n in stream[max(0, j-12):j+12] if (line, n) != (i, value))
        if value == 1 or near:
            cuts.setdefault(i, []).append(a)
            headings.add(us[i][0])


def _quoted_successor(stream, j, value, i):
    """The next outer number after a quoted restart run (.1, .2, ...)."""
    expect = 1
    for line, _, n in stream[j+1:j+8]:
        if line - i > 10:
            return False
        if n == value + 1:
            return expect > 1
        if n != expect:
            return False
        expect += 1
    return False


_CITE_TAIL = re.compile(r"\b(?:to|in|of|see|at|under|per|from|and|or)\s+(?:[A-Z][\w’']*\s?){1,4}$")
_STOP = re.compile(r"(?<!\d)(?:[.!?…][\"”’)]?|\.\.\.)\s+")


_CAPTION_SMALL = frozenset("and of the to in for on or a an by with".split())
_REF_NOUN = re.compile(r"(?:Article|Articles|Schedule|Part|Rule|Rules|Paragraph|Paragraphs|Section|Sections|"
                       r"Chapter|Regulation|Regulations|Annex|Appendix|Clause|Clauses|Para|No|Page|Tab|"
                       r"Exhibit|Ground|Grounds|Order|Orders|Direction|Item|Issue|Volume|Bundle)$")


def _stop_caption(prefix):
    """A short title-case caption after a sentence end ("... 2022). The Defence and
    Counterclaim"), not a reference that the number would complete."""
    stops = list(_STOP.finditer(prefix))
    if not stops:
        return False
    words = prefix[stops[-1].end():].split()
    return (0 < len(words) <= 8 and words[0][0].isupper() and not _REF_NOUN.search(words[-1])
            and all(w[0].isupper() or w in _CAPTION_SMALL for w in words))


_CLOSE_AT = re.compile(r"(By (?:Order of )?the Court|(?<![\u0621-\u064a])(?:و?بھ?ذا|و?بهذا) أمرت المحكمة|"
                       r"(?<![\u0621-\u064a])صدر عن المحكمة)\s*[،,]?")
_CLOSE_TAIL = re.compile(r"\s*(?:[\[\]]{1,2}\s*(?:ال)?(?:signed|توقيع|مو\s?\u0651?ق\u0651?ع)\s*[\[\]]{0,2}\s*)?"
                         r"(?:(?:القاض|السيد|حضرة|رئيس|Justice|Judge|Lord|Sir|Mr|Ms|Dr|Registrar|Chief|President|"
                         r"Associate|The Hon)[^.!?؟]{0,80})?\s*")


def _inline_closing(t):
    """The closing formula on the line of the last reason ("... paid by the Defendant. By the Court
    Justice A", "... هذا النزاع. بهذا أمرت المحكمة،"), or followed by the judge on its own line:
    (cut before the formula or None, cut after it or None)."""
    ms = list(_CLOSE_AT.finditer(t))
    if not ms:
        return None
    m = ms[-1]
    prefix = t[:m.start()].rstrip()
    if prefix and not (re.search(r"[.،,:;؛!?؟”\"\])]$", prefix) or t[:m.start()].endswith("  ")):
        return None
    if not _CLOSE_TAIL.fullmatch(t[m.end():]):
        return None
    before = m.start() if prefix else None
    after = m.end() if t[m.end():].strip() else None
    return (before, after) if before is not None or after is not None else None


def _buried_onsets(us, lo, cuts, headings):
    """A paragraph number after a sentence end or a caption on the same
    line ("... reserved. Background 3. The ..."). Both outer neighbours must
    be printed (N-1 before, N+1 line-leading after or later on the line)."""
    stream = []
    for i in range(lo, len(us)):
        t = us[i][2]
        if _furniture(t):
            continue
        for m in _EN_GUTTER.finditer(t):
            stream.append((i, m.start(), int(m[1])))
    leading = {(n, i) for i, a, n in stream if not a}
    for j, (i, a, value) in enumerate(stream):
        t = us[i][2]
        prefix = t[:a].rstrip()
        if not a or not prefix or a in cuts.get(i, ()) or value < 2:
            continue
        cited = _CITE_TAIL.search(prefix) and not _stop_caption(prefix)
        if (_SHORT_REF.search(prefix) or _REF.search(prefix) or _END_REF.search(prefix)
                or _NON_TITLE_END.search(prefix) or cited
                or re.search(r"[\d,]$", prefix)
                or prefix.count('“') > prefix.count('”') or prefix.count('"') % 2):
            continue
        outer = [n for line, off, n in stream[:j] if not off]
        if outer and outer[-1] >= value:
            continue
        same = [off for line, off, n in stream[max(0, j-3):j] if line == i]
        if same and len(t[same[-1]:a].split()) < 7:
            continue
        nxt = [(line, off) for line, off, n in stream[j+1:j+12]
               if n == value+1 and line - i <= 25]
        reach = 25 if any(line == i for line, _ in nxt) else 12
        prev = [line for line, _, n in stream[max(0, j-10):j] if n == value-1 and i - line <= reach]
        # N+1 line-leading or on this line; or N+1 buried too and N+2 line-leading soon after
        after = any(not off or line == i for line, off in nxt) or any(
            n == value+2 and not off and 0 < line - nxt[0][0] <= 25
            for line, off, n in stream[j+1:j+16]) if nxt else False
        # The last number of a list has no N+1 to corroborate it ("... until the
        # date of payment. 173.Although ..."): accept it after a sentence end
        # when no later number in the stream continues or repeats the list.
        final = (bool(prev) and not after and bool(re.search(r"[.!?)\]\"”’]$", prefix))
                 and not any(n >= value for _, _, n in stream[j+1:]))
        if not (prev and (after or final)):
            continue
        # a line-leading twin of this number inside the bracket (N-1 .. N+1)
        # is the real onset; one outside it belongs to another list
        hi = nxt[0][0] if nxt else i + 25
        if any((value, k) in leading for k in range(max(prev[-1], i-25), min(hi, i+25)+1)):
            continue
        cuts.setdefault(i, []).append(a)
        if final:
            # the prefix ends a sentence of the previous reason: no caption
            continue
        stops = list(_STOP.finditer(prefix))
        if stops:
            c = stops[-1].end()
            caption = prefix[c:]
            if caption and len(caption) <= 100 and caption[0].isupper() and len(caption.split()) <= 14:
                cuts[i].append(c)
                headings.add(us[i][0] + len(t[:c].encode()))
        elif prefix[0].isupper() and len(prefix) <= 100 and i > lo:
            k = i - 1
            while k > lo and _furniture(us[k][2]):
                k -= 1
            if re.search(r"[.:;?!”’)\d]$", us[k][2].rstrip()):
                headings.add(us[i][0])


def split_qic(us, lo):
    """Replace units before occurrence paths are minted. Preserve source byte spans."""
    cuts, headings = _cuts(us, lo)
    from compiler.frontends.common.boundaries import split_points
    for i in range(lo, len(us)):
        s, _, text = us[i]
        pts = split_points(text, 'en', 'QA', host='judgment')
        if tuple(p.kind for p in pts) == ('heading', 'paragraph'):
            for p in pts:
                cuts.setdefault(i, []).append(len(text.encode()[:p.offset].decode()))
                if p.kind == 'heading':
                    headings.add(s + p.offset)
    out = []
    for i, (s, e, t) in enumerate(us):
        start = 0
        for stop in sorted(set(cuts.get(i, ()))):
            prefix = t[start:stop].rstrip()
            if prefix:
                a = s + len(t[:start].encode())
                out.append((a, a+len(prefix.encode()), prefix))
                start = stop
        out.append((s+len(t[:start].encode()),e,t[start:]))
    us[:] = out
    return headings


def classify(us, data, rec):
    n = len(us)
    if _fm_end(us) is None:
        return dict(labels=[("body", "paragraph")] * n, official_ids=[], parties=[])
    fe, hd, rs, op, fs, qtype, qrule = starts(us)
    qic = qtype is not None
    inline = set()
    if qic and rs is not None:
        inline = split_qic(us, rs)
        n = len(us)
    st = [(0, "header")] + ([(rs, "reasoning")] if rs is not None else [])
    if fs:
        st += [(fs[0], "facts")] + ([(fs[1], "reasoning")] if fs[1] is not None else [])
    secs = sections_from_starts(n, st + ([(op, "operative_part")] if op is not None else []))
    appeals = set() if qic else appeal_titles(us)
    labels, prin, closing = [], False, False
    for i, (s, e, t) in enumerate(us):
        sec = secs[i]
        if sec == "header":
            labels.append((sec, "heading" if i == hd else "note")); continue
        if qic:
            if s in inline or (i == rs and qrule == 1) or qic_section(t):
                k, closing = "heading", False
            elif ATTACH.match(t.strip()) and (not labels or labels[-1][1] in ("note", "signature")
                                              or us[i - 1][2].rstrip().endswith((".", ":", "،."))):
                k, closing = "heading", False
            elif _furniture(t):
                k = "note"
            elif CLOSING.match(t.strip()):
                k, closing = "signature", True
            elif closing and PAGE_AR.match(t.strip()):
                k = "note"
            elif closing and len(t) <= 90 and not NEXT_NUM.match(t.strip()) and not REP.search(t):
                k = "signature"
            elif rs is not None and i > rs and qic_untitled_heading(us, i):
                k, closing = "heading", False
            else:
                k, closing = "paragraph", False
        elif SUBHEAD.match(t):
            k, prin = "heading", t.endswith("المبادئ")
        elif i in appeals or i == op or COURT_LINE.match(t) or FACTS_LINE.match(t):
            k, prin = "heading", False
        elif t == "---" or RULE_LINE.match(t):
            k = "note"
        elif op is not None and i > op and BENCH.search(t):
            k = "signature"
        else:
            k = "note" if prin else "paragraph"
        labels.append((sec, k))
    return dict(labels=labels, official_ids=[], parties=[], opinion_type="unspecified")
