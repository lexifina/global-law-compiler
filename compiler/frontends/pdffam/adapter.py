"""PDF text (extract.py) -> AST rows (source, acquisition, text, rendition, tree, node, notread).

Tree shape (rule-based on the text layer's lines; basis file_layout, quality print_derived):
  instrument
    heading            the first lines before any label (at most 3)
    preamble           the rest of the front matter, as one paragraph (counted label)
    division (rank r)  a division label line; closes open divisions of rank >= r
      heading          the label line and up to 3 short title lines after it
      provision        a provision label line and its words up to the next label; where no provision word
                       occurs, a run 1., 2., 3. ... of numbered block starts (labels.numbered_runs)
      paragraph        words under a division before its first provision (counted label)
    furniture          page numbers and running heads (a line repeated at a page edge on >= 3 pages),
                       child of the node whose words they interrupt
A document with no provision label is a shallow tree: heading, then one paragraph per page;
tree.ext.shallow = True. Textless pages are notread rows (no_text_layer, at page), never guessed;
a document without any text has no text or tree, only source, acquisition and notread.
Every node carries ext.pages = [first, last] from the page_map."""
import hashlib, json, re
from . import ADAPTER_VERSION
from . import extract as X
from ..common import margin_captions as MC
from ..common import page_furniture as PFN
from .labels import classify, canon, printed_label, roman_head, ROMAN_HEAD, label_number, PAGE_NO, GRAMMAR, numbered, numbered_runs, numbered_run_list, cited_rest, act_reference, label_steps, BARE_HEAD, BIDI, \
    CONTENTS_HEAD, BODY_START, LIST_END, SIDE_NOTE, EDITORIAL, BARE_NO, ANNEX_HEAD, FOOTNOTE, ANNEX_HEAD_TC, ANNEX_TITLED, SEE_REF

PARSER = "pdffam-" + ADAPTER_VERSION


def _impl_digest():
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    h = hashlib.sha256()
    for name in ("__init__.py", "extract.py", "labels.py", "adapter.py", "../common/page_furniture.py",
                 "../common/margin_captions.py", "../common/furniture.py"):
        with open(os.path.join(here, name), "rb") as f:
            b = f.read()
        h.update(name.encode() + b"\0" + str(len(b)).encode() + b"\0" + b)
    return h.hexdigest()


IMPL = _impl_digest()
HEAD_MAX, TITLE_LINES, TITLE_LEN, RUN_HEAD_PAGES, RUN_HEAD_LEN = 3, 3, 160, 3, 120
END_PUNCT = tuple('.:;"”»)]') + ("–", "—", "-", "\u0589", "\u0964", "\u06d4", "\u3002")   # Armenian, Devanagari, Urdu, CJK full stops
GATE_STEP = 0.8          # share of label steps that are +1, 0 or a restart at 1
GATE_FIRST = 2           # the first label of each word is at most this number
FUSED_ONE = re.compile(r"^(?P<a>.{20,}[:\u2014\u2013-])\s*(?P<b>1\.)$")
# The same with the first section's words on the line ("... the following Ordinance:1. (1) This Ordinance ..."):
# only after an enacting word and a colon, so that a list opened by a colon inside a section stays whole.
FUSED_ONE_TEXT = re.compile(r"^(?P<a>(?:.{20,}\b)?(?:Ordinance|Act|Regulations?|Order|Rules|enacted|follows)\s*:)\s*(?P<b>1\.\s.+)$")
# The enacting words can sit later on the line ("... promulgate the following Ordinance:1. (1) ...", "It is hereby
# enacted as follows:--1. This Act ..."): only "the following <instrument>" or "enacted as follows", with an optional
# dash after the colon, so that "the fees shall be as follows:1." inside a section stays whole. A first CHAPTER or
# PART heading fused there ("... the following Ordinance:CHAPTER - I") is split the same way.
FUSED_ONE_LEAD = re.compile(r"^(?P<a>.*\b(?:following\s+(?:Ordinance|Act|Regulations?|Order|Rules)|enacted\s+as\s+follows)"
                            r"\s*:\s*(?:-{1,2}|[\u2014\u2013])?)\s*(?P<b>(?:1\.\s|(?:CHAPTER|PART)\b).+)$")

# "It is hereby enacted as follows.1." (a full stop in place of the colon): split the same way, only after
# "enacted as follows".
FUSED_ONE_DOT = re.compile(r"^(?P<a>.*\benacted\s+as\s+follows\s*\.)\s*(?P<b>1\.(?:\s.+)?)$")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def acq_id(h, path, holding, retrieved_at, basis=None):
    """Core acquisition key (table 31) over (bytes, holding, path, retrieval time): the same bytes held at
    two paths, at the same relative path in two holdings, or retrieved twice are distinct (FLAG-70103).
    The retrieval basis is carried in ext.retrieval_basis, not in the key."""
    from . import idkeys
    return idkeys.acquisition_id(h, holding, path, retrieved_at)


class AcquisitionConflict(ValueError):
    """One acquisition id met with two different rows."""


class N:
    __slots__ = ("kind", "lines", "children", "label", "rank", "ext", "raw")

    def __init__(self, kind, label=None, rank=None):
        self.kind, self.lines, self.children, self.label, self.rank, self.ext = kind, [], [], label, rank, {}
        self.raw = None   # label as printed, when it differs from the canonical label

    def span(self):
        iv = list(self.lines) + [c.span() for c in self.children]
        iv = [x for x in iv if x is not None]
        if not iv:
            return None
        return min(a for a, _ in iv), max(b for _, b in iv)


def lines_of(text):
    """(start, end, str) per non-blank line; end excludes the LF."""
    out, pos = [], 0
    for raw in text.split(b"\n"):
        e = pos + len(raw)
        s = raw.decode("utf-8")
        if s.strip():
            lead = len(raw) - len(raw.lstrip(b" \t"))
            out.append((pos + lead, e, s.strip()))
        pos = e + 1
    return out


def page_index(pm):
    import bisect
    starts = [a for _, a, _ in pm]
    return lambda off: pm[max(0, bisect.bisect_right(starts, off) - 1)][0]


# a gazette running head at a page edge, OCR variants of GAZETTE included ("GAZEITE", "GAZETIE")
MASTHEAD = re.compile(r"^\S.{0,40}\bVol\.?\s*\d+\W{1,4}No\.?\s*\d+\W.{0,30}\b(?:19|20)\d\d\W*$")
GAZETTE_HEAD = re.compile(r"\bGAZ[A-Z]{3,5}\b.*\bEXTRAORDINARY\b", re.I)


# A line that is only an enumerator or a table mark ("(2)", "(b)", "x", "iv.", "I"): text wherever it stands.
CLAUSE_END = re.compile(r"(?:[;:,]|\b(?:or|and|of|for|to|the|by|in))\s*$")   # a wrapped clause, not a head
NUM_OPEN = re.compile(r"^\s*[(\[]?\d+[A-Z]?(?:-[A-Z])?[.)\]](?:\s|$)")   # "5.", "(2)", "16A.": a provision opens
ENUM_CELL = re.compile(r"^[(\[]?(?:\d{1,3}|[a-z]{1,2}|[ivxlc]{1,5}|[IVXLC]{1,5})[.)\]]?$")
# A word of four letters or more: a short line without one ("Yes", "Nil", "GND") is a running head only when
# it is not found inside pages as often as at their edges (a repeated table cell is not).
RTL = re.compile(r"[\u0590-\u07bf]")


def wordy(t):
    """True when t holds a run of four letters or more (combining vowel signs count as characters of the run)."""
    import unicodedata
    run = 0
    for ch in t:
        if ch.isalpha() or (run and unicodedata.category(ch).startswith("M")):
            run += 1       # Thaana, Devanagari and Arabic words are short in letters but carry vowel signs
            if run >= 4:
                return True
        else:
            run = 0
    return False


def page_lines(text, lines):
    """Indexes of the lines common/page_furniture.py finds to be page numbers or running heads in the whole
    text (whole lines, evidence from the document itself): what the page model leaves in the text. They are
    parsed with the body (so no other decision changes) and only then held as furniture (_take_line)."""
    import bisect
    starts = [s for s, _, _ in lines]
    out = set()
    for s, e, _role in PFN.spans(text):
        if _role not in ("folio", "running_head"):
            continue
        i = bisect.bisect_right(starts, s) - 1
        if i >= 0 and lines[i][0] <= s and e <= lines[i][1] and not text[lines[i][0]:s].strip() \
                and not text[e:lines[i][1]].strip():
            out.add(i)
    return out


def _take_line(node, iv):
    """Remove the line iv from the provision or paragraph (or a part of one) that holds it; False when
    another kind of node holds it (then it stays where it is)."""
    for c in node.children:
        if iv in [tuple(x) for x in c.lines]:
            if c.kind not in WORD_KINDS or c.kind == "cell":
                return False
            c.lines = [x for x in c.lines if tuple(x) != iv]
            return True
        sp = c.span()
        if sp and sp[0] <= iv[0] and iv[1] <= sp[1] and _take_line(c, iv):
            return True
    return False


TABLE_FIGURE = re.compile(r"[0-9][0-9 .,:;/%()+–-]{0,9}")   # a figure cell: "1,2", "3.2", "45 %"


