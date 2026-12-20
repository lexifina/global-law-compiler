"""Span re-read: the declared transforms under which a node's own text is found in its span.

Applied to the span read through the proved alignment (NFC, LF). The upstream text is
NFC-normalised first. The text side is never stripped of anything but white space runs
and character references, so no word, digit, sign ("<", ">", "%") or caret is erased.
Every match must lie on token boundaries: a needle that starts or ends with a letter or
digit may not continue a letter or digit run of the span ("1" is not found in "10").
Exact transforms (EXACT): the words of the text are in the span, in order and contiguous.
T0 exact: the span equals the text.
T1 substring: the text occurs in the span. Spans with markup (CDATA, real tags,
   comments, processing instructions or character references) skip T0, T1 and T2 and are
   read only through their content projection (T3 onwards): attribute values, comments and
   tag syntax are never displayed text (FLAG-20139), and a CDATA delimiter is no token
   boundary (FLAG-20138).
T2 white space: both with runs of white space as one space, trimmed.
T3 markup: in the span only, read by one left-to-right lexer that consumes each XML
   construct whole (quoted attribute values included, so a ">" in quotes or a CDATA
   spelling inside a comment shows nothing, FLAG-20141): CDATA payloads literal, comments
   and processing instructions omitted (character data on both sides joins, as in XML),
   real tags (<name ...>, </name>, declarations) replaced by a space, character
   references decoded; then T2. A "<" not followed by a tag name is text and stays.
T4 inline markup removed: as T3, but inline tags (b, i, u, em, strong, span, a, font, small,
   sub) are removed without a space, so a word split by formatting reads as one word.
T5 naive tag strip (APPROXIMATE since FLAG-20168: the strip keeps script and style payloads
   and comment tails, which are not displayed text, so T5 earns no exact credit;
   markup mode, span with markup, whole span only): the text equals the
   span with every "<...>" run (from "<" to the next ">") replaced by a space, character
   references decoded and white space runs joined. This is how the upstream effort read
   whole HTML pages: script and style content and a stray "-->" are characters of the span
   outside any tag and stay text. Only equality with the whole stripped span counts, so a
   part of a page, an attribute value or a comment's words are never matched by T5, and a
   tag between two digits leaves a space, never "1000" for "1</p><p>000". Guard: every
   token of the displayed content (the T3 projection of the span without its script and
   style elements, which a browser never displays) must be a whole token of the naive
   strip, in order, so a naive strip that hides displayed words (a CDATA payload, a
   processing instruction or a quoted ">" inside a tag) or splits one ("10<?x?>00") is
   refused.
T6 superscript: <sup>x</sup> in the span read as ^x (the upstream notation), after T3;
   the caret of the text must be there.
T7 table cells: a table text "a | b; c | d" (cells split first, empty cells dropped) holds
   when its cells joined by one space occur in the T3 span. Cells are read literally on the
   text side (only character references decoded): markup is removed from the span only.
T8 block tags as optional space: in the span, every run of tags (and the white space
   around it) becomes one boundary mark, a superscript opening one superscript mark. The
   text matches when its characters occur in order and contiguous, where a space of the
   text matches a space or a mark, and a mark of the span may also stand between two
   non-space characters of the text, never between two digits (so "1</DT>000" does not
   read as "1000", and no white space between digits is ever removed). A caret of the text
   matches a caret or a superscript mark. Ordinary white space matches only white space.
   Covers upstream texts that join blocks ("1.an" for "<DT>1.</DT><DD>an") or put a space
   where the source has only a tag ("A. Die" for "A.</P><P>Die").
Approximate transforms (APPROX), reported and never counted as exact:
A5 no white space: all white space removed after T3, refused when it joins two digits.
A7 table cells in order: every non-empty cell, read literally, occurs in the T3 span in order.
U9 shingle: the upstream checker's fallback (90 % of 5-word shingles found).
"""
import html
import re
import unicodedata