def furniture_lines(lines, pm):
    """Indexes of lines that are page furniture: a page number, or a running head (the same short line,
    digits aside, at a page edge (first or last two lines) on >= 3 pages). Label lines never are."""
    pg = page_index(pm)
    arm = _armenian(lines)
    by_page = {}
    for i, (s, _, _) in enumerate(lines):
        by_page.setdefault(pg(s), []).append(i)
    edge, inner, tip = set(), {}, set()
    for ix in by_page.values():
        edge.update(ix[:2] + ix[-2:])
        tip.update((ix[0], ix[-1]))      # the very first and last line of a page
        if len(ix) > 6:     # the third line from a page edge, read only behind two furniture lines
            inner[ix[2]], inner[ix[-3]] = ix[:2], ix[-2:]
    key = lambda t: re.sub(r"\d+", "#", t.lower())
    note = lambda t: bool(FOOTNOTE.match(t) or EDITORIAL.match(t))   # a revision footnote is never furniture
    def ends_sentence(i):
        """The last words of a sentence wrapped from the line before on the same page ("... any Provincial" /
        "Government."): text, even where the same words end sentences at the edges of other pages."""
        t, j = lines[i][2].strip(), i - 1
        if j < 0 or pg(lines[j][0]) != pg(lines[i][0]) or not t or t[0].isdecimal():
            return False
        p = lines[j][2].rstrip()
        return len(p) >= 50 and (p[-1].isalnum() or p[-1] == ",") and t.endswith((".", ";")) and len(t.split()) <= 4
    seen = {}
    bare = {}            # "130." alone on an edge line, by (number - page): furniture only where it counts the pages
    for i in edge:
        m = BARE_NO.match(lines[i][2])
        if m:
            bare.setdefault(int(m.group("n")) - pg(lines[i][0]), set()).add(i)
    nbare = sum(len(v) for v in bare.values())
    counted = set()
    for ix in bare.values():
        if len({pg(lines[i][0]) for i in ix}) >= RUN_HEAD_PAGES and 2 * len(ix) >= nbare:
            counted |= ix
    plain = {}           # "5" alone on an edge line, by (number - page), as for BARE_NO
    for i in edge:
        t = lines[i][2].strip()
        if t.isdecimal() and len(t) <= 4:
            plain.setdefault(int(t) - pg(lines[i][0]), set()).add(i)
    folio = set()
    for ix in plain.values():
        if len({pg(lines[i][0]) for i in ix}) >= RUN_HEAD_PAGES:
            folio |= ix
    def marker(i):
        """A lone digit outside any folio sequence, next to another such digit or to a revision note
        ("Substituted vide ..." / "4" / "5"): an amendment or footnote marker, text, not a page number."""
        t = lines[i][2].strip()
        if not (t.isdecimal() and len(t) <= 4) or i in folio:
            return False
        for j in (i - 1, i + 1):
            if 0 <= j < len(lines):
                u = lines[j][2].strip()
                if (u.isdecimal() and len(u) <= 4 and j not in folio) or note(u):
                    return True
        return False
    inside = {}          # the same short line deep inside pages (eight lines or more from an edge): body text, e.g. a
    for ix in by_page.values():      # repeated table cell; a head of several lines (volume, number, date) is not deep
        for i in ix[8:-8]:
            u = lines[i][2].strip()      # verbatim, digits kept: a cited "2023/R-12" is not the head "2023/R-79"
            inside[u] = inside.get(u, 0) + 1
    def running(t):
        """A running head: a short line, more than one character, at page edges on >= RUN_HEAD_PAGES pages and
        found inside pages less often than at their edges."""
        n, u = len(seen.get(key(t), ())), t.strip()
        if arm:               # Armenian government decisions print page numbers only: a line repeated at page edges
            return False      # there is amending wording or a table cell (V2 01:12Z: 47322, 47121), never a head
        if len(t) > RUN_HEAD_LEN or n < RUN_HEAD_PAGES or len(u) <= 1 or ENUM_CELL.match(u) or u.isdecimal():
            return False      # a bare number is a page number only through page_no or beside a head
        if RTL.search(u):  # Thaana, Arabic, Hebrew OCR splits a gazette head into fragments of a few letters that
            return sum(ch.isalpha() for ch in u) >= 2      # also recur in the body: the edge count alone decides
        return wordy(u) or inside.get(u, 0) < n
    def page_no(i):
        """A page number: a form with a page word or dashes ("Page 3 of 9", "- 12 -"), or a bare number that is part
        of a folio sequence (number minus page ordinal constant on >= RUN_HEAD_PAGES pages). A bare year or
        figure at a page edge is text."""
        t = lines[i][2].strip()
        if not PAGE_NO.match(t):
            return False
        if not t.isdecimal():
            return True
        if i in folio:
            return True
        if folio or i not in tip:
            return False
        # no folio sequence: a lone number at a page's first or last line, unless it stands in a table or quoted
        # block: a neighbouring line (on this page or across the break) that is a cell: a short figure or at most
        # three characters with at most one letter ("1,2" / "47", "«" / "39", "2" / "3.2", "դ»" / "2"; V3 02:08Z,
        # AM 47322: operative table cells were taken). A leader line ("........") or a word ("and") is no cell.
        for j in (i - 1, i + 1):
            if 0 <= j < len(lines):
                u = lines[j][2].strip()
                if TABLE_FIGURE.fullmatch(u) or (len(u) <= 3 and sum(ch.isalpha() for ch in u) <= 1):
                    return False
        return True
    for i in edge | set(inner):
        t = lines[i][2]
        if len(t) <= RUN_HEAD_LEN and classify(t) is None and not note(t) and not BARE_NO.match(t) \
                and not ends_sentence(i):
            seen.setdefault(key(t), set()).add(pg(lines[i][0]))
    heads = {}           # a division label line repeated verbatim at page edges: a running head
    for i in edge:
        t = lines[i][2]
        c = classify(t)
        if c is not None and c[0] == "division" and len(t) <= RUN_HEAD_LEN:
            heads.setdefault(re.sub(r"\s+", " ", t), set()).add(pg(lines[i][0]))
    out = set()
    for i in edge:
        t = lines[i][2]
        if note(t) or ends_sentence(i) or marker(i):
            continue
        if BARE_NO.match(t):
            if i in counted:
                out.add(i)
            continue
        if classify(t) is not None:
            if len(heads.get(re.sub(r"\s+", " ", t), ())) >= RUN_HEAD_PAGES:
                out.add(i)
            continue
        if page_no(i) or running(t) or GAZETTE_HEAD.search(t) or MASTHEAD.search(t):
            out.add(i)
    for _ in range(2):     # a short line that stands beside the same running head on most of that head's pages:
        pair = {}          # the second line of a two-line head ("Políticas, Bases y Lineamientos en Materia" / "de")
        for i in (edge | set(inner)) - out:
            t = lines[i][2]
            if len(t) > RUN_HEAD_LEN or note(t) or not t.strip() or NUM_OPEN.match(t) \
                    or (re.search(r"\d", t) and not RTL.search(t)) or len(t.strip()) < 2 or CLAUSE_END.search(t):
                continue   # a numbered line ("5." after "5|Page"), a figure, a one-letter cell, a clause: text
            for j in (i - 1, i + 1):
                if j in out and pg(lines[j][0]) == pg(lines[i][0]) and not lines[j][2].strip().isdecimal():
                    pair.setdefault((key(lines[j][2]), j - i, key(t)), []).append(i)
        for (hk, _, _), ix in pair.items():
            if len({pg(lines[i][0]) for i in ix}) >= max(RUN_HEAD_PAGES, len(seen.get(hk, ())) / 2):
                out.update(i for i in ix if classify(lines[i][2]) is None)
    for i in (edge | set(inner)) - out:   # a bare number beside a running head or gazette head of its page: the printed page number
        t = lines[i][2].strip()
        if t.isdecimal() and len(t) <= 4 and not marker(i):
            for j in (i - 1, i + 1):
                if j in out and pg(lines[j][0]) == pg(lines[i][0]) and not lines[j][2].rstrip().endswith(".") \
                        and not PAGE_NO.match(lines[j][2].strip()):   # not a folio, not a note sentence
                    out.add(i)
                    break
    for i, outer in inner.items():   # a running head of three lines ("17 | Page", act title, act number)
        t = lines[i][2]
        if all(j in out for j in outer) and classify(t) is None and running(t):
            out.add(i)
    return out


# The Armenian government's decision formula, printed letter-spaced at the end of the preamble ("... Հայաստանի
# Հանրապետության կառավարությունը ո ր ո շ ու մ [է.]"): the operative point 1. below it starts a block.
AM_DECIDES = re.compile(r"(?:ո ր ո շ ու մ(?:\s*է)?\s*[.\u0589\u2024:]?|կառավարությունը)\s*$")


def _accept(prev, cls):
    """A label line is taken as a label only at a block start: first line, or the line before ends a
    sentence or a heading (closing punctuation, or a short line). Other matches are wrapped body text."""
    if prev is None:
        return True
    t = prev[2]
    return t.endswith(END_PUNCT) or len(t) < 60 or classify(t) is not None or bool(AM_DECIDES.search(t))


def _title_line(t):
    """A heading line: no closing sentence punctuation, and in capitals or in title case (most words of four
    letters or more start with a capital: "Das Diretrizes para a Fiscalização e a Cobrança ... do IBS")."""
    t = t.strip()
    if not t or t.endswith((",", ";", ":", "-", "\u2013")):
        return False
    if t.isupper():
        return True
    w = [x for x in re.findall(r"[^\W\d_]+", t) if len(x) >= 4]
    return len(w) >= 3 and sum(1 for x in w if x[0].isupper()) >= 0.75 * len(w)


def _after_title(prev, line, cls):
    """An explicit article label ("Art. 3º Os Estados ...", "Artículo 5. Las ...") after a long section title is
    a block start: the label's text starts with a capital (a wrapped citation "art. 5º desta Lei" does not)."""
    if prev is None or cls is None or cls[0] != "provision":
        return False
    rest = line.strip()[len(cls[2]):].lstrip(" .\u00ba\u00b0\u00aa-\u2013:")
    return (rest == "" or rest[0].isupper()) and _title_line(prev[2])


# the instrument number's sign at the end of a head line ("8 October 2026 N", "No.", "\u2116") and the number
# printed alone on the next line ("1460 - \u0546", "12/2020")
NUM_SIGN = re.compile(r"(?:\bN|\bNo\.?|\bNr\.?|\u2116)\s*$")
NUM_REST = re.compile(r"^[\d\s\-\u2013/.]{1,12}[^\W\d_]{0,3}\s*$")
HEAD_EXTRA = 4
AM_DATE_NUM = re.compile(r"թվականի\s+N\s*\d+\s*[-\u2013]?\s*[ՆԱ]?\s*$")   # "... 2026 թվականի N 1454 - Ն"
AM_TITLE_MAX = 30                # titles of 16 lines and more are printed
DASH_RULE = re.compile(r"[-\u2013\u2014_]{5,}")