CDATA = re.compile(r"<!\[CDATA\[(.*?)\]\]>", re.S)
TAG = re.compile(r"<!--.*?-->|<\?.*?\?>|<![A-Za-z][^<>]*>|</?[A-Za-z][\w:.-]*(?:\s[^<>]*)?/?>", re.S)
INLINE = re.compile(r"</?(?:b|i|u|em|strong|span|a|font|small|sub)(?:\s[^<>]*)?/?>", re.I)
SUP = re.compile(r"<sup(?:\s[^<>]*)?>", re.I)
WS = re.compile(r"\s+")
ALNUM = re.compile(r"\w")
EXACT = ("T0", "T1", "T2", "T3", "T4", "T6", "T7", "T8")
NAIVE_TAG = re.compile(r"<[^>]*>")
# FLAG-20168/20171: raw-text bodies of script and style end at the first "</script" or
# "</style" followed by white space, "/" or ">" (the HTML tokenizer rule); the end tag then runs
# to its ">" (or the end of the window); a body whose end tag is outside the window runs to the
# end of the window; an opening tag clipped by the window hides the rest of it. A window that
# starts inside a body (an end tag with no opening before it) hides everything before that end tag.
NOT_SHOWN = re.compile(r"<(script|style)(?=[\s/>]|\Z)[^>]*(?:>.*?(?:</\1(?=[\s/>]|\Z)[^>]*(?:>|\Z)|\Z)|\Z)",
                       re.I | re.S)
LEAD_END = re.compile(r"^(?:(?!<(?:script|style)(?=[\s/>]|\Z)).)*?</(script|style)(?=[\s/>]|\Z)[^>]*(?:>|\Z)",
                      re.I | re.S)


def hide_raw_text(s):
    """The span without what a browser never displays: script and style bodies and tags."""
    m = LEAD_END.match(s)
    if m:
        s = " " + s[m.end():]
    return NOT_SHOWN.sub(" ", s)
APPROX = ("T5", "A5", "A7", "U9")


def norm(s):
    return WS.sub(" ", s).strip()


# Spans are fragments, not always complete XML documents. One left-to-right lexer
# consumes each construct whole (CDATA section, comment, processing instruction,
# declaration, tag with quoted attribute values), so a ">" inside quotes or a CDATA
# spelling inside a comment never exposes hidden words.
# XML 1.0 fifth edition, productions 4 and 4a.
_NAME_START = (r":A-Z_a-z\xC0-\xD6\xD8-\xF6\xF8-\u02FF\u0370-\u037D\u037F-\u1FFF"
               r"\u200C-\u200D\u2070-\u218F\u2C00-\u2FEF\u3001-\uD7FF\uF900-\uFDCF"
               r"\uFDF0-\uFFFD\U00010000-\U000EFFFF")
_NAME = rf"[{_NAME_START}][{_NAME_START}.0-9\xB7\u0300-\u036F\u203F-\u2040-]*"
TOKEN = re.compile(r"""<!\[CDATA\[(.*?)\]\]>|<!--.*?-->|<\?.*?\?>|"""
                   rf"""</?{_NAME}(?:\s(?:[^<>"']|"[^"]*"|'[^']*')*)?/?>|<![A-Za-z][^<>]*>""", re.S)


def _project(s, gap, inline_join=False, sup=None):
    """Displayed character data: CDATA payloads literal, comments and processing
    instructions omitted (they join the text on both sides, as in XML), tags as gap."""
    out, pos = [], 0
    for mt in TOKEN.finditer(s):
        out.append(html.unescape(s[pos:mt.start()]))
        pos = mt.end()
        tok = mt[0]
        if mt[1] is not None:
            out.append(mt[1])
        elif tok.startswith(("<!--", "<?")):
            continue
        elif sup and SUP.fullmatch(tok):
            out.append(sup)
        elif inline_join and INLINE.fullmatch(tok):
            continue
        else:
            out.append(gap)
    out.append(html.unescape(s[pos:]))
    return "".join(out)