def _head_end(body, first, cs, editorial):
    """End of the instrument heading: the first HEAD_MAX lines, then the rest of an instrument number split over
    two lines, and after it the title printed in capitals (at most HEAD_EXTRA more lines, never into the contents,
    a note or the first label)."""
    end = min(first, HEAD_MAX)
    stop = min(first, cs[0] if cs and cs[0] >= end else first)
    if 0 < end < stop and AM_DATE_NUM.search(body[end - 1][2]):
        # Armenian government decision: issuer, ՈՐՈՇՈՒՄ, "8 հոկտեմբերի 2026 թվականի N 1454 - Ն", then the title in
        # capitals and a rule of dashes; the preamble (Ղեկավարվելով ... ո ր ո շ ու մ է.) follows the rule
        lim = min(stop, end + AM_TITLE_MAX)
        while (end < lim and end not in editorial and body[end][2].isupper()
               and not DASH_RULE.fullmatch(body[end][2].strip())):
            end += 1
        if end < stop and end not in editorial and DASH_RULE.fullmatch(body[end][2].strip()):
            end += 1
        return end
    if not (0 < end < stop and NUM_SIGN.search(body[end - 1][2]) and NUM_REST.match(body[end][2])):
        return end
    end += 1
    lim = min(stop, end + HEAD_EXTRA)
    while end < lim and end not in editorial and body[end][2].isupper() and len(body[end][2]) <= 2 * TITLE_LEN:
        end += 1
    return end


# a body line under a heading: an item marker ("g) Whenever ...", "(1) new ...") or a lower-case continuation
TITLE_BODY_LINE = re.compile(r"^\s*(?:\(?[a-z0-9]{1,3}\)\s|[a-z])")


def _title_more(t):
    """A further line of a heading's title: capitals, title case, or a short line; never an item ("g) ...") or a
    lower-case continuation, and never a long sentence-case line (body text under a running chapter head)."""
    if t.isupper() or _title_line(t):
        return True
    return not TITLE_BODY_LINE.match(t) and len(t.strip()) < 60


# "Section – 6." alone on a line: a cell of a schedule's table (extent of a repeal), not a division head
ANNEX_CELL = re.compile(r"^[A-Z][a-z]+\s+[-\u2013\u2014]\s*(?:\d+[A-Z]?|[IVXLC]+)\s*\.?\s*$")


# The words after a label in a revised edition's note ("Section 9 omitted by Khyber Pakhtunkhwa Act No. XII of
# 1973.", "Rule 4 substituted vide ..."): the line records an amendment, it does not open the provision.
AMEND_NOTE = re.compile(r"^[\s,.]*(?:(?:and|to)\s+\S+\s+)?(?:was\s+|were\s+|have\s+been\s+|has\s+been\s+)?"
                        r"(?:omitted|amended|substituted|inserted|added|renumbered|deleted|repealed|subs\.?|ins\.?)"
                        r"\s+(?:by|vide)\b", re.I)


def _annex_head(body, i):
    """A schedule or appendix head line: capitals alone on the line (ANNEX_HEAD); title case alone on the line
    with the next line naming the section it serves ("First Schedule" / "(see section 43)"); or a numbered
    title-case head with its title on the same line ("Appendix IV Permit to Fly (CAA Form 20b)") at a block start."""
    t = body[i][2].strip()
    if ANNEX_HEAD.match(t):
        return True
    # Consolidated schedules: the heading itself names its sections, or a
    # bracketed heading with a trailing comma has a separate reference line.
    if re.match(r"^SCHEDULE\s*[-–—]\s*[IVX]+,? OF SECTIONS? \d+\(", t):
        return True
    if re.fullmatch(r"\[SCHEDULE\s*[-–—]\s*[IVX]+,", t):
        return i + 1 < len(body) and bool(SEE_REF.match(body[i + 1][2].replace("[", "(", 1)))
    if ANNEX_HEAD_TC.match(t):
        return i + 1 < len(body) and bool(SEE_REF.match(body[i + 1][2].strip()))
    return len(t) <= 120 and bool(ANNEX_TITLED.match(t)) and _accept(body[i - 1] if i else None, None)


def _caps_division(body, i, c):
    """A division line in capitals with nothing after its number ("CHAPTER VIII."), followed by a title line in
    capitals, is a heading even where the line before it is an unclosed fragment (a footnote ending a page)."""
    if not c or c[0] != "division":
        return False
    t = body[i][2].strip()
    w = c[2].split()[0]
    if re.fullmatch(re.escape(c[2]) + r"\s*\[[^\[\]]{3,}\]\s*\.?", t) and w.isupper():
        return True                      # "CHAPTER VIII [Of the Enforcement of Public Duties.]": a head, title bracketed
    if not (t.startswith(w) and w.isupper() and t.rstrip(" .:").split()[-1] == c[3]):
        return False                     # capitals, and the number ends the line
    nxt = body[i + 1][2].strip() if i + 1 < len(body) else ""
    letters = [ch for ch in nxt if ch.isalpha()]
    return len(letters) >= 4 and all(ch.isupper() for ch in letters) and classify(nxt) is None


def split_fused(lines):
    """A first section number fused to the enacting words ("... the following Ordinance:1.") is its own line:
    the line is split after the colon, offsets exact."""
    out = []
    for s, e, t in lines:
        m = FUSED_ONE.match(t) or FUSED_ONE_TEXT.match(t) or FUSED_ONE_LEAD.match(t) or FUSED_ONE_DOT.match(t)
        if m:
            k = s + len(t[:m.start("b")].encode("utf-8"))
            out.append((s, s + len(m.group("a").encode("utf-8")), m.group("a")))
            out.append((k, e, m.group("b")))
        else:
            out.append((s, e, t))
    return out


_HEAD_LINE = re.compile(r"^[A-Z][^.\n]{0,120}\.\s*(?:-{2,3}|[\u2013\u2014])")


# The first text line after a bare note marker in a revised edition's footnote block ("5.", then "Subs, for the
# figures ...", "The word "and" omitted ibid", "Add, by ...", "For statement of objects ..."): note words, checked
# only on the line right after a bare marker, never on a numbered line's own words.
# note words after a footnote number that NOTE_START (a note line of its own) leaves out: "Subs, for", "Subs, ibid",
# "For notification see ..."
NOTE_REST = re.compile(r"^(?:(?:Subs?|Ins|Added|Omitted)[.,:]?\s+(?:for|ibid)\b|For\s+(?:notification|rules)\s+see\b)", re.I)
NOTE_START = re.compile(r"^(?:The\s+(?:words?|figures?|letters?|commas?|Preamble|original)\b[^\n]{0,100}?\b"
                        r"(?:omitted|added|inserted|substituted|subs|re-?numbered)\b"
                        r"|The\s+brackets\s+and\s+the\s+words?\b"
                        r"|(?:Subs?|Substituted|Ins|Inserted|Omitted|Add|Added|Deleted|Rep|Repealed)[.,:]?\s+(?:by|vide|ibid|for)\b"
                        r"|For\s+statement\s+of\s+objects\b)", re.I)


def _editorial(body, i, label):
    """A numbered line that is an editorial footnote: its words are a note text, or it is a bare marker
    followed (within three lines, other bare markers aside) by a note text."""
    rest = body[i][2][len(label):].strip()
    if rest:                             # note words: "Subs, for the word ...", "The word ... omitted by ..."
        return bool(EDITORIAL.match(rest) or NOTE_START.match(rest) or NOTE_REST.match(rest))
    k = 0
    for j in range(i + 1, min(len(body), i + 8)):
        t = body[j][2]
        nb = numbered(t)
        if (nb and t.strip() == nb[0]) or re.fullmatch(r"\([a-z]{1,3}\)", t.strip()):
            continue                     # other bare note markers ("2.", "(a)") stacked under this one
        if not k and _HEAD_LINE.match(t.strip()):     # the bare number's own heading ("Power to make rules.---")
            return False
        if EDITORIAL.match(t) or (not k and (NOTE_START.match(t.strip()) or NOTE_REST.match(t.strip()))):
            return True
        k += 1
        if k >= 3:
            break
    return False


def _fill_gaps(body, cands, navigation, editorial):
    """Between consecutive candidates n and n + 2, the body line numbered n + 1 that lies between them is taken
    as the missing item, though its line before is a fragment (marginal notes, columns) or it looked like a note
    marker: the numbers on both sides place it. One line only: with none or two such lines nothing is added.
    Added candidates carry a fourth element (True)."""
    out = []
    for k, c in enumerate(cands):
        out.append(c)
        if k + 1 < len(cands):
            i, n = c[0], c[1]
            j, m = cands[k + 1][0], cands[k + 1][1]
            if m == n + 2 and j - i > 1:
                hit = [q for q in range(i + 1, j) if body[q][0] not in navigation
                       and (nb := numbered(body[q][2])) and nb[1] == n + 1 and nb[0].strip(". [\u2024") == str(n + 1)]
                if not hit:              # the number printed without its point ("27", then the section text)
                    hit = [q for q in range(i + 1, j - 1) if body[q][0] not in navigation
                           and body[q][2].strip() == str(n + 1) and body[q + 1][2][:1].isupper()]
                if len(hit) == 1:
                    editorial.discard(hit[0])
                    out.append((hit[0], n + 1, False, True))
                    continue
            if m >= n + 2 and j - i > 1:
                # sections left out of a revised edition and printed as one omission line ("[9, 10 * * *]"):
                # the numbers on both sides place it; the line stays text, the run goes on across it
                want = list(range(n + 1, m))
                hit = [q for q in range(i + 1, j) if (o := OMITTED_SECS.match(body[q][2].strip()))
                       and [int(x) for x in re.findall(r"\d+", o[1])] == want]
                if len(hit) == 1:
                    out.extend((hit[0], k, False, True, "omitted") for k in want)
    return out


OMITTED_SECS = re.compile(r"^\[((?:\d{1,3}\s*,\s*)*\d{1,3})\s*(?:\*\s*){3,}\]\s*[.;]?$")