def markup(s, inline_join=False, superscript=False):
    return norm(_project(s, " ", inline_join, "^" if superscript else None))


def naive_strip(s):
    """T5 projection: every "<...>" run becomes a space, then character references, then norm."""
    return norm(html.unescape(NAIVE_TAG.sub(" ", s)))


def shows_all(displayed, stripped):
    """Every token of displayed occurs, in order, as a whole token of stripped."""
    it = iter(stripped.split(" "))
    return all(any(w == x for x in it) for w in displayed.split(" ") if w)


def textside(t):
    return norm(html.unescape(t))


def find_bounded(needle, hay):
    """Index of the first occurrence of needle in hay that does not continue a letter or
    digit run at either end, or -1."""
    if not needle or not ALNUM.search(needle):
        return -1
    a, b = needle[0].isalnum(), needle[-1].isalnum()
    i = hay.find(needle)
    while i >= 0:
        j = i + len(needle)
        if not (a and i > 0 and hay[i - 1].isalnum()) and not (b and j < len(hay) and hay[j].isalnum()):
            return i
        i = hay.find(needle, i + 1)
    return -1


# scripts written without spaces between words: a letter next to the title is not a longer
# word (Thai, Lao, Myanmar, Khmer, kana, CJK ideographs)
UNSPACED = re.compile("[\u0e00-\u0eff\u1000-\u109f\u1780-\u17ff\u3040-\u30ff\u31f0-\u31ff"
                      "\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\U00020000-\U0003ffff]")


def find_title(needle, hay):
    """Index of a verbatim occurrence of a title in hay, or -1. First choice: the first
    occurrence that continues no letter or digit run (find_bounded). Otherwise the first
    occurrence whose every touching edge joins two characters of scripts without word
    spaces (there a neighbouring letter does not make a longer word). A title in a spaced
    script that continues a word or a number is refused."""
    i = find_bounded(needle, hay)
    if i >= 0 or not needle or not ALNUM.search(needle):
        return i
    i = hay.find(needle)
    while i >= 0:
        j = i + len(needle)
        left = (i == 0 or not (needle[0].isalnum() and hay[i - 1].isalnum())
                or bool(UNSPACED.match(needle[0]) and UNSPACED.match(hay[i - 1])))
        right = (j == len(hay) or not (needle[-1].isalnum() and hay[j].isalnum())
                 or bool(UNSPACED.match(needle[-1]) and UNSPACED.match(hay[j])))
        if left and right:
            return i
        i = hay.find(needle, i + 1)
    return -1


def bounded(needle, hay):
    """needle occurs in hay without continuing a letter or digit run at either end."""
    if not needle or not ALNUM.search(needle):
        return False
    a, b = needle[0].isalnum(), needle[-1].isalnum()
    i = hay.find(needle)
    while i >= 0:
        j = i + len(needle)
        if not (a and i > 0 and hay[i - 1].isalnum()) and not (b and j < len(hay) and hay[j].isalnum()):
            return True
        i = hay.find(needle, i + 1)
    return False


def cells(t):
    """Text-side cells are literal (FLAG-20119): no markup is removed from the text, so a
    cell such as "<rate>" or "<x and y>" must itself occur in the span."""
    return [c for c in (textside(x) for x in re.split(r" \| |; ", t)) if c]


def cells_in_order(cs, s):
    pos = 0
    for c in cs:
        i = s.find(c, pos)
        if i < 0:
            return False
        pos = i + len(c)
    return True


def shingle(t, s, k=5, need=0.9):
    w = t.split()
    if len(w) < k:
        return False
    sh = [" ".join(w[i:i + k]) for i in range(len(w) - k + 1)]
    return sum(1 for x in sh if x in s) >= need * len(sh)


MARK = "\x01"
SUPMARK = "\x03"