ENACT_LEAD = re.compile(r"^(?:NOW,?\s+THEREFORE\b|BE\s+IT\s+(?:THEREFORE\s+)?ENACTED\b)")
# English closing formulas that open the signature block after the last provision
EN_CLOSING = re.compile(r"^(?:BY ORDER OF\b|By order of the\b|Dated (?:this|at)\b.*\b(?:day|20[0-9]{2}|19[0-9]{2})\b"
                        r"|Given under my hand\b|IN WITNESS WHEREOF\b|In witness whereof\b)")
BODY_LEAD = re.compile(r"^(?:be\s+it\s+enacted|whereas\b|now,?\s+therefore\b)", re.I)


def _hd(line):
    """A navigation heading word as printed, without its closing full stop or colon ("CONTENTS.", "SECTIONS:")."""
    return line.strip(" .:")


CAPS_HEAD = re.compile(r"[A-Z][A-Z ,'&-]{2,59}")


# Gazette leaves can hold the end of an order and the start of several others.
# Look on the body stream (furniture removed) so that a folio cannot separate
# an approval from its attribution. Never truncate the following numbered run.
UA_SIGNED = re.compile(r"(?:Прем[’'ʼ]єр-міністр|Президент) України\s+(?:[А-ЯІЇЄ][а-яіїєґ’'-]*\.?\s*){1,2}"
                       r"[А-ЯІЇЄҐ][А-ЯІЇЄҐ’'-]{2,}\.?")
UA_ATTACH = re.compile(r"Додаток(?: [0-9]{1,3})?")
CY_TITLE = re.compile(r"(?:Application|Cymhwyso|Duration of this Order|Cyfnod para[’']r Gorchymyn hwn)", re.I)
CY_SIGN = ("Llofnodwyd ar ran ", "Signed on behalf of ")
AM_GOV = "ՀԱՅԱՍՏԱՆԻ ՀԱՆՐԱՊԵՏՈՒԹՅԱՆ"
AM_PLACE = "Երևան"
AM_SIGNER = ("ՎԱՐՉԱՊԵՏ", "ՓՈԽՎԱՐՉԱՊԵՏ")    # Prime Minister, Deputy Prime Minister
AM_GOV_SIGNER = re.compile(AM_GOV + r"\s+(?:" + "|".join(AM_SIGNER) + ")")


def _transitions(body, first):
    """Breaks only: leave the numbering pass and its sequence checks intact."""
    visible = [l[2].strip() for l in body] + [""]
    # In a bilingual order the closing columns can be interleaved. Do not
    # mislabel the parallel text in the other column as part of a signature.
    parallel = all(any(t.startswith(p) for t in visible) for p in CY_SIGN)
    for i in range(first + 1, len(body)):
        t, below = visible[i], visible[i + 1]
        if UA_SIGNED.fullmatch(t):
            yield i, "signature"
        elif EN_CLOSING.match(t):
            yield i, "closing"
        elif (((t == AM_GOV and below in AM_SIGNER) or AM_GOV_SIGNER.fullmatch(t)) and visible[i - 1] != AM_PLACE
              or (t == AM_PLACE and below == AM_GOV and visible[min(i + 2, len(visible) - 1)] in AM_SIGNER)):
            yield i, "closing"           # Armenian signature block: ՀԱՅԱՍՏԱՆԻ ՀԱՆՐԱՊԵՏՈՒԹՅԱՆ / ՎԱՐՉԱՊԵՏ / signer / Երևան / date
        elif (t == "ЗАТВЕРДЖЕНО" and below.startswith(("постановою Кабінету Міністрів", "Указом Президента"))
              or t == "КАБІНЕТ МІНІСТРІВ УКРАЇНИ" and below in ("ПОСТАНОВА", "РОЗПОРЯДЖЕННЯ")
              or t == "УКАЗ ПРЕЗИДЕНТА УКРАЇНИ" and below.startswith("Про ")):
            yield i, "heading"
        elif UA_ATTACH.fullmatch(t) and below.startswith("до "):
            yield i, "annex"
        elif parallel:
            if t.startswith(CY_SIGN):
                yield i, "paragraph"
            elif CY_TITLE.fullmatch(t) or re.fullmatch(r"ATODLEN(?: [0-9]+)?", t):
                yield i, "heading"


def _ni_references(root, text, pm):
    """A page-end citation block may interrupt even a numbered paragraph."""
    def detach(nd, start, end):
        for c in nd.children:
            if detach(c, start, end):
                return True
        if nd.kind not in ('provision', 'paragraph', 'signature'):
            return False
        selected = [(a, b) for a, b in nd.lines if start <= a and b <= end]
        if not selected or selected[0][0] != start or selected[-1][1] != end or len(selected) == len(nd.lines):
            return False
        nd.lines = [iv for iv in nd.lines if iv not in selected]
        return True

    for _, lo, hi in pm:
        page = text[lo:hi]
        m = re.search(rb'(?m)^\(a\) (?:Formerly the Department |S\.R\. \d{4} No\. )', page)
        if not m:
            continue
        block = re.sub(rb'\n\s*\d+\s*$', b'', page[m.start():].rstrip())
        if any(not re.match(rb'^(?:\([a-z]\) |Ireland\) Order |and No\. |\d+ and S\.R\. )', line)
               for line in block.splitlines()):
            continue
        marks = re.findall(rb'(?m)^\(([a-z])\) ', block)
        if not 2 <= len(marks) <= 26 or b''.join(marks) != b'abcdefghijklmnopqrstuvwxyz'[:len(marks)]:
            continue
        if any(not re.search(rb'\w\(' + k + rb'\)', page[:m.start()]) for k in marks):
            continue
        if len(re.findall(rb'(?m)^\([a-z]\) (?:Formerly |(?:See )?S\.[RI]\. |\d{4} c\. )', block)) != len(marks):
            continue
        start = lo + m.start()
        end = start + len(block)
        if detach(root, start, end):
            _insert(root, _note((start, end)), (start, end))


def _ni_amendment(body):
    """Short statutory rules: the article named below SCHEDULE is a cross-reference.
    Require each article to have its own caption, a sealed end and a matching note.
    Other layouts (including multiple schedules) retain the general numbering pass.
    """
    if not body or body[0][2] != "STATUTORY RULES OF NORTHERN IRELAND":
        return
    lines = [l[2] for l in body]
    if lines.count("EXPLANATORY NOTE") != 1:
        return
    end = lines.index("EXPLANATORY NOTE")
    seals = [i for i in range(end) if lines[i].startswith("Sealed with the Official Seal of ")]
    if not seals:
        return
    start = next((i for i in range(seals[0]) if lines[i].lower() == "citation and commencement"), None)
    if start is None or start + 1 >= seals[0]:
        return
    lead = re.match(r"1\.(?:—\(1\))? (This Order|These Regulations) may be cited as ", lines[start + 1])
    if not lead:
        return
    kind = lead[1].split()[1]
    if lines[end + 1:end + 2] != [f"(This note is not part of the {kind})"]:
        return
    breaks = {start: "heading", end: "note", **{i: "closing" for i in seals}}
    labels = {}
    for i in range(start + 1, seals[0]):
        nb = numbered(lines[i])
        if not nb:
            continue
        label = f"{len(labels) + 1}."
        if nb[0] != label:
            return
        if labels:
            # A wrapped amendment caption can continue on a second line.
            j = next((k for k in (i - 1, i - 2) if k > max(labels) and
                      (lines[k].startswith(("Amendment to ", "Amendment of ")) or lines[k] == "Revocation")), None)
            if j is None:
                return
            breaks[j] = "heading"
        labels[i] = ("provision", None, label, label[:-1])
    if len(labels) < 2:
        return
    heads = {i for i in range(end) if ANNEX_HEAD.match(lines[i])}
    if heads:
        h = min(heads)
        if len(heads) != 1 or h <= seals[-1] or lines[h] != "SCHEDULE" or h + 1 >= end:
            return
        word = "Article" if kind == "Order" else "Regulation"
        if lines[h + 1] not in {f"{word} {c[3]}" for c in labels.values()}:
            return
    for i in range(end + 1, len(lines)):
        if lines[i].startswith("© Crown copyright"):
            breaks[i] = "editorial"
            break
    return labels, heads, breaks


_CITE_CAP = re.compile(r"\b(?:short\s+title|citation|title\s+and\s+commencement)\b", re.I)
_CITE_TXT = re.compile(r"\bmay\s+be\s+cited\b|\btitle\s+of\s+th(?:is|ese)\b|\bshall\s+be\s+called\b|\bcited\s+as\b", re.I)
_DEF_CAP = re.compile(r"^(?:interpretation|definitions?)\b", re.I)
_DEF_TXT = re.compile(r"\bmeans\b|\bIn\s+th(?:is|ese)\s+(?:Act|Order|Ordinance|Regulations?|Rules?|By-?laws?|Decree)\b")