def marked(s):
    """The span with tag runs as MARK and superscript openings as SUPMARK (see T8)."""
    x = _project(s, MARK, sup=SUPMARK)
    x = re.sub(r"[\s\x01]*\x03[\s\x01\x03]*", SUPMARK, x)
    x = re.sub(r"[\s\x01]*\x01[\s\x01]*", MARK, x)
    return WS.sub(" ", x)


def t8_pattern(t):
    p = []
    if t[0].isalnum():
        p.append(r"(?<!\w)" + (r"(?<!\d[\x01\x03])" if t[0].isdigit() else ""))
    for i, c in enumerate(t):
        if c == " ":
            p.append("[ \x01\x03]")
            continue
        if i > 0 and t[i - 1] != " " and not (t[i - 1].isdigit() and c.isdigit()):
            p.append("[\x01\x03]?")
        p.append("[\x03^]" if c == "^" else re.escape(c))
    if t[-1].isalnum():
        p.append(r"(?!\w)" + (r"(?![\x01\x03]\d)" if t[-1].isdigit() else ""))
    return "".join(p)


def t8(nt, s):
    t = re.sub(r"\s*\^\s*", "^", nt)
    if not t or MARK in t + s or SUPMARK in t + s or not ALNUM.search(t):
        return False
    return re.search(t8_pattern(t), marked(s)) is not None


DIGIT_GAP = re.compile(r"\d\s+\d")


def has_markup(s):
    """The span holds CDATA, a real tag, comment or processing instruction, or a character reference."""
    return bool(TOKEN.search(s) or html.unescape(s) != s)


MARKUP_SOURCES = (".xml", ".html", ".htm", ".xhtml")


def source_mode(path):
    """'markup' for a source held as XML or HTML, else 'plain' (text, markdown, PDF text):
    in a plain source every character, "<" and ">" included, is source text."""
    return "markup" if (path or "").lower().endswith(MARKUP_SOURCES) else "plain"


def check(text, span_text, mode="markup"):
    """Return the name of the first transform that holds, 'empty' or 'fail'.
    mode 'markup' (XML or HTML source): a span with markup is read only through its content
    projection. mode 'plain': the span's characters are the text, so literal T0 to T2 come
    first, then the projection (T3 onwards) as for any span."""
    if mode not in ("markup", "plain"):
        raise ValueError("unknown source mode: %r" % (mode,))
    t = unicodedata.normalize("NFC", text or "")
    if not t.strip():
        return "empty"
    s0 = span_text
    # FLAG-20168: in markup mode script and style elements are never displayed, so no
    # exact path reads their payload; the naive strip (T5) sees the span as received.
    s = hide_raw_text(s0) if mode == "markup" else s0
    # Literal comparisons only on spans without markup; otherwise the content projection.
    mk = mode == "markup" and has_markup(s0)
    if not mk and t == s:
        return "T0"
    if not ALNUM.search(t):
        if mk:
            return "T3" if t in markup(s) else "fail"
        return "T1" if t in s else "fail"  # signs only: literal match or nothing
    if not mk and bounded(t, s):
        return "T1"
    nt = textside(t)
    if not mk and bounded(norm(t), norm(s)):
        return "T2"
    m = markup(s)
    # The text read literally against the displayed content (CDATA payloads are literal).
    if mk and bounded(norm(t), m):
        return "T3"
    if bounded(nt, m):
        return "T3"
    if bounded(nt, markup(s, inline_join=True)):
        return "T4"
    if mk and norm(t) == naive_strip(s0) and shows_all(markup(s), norm(t)):
        return "T5"
    if "^" in nt:
        c = re.sub(r"\s*\^\s*", "^", markup(s, superscript=True))
        if bounded(re.sub(r"\s*\^\s*", "^", nt), c):
            return "T6"
    cs = cells(t) if " | " in t else None
    if cs and bounded(" ".join(cs), m):
        return "T7"
    if t8(nt, s):
        return "T8"
    if not DIGIT_GAP.search(nt) and not DIGIT_GAP.search(m) and bounded(nt.replace(" ", ""), m.replace(" ", "")):
        return "A5"
    if cs and cells_in_order(cs, m):
        return "A7"
    if shingle(nt, m):
        return "U9"
    return "fail"