def _margin_captions(text, body, cls, first):
    """Margin headings printed apart from their section's number (common.margin_captions): a short caption
    paragraph (blank lines around it) as the last words before a section's number line. Prints differ in
    which section it belongs to: the next (the caption is set at the head of its section, UK orders) or the
    one it follows (the margin note beside a section is extracted after its text, PK/IN acts). The direction
    is read from anchor captions only ('Short title' owns the section that says 'may be cited', 'Interpretation'
    or 'Definition' the one that says 'means'); none or a contradiction reads nothing. Read as a series (at
    least two captions, at least half of the sections); parallel texts (two sections in a row with one label)
    are left alone. -> {caption body index: (owning provision body index, 'precede'|'follow')}"""
    P = [i for i, c in enumerate(cls) if c and c[0] == "provision" and i >= first]
    if len(P) < 3 or any(cls[a][2] == cls[b][2] for a, b in zip(P, P[1:])):
        return {}

    def blank(k):                        # a blank line between body[k-1] and body[k]
        return 0 < k < len(body) and text[body[k - 1][1]:body[k][0]].count(b"\n") >= 2

    blocks = {}
    for k in range(1, len(P)):
        a, b = P[k - 1], P[k]
        if not blank(b):
            continue
        j = b
        i = j - 1
        while i > a and not blank(i):
            i -= 1
        def worded(x):                   # the previous section has words of its own before line x
            return x > a + 1 or x == a + 1 and len(body[a][2].split()) > 1
        if not worded(i) or j - i > 3 or not blank(i):
            continue                     # the section's own words must come before the caption
        if any(cls[x] or body[x][2].strip(" .").isdigit() or re.search(r"\bpage\b", body[x][2], re.I)
               for x in range(i, j)):
            continue
        words = " ".join(body[x][2] for x in range(i, j))
        if not MC.caption_words(words, True):
            continue
        # a parallel print sets the caption in both languages, one paragraph each ('Dehongli', 'Interpretation')
        i2 = i - 1
        while i2 > a and not blank(i2):
            i2 -= 1
        if worded(i2) and blank(i2) and i - i2 <= 2 and not any(cls[x] for x in range(i2, i)) \
                and MC.caption_words(" ".join(body[x][2] for x in range(i2, i))):
            i = i2
        blocks[k] = (i, j, words)
    if len(blocks) < 2 or 2 * len(blocks) < len(P) - 1:
        return {}

    def section_text(k):
        end = P[k + 1] if k + 1 < len(P) else len(body)
        return " ".join(body[x][2] for x in range(P[k], end) if not any(i <= x < j for i, j, _ in blocks.values()))
    votes = set()
    for k, (i, j, words) in blocks.items():
        for cap, txt in ((_CITE_CAP, _CITE_TXT), (_DEF_CAP, _DEF_TXT)):
            if cap.search(words):
                nxt, prv = bool(txt.search(section_text(k))), bool(txt.search(section_text(k - 1)))
                if nxt != prv:
                    votes.add("precede" if nxt else "follow")
    if len(votes) != 1:
        return {}
    way = votes.pop()
    out = {}
    for k, (i, j, _) in blocks.items():
        owner = P[k] if way == "precede" else P[k - 1]
        for x in range(i, j):
            out[x] = (owner, way)
    return out


def build(text, pm):
    """-> (root N, stats dict). Lines of `text` only; furniture inserted afterwards."""
    lines = split_fused(lines_of(text))
    furn = furniture_lines(lines, pm)
    pages = page_lines(text, lines) - furn     # read in the body; carved out of provisions at the end
    # CONTENTS / [PREAMBLE /] SECTIONS introduces a navigation run. Keep
    # its lines as front matter, never candidates for local provision keys.
    toc = None
    for i, (_, _, line) in enumerate(lines[:40]):
        if _hd(line).upper() == "CONTENTS":
            j = i + 1
            if j < len(lines) and _hd(lines[j][2]).upper() == "PREAMBLE":
                j += 1
            # up to three part headings in capitals between CONTENTS and the list ("PRELIMINARY", then "Sections")
            j0 = j
            k = j
            while k < min(j + 3, len(lines)) and CAPS_HEAD.fullmatch(_hd(lines[k][2])) \
                    and _hd(lines[k][2]).upper() != "SECTIONS":
                k += 1
            if k > j and k < len(lines) and (_hd(lines[k][2]).upper() == "SECTIONS"
                                             or numbered(lines[k][2]) == ("1.", 1)):
                j = k
            if j < len(lines) and _hd(lines[j][2]).upper() == "SECTIONS":
                toc = j
                break
            if j < len(lines) and numbered(lines[j][2]) == ("1.", 1):
                toc = j0 - 1             # CONTENTS [/ PREAMBLE] [/ part heads] followed by the first listed section
                break
    if toc is None and not any(_hd(l[2]).upper() == "CONTENTS" for l in lines[:40]):
        # "PREAMBLE / SECTIONS" heading the list of section titles with no CONTENTS line above it
        for i in range(1, min(40, len(lines))):
            if lines[i][2].strip(" .") == "SECTIONS" and lines[i-1][2].strip(" .") == "PREAMBLE":
                toc = i
                break
    navigation = set()
    if toc is not None:
        starts = [i for i in range(toc + 1, len(lines)) if numbered(lines[i][2]) == ("1.", 1)]
        if starts:
            restart = starts[1] if len(starts) > 1 else len(lines)
            # The contents end where the enacting text begins ("WHEREAS", "NOW, THEREFORE", "Be it enacted"),
            # so a note marker "1." further down never extends them over the body.
            lead = next((i for i in range(starts[0] + 1, restart) if BODY_LEAD.match(lines[i][2])), None)
            if lead is not None:
                restart = lead
            navigation = {lines[i][0] for i in range(toc, restart)}
            # Repeated standalone labels at page edges resemble running
            # heads after digit folding. Restore only a confirmed body run.
            run = numbered_runs([(i, nb[1]) for i in range(restart, len(lines))
                                 if (nb := numbered(lines[i][2]))])
            furn.difference_update(run)
    body = [l for i, l in enumerate(lines) if i not in furn]
    citations = set()
    # An Act heading can be fused to the first citation in the PDF text layer.
    # Only follow a contiguous list of parenthesised titles, stopping at a
    # full stop or at the first non-entry. Keep these lines in the source.
    foreign = False
    continuation = -1
    for i, (_, _, line) in enumerate(body):
        if i <= continuation:
            continue
        heading = re.fullmatch(r"The Act of [0-9]{4}\s*(.*)", line)
        if heading:
            line = heading[1]
            foreign = True
        if not foreign or not line:
            continue
        foreign = False
        if not re.match(r"Section\s+[0-9]+[A-Z]?\s+\(", line):
            continue
        for j in range(i, min(i + 4, len(body))):
            if j > i and classify(body[j][2]):
                break
            end = re.search(r"\)\s*([;.])$", body[j][2])
            if end:
                citations.add(body[i][0])
                continuation = j
                foreign = end[1] == ";"
                break
    st = dict(candidates_rejected=0, divisions=0)
    cls = []
    prev = None
    for bi, l in enumerate(body):
        c = None if l[0] in navigation else classify(l[2])
        if c is not None and (l[0] in citations or not (_accept(prev, c) or _caps_division(body, bi, c)
                                                         or _after_title(prev, l[2], c))):
            st["candidates_rejected"] += 1
            c = None
        if c is not None and act_reference(l[2], c[2]):
            st["act_references"] = st.get("act_references", 0) + 1   # "Section 8 of the principal Act is ...": a reference
            c = None
        if c is not None and c[0] == "provision" and AMEND_NOTE.match(l[2].strip()[len(c[2]):]):
            st["amend_notes"] = st.get("amend_notes", 0) + 1     # "Section 9 omitted by ... Act No. XII of 1973."
            c = None
        if c is not None and c[0] == "provision" and cited_rest(l[2], c[2]):
            st["cited_lists"] = st.get("cited_lists", 0) + 1     # "Section 120 (Title);": a citation
            c = None
        cls.append(c)
        prev = l
    # Amendment marginalia: a line that is only a label, followed by a one-word note line (amended, inserted,
    # substituted ...), is a side note, not a provision, when an independent numbered run opens before it.
    # A label line inside an open quotation (inserted or substituted words) is body text.
    notes = set()
    for i, c in enumerate(cls[:-1]):
        if (c and c[0] == "provision" and body[i][2].strip(" .") == c[2]
                and SIDE_NOTE.match(body[i + 1][2].strip(" .:"))):
            notes.add(i)
    if any(c and c[0] == "provision" and i not in notes for i, c in enumerate(cls)):
        notes.clear()                    # a genuine labelled heading elsewhere: captions stay provisions
    if notes:
        run = numbered_runs([(i, nb[1]) for i, l in enumerate(body)
                             if (nb := numbered(l[2])) and _accept(body[i-1] if i else None, None)])
        notes = {i for i in notes if run and min(run) < i}
        for i in notes:
            cls[i] = None
    for i in _quoted(body):
        if cls[i] and cls[i][0] == "provision":
            cls[i] = None
            st["quoted"] = st.get("quoted", 0) + 1
    nprov = sum(1 for c in cls if c and c[0] == "provision")
    if nprov:
        # Label words met only under a schedule or appendix head and out of sequence there ("Section 4 (1) For ..."
        # as a table row), while a numbered run opens above that head: the rows are text of the schedule and the
        # numbered sections are the provisions. Only where the label gate would refuse the labels anyway.
        first = next(i for i, c in enumerate(cls) if c and c[0] == "provision")   # chapter heads may come first
        ncand = [(i, nb[1]) for i, l in enumerate(body[:first])
                 if l[0] not in navigation and (nb := numbered(l[2]))
                 and (_accept(body[i-1] if i else None, None) or BARE_HEAD.match(BIDI.sub("", l[2]).strip()))]
        nrun = numbered_run_list(ncand)
        h = next((i for i, l in enumerate(body[:first]) if nrun and i > nrun[0][0][0]
                  and l[0] not in navigation and ANNEX_HEAD.match(l[2])), None)
        # One or two label words under the head while a run of five or more numbered sections opens above it
        # ("Section 3 7 and 38" as a schedule row): the rows are text of the schedule, whatever their sequence.
        few = nprov <= 2 and max((len(r) for r in nrun), default=0) >= 5
        if h is not None and (few or label_steps([c for c in cls if c and c[0] == "provision"], GATE_FIRST, GATE_STEP)
                              or label_steps([c for c in cls if c and c[0] == "division"], GATE_FIRST, GATE_STEP)):
            if few and not label_steps([c for c in cls if c and c[0] == "provision"], GATE_FIRST, GATE_STEP):
                st["annex_rows"] = nprov         # only the label words under the head; division heads stay
                cls = [None if c and c[0] == "provision" else c for c in cls]
            else:
                st["annex_rows"] = sum(1 for c in cls if c)
                # division heads above the schedule head stay heads of the numbered body, when they read as a
                # sequence ("CHAPTER II" ... "CHAPTER XIX" between numbered sections); the rest is schedule text
                keep = [c if c and c[0] == "division" and i < h else None for i, c in enumerate(cls)]
                kd = [c for c in keep if c]
                cls = keep if kd and not label_steps(kd, GATE_FIRST, GATE_STEP) else [None] * len(cls)
                st["annex_rows"] -= len(kd) if cls is keep else 0
            nprov = 0
    # numbered footnotes of a revised edition printed as their own lines ("4 Subs. vide ...")
    editorial = {i for i, l in enumerate(body) if cls[i] is None and FOOTNOTE.match(l[2])}
    heads = set()                        # schedule and appendix head lines (numbered-section texts)
    if nprov == 0:                       # numbered sections, only where no provision word labels the text
        cands, prev = [], None
        gq = _guillemets(body) if _armenian(body) else set()
        for i, l in enumerate(body):
            nb = numbered(l[2]) if cls[i] is None and i not in gq else None
            if nb and l[0] not in navigation and (_accept(prev, None) or BARE_HEAD.match(BIDI.sub("", l[2]).strip())):
                if _editorial(body, i, nb[0]):
                    editorial.add(i)
                else:
                    cands.append((i, nb[1], nb[0].strip(". [\u2024") != str(nb[1])))
            prev = l
        if editorial:                   # note texts that follow the marked notes
            for i in range(len(body)):
                if i not in editorial and (i - 1 in editorial or i - 2 in editorial) and cls[i] is None \
                        and EDITORIAL.match(body[i][2]):
                    editorial.add(i)
            st["editorial"] = len(editorial)
        # A lettered lead-in ending in a colon introduces subordinate items,
        # not a new schedule. Drop only its successive lower-case fragments;
        # leave a surrounding numbered run open across the enumeration.
        outer = []
        expected = None
        for i, n, lettered in cands:
            if n == 1:
                expected = (1 if i and re.fullmatch(r"\([a-z]\)\s+.+:", body[i-1][2]) else None)
            if n == expected and re.match(r"[0-9]+\.\s+[a-z]", body[i][2]):
                expected += 1
                continue
            expected = None
            outer.append((i, n, lettered))
        cands = _fill_gaps(body, outer, navigation, editorial)
        st["gap_filled"] = sum(1 for c in cands if len(c) == 4)
        allr = numbered_run_list(cands)
        runs = [r for r in allr if not _enumeration(body, r)]
        st["enumerations"] = len(allr) - len(runs)
        cols = [r for r in runs if _column(body, r)]
        runs = [r for r in runs if r not in cols]
        st["columns"] = len(cols)
        # With the contents list already set aside (navigation), a restart at 1 below a schedule or appendix
        # head is that head's item list, never proof that the run above it is a second contents list.
        nav = _contents_runs(body, runs, [i for i, l in enumerate(body) if navigation and cls[i] is None
                                          and l[0] not in navigation and ANNEX_HEAD.match(l[2])])
        runs = [r for r in runs if r not in nav]
        st["contents_runs"] = len(nav)
        if not runs and not nav:
            one = [c for c in cands if c[1] == 1 and not c[2]]
            if len(one) == 1 and one[0][0] and any(AM_DECIDES.search(body[j][2])
                                                   for j in range(max(0, one[0][0] - 3), one[0][0])):
                runs = [[one[0][:2]]]            # Armenian decision with one point (its amending words quoted)
                st["single_point"] = 1
        if nav:
            a0, a1 = nav[0][0][0], nav[-1][-1][0]
            end = next((i for i in range(a1 + 1, len(body)) if BODY_START.match(body[i][2]) or numbered(body[i][2])
                        or (cls[i] and cls[i][0] == "division")), len(body))
            hd = max((i for i, l in enumerate(body[:a0]) if CONTENTS_HEAD.match(l[2])), default=a0)
            for i in range(hd, end):                 # division lines listed in the contents are text
                if cls[i] and cls[i][0] == "division":
                    cls[i] = None
                    st["contents_divisions"] = st.get("contents_divisions", 0) + 1
            st["contents_span"] = (hd, end)
        elif navigation:                         # CONTENTS / SECTIONS run found before classification
            ix = [i for i, l in enumerate(body) if l[0] in navigation]
            hd = max((i for i in range(ix[0] + 1) if CONTENTS_HEAD.match(body[i][2])), default=ix[0])
            st["contents_span"] = (hd, ix[-1] + 1)
        if runs:                         # a schedule or appendix head after the first section closes the numbered
            cs = st.get("contents_span") or (0, 0)      # body: the items numbered under it are not sections
            ah = [i for i, l in enumerate(body) if cls[i] is None and _annex_head(body, i)
                  and l[0] not in navigation and not cs[0] <= i < cs[1]]
            h = next((i for i in ah if i > runs[0][0][0]), None)
            if h is not None:
                runs = [k for k in ([m for m in r if m[0] < h] for r in runs) if k]
                heads = {i for i in ah if i >= h}
                st["annexes"] = len(heads)
        h0 = min(heads, default=len(body))
        omitted = {c[0] for c in cands if len(c) > 4}
        for i in (i for r in runs for i, _ in r if i not in omitted):
            nb = numbered(body[i][2]) or (body[i][2].strip(), 0)
            cls[i] = ("provision", None, nb[0], re.sub(r"(?<=\d)\.(?=[A-Z])", "", nb[0].strip(". [\u2024").lstrip(".").strip(". ")))
            st["numbered"] = st.get("numbered", 0) + 1
        nprov = st.get("numbered", 0)
        if nprov:                        # Roman division heads I, II, III ... between numbered sections
            cs = st.get("contents_span") or (0, 0)
            rh = [(i, label_number(r)) for i, l in enumerate(body)
                  if cls[i] is None and i < h0 and l[0] not in navigation and not cs[0] <= i < cs[1]
                  and (r := roman_head(l[2])) and _accept(body[i-1] if i else None, None)]
            if len(rh) >= 2 and [n for _, n in rh] == list(range(1, len(rh) + 1)):
                for i, n in rh:
                    r = roman_head(body[i][2])
                    cls[i] = ("division", 3, r, r)
                st["roman_heads"] = len(rh)
    ni = _ni_amendment(body)
    if ni:
        labels, heads, boundaries = ni
        cls = [labels.get(i) for i in range(len(body))]
        notes.clear()
        editorial.clear()
        nprov = st["numbered"] = len(labels)
    if nprov:
        bad = label_steps([c for c in cls if c and c[0] == "provision"], GATE_FIRST, GATE_STEP) \
            or label_steps([c for c in cls if c and c[0] == "division"], GATE_FIRST, GATE_STEP)
        if bad:                          # labels out of sequence: not trusted, the tree is kept shallow
            st["shallow_reason"], st["gate"] = "label_sequence", bad
            cls = [None] * len(cls)
            nprov = 0
    pg0 = page_index(pm)
    live, inked = {pg0(l[0]) for l in body}, {pg0(l[0]) for l in lines}
    st["thin_pages"] = [p for p, _, _ in pm if p in inked and p not in live]     # furniture only
    root = N("instrument")
    first = next((i for i, c in enumerate(cls) if c), len(body))
    if ni:
        first = min(first, min(boundaries))
    head = N("heading")
    head.lines = [body[i][:2] for i in range(_head_end(body, first, st.get("contents_span"), editorial))]
    if head.lines:
        root.children.append(head)
    if nprov == 0:
        st["shallow"] = True
        pg = page_index(pm)
        cur, cur_p = None, None
        for l in body[len(head.lines):]:
            p = pg(l[0])
            if cur is None or p != cur_p:
                cur, cur_p = N("paragraph"), p
                root.children.append(cur)
            cur.lines.append(l[:2])
    else:
        if first > len(head.lines):
            pre = N("preamble")
            cs = st.get("contents_span")
            cs = cs if cs and cs[0] < first else None        # contents after the first label stay in the body
            hm = len(head.lines)
            cuts = sorted({hm, first} | ({max(hm, cs[0]), min(first, cs[1])} if cs else set()))
            enact = {i for i in range(hm, first) if ENACT_LEAD.match(body[i][2])
                     and not (cs and cs[0] <= i < cs[1])}
            cuts = sorted(set(cuts) | enact)
            for a, b in zip(cuts, cuts[1:]):
                if a >= b:
                    continue
                par = N("enacting_words" if a in enact else "paragraph")
                par.lines = [body[i][:2] for i in range(a, b) if i not in editorial]
                eds = [_note(body[i][:2]) for i in range(a, b) if i in editorial]
                if cs and a == max(hm, cs[0]):
                    par.ext["role"] = "contents"
                if par.lines and par.kind == "enacting_words":   # a leaf: its notes are its siblings
                    pre.children.append(par)
                    pre.children.extend(eds)
                    pre.children.sort(key=lambda c: c.span()[0])
                elif par.lines:                      # footnotes printed among the opening words are its children
                    par.children.extend(eds)
                    pre.children.append(par)
                else:
                    pre.children.extend(eds)
            root.children.append(pre)
        captions = {} if ni else _margin_captions(text, body, cls, first)
        if captions:
            st["margin_captions"] = len({o for o, _ in captions.values()})
        owners, cap_nodes = {}, {}
        stack = []          # open divisions
        cur = None          # node receiving body lines
        title = 0           # title lines still allowed for a division heading
        # Pages after an unread page (a textless page between two read pages): the first
        # body line there is not known to continue the open provision. Until the next
        # division or provision heading those lines are held as unparsed, not carried.
        pg = page_index(pm)
        after_gap = {q for (p, _, _), (q, _, _) in zip(pm, pm[1:]) if q != p + 1}
        gap_seen = set()
        breaks = boundaries if ni else dict(_transitions(body, first))
        for i in range(first, len(body)):
            l, c = body[i], cls[i]
            parent = stack[-1] if stack else root
            if i in captions:                # a margin heading: a heading child of the section it captions
                owner, way = captions[i]
                h = cap_nodes.get(owner)
                if h is None:
                    h = cap_nodes[owner] = N("heading")
                    h.ext["role"] = "caption"
                    if owner in owners:
                        owners[owner].children.append(h)
                h.lines.append(l[:2])
                continue
            if after_gap:
                lp = pg(l[0])
                if lp in after_gap and lp not in gap_seen:
                    gap_seen.add(lp)
                    if not (c and c[0] in ("division", "provision")) and i not in notes and i not in heads:
                        cur = N("unparsed")
                        cur.ext.update(reason="after_unread_page", quality="parse_partial")
                        parent.children.append(cur)
                        st["unparsed"] = st.get("unparsed", 0) + 1
                        cur.lines.append(l[:2])
                        title = 0
                        continue
            br = breaks.get(i) if not c and i not in editorial and i not in notes and i-1 not in notes else None
            if br == "closing" and stack and stack[0].kind == "annex":
                br = None                            # a form in a schedule (Dated this ... day of ...)
            if br and br != "annex" and i not in heads:
                stack.clear()
                d = N("signature" if br == "closing" else br)
                d.lines.append(l[:2])
                root.children.append(d)
                # An attestation owns its line only. A parallel closing block is
                # a paragraph, bounded by the next heading, label or attestation.
                # An English closing block (BY ORDER OF / Dated this ...) owns the signer lines below
                # it, up to the next heading, label or attestation.
                cur = d if ni or br in ("paragraph", "closing") else None
                title = 0
                continue
            if i in heads or br == "annex":
                stack.clear()
                d = N("annex", label=l[2].rstrip(" .:"), rank=0)
                h = N("heading")
                h.lines.append(l[:2])
                d.children.append(h)
                root.children.append(d)
                stack.append(d)
                cur, title = h, TITLE_LINES
                continue
            if i in editorial and not (c and c[0] in ("division", "provision")):
                ed = _note(l[:2])
                if cur is not None and cur.kind in ("provision", "paragraph"):
                    cur.children.append(ed)          # a note inside a paragraph is its child, never its sibling
                else:
                    parent.children.append(ed)
                    cur, title = None, 0             # the words after the note open a new paragraph
                continue
            if i in notes or i-1 in notes:
                if i in notes:
                    note = N("note")
                    note.ext["role"] = "side_note"
                    note.lines.extend([l[:2], body[i+1][:2]])
                    (cur if cur is not None and cur.kind == "provision" else parent).children.append(note)
                continue
            if c and c[0] == "division" and stack and stack[0].kind == "annex" and ANNEX_CELL.match(l[2]):
                st["annex_cells"] = st.get("annex_cells", 0) + 1
                c = None
            if c and c[0] == "division":
                while stack and stack[-1].rank >= c[1]:
                    stack.pop()
                d = N("division", label=c[2], rank=c[1])
                d.raw = printed_label(l[2]) or ROMAN_HEAD.match(l[2]).group("num")
                h = N("heading")
                h.lines.append(l[:2])
                d.children.append(h)
                (stack[-1] if stack else root).children.append(d)
                stack.append(d)
                cur, title = h, TITLE_LINES
                st["divisions"] += 1
            elif c and c[0] == "provision":
                p = N("provision", label=c[2])
                if i in cap_nodes:
                    p.children.append(cap_nodes[i])
                owners[i] = p
                p.lines.append(l[:2])
                parent.children.append(p)
                cur, title = p, 0
            elif ni and cur is not None and cur.kind == "heading" and not stack:
                cur.lines.append(l[:2])
            elif title and cur is not None and cur.kind == "heading" and len(l[2]) <= TITLE_LEN \
                    and (l[2].isupper() or not l[2].endswith((".", ";", ":"))) and _title_more(l[2]):
                cur.lines.append(l[:2])
                title -= 1
            else:
                if cur is None or cur.kind == "heading":
                    cur = N("paragraph")
                    parent.children.append(cur)
                cur.lines.append(l[:2])
                title = 0
    _subsections(root, text, st)
    if ni:
        _ni_references(root, text, pm)
    for i in sorted(furn):
        _insert(root, N("furniture"), lines[i][:2])
    for i in sorted(pages):
        if _take_line(root, tuple(lines[i][:2])):
            _insert(root, N("furniture"), lines[i][:2])
    return root, st