WORD = re.compile(r"\d+|[^\W\d_]+")
# The word that names a node's own kind where a label prints it ("1. peatükk", "SCHEDULE I2",
# "Pt. II"), by taxast kind, compared case-folded. empty_rest takes one away per node.
DESIGNATORS = {
    "part": {"part", "pt", "teil", "osa", "partie", "parte", "livre", "titre", "title", "book"},
    "chapter": {"chapter", "ch", "kapitel", "peatükk", "jagu", "alljagu", "osa", "chapitre",
                "capitolo", "capítulo", "abschnitt", "unterabschnitt", "titel", "division"},
    "section": {"section", "s", "sec", "art", "article", "artikel", "paragrahv", "regulation"},
    "schedule": {"schedule", "sch", "annex", "anhang", "anlage", "annexe", "lisa", "appendix"},
}


def _case_parts(w):
    """A run of letters split where case changes: "PtIICh" -> Pt, II, Ch."""
    out, cur = [], ""
    for i, c in enumerate(w):
        if cur and c.isupper() and (cur[-1].islower() or
                                    (i + 1 < len(w) and w[i + 1].islower() and cur[-1].isupper())):
            out.append(cur)
            cur = ""
        cur += c
    if cur:
        out.append(cur)
    return out


def own_pieces(source, span, child_spans):
    """The parts of a node span that lie outside its children: a list of byte strings.

    source: the bytes the spans count in; span and child_spans: {"start", "end"} in those
    bytes. A child span is clipped to the node span (a child may run past its parent); one
    that is not two integers in order is ignored."""
    lo, hi = span["start"], span["end"]
    cut = []
    for c in child_spans:
        try:
            a, b = max(int(c["start"]), lo), min(int(c["end"]), hi)
        except (TypeError, KeyError, ValueError):
            continue
        if a < b:
            cut.append((a, b))
    out, pos = [], lo
    for a, b in sorted(cut):
        if a > pos:
            out.append(source[pos:a])
        pos = max(pos, b)
    if pos < hi:
        out.append(source[pos:hi])
    return out


def words(s):
    """Word tokens: runs of digits, and runs of letters split where case changes."""
    out = []
    for w in WORD.findall(unicodedata.normalize("NFC", s or "")):
        out.extend([w] if w[0].isdigit() else _case_parts(w))
    return out


def empty_rest(pieces, labels, mode="markup", kind=None):
    """What a node with no words of its own still shows in its span, as word tokens.

    pieces: own_pieces of the node. labels: [number, title, ...] as received (None allowed).
    The words of the pieces are read (mode markup: through the content projection, as in
    check, and then without the tags that stand literally inside CDATA, since such a
    section holds markup as text); a word is a run of digits or a run of other word
    characters, so "5.1" and "Sch.43Pt1" split into their parts. A word of the number is
    taken away wherever it stands (a label may be printed more than once); a word of a
    title is taken away once per time it stands in the title; with kind, one word naming
    that kind (DESIGNATORS) is taken away as well. Returns the words left, in
    order: [] means the span holds nothing but the node label and title."""
    if mode not in ("markup", "plain"):
        raise ValueError("unknown source mode: %r" % (mode,))
    s = " ".join(p.decode("utf-8", "replace") if isinstance(p, bytes) else p for p in pieces)
    if mode == "markup":
        s = TAG.sub(" ", markup(hide_raw_text(s)))
    labels = list(labels) + [None]
    number = set(words(labels[0]))
    have = {}
    for lab in labels[1:]:
        for w in words(lab):
            have[w] = have.get(w, 0) + 1
    desig = set(DESIGNATORS.get(kind, ()))
    rest = []
    for w in words(s):
        if w in number:
            continue
        if w.casefold() in desig:
            desig = set()
            continue
        if have.get(w, 0) > 0:
            have[w] -= 1
        else:
            rest.append(w)
    return rest