SUBSEC = re.compile(rb"\(([0-9]{1,3})\)\s")


def _subsections(nd, text, st):
    """A provision without children whose own lines open numbered subsections (1), (2) ... in
    ascending order: each run from its marker to the next marker becomes a paragraph child.
    The words before the first marker stay the provision's lead-in. When the chain starts at (2),
    (1) printed on the label line after the label opens the first paragraph there."""
    for c in nd.children:
        if c.kind == "provision" and len(c.lines) > 1 and all(
                k.kind == "heading" and k.ext.get("role") == "caption" for k in c.children):
            _split_provision(c, text, st)
        elif c.kind != "provision":
            _subsections(c, text, st)


def _split_provision(p, text, st):
    ls = sorted(p.lines)
    marks = []
    want = None
    for j, (a, b) in enumerate(ls):
        if j == 0:
            continue
        m = SUBSEC.match(text[a:b])
        if not m:
            continue
        n = int(m.group(1))
        if want is None and n in (1, 2) or want is not None and n == want:
            marks.append((j, n))
            want = n + 1
    if len(marks) < 2 and not (marks and marks[0][1] == 2):
        return
    own = ls[:marks[0][0]]
    kids = []
    if marks[0][1] == 2:                    # (1) on the label line
        a, b = ls[0]
        k = text.find(b"(1)", a, b)
        if k <= a or text[k + 3:k + 4] not in (b" ", b"\t") or not text[a:k].strip():
            return
        k0 = k
        while text[k0 - 1:k0] in (b" ", b"\t"):
            k0 -= 1
        q = N("paragraph", label="(1)")
        q.lines.append((k, b))
        own = [(a, k0)] + own[1:]
        kids.append(q)
        q.lines.extend(ls[1:marks[0][0]])
        own = own[:1]
    ends = [j for j, _ in marks[1:]] + [len(ls)]
    for (j, n), e in zip(marks, ends):
        q = N("paragraph", label="(%d)" % n)
        q.lines.extend(ls[j:e])
        kids.append(q)
    p.lines = own
    p.children.extend(kids)
    p.children.sort(key=lambda c: c.span()[0])
    st["subsections"] = st.get("subsections", 0) + len(kids)


def _note(iv):
    ed = N("editorial")
    ed.ext["role"] = "footnote"
    ed.lines.append(iv)
    return ed


def _insert(node, f, iv):
    for c in node.children:
        sp = c.span()
        if sp and sp[0] < iv[0] and iv[1] < sp[1]:
            if c.kind in ("heading", "furniture", "enacting_words", "signature", "note", "editorial"):
                c.lines.append(iv)        # a leaf owns the words it spans (content model: no children)
            else:
                _insert(c, f, iv)
            return
    f.lines.append(iv)
    node.children.append(f)
    node.children.sort(key=lambda c: c.span()[0])


# kinds that may carry their own words around children (lead-in, between, closing words)
WORD_KINDS = {"provision", "paragraph", "subparagraph", "point", "indent", "recital", "cell"}


def role_segments(nd, th, A=None):
    """Own-word segments of a node that has children: each own line, cut around the children's
    spans, marked lead_in (before the first child), closing (after the last) or between.
    None when the node keeps a single plain segment."""
    if nd.kind not in WORD_KINDS or not nd.children or not nd.lines:
        return None
    cs = sorted(x for x in (c.span() for c in nd.children) if x is not None)
    if not cs:
        return None
    first, last = cs[0][0], max(b for _, b in cs)
    out = []
    for a, b in sorted(nd.lines):
        pieces, pos = [], a
        for ca, cb in cs:
            if cb <= pos or ca >= b:
                continue
            if ca > pos:
                pieces.append((pos, ca))
            pos = max(pos, cb)
        if pos < b:
            pieces.append((pos, b))
        for x, y in pieces:
            role = "lead_in" if y <= first else "closing" if x >= last else "between"
            out.append([th, x, y, role])
    if A is not None and out:          # lines that hold only white space the line splitter drops (U+2006, U+00A0 ...)
        merged = [out[0]]                # stay inside the own segment they sit between, when no child lies there
        for sg in out[1:]:
            pv = merged[-1]
            if (sg[3] == pv[3] and pv[2] < sg[1] and not any(ca < sg[1] and cb > pv[2] for ca, cb in cs)
                    and A[pv[2]:sg[1]].strip() and _white_space_only(A[pv[2]:sg[1]])):
                pv[2] = sg[2]
            else:
                merged.append(sg)
        out = merged
    return out or None


# Unicode White_Space, exactly (B1.md B1.3-separators-0616); str.isspace() also takes U+001C-001F
WHITE_SPACE = frozenset([*range(0x09, 0x0E), 0x20, 0x85, 0xA0, 0x1680, *range(0x2000, 0x200B), 0x2028, 0x2029,
                         0x202F, 0x205F, 0x3000])


def _white_space_only(b):
    """True when the bytes decode strictly as UTF-8 and every code point is Unicode White_Space."""
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:
        return False
    return bool(t) and all(ord(c) in WHITE_SPACE for c in t)


NOT_ENACTED = {"furniture", "note", "editorial"}


def enacted_spans(nd, A, th):
    """Ordered spans of a provision's enacted words: its own lines and its descendants' lines, without the
    printed label at its start and without furniture, notes or editorial parts (and what they hold)."""
    iv = []

    def take(x):
        iv.extend(x.lines)
        for c in x.children:
            if c.kind not in NOT_ENACTED:
                take(c)
    take(nd)
    iv.sort()
    out = []
    if iv and nd.label:
        a, b = iv[0]
        lb = (nd.raw or nd.label).encode("utf-8")
        if A[a:a + len(lb)] == lb:
            a += len(lb)
            while a < b and A[a:a + 1] in (b" ", b"\t"):
                a += 1
        iv[0] = (a, b)
    for a, b in iv:
        out.append((th, a, b))
    return out


def emit(out, rec, data, keys, run, cc):
    """Append the rows of one PDF to out (table -> rows; out["_blobs"] sha -> bytes); returns (tree_id|None, stat).
    rec: work, expression, holding, path, licence, authority, retrieved_from, retrieved_at, robots_state,
    meta (title, number, date, language: as stated in the holding)."""
    add = lambda t, r: out.setdefault(t, []).append(r)
    blobs = out.setdefault("_blobs", {})
    h = sha(data)
    blobs[h] = data
    seen = out.setdefault("_seen", {"source": set(), "acquisition": set()})
    if h not in seen["source"]:
        seen["source"].add(h)
        add("source", dict(source_sha256=h, bytes=len(data)))
    acqs = sorted(rec.get("acquisitions") or [rec], key=lambda a: (a["holding"], a["path"]))
    aid = None
    byid = out.setdefault("_acq_rows", {})
    for a in acqs:
        i = keys.acquisition_id(h, a["holding"], a["path"], a.get("retrieved_at"))
        aid = aid or i
        row = dict(acquisition_id=i, source_sha256=h, media_type="application/pdf",
                   holding=a["holding"], path=a["path"],
                   robots_state=a.get("robots_state") or "not_recorded",
                   licence=a.get("licence"), authority=a.get("authority") or "official_copy",
                   retrieved_from=a.get("retrieved_from"), retrieved_at=a.get("retrieved_at"),
                   **({"ext": dict(a["ext"])} if a.get("ext") else {}))
        if i in seen["acquisition"]:
            if byid.get(i) != row:
                raise AcquisitionConflict("%s names two different acquisition rows" % i)
            continue
        seen["acquisition"].add(i)
        byid[i] = row
        add("acquisition", row)
    x = X.extract(data)
    stat = dict(pages=x["pages"], textless=len(x["textless"]), nodes=0, provisions=0, unparsed=0,
                references=0, stated=None)
    first = h not in seen.setdefault("notread", set())
    seen["notread"].add(h)
    for p in (x["textless"] if first else ()):
        add("notread", dict(document=h, reason="no_text_layer", at={"page": p}, span=None,
                            explanation="page has no text layer; not read"))
    if not x["text"]:
        stat["shallow"] = True
        return None, stat
    A, pm = x["text"], x["page_map"]
    th = sha(A)
    blobs[th] = A
    # one text row per (text, source): two different PDFs whose text layers give the same bytes each keep
    # their own text row (own acquisition), so every source shows the text that was read from it
    if (th, h) not in seen.setdefault("text", set()):
        seen["text"].add((th, h))
        add("text", dict(text_sha256=th, acquisition=aid, source_sha256=h, extractor=X.EXTRACTOR,
                         offset_unit="utf8-bytes", method="text_layer", page_map=pm,
                         ext={"page_info": x["page_info"], "textless": x["textless"], "pages": x["pages"]}))
    work, expr = rec["work"], rec["expression"]
    rend = keys.rendition_id(expr, th, PARSER)
    add("rendition", dict(rendition_id=rend, work=work, expression=expr, text=th, format=keys.FMT,
                          components=[[th, keys.recipe(PARSER)]], recipe=keys.recipe(PARSER)))
    digests = keys.build_spec_digests(IMPL, PARSER, X.EXTRACTOR, GRAMMAR)
    tid = keys.tree_id(work, expr, rend, digests)
    root, bst = build(A, pm)
    tree = dict(tree_id=tid, rendition=rend, root_key=None, origin="built", first_run=run,
                build_spec={"work": work, "expression": expr, "digests": digests},
                ext={"shallow": bool(bst.get("shallow")), "meta": rec.get("meta") or {},
                     **({"shallow_reason": bst["shallow_reason"]} if bst.get("shallow_reason") else {}),
                     **({"thin_pages": bst["thin_pages"]} if bst.get("thin_pages") else {})})
    add("tree", tree)
    suspect = {p for p, _, q, _ in x["page_info"] if q == "suspect"}
    nodes, seen_pk = [], {}

    def walk(nd, parent, path, ordn, lpath):
        nk = keys.node_key(tid, path)
        s, e = nd.span()
        if parent is None:               # the root holds the whole rendition: leading and final white space included
            s, e = 0, len(A)
        p0, p1 = X.page_of(pm, s, e)
        q = "ocr_suspect" if any(p in suspect for p in range(p0, p1 + 1)) else "print_derived"
        q = nd.ext.pop("quality", None) or q
        n = dict(tree_id=tid, node_key=nk, parent_key=parent, ord=ordn, ord_source="file_order",
                 kind=nd.kind, segments=role_segments(nd, th, A) or [[th, s, e, None]], basis="file_layout",
                 state_printed="text", quality=q, ext=dict(nd.ext, pages=[p0, p1]))
        if nd.label is not None:
            n["label_raw"], n["label_source"] = nd.raw or nd.label, "text"
        elif nd.kind in ("division", "provision", "paragraph"):
            n["label_source"] = "counted"
        step = nd.kind + ":" + (canon(nd.label) if nd.label else "#%d" % ordn)
        lp = lpath + [step]
        if nd.kind == "provision":
            base = sha(("|".join([work] + lp)).encode())[:20]
            k = seen_pk.get(base, 0)
            seen_pk[base] = k + 1
            # FLAG-70126: provision keys are minted by the registry (not on main); this family hands over
            # its draft key as a candidate and the contract expression key of the enacted words only
            n["ext"]["provision_candidate"] = "p:%s-%s%s" % (cc, base, "" if k == 0 else "-%d" % k)
            n["ext"]["identity_pending"] = "registry_not_merged"
            n["ext"]["expression_key"] = keys.pexpr_key(keys.enacted_text({th: A}, enacted_spans(nd, A, th)))
        nodes.append(n)
        for i, c in enumerate(nd.children, 1):
            walk(c, nk, path + [i], i, lp)
        return nk

    tree["root_key"] = walk(root, None, [1], 1, [])
    out.setdefault("node", []).extend(nodes)
    stat.update(nodes=len(nodes), provisions=sum(1 for n in nodes if n["kind"] == "provision"),
                unparsed=sum(1 for n in nodes if n["kind"] == "unparsed"),
                divisions=bst["divisions"], candidates_rejected=bst["candidates_rejected"],
                shallow=bool(bst.get("shallow")), suspect_pages=len(suspect), numbered=bst.get("numbered", 0))
    return tid, stat


QUOTE_MAX, LEADIN_MAX = 60, 6
GUILLEMET_MAX = 400
LEADIN = re.compile(r"\bby\s+(?:inserting|substituting|adding)\b(?:[^“”]*)$", re.I)


def _quoted(body):
    """Indexes of lines inside an open quotation: after a line with more “ than ”, or after a lead-in ending
    "by inserting/substituting/adding (the words)", up to the line closing it with ”. An opening that is not
    closed within QUOTE_MAX lines (LEADIN_MAX for a lead-in) is ignored (a stray mark of the text layer)."""
    out, i = set(), 0
    while i < len(body):
        t = body[i][2]
        lim = QUOTE_MAX if t.count("“") > t.count("”") else LEADIN_MAX if LEADIN.search(t) else 0
        if lim:
            for j in range(i + 1, min(len(body), i + 1 + lim)):
                if "”" in body[j][2]:
                    out.update(range(i + 1, j + 1))
                    i = j
                    break
        i += 1
    return out


def _armenian(body):
    """An Armenian-script document: most of its first lines are in Armenian letters. The guillemet rule is applied to
    these only; elsewhere (uk, ru, fr ...) it is not yet read against the documents."""
    head = [l[2] for l in body[:8] if l[2].strip()]
    return bool(head) and 2 * sum(1 for t in head if ARMENIAN.search(t)) > len(head)


ARMENIAN = re.compile("[\u0531-\u0556\u0561-\u0587]")


def _guillemets(body, lim=GUILLEMET_MAX):
    """Indexes of lines inside a quotation in guillemets that opens on one line and closes on a later one
    (« inserted or substituted words », as in amending decisions): numbers there are points of the quoted text,
    not of this act. Nested guillemets are counted; an opening not closed within `lim` lines is ignored."""
    out, i = set(), 0
    while i < len(body):
        d = body[i][2].count("\u00ab") - body[i][2].count("\u00bb")
        if d > 0:
            for j in range(i + 1, min(len(body), i + 1 + lim)):
                d += body[j][2].count("\u00ab") - body[j][2].count("\u00bb")
                if d <= 0:
                    out.update(range(i + 1, j + 1))
                    i = j
                    break
        i += 1
    return out


def _column(body, run):
    """A numbered run is a table column (a schedule's serial numbers printed one per line before their
    entries), not sections, when most of its items are a bare number whose next line is the next item."""
    bare = sum(1 for a, b in zip(run, run[1:]) if b[0] == a[0] + 1 and (numbered(body[a[0]][2]) or (None,))[0] == body[a[0]][2].strip())
    return len(run) >= 3 and 2 * bare > len(run)


ENACTING = re.compile(r"hereby\s+enacted|enacted\s+as\s+follows|be\s+it\s+enacted|promulgate", re.I)


def _enumeration(body, run):
    """A numbered run is an enumeration, not sections, when most of its items (each item's last line before the
    next item) end as list items (", or", ", and", ";"), or when it follows a lead-in line ending ":"
    and any item ends as a list item."""
    ends = [body[b[0] - 1][2] for a, b in zip(run, run[1:])]
    listy = sum(1 for t in ends if LIST_END.search(t))
    if ends and 2 * listy > len(ends):
        return True
    i0 = run[0][0]
    lead = body[i0 - 1][2] if i0 else ""
    # the enacting words may wrap: "It is hereby enacted ... as" / "follows:"
    lead2 = (body[i0 - 2][2] + " " + lead) if i0 > 1 else lead
    # A list of repealed enactments can consist entirely of full sentences.
    if re.search(r"\bthe following (?:enactments|Acts) are (?:hereby )?repealed:$", lead, re.I):
        return True
    if lead.endswith(":") and listy and not ENACTING.search(lead2):
        return True
    return False


def _contents_runs(body, runs, annex=()):
    """Runs that are a contents list: after a contents heading (CONTENTS, ARRANGEMENT OF SECTIONS ...), a run
    followed by a later run restarting at 1, with a body start (PREAMBLE, Be it enacted ...) between them or a
    later run at least as long. Returns the runs to drop (they stay as text in the front matter)."""
    heads = [i for i, l in enumerate(body) if CONTENTS_HEAD.match(l[2])]
    if not heads or len(runs) < 2:
        return []
    drop = []
    for a, b in zip(runs, runs[1:]):
        if heads[0] > a[0][0] or b[0][1] != 1:
            continue
        between = any(BODY_START.match(body[i][2]) for i in range(a[-1][0] + 1, b[0][0]))
        if not between and any(a[-1][0] < i < b[0][0] for i in annex):
            break                        # `b` numbers the items of a schedule or appendix: `a` is the body
        if between or len(b) >= len(a):
            drop.append(a)
        break
    return drop
