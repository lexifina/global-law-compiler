"""Gazette items (family F2B gazette collections): one held file holds one published gazette item
(an act, notice or rule document) as text or markdown. Adapted from glc-f-land-act f28640a
(compiler/frontends/landact/adapter.py); the split uses the local split.py (engine split_text
with the FLAG-10158 heading guard).

emit() turns one file into the rows of one tree. The split into provisions reuses the lint
engine splitter (lawlint.adapters.core.split_text, read only) on the same lines the legacy
index used, so tree provisions and index provisions are counted on one basis; every byte range
is recomputed here on the NFC / LF text so the tree replays exactly.

Tree shape: instrument root -> [note: front matter] [heading: title line] [note: publisher
key list] then the chunks in file order: preamble, provision (owns its words, childless),
annex; division containers from the splitter context, each with a heading leaf over its
marker lines; any other non-blank line run is a furniture leaf. Nothing is invented: every
node covers bytes of the file.
Keys come from the identity core on main (compiler/ids through idkeys.py)."""
from __future__ import annotations

import difflib
import hashlib
import os
import re
import sys
import unicodedata

try:   # the pinned lint engine (compiler/frontends/LINT_ENGINE_PIN); GLC_LINT_ENGINE overrides it
    from compiler.frontends.lint_engine import engine_on_path
except ImportError:   # imported with compiler/frontends, not the repository root, on sys.path
    from lint_engine import engine_on_path
ENGINE = engine_on_path()
from lawlint.adapters.core import read_frontmatter   # noqa: E402
from .split import split_text   # noqa: E402
from ..common import margin_captions as MC   # noqa: E402
from .desig import classify_line, STRUCT_UNITS   # noqa: E402
from .interleaved import anchors, ANCHOR, _cells as CELLS   # noqa: E402

from ..common.item_label import item_label
from ..common.printed_label import printed_label
from ..common.survival import surviving_depth
from ..common.furniture import running_furniture, PAGE_NO
from ..common import page_furniture  # noqa: E402
from ..common.furniture import trailing_for, place_date_line, signature_start  # noqa: E402
from ..common.heading_sets import headings_for  # noqa: E402
from ..common.span_close import close_span, unowned  # noqa: E402
from . import ADAPTER_VERSION   # noqa: E402

PARSER = "gazette/" + ADAPTER_VERSION
MEDIA = "text/markdown"
_HERE = os.path.dirname(os.path.abspath(__file__))


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _impl():
    h = hashlib.sha256()
    for f in sorted(os.listdir(_HERE)):
        if f.endswith(".py"):
            with open(os.path.join(_HERE, f), "rb") as fh:
                h.update(f.encode() + b"\0" + fh.read())
    # Shared boundaries and their marker tables affect the chosen spans.
    for name in ('../common/printed_label.py', '../common/cjk_numerals.py', '../common/label_numbers.py',
                 '../common/item_label.py', '../common/boundaries.py', '../common/furniture.py', '../common/page_furniture.py', '../common/heading_sets.py',
                 '../common/span_close.py', '../common/survival.py', '../../tests/shared/absorb.py'):
        with open(os.path.join(_HERE, name), 'rb') as fh:
            h.update(name.encode() + b"\0" + fh.read())
    return h.hexdigest()


IMPL = _impl()
KEYLIST = re.compile(r"^- [^:\n]{1,48} ?: \S")   # '- Nature : Arrete' (JO) and '- Fundstelle: BGBl. I' (BGBl)
BODY_HEAD = re.compile(r"^#{2,6}\s*(text|texte|wortlaut)\s*$", re.I)
# a publisher note that the text layer's line order is not the reading order (two-column pages interleaved):
# the provisions are read from their designation cells (interleaved.py), each partly (quality parse_partial);
# where fewer than two designations are read, the text stays one whole-text provision (abstain)
INTERLEAVED = re.compile(r"zweispaltige Seiten erscheinen verschränkt|columns? (?:are |appear )?interleaved", re.I)
# the publisher's note on how a text without that warning was read (BGBl: OCR of page images, or the PDF text
# layer): an extraction note of the front, not body text
EXTRACTED = re.compile(r"^Text: OCR \(Tesseract, \w+\) der Seitenbilder der PDF-Ausgabe\b|"
                       r"^Text aus der PDF-Datei \(Textschicht\)\.\s*$")
ANNEX = {"ann", "sch", "app", "anl", "anx", "annex", "schedule", "anhang", "anexo", "bijlage"}
REPEALED = re.compile(r"^\W*(?:art\.?[^-]{0,20}-\s*)?\(?(abrog[ée]s?|repealed|aufgehoben|weggefallen|"
                      r"revogad[oa]s?|derogad[oa]s?|vervallen|abrogad[oa]s?)\)?\W*$", re.I)


def as_text(data: bytes) -> bytes:
    """The text the tree indexes: NFC of the UTF-8 source with CR LF / CR made LF (C01 replay)."""
    s = data.decode("utf-8")
    return unicodedata.normalize("NFC", s.replace("\r\n", "\n").replace("\r", "\n")).encode("utf-8")


def line_offsets(lines):
    off, p = [], 0
    for ln in lines:
        off.append(p)
        p += len(ln.encode("utf-8")) + 1
    return off


def trim(A: bytes, s: int, e: int):
    """Shrink [s, e) to its non-blank bytes; None when blank."""
    while s < e and A[s:s + 1] in (b" ", b"\n", b"\t", b"\f"):
        s += 1
    while e > s and A[e - 1:e] in (b" ", b"\n", b"\t", b"\f"):
        e -= 1
    return (s, e) if s < e else None


def _marker(t: str) -> bool:
    c = classify_line(t)
    if t.startswith("#") or (c and c[0] in STRUCT_UNITS) or FR_ORD_PART.match(t):
        return True
    return (not c and len(t) <= 120 and not t.endswith((";", ",")) and
            bool(re.match(r"^[^\W\d_]{3,}\.?\s+(\d+[a-z]?|[IVXLCDM]+)(?:[.:]|\s|$)", t)))


def _caps_title(t: str) -> bool:
    """A title line set in capitals (at least three letters, no lower-case letter, not itself a marker line)."""
    return (len(t) <= 400 and sum(ch.isalpha() for ch in t) >= 3 and t == t.upper() and not _marker(t)
            and not t.startswith("#"))


def split_gap(A: bytes, g):
    """A gap before newly opened divisions is [lead marker lines][orphan text][trailing marker lines]. The heading
    of the new division is only the trailing marker lines ('#' lines or structure lines, each with at most one
    short title line after it); the text before them is a provision the splitter did not mark, and the '#' lines
    in front of that text are its own marker. Returns (lead, orphan, trail) byte ranges, each None when absent."""
    s0, e0 = g
    ls, p = [], s0
    for ln in A[s0:e0].split(b"\n"):
        if ln.strip():
            ls.append((p, p + len(ln), ln.decode("utf-8", "replace").strip()))
        p += len(ln) + 1
    h, titles = len(ls), 0
    while h > 0:
        t = ls[h - 1][2]
        if h < len(ls) and re.match(r'^#{1,6}\s+Article\s+(?:[LRD]\.?\s*)?\d', t):
            # The following short sentence is the body of the printed
            # article, not its caption before the next chapter or title.
            if titles and ls[h][2].endswith(('.', ';', ':')):
                h += 1
                break
        if _marker(t):
            titles = 0
        elif titles == 0 and h >= 2 and _marker(ls[h - 2][2]) and len(t) <= 200:
            titles = 1
        elif titles == 0 and _caps_title(t):
            # a title in capitals running over several lines under its marker line ('Chương I' / 'SỬA ĐỔI, BỔ
            # SUNG ...' / 'NGHỊ ĐỊNH SỐ 52/2025/NĐ-CP ...'): every capital line belongs to the heading
            j = h - 1
            while j > 0 and h - j < 8 and _caps_title(ls[j - 1][2]):
                j -= 1
            if j > 0 and _marker(ls[j - 1][2]):
                titles, h = 1, j
                continue
            break
        else:
            break
        h -= 1
    if h == 0 or (h == len(ls) and len(ls) <= 3):
        return None, None, g
    trail = trim(A, ls[h][0], e0) if h < len(ls) else None
    k = 0
    while k < h - 1 and ls[k][2].startswith("#"):
        k += 1
    lead = trim(A, ls[0][0], ls[k - 1][1]) if k else None
    return lead, trim(A, ls[k][0], ls[h - 1][1]), trail


def heading_spans(A, span):
    """Stacked Markdown captions even when only one division was indexed."""
    a, b = span
    if A[a:a+1] == b'#' and b'\n#' in A[a:b]:
        titles = list(re.finditer(rb'(?m)^#{1,6}[ \t]+(?:sous[ -])?(?:livre|titre|chapitre|section|partie)\b',
                                  A[a:b], re.I))
        if len(titles) > 1 and (titles[0].start() == 0 or
                re.fullmatch(rb'#{1,6}\s+Article', A[a:a+titles[0].start()].strip())):
            cuts = [a] + [a+m.start() for m in titles[1:]] + [b]
            return [trim(A, s, e) for s,e in zip(cuts,cuts[1:])]
    return [span]


def marker_groups(A: bytes, g, n: int):
    """Split a heading gap into n groups, each starting at a marker line ('## Titre IV : ...', '### Chapitre Ier
    : ...'); None unless the gap holds exactly n marker lines and begins with one."""
    if n < 2:
        return None
    s0, e0 = g
    starts, p = [], s0
    for ln in A[s0:e0].split(b"\n"):
        t = ln.decode("utf-8", "replace").strip()
        if t and _marker(t):
            starts.append(p)
        elif t and not starts:
            return None
        p += len(ln) + 1
    if len(starts) != n:
        return None
    return [trim(A, a, starts[k + 1] if k + 1 < n else e0) for k, a in enumerate(starts)]


LIST_SUBJ = re.compile(r"^#+\s*List of Subjects\b")
BOLD_SEC = re.compile(r"^\*\*§ \d+\.[0-9A-Za-z][^*\n]{0,46}\*\* *$")
_FULL_SEC = re.compile(r"^\W*(?:§|sec\.|section)\s*(\d+\.[A-Za-z]\w*(?:-\w+)*)", re.I)


def full_step(path, lines, i):
    """'§ 165.T08-0912' (a temporary CFR section): the grammar reads the number 165 only; the step keeps the whole
    printed section number."""
    if not path or i < 0 or i >= len(lines) or not re.match(r"^(par|sec):\d+$", path[-1]):
        return list(path)
    m = _FULL_SEC.match(lines[i].strip())
    if not m or not m.group(1).startswith(path[-1].split(":")[1] + "."):
        return list(path)
    return list(path[:-1]) + ["sec:" + m.group(1)]


SUBPART_LINE = re.compile(r"^(#+\s*)?Subpart\s+[A-Z0-9]+\b")
INSTR_LINE = re.compile(r"^\d+\.\s+(The|In|Revise|Amend|Add|Remove|Redesignate|Section|Part|Subpart|Appendix)\b")


def head_first(A: bytes, orphan, step: str, instr: bool = False):
    """(heading range, rest range or None) when the first line of an orphan gap is the structure line that the
    splitter read as the new division's context step ('PART 33--...' for part:33); else None. With instr the
    rest must open with a numbered amending instruction ('1. The authority citation for part 39 ...'), so a
    title line under a chapter line ('CAPITULO XIII' / 'Del cumplimiento ...') stays in the heading."""
    s0, e0 = orphan
    ln = A[s0:e0].split(b"\n", 1)[0]
    t = ln.decode("utf-8", "replace").strip()
    c = classify_line(t)
    if not c or c[0] not in STRUCT_UNITS or ("%s:%s" % (c[0], c[1])).lower() != step.lower():
        return None
    h = trim(A, s0, s0 + len(ln))
    rest = trim(A, s0 + len(ln), e0)
    if rest and _PART_LINE.match(t) and A[h[1]:rest[0]].count(b"\n") == 1:
        # 'PART 4--ORGANIZATION AND FUNCTIONS, AVAILABILITY AND RELEASE OF' / 'INFORMATION, CONTRACTING OUTREACH
        # PROGRAM': the capital title wrapped onto the next line stays in the heading (FLAG-60115)
        ln2 = A[rest[0]:rest[1]].split(b"\n", 1)[0]
        w = ln2.decode("utf-8", "replace").strip()
        if (w.upper() == w and re.search(r"[A-Z]{3}", w) and len(w) <= 120 and not classify_line(w) and
                not INSTR_LINE.match(w)):
            h = (h[0], trim(A, rest[0], rest[0] + len(ln2))[1])
            rest = trim(A, rest[0] + len(ln2), rest[1])
            if not rest:
                return None
    if instr:
        # structure lines straight below ('## Subpart C--Standards ...') stay in the heading
        while rest:
            ln2 = A[rest[0]:rest[1]].split(b"\n", 1)[0]
            first = ln2.decode("utf-8", "replace").strip()
            if INSTR_LINE.match(first):
                break
            c2 = classify_line(first)
            if not (c2 and c2[0] in STRUCT_UNITS) and not SUBPART_LINE.match(first):
                return None
            h = (h[0], trim(A, rest[0], rest[0] + len(ln2))[1])
            rest = trim(A, rest[0] + len(ln2), rest[1])
        if not rest:
            return None
    return h, rest


EXPL_LINE = re.compile(r"^(algemene\s+|artikelsgewijze\s+)?(toelichting|memorie van toelichting|nota van toelichting|"
                       r"explanatory( note| memorandum)?|uzasadnienie|penjelasan)\b[\s:.]*$", re.I)
STRUCT_LINE = re.compile(r"^(hoofdstuk|titel|deel|afdeling|paragraaf|bab|bagian|rozdzia[łl]|dzia[łl])\s+"
                         r"([IVXLCDM]+|\d+[a-z]?)\b[.:]?(\s|$)", re.I)   # chapter words the splitter does not read
ANNEX_LINE = re.compile(r"^(bijlage|anexo|anexos|annex|annexe|anlage|anhang|za[łl][aą]cznik|schedule|appendix|"
                        r"lampiran|allegato|p[řr][íi]loha|liite|mell[ée]klet|anex[aă]|prilog|bilaga|bilag)\b", re.I)


def orphan_pieces(A: bytes, r):
    """Boundary lines inside unmarked gap text, as the splitter would read them without its title-length rule:
    structure lines ('Hoofdstuk II Vergoedingen'), '#' lines ('## Section 3'), stand-alone article lines
    ('Artikel 2 presentiegeld en reiskosten': at most 120 characters, not ending in ';' ',' '.') and annex heads
    ('Bijlage ...'). After an annex head only another annex head splits. Returns [(kind, s, e, info)] with kind
    'text' (before the first boundary), 'struct', 'sec', 'head', 'art', 'annex', 'expl' (an explanatory head such
    as 'Toelichting': ends an annex); s..e is the boundary line for struct/sec/head/expl and the whole piece for
    text/art/annex."""
    s0, e0 = r
    marks, p, in_annex = [], s0, False
    for ln in A[s0:e0].split(b"\n"):
        t = ln.decode("utf-8", "replace").strip()
        kind = info = None
        if t:
            if EXPL_LINE.match(t.lstrip("#*_ ").strip()):
                kind, in_annex = "expl", False
            elif (ANNEX_LINE.match(t.lstrip("#*_ ")) and len(t) <= 300 and not t.endswith((";", ",")) and
                  not re.match(r"^[#*_ ]*\w+\s*:", t)):         # 'bijlage: de bij ...' is a defined term
                kind, in_annex = "annex", True
            elif not in_annex:
                c = classify_line(t.lstrip("#").strip()) if t.startswith("#") else classify_line(t)
                if t.startswith("#"):
                    kind = ("sec" if c and c[0] == "sec" else "art" if c and c[0] == "art" else
                            "struct" if c and c[0] in STRUCT_UNITS else "head")
                elif c and c[0] in STRUCT_UNITS and len(t) <= 200:
                    kind = "struct"
                elif not c and STRUCT_LINE.match(t) and len(t) <= 200 and not t.endswith((";", ",", ".")):
                    m = STRUCT_LINE.match(t)
                    kind, c = "struct", (m.group(1).lower(), m.group(2), t[m.end(2):], "")
                elif (c and c[0] == "art" and len(t) <= 120 and not t.endswith((";", ",", ".")) and
                      not re.match(r"^[,;(]", (c[2] or "").strip())):
                    kind = "art"
                info = c
        if kind:
            marks.append((kind, p, p + len(ln), info))
        p += len(ln) + 1
    out, prev = [], s0
    if not marks or marks[0][1] > s0:
        first = marks[0][1] if marks else e0
        r0 = trim(A, s0, first)
        if r0:
            out.append(("text", r0[0], r0[1], None))
    for j, (kind, a, b, info) in enumerate(marks):
        nxt = marks[j + 1][1] if j + 1 < len(marks) else e0
        if kind in ("art", "annex"):
            rr = trim(A, a, nxt)
        else:
            rr = trim(A, a, b)
        if rr:
            out.append((kind, rr[0], rr[1], info))
        if kind not in ("art", "annex"):
            rest = trim(A, b, nxt)
            if rest:
                out.append(("text", rest[0], rest[1], None))
    return out


_AMEND_VERB = re.compile(r"\b(?:is|are) (?:amended|revised|added|removed|redesignated)\b|\b(?:continues|continue) to "
                         r"(?:be )?read\b|\bto read as follows\b")


# the part a direction is about: "1. The authority citation for part 163 ...", "2. Part 10 is amended",
# "3. The heading of part 4 ..." (a part named later in the sentence is only a reference)
_DIR_PART = re.compile(r"^\d+[A-Za-z]?\.\s+(?:the\s+)?(?:(?:authority\s+citation|heading|table\s+of\s+contents)\s+(?:for|of)\s+)?parts?\s+(\d+[A-Za-z]?)\b", re.I)


def in_part(path, step):
    """A numbered direction ('amend:1') inside 'PART 337': the numbering restarts in each part of a joint
    document, so the part is the first step of its address ('part:337/amend:1')."""
    if path and path[0].startswith("amend:") and step and str(step).startswith("part:"):
        return [step] + list(path)
    return path


def gap_path(A: bytes, r, n):
    """Path and label of an orphan piece: the first line naming an article, else a counted gap number."""
    for ln in A[r[0]:r[1]].decode("utf-8", "replace").split("\n"):
        c = classify_line(ln.strip())
        if c and c[0] == "art" and not ln.lstrip().startswith("#"):
            return ["art:%s" % c[1]], None
    first = next((ln.strip() for ln in A[r[0]:r[1]].decode("utf-8", "replace").split("\n") if ln.strip()), "")
    head = " ".join(A[r[0]:r[1]].decode("utf-8", "replace")[:400].split())
    m = INSTR_LINE.match(first)
    if m and _AMEND_VERB.search(head):
        # a numbered amending direction ('3. The authority citation for part 227 continues to read as
        # follows:'): its printed number is its address (FLAG-60115)
        # the part it names comes first: the step on the stack may be a part left earlier (FLAG-60115)
        pm = _DIR_PART.search(first)
        lead = ["part:" + pm.group(1)] if pm else []
        return lead + ["amend:" + first.split(".", 1)[0]], None
    return ["gap:%d" % n], None


def direction_pieces(A: bytes, r):
    """The numbered amending directions in the text after a part's heading, one range each ('12. The authority
    citation for part 73 is revised ...' / 'Authority: ...' then '13. Section 73.34 is amended ...'): each
    direction after a blank line starts a new piece (B1.3, 95-7491)."""
    s0, e0 = r
    cuts, p, prev_blank = [], s0, True
    for ln in A[s0:e0].split(b"\n"):
        t = ln.decode("utf-8", "replace").strip()
        if SUB_MARK.match(t) or (SUBPART_LINE.match(t) and NEXT_US.match(t) and
                                 len(t) <= 240 and not A[p+len(ln):e0].strip()):
            if p > s0:
                cuts.append(p)
            cuts.append(p + len(ln))  # Do not extend the heading over a following body.
        elif p > s0 and prev_blank and (DIRECTION_OPEN.match(t) or INSTR_LINE.match(t) and _DIRECTION.match(t)):
            cuts.append(p)
        prev_blank = not t or t == "0"
        p += len(ln) + 1
    out, a = [], s0
    for k in cuts + [e0]:
        piece = trim(A, a, k)
        if piece:
            out.append(piece)
        a = k
    return out


def replacement_run(lines, chunks, start):
    # Plain PART with or without Markdown discussion. Require a numbered direction
    # naming each set-out section; a section in a citation is not a new owner.
    if chunks[0]["path"] == ["pre"]:
        start = chunks[0]["line_start"] - 1
        chunks = chunks[1:]
    if len(chunks) < 2:
        return None
    ctx = chunks[0]["context"] or []
    if len(ctx) != 1 or not ctx[0].startswith("part:"):
        return None
    part = next((i for i in range(chunks[0]["line_start"] - 2, start - 1, -1)
                 if re.match(r"^PART " + re.escape(ctx[0][5:]) + r"[-—]", lines[i])), None)
    if part is None:
        return None
    out = []
    if any(line.strip() for line in lines[start:part]):
        out.append(dict(path=["pre"], context=[], a=start, b=part))
    lower = part + 1
    owners = set()
    for c in chunks:
        i = c["line_start"] - 1
        m = re.match(r"^Sec\. (\d+\.\d+)\s+", lines[i])
        if not m or not m[1].startswith(ctx[0][5:] + "."):
            return None
        if c["context"] != ctx or c["path"] != ["sec:" + m[1]]:
            return None
        j = next((k for k in range(i - 1, lower - 1, -1) if re.match(r"^\s*\d+\.\s", lines[k])), None)
        if j is None:
            return None
        direction = " ".join(" ".join(lines[j:i]).split())
        if not direction.endswith("read as follows:") or not re.search(
                r"\b(?:Section|Sec\.) " + re.escape(m[1]) + r"\b", direction):
            return None
        if lower > part + 1:
            out[-1]["b"] = j
        path = ["amend:" + direction.split()[0][:-1]]
        if path[0] in owners:
            return None
        owners.add(path[0])
        out.append(dict(path=path, context=ctx, a=j, b=i))
        out.append(dict(path=c["path"], context=ctx, a=i, b=len(lines), quoted_by=path))
        lower = i + 1
    tail = next((i for i in range(lower, len(lines)) if lines[i].startswith(("[FR Doc.", "    By direction of "))), None)
    if tail is not None:
        out[-1]["b"] = tail
        out.append(dict(path=["cont"], context=[], a=tail, b=len(lines)))
    return out


_PAREN_NUMBER = re.compile(r"^\*\*(§ (\d+\.\d+[A-Za-z]?(?:\([a-zA-Z0-9]+\))+(?:-[a-zA-Z0-9]+)+))\*\*\s*$")


def register_chunk(c, lines):
    i = c['line_start'] - 1
    path = full_step(c['path'], lines, i)
    lab = c.get('label_raw')
    # The splitter can give the right path but end the span at the
    # first number or even inside the second word. Require agreement
    # with that path and preserve the exact printed prefix.
    if lab and path and lab.lower().startswith(('artículo', 'articulo', 'phụ l')):
        line = lines[i].lstrip('# *\t')
        if line.startswith(lab) and (d := classify_line(line)) and d[0] + ':' + d[1] == path[-1]:
            label = (line[:-len(d[2])] if d[2] else line).rstrip()
            if len(label) > len(lab) and (label == printed_label(line) or
                    re.fullmatch(r'PHỤ LỤC\s+(?:[IVXLCDM]+|[0-9]+)[.:]?', label, re.I)):
                lab = label
    # In Register display labels the parentheses *preceding a hyphen*
    # can be part of the identifier, not the start of a subparagraph.
    m = _PAREN_NUMBER.fullmatch(lines[i])
    if m and path and path[-1] == 'par:' + m[2].partition('(')[0]:
        path[-1], lab = 'par:' + m[2], m[1]
    return dict(path=path, label_raw=lab, context=list(c.get('context') or []), a=i, b=c['line_end'])


_BOLD_NUM = re.compile(r"^\*\*§ (\d+\.[0-9A-Za-z][0-9A-Za-z.-]*?)\.?(?:\*\*| )")
_DIRECTION = re.compile(r"^\s*(\d+)\.\s")
_PART_LINE = re.compile(r"^(?:#+\s*)?PART \d+\w*\s*(?:[-\u2014\u2013]|$)")


def _cued(lines, i):
    """Line index of the numbered direction just before the bold section line i that sets it out ('8. Section
    52.524 is revised to read as follows:' before '**§ 52.524**'), else None (FLAG-10260)."""
    num = _PAREN_NUMBER.fullmatch(lines[i])
    m = _BOLD_NUM.match(lines[i]) or num
    if not m:
        return None
    j = next((k for k in range(i - 1, -1, -1) if lines[k].strip()), None)
    if j is None or not _DIRECTION.match(lines[j].removeprefix('Par. ')) or not lines[j].rstrip().endswith("read as follows:"):
        return None
    if not re.search(r"(?:\bSections?|\bSec\.|§§?)\s*" + re.escape(num[2] if num else m[1]) + r"(?![0-9A-Za-z]|\.\d)", lines[j]):
        return None
    return j


def _fence(lines, a, ch):
    """A Markdown discussion ('## § 52.524 Compliance Schedules') over bold section lines that numbered
    directions set out: the discussion is preamble and the sections are read from the 'List of Subjects'
    heading (else the 'PART' line, else the first direction), so that a summary and the replacement it
    describes do not share one address (FLAG-10260). None when there is no such direction or no overlap."""
    cued = [i for i in range(a, len(lines)) if BOLD_SEC.match(lines[i]) and _cued(lines, i) is not None]
    if not cued:
        return None
    b0 = cued[0]
    k = next((i for i in range(b0 - 1, a, -1) if LIST_SUBJ.match(lines[i])), None)
    if k is None:
        k = next((i for i in range(b0 - 1, a, -1) if _PART_LINE.match(lines[i])), None)
    if k is None:
        k = _cued(lines, b0)
    base = ch if ch and len(ch) >= 2 else split_text(lines[a:], first_line=a + 1, md_only=False, allow_one=True)
    before = {tuple(c["path"]) for c in base or [] if c["path"] != ["pre"] and c["line_start"] - 1 < k}
    after = {tuple(c["path"]) for c in base or [] if c["line_start"] - 1 >= k}
    if ch and len(ch) >= 2 and not (before & after):
        return None
    alt = split_text(lines[k:], first_line=k + 1, md_only=False, allow_one=True)
    if not alt or not any(c["path"] != ["pre"] for c in alt):
        return None
    if alt[0]["path"] == ["pre"]:
        alt[0] = dict(alt[0], line_start=a + 1)
    else:
        alt = [dict(path=["pre"], context=[], line_start=a + 1, line_end=k)] + alt
    return alt


FR_HEAD = re.compile(r"^\[Federal Register\b")
FR_LEAD = re.compile(r"^\s*(?:List of Subjects\b|For the reasons (?:set out|set forth|stated|discussed) in the preamble)")


def fr_preamble(lines, a, chunks):
    """US Federal Register text (not Markdown): the discussion before 'List of Subjects' (else 'For the reasons
    set forth in the preamble') up to the first 'PART' line or numbered direction after it is preamble, not
    an unmarked provision (FLAG-60115). Unchanged when the text has no '[Federal Register' line, no such line
    is read before the first section, or the preamble chunk would not grow."""
    if not chunks or not any(FR_HEAD.match(ln) for ln in lines[a:a + 30]):
        return chunks
    i0 = 1 if chunks[0]["path"] == ["pre"] else 0
    if i0 >= len(chunks) or "sb" in chunks[i0]:
        return chunks
    lo = chunks[0]["b"] if i0 else a
    hi = chunks[i0]["a"]
    k = next((i for i in range(lo, hi) if lines[i].lstrip().startswith("List of Subjects")), None)
    if k is None:
        k = next((i for i in range(lo, hi) if FR_LEAD.match(lines[i])), None)
    if k is None:
        if not i0 and (heads := register_fields(lines, a, hi)):
            return heads + chunks[i0:]
        return chunks
    j = next((i for i in range(k + 1, hi) if _PART_LINE.match(lines[i].strip()) or INSTR_LINE.match(lines[i].strip())),
             hi)
    if i0:
        if j <= chunks[0]["b"]:
            return chunks
        return [dict(chunks[0], b=j)] + chunks[1:]
    return [dict(path=["pre"], label_raw=None, context=[], a=a, b=j)] + chunks


def fr_end_direction(lines, a, chunks):
    """US Federal Register text (not Markdown): a numbered direction that ends a section's span after the
    '* * * * *' line and sets out a new part ('16. Title 40 is amended by adding part 74 to read as follows:'
    before 'PART 74--...') is not text of that section: it is its own provision (B1.7 #24)."""
    if not chunks or not any(FR_HEAD.match(ln) for ln in lines[a:a + 30]):
        return chunks
    seen = {tuple(c["path"]) for c in chunks}
    out = []
    for c in chunks:
        if "sb" in c or c.get("note_role") or c.get("head_role") or _kind(c["path"]) != "provision":
            out.append(c)
            continue
        nb = [j for j in range(c["a"] + 1, c["b"]) if lines[j].strip()]
        j = next((k for k in reversed(nb[-4:]) if _DIRECTION.match(lines[k])
                  and re.match(r"^\d+\.\s+(?:Title|Chapter|Part|Subpart|Section|Appendix|The|In)\b", lines[k].strip())),
                 None)
        if j is None:
            out.append(c)
            continue
        before = [k for k in nb if k < j]
        direction = " ".join(" ".join(lines[j:c["b"]]).split())
        if (not before or lines[before[-1]].strip() != "* * * * *" or not _AMEND_VERB.search(direction)
                or not direction.endswith(("read as follows:", "to read:", "as follows:"))):
            out.append(c)
            continue
        path = _dir_path(lines[j], c.get("context"))
        if tuple(path) in seen:
            out.append(c)
            continue
        seen.add(tuple(path))
        out.append(dict(c, b=j))
        out.append(dict(path=path, label_raw=None, context=list(c.get("context") or []), a=j, b=c["b"]))
    return out


def bold_quotes(lines, chunks):
    """A bold section line set out by the numbered direction just before it: the direction is its own
    provision ('amend:8') and the section the text it quotes (FLAG-10260)."""
    out, owners = [], set()
    for c in chunks:
        if not out or "sb" in c or c.get("head_role") or c.get("note_role") or not BOLD_SEC.match(lines[c["a"]]):
            out.append(c)
            continue
        j = _cued(lines, c["a"])
        prev = out[-1]
        path = _dir_path(lines[j], c["context"]) if j is not None else None
        if j is None or not (prev["a"] <= j < c["a"]) or "sb" in prev or tuple(path) in owners:
            out.append(c)
            continue
        owners.add(tuple(path))
        if prev["a"] == j:
            out.pop()
        elif j < prev["b"]:
            out[-1] = dict(prev, b=j)
        out.append(dict(path=path, label_raw=None, context=list(c["context"]), a=j, b=c["a"]))
        out.append(dict(c, quoted_by=path))
    return out


def _dir_path(direction, context):
    """Address of a numbered direction: 'amend:<n>' under the part it names first, else the part it stands in
    (the numbering restarts in each part of a joint document)."""
    direction = direction.strip().removeprefix('Par. ')
    n = _DIRECTION.match(direction)[1]
    pm = _DIR_PART.search(direction.strip())
    part = ("part:" + pm.group(1)) if pm else next((x for x in context or [] if str(x).startswith("part:")), None)
    return ([part] if part else []) + ["amend:" + n]


def fr_directions(lines, a, chunks):
    """US Federal Register text (not Markdown): a numbered direction at the end of a section's span that sets out
    the next section ('11. Section 172.429 ... is revised to read as follows:' before 'Sec. 172.429') closes the
    open section; the direction is its own provision and the next section the text it quotes (B1.7 #3)."""
    if not chunks or not any(FR_HEAD.match(ln) for ln in lines[a:a + 30]):
        return chunks
    out, owners = [], set()
    for i, c in enumerate(chunks):
        nxt = chunks[i + 1] if i + 1 < len(chunks) else None
        m = re.match(r"^Sec\. (\d+\.[0-9A-Za-z-]+)", lines[nxt["a"]]) if nxt and nxt["a"] < len(lines) else None
        if (m is None or "sb" in c or "sb" in nxt or c.get("note_role") or c.get("head_role") or nxt.get("quoted_by")
                or _kind(c["path"]) != "provision" or c["path"][-1:] == ["cont"] or nxt["a"] < c["b"]
                or any(l.strip() for l in lines[c["b"]:nxt["a"]])):
            out.append(c)
            continue
        j = next((k for k in range(c["b"] - 1, c["a"], -1) if _DIRECTION.match(lines[k])
                  and INSTR_LINE.match(lines[k].strip())), None)
        if j is None or c["b"] - j > 8:
            out.append(c)
            continue
        direction = " ".join(" ".join(lines[j:c["b"]]).split())
        if (not direction.endswith(("read as follows:", "to read:")) or not _AMEND_VERB.search(direction)
                or not re.search(r"\b(?:Sections?|Sec\.|\u00a7\u00a7?) ?" + re.escape(m[1]) + r"(?![0-9A-Za-z]|\.\d)",
                                 direction)):
            out.append(c)
            continue
        path = _dir_path(lines[j], c.get("context"))
        if tuple(path) in owners:
            out.append(c)
            continue
        owners.add(tuple(path))
        out.append(dict(c, b=j))
        out.append(dict(path=path, label_raw=None, context=list(c.get("context") or []), a=j, b=c["b"]))
        chunks[i + 1] = dict(nxt, quoted_by=path)
    return out


def _bold_collapsed(lines, a, ch):
    """True when two or more bold section lines ('**§ 17.1000**') after line a fall in one chunk of ch (or ch
    has fewer than two chunks): the text's sections were not read."""
    bold = [i for i in range(a, len(lines)) if BOLD_SEC.match(lines[i])]
    if len(bold) < 2:
        return False
    if not ch or len(ch) < 2:
        return True
    for k, c in enumerate(ch):
        s0 = c["line_start"] - 1
        e0 = min(c["line_end"], ch[k + 1]["line_start"] - 1) if k + 1 < len(ch) else len(lines)
        if sum(1 for x in bold if s0 <= x < e0) >= 2:
            return True
    return False


FR_DOC = re.compile(r"^\[FR Doc\.? .*\bFiled\b")
FR_SIGN = re.compile(r"^\s*(?:Issued in |By direction of |By order of |By the Commission|Dated: |Signed (?:at|in) )")
_MINOR = {"of", "the", "and", "for", "on", "in", "to", "a", "an", "&"}


def _agency_line(t):
    """'Federal Communications Commission.': a short line of capitalised words ending in a full stop."""
    t = t.strip()
    w = t[:-1].split()
    return (t.endswith(".") and 2 <= len(w) <= 8 and len(t) <= 80 and "(" not in t
            and all(x[0].isupper() or x.lower() in _MINOR for x in w))


def fr_tail(lines, chunks):
    """US Federal Register closing: the '[FR Doc. ... Filed ...]' line is publisher furniture (path 'cont'), and
    the signing lines just before it ('Issued in Renton, ...', the signer and title; or the agency line
    'Federal Communications Commission.') are a signature chunk (path 'sign'); the last chunk ends before
    them (B1.7). Unchanged when the last chunk is already furniture or no such line is read."""
    if not chunks or chunks[-1]["path"] == ["cont"] or "sb" in chunks[-1]:
        return chunks
    a0 = chunks[-1]["a"]
    i = next((k for k in range(len(lines) - 1, a0, -1) if FR_DOC.match(lines[k])), None)
    if i is None:
        return chunks
    sig = None
    for k in range(i - 1, max(a0, i - 9), -1):
        t = lines[k]
        if FR_SIGN.match(t):
            sig = k
            break
        if len(t) > 110:
            break
    if sig is None:                       # agency line, then up to three short signer/title lines
        seen = 0
        for k in range(i - 1, a0, -1):
            t = lines[k].strip()
            if not t:
                continue
            if len(t) > 110 or t[0] in "*#(|" or t.endswith(":"):
                break
            if _agency_line(t) and not lines[k - 1].strip():
                sig = k
            seen += 1
            if seen >= 4:
                break
    out = [dict(c) for c in chunks]
    end = sig if sig is not None else i
    out[-1]["b"] = min(out[-1]["b"], end)
    if sig is not None:
        out.append(dict(path=["sign"], label_raw=None, context=[], a=sig, b=i))
    out.append(dict(path=["cont"], label_raw=None, context=[], a=i, b=len(lines)))
    return out



ES_HEAD = re.compile(r"^\s*(?:De|Del)\s+(?:la\s+|las\s+|los\s+|lo\s+|quienes\s+)?[a-z\u00e1\u00e9\u00ed\u00f3\u00fa\u00f1]"
                     r"[^.;:,\n]{2,100}$")
ES_ART = re.compile(r"(?i)^\s*art[i\u00ed]culo\s")
ES_DIV = re.compile(r"(?i)^\s*(?:p[a\u00e1]rrafo|secci[o\u00f3]n|cap[i\u00ed]tulo|t[i\u00ed]tulo)\s+"
                    r"(?:[ivxlc]+|\d+)\s*[\u00b0\u00ba]?\.?\s*$")


def register_fields(lines, a, b):
    """Printed or marked-up publication fields. A run-in caption stays
    with its first paragraph rather than cutting off that paragraph."""
    if not any(FR_DOC.match(t) for t in lines[-10:]):
        return None
    i = a
    for field in ('AGENCY', 'ACTION', 'SUMMARY', 'SUPPLEMENTARY INFORMATION'):
        prefix = field + ':'
        j = next((k for k in range(i, min(b, a + 240))
                  if lines[k].startswith((prefix, '## ' + prefix))), None)
        if j is None:
            return None
        i = j + 1
    out = [_chunk(['pre'], a, j)]
    if not lines[j].partition(':')[2].strip():
        out.append(_chunk(['lead'], j, i, head_role='division_heading'))
    return out


def notice_preface(lines, a):
    """The Register field sequence in notices without a section series.

    These are publication fields, not operative paragraphs. Only the
    material following the supplementary caption is the residual body.
    """
    heads = register_fields(lines, a, len(lines))
    if not heads:
        return None
    i = heads[-1]['b']
    tail = fr_tail(lines, [_chunk(['text'], i, len(lines))])
    out = heads
    if tail[0]['b'] <= i or not any(t.strip() for t in lines[i:tail[0]['b']]):
        tail = tail[1:]
    return out + tail


def chunk_tails(lines, chunks):
    """Lines at the end of a chunk that belong to neither it nor the next one: a lone page number after a blank
    line ('4', printed between two pages of a Vietnamese gazette text) is publisher furniture (path 'cont'); a
    short unnumbered Spanish heading line ('De las disposiciones administrativas') just before the next
    'Art\u00edculo' is a heading (B1.4 spots VN 23-2019-nd-cp, MX 5460459). Both keep the chunk's context."""
    out = []
    for i, c in enumerate(chunks):
        nxt = chunks[i + 1] if i + 1 < len(chunks) else None
        if (nxt is None or "sb" in c or "sb" in nxt or c.get("note_role") or c["path"] in (["cont"], ["sign"])
                or nxt["a"] < c["b"] or any(l.strip() for l in lines[c["b"]:nxt["a"]])):
            out.append(c)
            continue
        k = next((j for j in range(c["b"] - 1, c["a"], -1) if lines[j].strip()), None)
        if k is None or k <= c["a"]:
            out.append(c)
            continue
        if PAGE_NO.fullmatch(lines[k]) and lines[k].strip().isdigit() and len(lines[k].strip()) <= 3 and not lines[k - 1].strip():
            out += [dict(c, b=k), dict(path=["cont"], label_raw=None, context=list(c["context"]), a=k, b=c["b"])]
            continue
        f = next((lines[j] for j in range(nxt["a"], min(nxt["b"], len(lines))) if lines[j].strip()), "")
        if (_kind(c["path"]) == "provision" and ES_HEAD.match(lines[k]) and ES_ART.match(f)
                and not lines[k - 1].strip().endswith(":") and len(lines[k].split()) >= 2):
            h = next((j for j in range(k - 1, c["a"], -1) if lines[j].strip()), None)
            if h is not None and ES_DIV.match(lines[h]) and k - h <= 3:
                k = h   # 'P\u00e1rrafo 2\u00b0' / 'Secci\u00f3n I' above the heading line belongs to the heading
            out += [dict(c, b=k), dict(path=list(c["path"]), label_raw=None, context=list(c["context"]), a=k,
                                       b=c["b"], head_role="unnumbered_heading")]
            continue
        out.append(c)
    return out


BARE_WRAP = re.compile(r"^#{1,6}\s*(?:Article|Articles|Art\.?)?\s*$", re.I)


FR_ORD_PART = re.compile(r"^(premi[eè]re|deuxi[eè]me|troisi[eè]me|quatri[eè]me|cinqui[eè]me|sixi[eè]me|septi[eè]me|"
                         r"huiti[eè]me|neuvi[eè]me|dixi[eè]me)\s+partie$", re.I)
_FR_ORD = ["premiere", "deuxieme", "troisieme", "quatrieme", "cinquieme", "sixieme", "septieme", "huitieme",
           "neuvieme", "dixieme"]
# a caption line in a bare wrapper under a new title ('I. - OPERATIONS A CARACTERE DEFINITIF', 'A. - Budget
# général'): a counted letter or numeral, ' - ', and a short title with no sentence punctuation
FR_CAPTION = re.compile(r"^(?:[IVXLC]+|[A-Z])\. - [^\W\d_][^.;:,]{0,80}$")
PLAIN_ART = re.compile(r"^(?:Article|Art\.)\s+(?:\d+|1er|premier)\b", re.I)


def _plain_struct(t):
    c = classify_line(t)
    if c and c[0] in STRUCT_UNITS and not t.startswith("#") and len(t) <= 120:
        return c
    m = FR_ORD_PART.match(t)
    if m:
        w = unicodedata.normalize("NFKD", m.group(1).lower()).encode("ascii", "ignore").decode()
        return ("part", str(_FR_ORD.index(w) + 1), "", "")
    return None


def struct_tails(lines, chunks):
    """Markdown text whose article wrappers ('## Article') carry the division lines in plain text: a structure
    line ('TITRE II') with its title lines in capitals ('LES UNITES DE FORMATION') at the end of a chunk opens a
    division over the chunks after it; it belongs to neither the article before it nor the next one (FLAG-10281).
    A line 'Deuxième partie' with its capital title just above it opens the part over that division. Bare
    wrappers after the title holding only captions ('I. - OPERATIONS A CARACTERE DEFINITIF') are a heading inside
    the new division. A wrapper holding nothing but such lines is publisher furniture. The next article may start
    with its own wrapper or with a plain 'Article 6' line. Not read inside an open quotation, nor after a line
    ending in ':' (amending words quoting a new title), except at the end of the preamble."""
    out, extra, base, ord_ = [], [], None, ["book", "part", "title", "chap", "div", "subdiv", "sect-group"]
    chunks = [dict(x) for x in chunks]
    for i, c in enumerate(chunks):
        nxt = chunks[i + 1] if i + 1 < len(chunks) else None
        if base is not None and list(c.get("context") or []) != base:
            extra, base = [], None
        if extra:
            c = dict(c, context=list(c["context"]) + [x[1] for x in extra])
        k_ = _kind(c["path"])
        hashed = nxt is not None and any(lines[j].startswith("#") for j in range(c["b"], nxt["a"] + 1))
        if (nxt is None or "sb" in c or "sb" in nxt or c.get("head_role") or c.get("note_role")
                or c.get("quoted_by") or k_ not in ("provision", "preamble") or _kind(nxt["path"]) != "provision"
                or nxt.get("quoted_by") or nxt.get("head_role") or nxt.get("note_role")
                or nxt["a"] < c["b"] or not (hashed or PLAIN_ART.match(lines[nxt["a"]].strip()))
                or any(lines[j].strip() and not lines[j].startswith("#") for j in range(c["b"], nxt["a"]))):
            out.append(c)
            continue
        nb = [j for j in range(c["a"], c["b"]) if lines[j].strip()]
        cap = len(nb)       # captions in bare wrappers at the end: nb[cap:]
        while True:
            q = cap
            while q > 0 and FR_CAPTION.match(lines[nb[q - 1]].strip()) and cap - q < 3:
                q -= 1
            if q < cap and q > 0 and BARE_WRAP.match(lines[nb[q - 1]]):
                cap = q - 1
                continue
            break
        h = cap
        while h > 0 and _caps_title(lines[nb[h - 1]].strip()) and cap - h < 4:
            h -= 1
        st = _plain_struct(lines[nb[h - 1]].strip()) if h > 0 else None
        if st is None or h < 2 or lines[nb[h - 1] - 1].strip():
            out.append(c)
            continue
        steps, s0 = [st], h - 1                      # nb[s0] is the first structure line
        if st[0] != "part":
            g = s0
            while (g > 0 and _caps_title(lines[nb[g - 1]].strip()) and not FR_ORD_PART.match(lines[nb[g - 1]].strip())
                   and s0 - g < 4):
                g -= 1
            if g > 1 and g < s0 and FR_ORD_PART.match(lines[nb[g - 1]].strip()) and not lines[nb[g - 1] - 1].strip():
                s0 = g - 1
                steps = [_plain_struct(lines[nb[s0]].strip()), st]
        k = nb[s0]
        prev = lines[nb[s0 - 1]].strip()
        body = "\n".join(lines[c["a"]:k])
        wrapper = all(BARE_WRAP.match(lines[j]) for j in nb[:s0])   # bare '## Article', no number
        if ((prev.endswith((":", ",", ";")) and k_ != "preamble" and not wrapper)
                or _guillemet_open(body) or any(x[0] not in ord_ for x in steps)):
            out.append(c)
            continue
        ctx0 = list(c["context"][:len(c["context"]) - len(extra)]) if extra else list(c["context"])
        for x in steps:
            lv = ord_.index(x[0])
            while extra and extra[-1][0] >= lv:
                extra.pop()
            extra.append((lv, "%s:%s" % (x[0], x[1])))
        base = list(chunks[i + 1].get("context") or [])
        if hashed:
            w = next(j for j in range(c["b"], nxt["a"] + 1) if lines[j].startswith("#"))
            chunks[i + 1]["a"] = w        # the next article's own '## Article' wrapper stays with it
        if wrapper:
            out.append(dict(path=["cont"], label_raw=None, context=list(c["context"]), a=c["a"], b=k))
        else:
            out.append(dict(c, b=k))
        if cap < len(nb):
            # the captions under the new title, with their bare wrappers: a heading inside the new division
            hc = ctx0 + [x[1] for x in extra]
            out.append(dict(path=list(c["path"]), label_raw=None, context=hc, a=nb[cap], b=c["b"],
                            head_role="caption"))
    return out


# a structure line of the next subdivision: French 'Chapitre II', 'Section 2 : Papier ...', 'Sous- section 2 : De la
# section ...' (a numbered word, then nothing, ':', ' - ' or a dash and the title); US 'Subpart B—Alabama',
# 'Subchapter C—Institutional Management', 'PART 540—CONTACT ...' (a letter or number, a dash and the title)
NEXT_FR = re.compile(r"^(?:#{1,6}\s*)?(?:TITRE|Titre|CHAPITRE|Chapitre|SECTION|Section|SOUS-\s?SECTION|Sous-\s?section|"
                     r"Sous-titre|SOUS-TITRE|LIVRE|Livre)\s+(?:[IVXLC]+|\d+|premier|PREMIER|Ier|1er|unique|UNIQUE)"
                     r"(?:\s*$|\s*:\s*\S|\s+-\s+\S|\s*[\u2014\u2013]\s*\S)")
NEXT_US = re.compile(r"^(?:#{1,6}\s*)?(?:Subpart|SUBPART|Subchapter|SUBCHAPTER|Part|PART)\s+(?:[A-Z]{1,3}|\d+[A-Z]?)"
                     r"\s*(?:\u2014|--|\u2013)\s*\S")
NEXT_CAPS = re.compile(r"^(?:[IVXLC]+|[A-H])\.\s*-\s+(?=(?:[^a-z]*[A-Z\u00c0-\u00dd]){8})[A-Z\u00c0-\u00dd][^a-z\u00e0-\u00ff]*$")
MD_ART_EMPTY = re.compile(r"^#{1,6}\s*Article\s*$")
def _guillemet_open(text):
    """True when a '\u00ab' quotation is still open at the end of text. French typography opens every paragraph of
    a quotation of several paragraphs with '\u00ab' and closes only the last with '\u00bb', so a line that starts
    with '\u00ab' while a quotation is open continues it instead of opening another (FX3b, gazette FR: a division
    heading after an amending article that quotes two paragraphs was held inside that article)."""
    depth = 0
    for ln in text.split("\n"):
        t = ln.strip()
        if depth and t.startswith("\u00ab"):
            t = t[1:]
        depth = max(0, depth + t.count("\u00ab") - t.count("\u00bb"))
    return depth > 0


_SENT_END = (".", ")", "]", "\u00bb", "\"", "\u201d", "*")


def _next_struct(t):
    t = t.strip()
    return (len(t) <= 160 and not t.endswith((".", ";", ",", ":")) and "issued under" not in t
            and bool(NEXT_FR.match(t) or NEXT_US.match(t) or (len(t) <= 100 and NEXT_CAPS.match(t))))


def _caption_line(t):
    t = t.strip().lstrip("#").strip()
    return (0 < len(t) <= 120 and not t.endswith((".", ";", ",", ":")) and sum(ch.isalpha() for ch in t) >= 3
            and "\u00ab" not in t and not PLAIN_ART.match(t) and not ES_ART.match(t))


def next_heads(lines, chunks):
    """The heading of the next subdivision printed at the end of an article, just before the next article
    ('Chapitre II' and its caption 'Gestion de la réserve naturelle'; '## Section 2 : Papier à rouler les
    cigarettes'; 'Subpart B—Litigation' before '**§ 1984.106**'; a wrapped 'Sous- section 2 : De la section du
    contrôle des / questions diplomatiques') belongs to neither article: it is a heading (B1.3 screen, B1.7 #5).
    The structure line may carry up to three caption lines after it and stacked structure lines above it. Read
    only when the line before ends a sentence or is itself a heading line, never inside an open quotation."""
    out = []
    for i, c in enumerate(chunks):
        nxt = chunks[i + 1] if i + 1 < len(chunks) else None
        if (nxt is None or "sb" in c or "sb" in nxt or c.get("note_role") or c.get("head_role") or c.get("quoted_by")
                or nxt.get("quoted_by") or nxt.get("note_role") or nxt.get("head_role") or c.get("abstain")
                or _kind(c["path"]) != "provision" or _kind(nxt["path"]) != "provision" or nxt["a"] < c["b"]
                or any(lines[j].strip() and not lines[j].startswith("#") for j in range(c["b"], nxt["a"]))):
            out.append(c)
            continue
        nb = [j for j in range(c["a"], c["b"]) if lines[j].strip()]
        h = None
        for back in range(1, 5):            # the structure line, then 0..3 caption lines
            if len(nb) <= back:
                break
            t = lines[nb[-back]]
            spanish = False
            if (t.startswith('CAPÍTULO ') and lines[nxt['a']].strip().startswith('ARTÍCULO ')
                    and not t.endswith(('.', ';', ':'))):
                raw = ('\n' + t).encode()
                spanish = close_span(raw, 0, len(raw), heading_max=360, trailing=())[1] == 'heading'
            if spanish or _next_struct(t):
                h = len(nb) - back
                break
            if not _caption_line(t):
                break
        if h is None:
            out.append(c)
            continue
        while h > 1 and (_next_struct(lines[nb[h - 1]]) or MD_ART_EMPTY.match(lines[nb[h - 1]])):
            h -= 1                          # '## Section 1 : ...' above '### Sous-section 1 : ...'; '## Article'
        if h < 2 and not (spanish and h == 1 and ES_ART.match(lines[nb[0]].strip())):
            out.append(c)
            continue
        prev = lines[nb[h - 1]].strip()
        body = "\n".join(lines[c["a"]:nb[h]])
        if (not (prev.endswith(_SENT_END) or prev.startswith("#") or re.fullmatch("={5,}", prev)) or _guillemet_open(body)
                or body.count("\u201c") > body.count("\u201d")):
            out.append(c)
            continue
        k = nb[h]
        out += [dict(c, b=k), dict(path=list(c["path"]), label_raw=None, context=list(c["context"]), a=k, b=c["b"],
                                   head_role="division_heading")]
    return out


# A Markdown part followed by directions but no section labels is still an
# operative series. A discussion heading alone does not establish one.
PART_MARK = re.compile(r'^(?:#{1,6}\s+)?PART\s+(\d+[A-Z]?)\s*[-—–]')
SUB_MARK = re.compile(r'^#{1,6}\s+Subpart\s+[A-Z0-9]+\s*[-—–]')
DIRECTION_OPEN = re.compile(r'^\d+\.\s+(?:Revise|Amend|Add|Remove|Redesignate)\b')
SUPPLEMENT = re.compile(r'^#{1,6}\s+(?:Appendix|Supplement No\.)\s+\w+')


_OWN = ('sb', 'head_role', 'note_role', 'quoted_by')


def margin_heads(lines, chunks):
    """Margin headings set apart from their section number (common.margin_captions), read as a series: a
    caption printed on its own just before a section's number line ('Interpretation' then '## Regulation 2')
    leaves the end of the previous section and becomes a caption heading before its section, as the
    publisher captions of caption_runs. Only the detached form; columns and quotations are left alone."""
    def numbered(c):
        return _kind(c['path']) == 'provision' and c['a'] < len(lines) and MC.NUMBER_HEAD.match(lines[c['a']].strip())
    ks = [k for k in range(1, len(chunks)) if numbered(chunks[k])
          and not any(x in chunks[k] or x in chunks[k - 1] for x in _OWN)
          and _kind(chunks[k - 1]['path']) in ('provision', 'preamble')
          and chunks[k - 1]['b'] <= chunks[k]['a']
          and not any(t.strip() for t in lines[chunks[k - 1]['b']:chunks[k]['a']])]
    if len(ks) < 2:
        return chunks
    total = sum(1 for c in chunks if numbered(c) and not c.get('head_role'))
    units = [(chunks[k]['a'], chunks[k]['b'],
              chunks[k - 1]['a'] + 1 if numbered(chunks[k - 1]) else chunks[k - 1]['a']) for k in ks]
    found = {a: g for a, g in MC.series(lines, units, total).items() if g[0] == 'detached'}
    if not found:
        return chunks
    out = []
    for k, c in enumerate(chunks):
        g = found.get(c['a']) if k in ks else None
        if g:
            _, i, j = g
            out[-1] = dict(out[-1], b=i)
            out.append(_chunk(['lead'], i, j, c['context'], head_role='caption'))
        out.append(c)
    return out


def _chunk(path, a, b, ctx=(), **kw):
    return dict(path=path, label_raw=None, context=list(ctx), a=a, b=b, **kw)


CFR_HEADS = headings_for('us_cfr', default=False)


# The span and its role have already been read. These are addresses only;
# do not infer a new heading, section or annex boundary from a number.
_CAPTION_LABEL = re.compile(
    r'(?i)^(?:(?:sub)?part|(?:sous-)?section|chapitre|titre|livre|chapter|'
    r'kapitel|abschnitt|mục|chương|cap[íi]tulo|t[íi]tulo)[ \t]+'
    r'(?:\d+(?:\.\d+)*(?:er|[a-z])?|[ivxlcdm]+|[a-z]|premier)(?!\w|\.\d)')
_ANN_LABEL = re.compile(r'(?i)^(?:annexe?|appendix|supplement no\.|anhang|anlage|anexo)'
                        r'[ \t]+(?:\d+(?:\.\d+)*[a-z]?|[ivxlcdm]+|[a-z])(?!\w)(?:[ \t]*\([a-z]\))?')


def _printed(n, data):
    """Read labels on already delimited captions and explicit directions."""
    k = n['kind']
    if k not in ('provision', 'heading', 'annex') or n.get('label_source') != 'counted':
        return
    path = n.get('ext', {}).get('path') or []
    if k == 'provision' and (not path or not path[-1].startswith(('amend:', 'art:'))):
        return
    _, a, b, _ = n['segments'][0]
    line = data[a:min(a+256, b)].decode('utf-8', 'ignore').partition('\n')[0].lstrip('# *\t')
    if k == 'provision' and path[-1].startswith('art:'):
        # A separate wrapper may carry the publisher caption while the
        # provision starts at the visible article label. Require agreement.
        d = classify_line(line)
        if not d or d[0] != 'art' or 'art:' + str(d[1]) != path[-1] or d[2]:
            return
        marker = printed_label(line)
        if not marker or marker != line.strip():
            return
    elif k == 'heading' and line.startswith('第'):
        marker = printed_label(line, 'zh')
        if not marker.startswith('第') or not marker.endswith(('章', '节', '節', '編', '编', '部')):
            return
    elif k == 'provision':
        number = line.removeprefix('Par. ')
        marker = item_label(number)
        if not marker or marker != path[-1][6:] + '.':
            return
        if line != number:
            marker = 'Par. ' + marker
    else:
        match = (_CAPTION_LABEL if k == 'heading' else _ANN_LABEL).match(line)
        if not match:
            return
        marker = match[0]
    n.update(label_source='text', label_raw=marker)


def _status_action(lines, first, end, part):
    """A section status in a filed rule. Confirm the part number and the exact
    section in the immediately following numbered direction (not an index)."""
    text = lines[first].strip().strip('*')
    m = re.fullmatch(r'(\d+[A-Z]?)\.(\d+(?:-\d+)?)(?:\s+(\[(?:Amended|Removed)\]))?', text, re.I)
    if not m or m[1] != part:
        return None
    status = m[3]
    for j in range(first + 1, min(first + 6, end)):
        t = lines[j].strip()
        if not t:
            continue
        if not status:
            status = t.strip('*')
            if status.lower() not in ('[amended]', '[removed]'):
                break
            continue
        imperative = re.match(r'^\d+\. In (?:section|§)\s*[\w.-]+, (?:amend|revise|remove|add|redesignate)\b', t)
        if not _DIRECTION.match(t) or not (DIRECTION_OPEN.match(t) or imperative
                                           or INSTR_LINE.match(t) and _AMEND_VERB.search(t)):
            break
        if re.search(r'(?:\bsection|§)\s*' + re.escape(part + '.' + m[2]) + r'(?![\w-]|\.\d)', t, re.I):
            return j
        break
    return None


def _part_action(caption, opening):
    part = PART_MARK.match(caption)
    if not part or not caption.upper().endswith(('[REMOVED]', '[REMOVED AND RESERVED]', '[CORRECTED]')):
        return False
    ref = r'\bpart\s+' + part[1] + r'\b'
    action = 'correct' if caption.upper().endswith('[CORRECTED]') else 'remov'
    return re.search(ref + r'\s+is (?:hereby )?' + action + r'ed\b|\b' + action + r'ing\s+' + ref, opening, re.I)


def register_caption(lines, i, end):
    """Confirm a Register part/subpart in the filed rule, not the discussion
    or a table of contents. Include a wrapped title before testing the
    common heading grammar and the printed instruction on the next line."""
    if not NEXT_US.match(lines[i].strip()):
        return None
    caption = [lines[i].strip()]
    for j in range(i + 1, min(i + 9, end)):
        t = lines[j].strip()
        if not t:
            continue
        confirmation = re.match(r'^(?:\d+\.\s+)?(?:Accordingly,|For the reasons\b)', t)
        p = PART_MARK.match(caption[0])
        status = p and _status_action(lines, j, end, p[1])
        if t.startswith('Par. ') and p:
            subject = _DIR_PART.match(t[5:])
            if subject and subject[1] == p[1]:
                t = t[5:]
        if _DIRECTION.match(t) or confirmation or status:
            data = ('\n' + ' '.join(caption)).encode()
            if close_span(data, 0, len(data), headings=CFR_HEADS, trailing=(), strip_md=True,
                          heading_max=320)[1] != 'heading':
                break
            opening = ' '.join(s.strip() for s in lines[j:min(j + 4, end)])
            if status:
                return j, 'status'
            if confirmation:
                opening = ' '.join(' '.join(lines[j:min(j+9, end)]).split())
                if (_part_action(caption[0], opening) or 'Accordingly,' in t and
                        re.search(r'\b(?:interim final|adopt\w* (?:as )?a final rule)\b', opening)):
                    return j, 'confirm'
            elif (DIRECTION_OPEN.match(t) or INSTR_LINE.match(t) and _AMEND_VERB.search(opening)
                  or re.fullmatch(r'\d+\. Reserved part \d+ is removed\.', t)):
                return j, 'amend'
            break
        if (t.startswith('## ') and caption[0].endswith('[AMENDED]') and _caption_line(t)
                and next((l.strip() for l in lines[j+1:min(j+4, end)] if l.strip()), '').startswith('Pursuant to ')):
            data = ('\n' + caption[0]).encode()
            if close_span(data, 0, len(data), headings=CFR_HEADS, trailing=(), strip_md=True)[1] == 'heading':
                return j, 'peer'
            break
        if len(caption) > 3 or len(t) > 110 or NEXT_US.match(t) or t.startswith(('#', 'Sec.')):
            break
        if not (t.isupper() or t.startswith(('and ', 'of ', 'for ')) and _caption_line(t)):
            break
        caption.append(t)
    return None


def part_series(lines, start):
    """Recover instruction-only parts. Require the filing mark and an explicit
    numbered action immediately after the part title; keep the authority block
    with its instruction, but not any subsequent subpart or replacement text."""
    if not any(PART_MARK.match(t) for t in lines[start:]):
        return None
    end = next((i for i in range(len(lines) - 1, start, -1) if FR_DOC.match(lines[i])), None)
    if not end:
        return None
    marks = []
    part = None
    following = {}
    for i in range(start, end):
        t = lines[i].strip()
        m = PART_MARK.match(t)
        if m:
            pair = register_caption(lines, i, end)
            if not pair:
                if part:
                    return None
                continue
            following[pair[0]] = pair[1]
            if pair[1] == 'peer':
                following[next(k for k in range(pair[0]+1, end) if lines[k].strip())] = 'confirm'
            part = 'part:' + m[1]
            marks.append((i, part, 'part'))
        elif part:
            if following.get(i) == 'status' or _status_action(lines, i, end, part[5:]):
                marks.append((i, part, 'head'))
            elif i in following:
                marks.append((i, part, following[i]))
            elif _DIRECTION.match(t) and (_AMEND_VERB.search(t) or DIRECTION_OPEN.match(t) or INSTR_LINE.match(t)):
                marks.append((i, part, 'amend'))
            elif (pair := register_caption(lines, i, end)):
                following[pair[0]] = pair[1]
                marks.append((i, part, 'head'))
            elif SUPPLEMENT.match(t):
                marks.append((i, part, 'annex'))
            elif SUB_MARK.match(t) or BOLD_SEC.match(t):
                marks.append((i, part, 'head'))
            elif t.startswith('## ') and not t.startswith('## Authority') and marks[-1][2] == 'amend':
                marks.append((i, part, 'quoted'))
    if not marks:
        return None
    out = [_chunk(['pre'], start, marks[0][0])] if marks[0][0] > start else []
    for n, (i, part, kind) in enumerate(marks):
        j = marks[n + 1][0] if n + 1 < len(marks) else end
        if kind == 'amend':
            out.append(_chunk(_dir_path(lines[i], [part]), i, j, [part]))
        elif kind == 'confirm':
            out.append(_chunk([part, 'confirmation'], i, j, [part]))
        elif kind == 'annex':
            out.append(_chunk(['app:' + SUPPLEMENT.match(lines[i])[0].split()[-1]], i, j, [part]))
        elif kind == 'quoted':
            out.append(_chunk(['replacement'], i, j, [part], quoted_by=out[-1]['path']))
        else:
            out.append(_chunk([part], i, j, [part], head_role='division_heading'))
    return fr_tail(lines, out)


def subpart_tails(lines, chunks):
    """A subpart title between the text being amended and the next instruction
    is not part of the quote, even after an unpunctuated '[Reserved]' line."""
    out = []
    for c in chunks:
        if c.get('head_role') or c.get('note_role') or _kind(c['path']) != 'provision':
            out.append(c)
            continue
        a, b = c['a'], c['b']
        marks = []
        for i in range(a + 1, b):
            pair = register_caption(lines, i, len(lines))
            if pair and pair[1] == 'amend':
                marks.append((i, pair[0]))
            elif SUB_MARK.match(lines[i]):
                j = next((k for k in range(i + 1, min(i + 5, len(lines))) if lines[k].strip()), None)
                if j and INSTR_LINE.match(lines[j]):
                    marks.append((i, j))
        if not marks:
            out.append(c)
            continue
        out.append(dict(c, b=marks[0][0]))
        ctx = c['context']
        for n, (h, j) in enumerate(marks):
            end = marks[n + 1][0] if n + 1 < len(marks) else b
            out.append(_chunk(c['path'], h, min(j, end), ctx, head_role='division_heading'))
            if j < end:
                out.append(_chunk(_dir_path(lines[j], ctx), j, end, ctx))
    # An intervening part or subpart can also be in an unclaimed
    # interval between the preamble and the first revised section, or
    # between two sections under different parts.
    stream = []
    for n, c in enumerate(out):
        stream.append(c)
        if n + 1 == len(out) or 'sb' in c:
            continue
        nxt = out[n + 1]
        if 'sb' in nxt or _kind(nxt['path']) != 'provision' or nxt.get('head_role'):
            continue
        hi = nxt['a']
        marks = []
        for i in range(c['b'], hi):
            pair = register_caption(lines, i, hi)
            if pair and pair[1] == 'amend':
                h = i
                if SUB_MARK.match(lines[i]):
                    # A part-level authority line following adjacent titles
                    # addresses the pair. A section revision does not.
                    prev = i - 1
                    while prev >= c['b'] and not lines[prev].strip():
                        prev -= 1
                    if prev >= c['b'] and (not marks or prev > marks[-1][1]):
                        p = PART_MARK.match(lines[prev].strip())
                        subject = _DIR_PART.match(lines[pair[0]].strip().removeprefix('Par. '))
                        if p and subject and p[1] == subject[1]:
                            h = prev
                marks.append((h, pair[0]))
        ctx = nxt['context']
        for k, (h, j) in enumerate(marks):
            end = marks[k+1][0] if k+1 < len(marks) else hi
            stream.append(_chunk(['lead'], h, j, ctx, head_role='division_heading'))
            stream.append(_chunk(_dir_path(lines[j], ctx), j, end, ctx))
    return stream


SPACED_ANNEX = re.compile(r'^(?:#{1,6}\s+)?A +N +N +E +X +E(?: +(?:[A-Z]|[IVXL]+|\d+))?\s*$')
# closing date line of a Thai secondary instrument (the act's 'ให้ไว้ ณ วันที่' heads the act, so it is not one)
_TH_CLOSING = ('ประกาศ ณ วันที่', 'สั่ง ณ วันที่', 'ประกาศ ณ  วันที่')
_TH_NOT_SIGNER = ('ข้อ', 'มาตรา', 'หมวด', 'บัญชี', 'แนบท้าย', 'ตาราง', 'หมายเหตุ', 'เล่ม', 'ส่วนที่', '#', '|')


THAI_GZ = "ราชกิจจานุเบกษา".encode("utf-8")


def thai_page_spans(A, s, e):
    """Byte spans [start, end) of Royal Gazette page furniture inside A[s:e]: a page line ('หน้า ๑๐',
    'หน้า๑๐', 'หน้า ๑๐ (เล่มที่ ๒)'), any stray tone-mark lines, and the masthead line ('เล่ม ...
    ราชกิจจานุเบกษา ...') when it follows; a page line alone inside running text is furniture too."""
    out = []
    t = A[s:e]
    pos = 0
    lines = t.split(b"\n")
    i = 0
    while i < len(lines):
        ln = lines[i].decode("utf-8", "replace")
        if _TH_DESIG.match(ln) and _TH_CATCH.search(ln):
            # a page catchword ('ข้อ ๒๐ …') and the folio after it ('- ๕ -'): the next page's first words
            j = i + 1
            while j < len(lines) and j <= i + 2 and not lines[j].strip():
                j += 1
            if j < len(lines) and _THAI_FOLIO.fullmatch(lines[j].decode("utf-8", "replace").strip()):
                a0 = s + pos + (len(lines[i]) - len(lines[i].lstrip()))
                end = s + pos + sum(len(x) + 1 for x in lines[i:j + 1]) - 1
                out.append((a0, end))
                for x in lines[i:j + 1]:
                    pos += len(x) + 1
                i = j + 1
                continue
        if thai_page(ln):
            j = i + 1
            while j < len(lines) and j <= i + 3 and (not lines[j].strip() or
                                                    _THAI_STRAY.fullmatch(lines[j].decode("utf-8", "replace").strip())):
                j += 1
            last = i
            if j < len(lines):
                nx = lines[j].decode("utf-8", "replace")
                if nx.lstrip().startswith("เล่ม") and "ราชกิจจานุเบกษา" in nx:
                    last = j
            a0 = s + pos + (len(lines[i]) - len(lines[i].lstrip()))
            end = s + pos + sum(len(x) + 1 for x in lines[i:last + 1]) - 1
            out.append((a0, end))
            for x in lines[i:last + 1]:
                pos += len(x) + 1
            i = last + 1
            continue
        pos += len(lines[i]) + 1
        i += 1
    return [f for f in out if f[0] < f[1]]


# first words of a Thai instrument title, and of the text that follows its title block
_TH_INSTR = ('ประกาศ', 'พระราชบัญญัติ', 'พระราชกฤษฎีกา', 'พระราชกำหนด', 'กฎกระทรวง', 'ระเบียบ', 'คำสั่ง',
             'ข้อบังคับ', 'ข้อบัญญัติ', 'เทศบัญญัติ')
_TH_BODY = ('อาศัยอำนาจ', 'โดยที่', 'ด้วย', 'ตามที่', 'ภูมิพลอดุลยเดช', 'ให้ไว้', 'เพื่อ', 'โดยเป็น',
            'ข้อ ', 'ข้อ๑', 'มาตรา', 'โดย', 'ตาม', 'เนื่องจาก', 'อนุสนธิ', 'ให้')


_TH_DESIG = re.compile(r'^\s*(?:ข้อ|มาตรา)\s*[๐-๙0-9]+(?:/[๐-๙0-9]+)?(?:\s|$)(?!\s*(?:แห่ง|และ|หรือ|ถึง|วรรค))')
_TH_DATE_LINE = re.compile(r'(?:ประกาศ|สั่ง|ให้ไว้)\s+ณ\s+วันที่\s*[๐-๙0-9]{1,2}\s*\S+\s*'
                           r'(?:พ\s*\.\s*ศ\s*\.\s*)?[๐-๙0-9]{4}')


def _thai_volume(line):
    t = line.strip()
    return t.startswith('เล่ม') and 'ราชกิจจานุเบกษา' in t and len(t) <= 90


def thai_page(line):
    """A Royal Gazette page line: 'หน้า ๑๐', 'หน้า๑๐', also with its volume 'หน้า ๑๐ (เล่มที่ ๒)'."""
    return bool(_THAI_PAGE.fullmatch(line.strip()))


_THAI_FOLIO = re.compile(r'-\s*[0-9๐-๙]{1,4}\s*-')
_TH_CATCH = re.compile(r'(?:\.\s*\.\s*\.|\u2026)\s*$')
_THAI_PAGE = re.compile(r'หน้า\s*[0-9๐-๙]{1,4}(?:\s*\(เล่?มที่\s*[0-9๐-๙]{1,3}\))?')
# a tone or vowel mark left alone on a line by the text layer (between page and masthead)
_THAI_STRAY = re.compile('[\u0e31\u0e34-\u0e3a\u0e47-\u0e4e]{1,3}')


def countersignature(lines, chunks):
    """Separate a Thai countersignature, any printed page masthead, and
    the explanatory note after it. Do not take a reference in running text."""
    c = chunks[-1]
    if _kind(c['path']) != 'provision' or c.get('quoted_by'):
        return chunks
    a, b = c['a'], c['b']
    sig = next((i for i in range(a + 1, b) if lines[i].strip() == 'ผู้รับสนองพระราชโองการ'), None)
    if not sig:
        return chunks
    note = next((i for i in range(sig + 1, b) if re.match(r'^หมายเหตุ\s*[:\-]', lines[i])), b)
    page = next((i for i in range(sig + 1, note) if thai_page(lines[i]) and
                 any('ราชกิจจานุเบกษา' in t for t in lines[i + 1:i + 4])), note)
    if page - sig not in range(2, 13):
        return chunks
    out = chunks[:-1] + [dict(c, b=sig), _chunk(['sign'], sig, page)]
    if page < note:
        out.append(_chunk(['cont'], page, note))
    if note < b:
        out.append(_chunk(['note'], note, b, note_role='explanatory'))
    return out


NOTICE = re.compile(r'^Bekanntmachung\s+über den Geltungsbereich des [ÜU]bereinkommens Nr\.\s*(\d+)\b')


def notice_title(lines, j, stop):
    if (lines[j].strip() not in ('Bekanntmachung', 'Bekanntmachu~g') or j+3 >= stop or
            not lines[j+1].strip().startswith(('des ', 'über ', 'der ', 'zu '))):
        return None
    k = next((i for i in range(j+2, min(stop, j+13))
              if re.fullmatch(r'Vom \d{1,2}\. \w+ \d{4}', lines[i].strip())), None)
    if k and not any(l.strip() == 'Bekanntmachung' for l in lines[j+1:k]):
        return ''.join(''.join(lines[j:k]).split())


def notice_page(lines, j, abstain):
    """Align the numbered agreement in the publisher title to exactly one
    notice on a shared page. Preserve other notices as unread, not as part
    of this notice. No inference from date order or from a number alone."""
    target = next((NOTICE.match(t[2:]) for t in lines[:j] if t.startswith('# ')), None)
    if not target:
        # Select a notice by its complete, unique printed title too.
        # No similarity or OCR substitution; unmatched matter remains
        # partial. In particular date alone cannot identify this item.
        title = next((''.join(t[2:].split()) for t in lines[:j] if t.startswith('# Bekanntmachung ')), None)
        if not title:
            return None
        items = [(i, h) for i in range(j, len(lines)) if (h := notice_title(lines, i, len(lines)))]
        if len(items) < 2 or sum(h == title for _, h in items) != 1:
            return None
        out = []
        if j < items[0][0]:
            out.append(_chunk(['lead'], j, items[0][0], note_role='interleaved_body', lead_mark=True))
        for (i, h), end in zip(items, [z for z, _ in items[1:]] + [len(lines)]):
            if h == title:
                out.append(_chunk(['text'], i, end, abstain=abstain))
            else:
                out.append(_chunk(['lead'], i, end, note_role='adjacent_notice', lead_mark=True))
        return out
    starts = []
    for i in range(j, len(lines)):
        if lines[i].strip() == 'Bekanntmachung':
            m = NOTICE.match(' '.join(' '.join(lines[i:i + 4]).split()))
            if m:
                starts.append((i, m[1]))
    hits = [n for n, (_, num) in enumerate(starts) if num == target[1]]
    if len(starts) < 2 or len(hits) != 1:
        return None
    n = hits[0]
    a = starts[n][0]
    b = starts[n + 1][0] if n + 1 < len(starts) else len(lines)
    def other(lo, hi):
        return _chunk(['lead'], lo, hi, note_role='adjacent_notice', lead_mark=True)
    return (([other(j, a)] if a > j else []) + [_chunk(['text'], a, b, abstain=abstain)] +
            ([other(b, len(lines))] if b < len(lines) else []))


LV_HEADER = re.compile(rb'<div\s+class="docContent"\s*>\s*'
                       rb'(<p class="lik_noteik">.*?</p>)\s*(<p class="lik_dat">.*?</p>)\s*'
                       rb'(<h3\b[^>]*>.*?</h3>)\s*(?:<(i|b|font|strong)\b[^>]*>\s*</\4>\s*)*(<p class="lik_izd">.*?</p>)', re.S | re.I)
LV_OLD = re.compile(rb'<div\s+class="docContent"\s*>\s*(?:<b>\s*</b>\s*)?'
                    rb'(<p align="RIGHT">Ministru kabineta noteikumi [^<]+</p>)\s*'
                    rb'(<p align="RIGHT">[^<]+</p>)\s*(<b>\s*<h4 align="center">.*?</h4>\s*</b>)\s*'
                    rb'(<p align="RIGHT">\s*<i>Izdoti [^<]*</i>\s*</p>)', re.S | re.I)
LV_ITALIC = re.compile(rb'<p align="RIGHT">[^<]*(?:\s*<i>[^<]+</i>)+\s*</p>', re.S | re.I)
LV_SIGN = re.compile(rb'<p class="lik_paraksts">.*?</p>', re.S | re.I)
LV_BLOCK = re.compile(rb'<table\b[^>]*>.*?</table>|<h4\b[^>]*>.*?</h4>|<p\b[^>]*>.*?</p>', re.S | re.I)
LV_POINT = re.compile(rb'<p(?:\s[^>]*)?>\s*(\d+\.)(?=\s|\xc2\xa0|&nbsp;|<)', re.I)
LV_SUBPT = re.compile(rb'(?:\s|&nbsp;|\xc2\xa0|<(?:b|i|strong|font|span|u)\b[^>]*>)*(\d{1,3}\.)(?=\s|\xc2\xa0|&nbsp;|<)', re.I)
LV_END = re.compile(rb'(?:<div style="clear:both;">\s*</div>\s*)?</div>\s*\Z', re.I)
LV_ROMAN_P = re.compile(rb'<p\b[^>]*align="?center"?[^>]*>(?:\s|&nbsp;|\xc2\xa0|<(?:b|strong|font|i)\b[^>]*>)*'
                        rb'[IVXLC]{1,6}\.(?:\s|&nbsp;|\xc2\xa0)+[^\s<]', re.I)
LV_APP = re.compile(rb'<p\b[^>]*>\s*(?:(\d+\.)\s*)?Pielikums\b', re.I)


class _Span:
    """A block found by LV_BLOCK / LV2_BLOCK, with a table extended to its own </table> (tables nest)."""
    __slots__ = ('a', 'b', 'data')

    def __init__(self, data, a, b):
        self.data, self.a, self.b = data, a, b

    def start(self):
        return self.a

    def end(self):
        return self.b

    def span(self):
        return self.a, self.b

    def __getitem__(self, k):
        assert k == 0
        return self.data[self.a:self.b]


LV_TABLE_TAG = re.compile(rb'<(/?)table\b[^>]*>', re.I)


def lv_blocks(rx, data, a, b):
    """rx.finditer(data, a, b), except that a table block runs to the </table> matching its <table> (the lazy
    pattern stops at the first </table>, inside a nested table, and leaves the rest of the outer table unread)."""
    pos = a
    while True:
        m = rx.search(data, pos, b)
        if not m:
            return
        e = m.end()
        if m[0][:6].lower() == b'<table':
            depth, e = 0, None
            for t in LV_TABLE_TAG.finditer(data, m.start(), b):
                depth += -1 if t[1] else 1
                if depth == 0:
                    e = t.end()
                    break
            e = e or m.end()
        yield _Span(data, m.start(), e)
        pos = e


def lv_chunks(s, lines, j):
    """Cabinet regulations: elements can abut, including two signatures on one line.
    Only split the recognised header/body/signature sequence. A numbered point
    inside a table or in a quoted replacement is not an address of this act."""
    data = s.encode()
    b0 = sum(len(ln.encode()) + 1 for ln in lines[:j])
    h = LV_HEADER.match(data, b0)
    if h:
        signs = list(LV_SIGN.finditer(data, h.end()))
    elif (h := LV_OLD.match(data, b0)) and (end := LV_END.search(data, h.end())):
        signs = list(lv_blocks(LV_BLOCK, data, h.end(), end.start()))[-2:]
        if len(signs) != 2 or not all(LV_ITALIC.fullmatch(m[0]) for m in signs) or data[signs[-1].end():end.start()].strip():
            return None
    else:
        return None
    if not signs:
        return None
    chunks = []

    def piece(a, b, step='lead', **kw):
        if data[a:b].strip():
            chunks.append(_chunk([step], j, j, sb=a, eb=b, **kw))

    piece(b0, h.start(1), note_role='markup')
    piece(*h.span(1), head_role='instrument_number')
    piece(*h.span(2), note_role='date')
    piece(*h.span(3), head_role='title')
    piece(*h.span(5 if h.re is LV_HEADER else 4), 'pre')
    a, step, quoted, seen = h.end(), 'text', False, False
    prev, last_n = h.end(), 0
    for m in lv_blocks(LV_BLOCK, data, a, signs[0].start()):
        block = m[0]
        # a quotation can open or close in text between the blocks ('<div>"<span>22. ...</span></div>')
        if re.sub(rb'<[^>]*>', b'', data[prev:m.start()]).count(b'"') % 2:
            quoted = not quoted
        prev = m.end()
        if block[:6].lower() == b'<table':
            if quoted and re.search(rb'["\xe2\x80\x9d]\s*[.;,]?\s*\Z', re.sub(rb'<[^>]*>|&nbsp;|\s', b'', block)):
                quoted = False
            continue
        if not quoted and (block[:3].lower() == b'<h4' or LV_ROMAN_P.match(block) and len(block) < 400):
            piece(a, m.start(), step)
            piece(*m.span(), head_role='division_heading')
            a, step = m.end(), 'text'
            continue
        # a paragraph can hold the next point after <br><br> (a quotation closed before it): the next number of
        # the series there opens it too
        subs = [m.start()] + (lv_sub(data, m.start(), m.end()) if block[:2].lower() == b'<p' else [])
        for k, (x, y) in enumerate(zip(subs, subs[1:] + [m.end()])):
            number = LV_POINT.match(block) if k == 0 else LV_SUBPT.match(data, x, y)
            if k and number and int(number[1][:-1]) != last_n + 1:
                number = None
            if not quoted and number:
                piece(a, x, 'pre' if step == 'text' and not seen else step)
                seen = True
                a, step = x, 'par:' + number[1][:-1].decode()
                last_n = int(number[1][:-1])
            # Count text quotes only, never attribute delimiters.
            if re.sub(rb'<[^>]*>', b'', data[x:y]).count(b'"') % 2:
                quoted = not quoted
    piece(a, signs[0].start(), step)
    if not any(c['path'][0] == 'text' or c['path'][0].startswith('par:') for c in chunks):
        return None
    # HTML boundaries can be mid-line. Use byte complements here, not
    # a line-oriented close: intervening matter must not become a signature.
    a = signs[-1].end()
    gaps = unowned(signs[0].start(), a, (sig.span() for sig in signs))
    for sig in signs:
        piece(*sig.span(), 'sign')
    footer = LV_END.search(data, a)
    z = footer.start() if footer else len(data)
    ordinal = 0
    # An attachment can have its own signature. Between signatures,
    # require the Cabinet attribution, not just the word in a paragraph.
    for lo, hi in [*gaps, (a, z)]:
        apps = []
        for block in lv_blocks(LV_BLOCK, data, lo, hi):
            app = LV_APP.match(data, block.start(), block.end())
            if not app:
                continue
            if lo < a:
                body = data[app.end():block.end()].decode('utf-8')
                if not re.match(r'\s*<br\s*/?>\s*(?:Latvijas būvnormatīvam LBN \d+-\d+.*?'
                                r'\(apstiprināts ar )?Ministru\s+kabineta\b', body, re.I | re.S):
                    continue
            apps.append(app)
        role = 'between_signatures' if lo < a else 'after_signature'
        piece(lo, apps[0].start() if apps else hi, note_role=role if lo < a or not apps else 'markup',
              lead_mark=lo < a or not apps)
        for i, app in enumerate(apps):
            ordinal += 1
            piece(app.start(), apps[i + 1].start() if i + 1 < len(apps) else hi, 'annex:' + str(ordinal))
            if app[1]:
                chunks[-1]['label_raw'] = app[1].decode()
    if gaps:
        chunks.sort(key=lambda c: c['sb'])
    piece(z, len(data), note_role='markup')
    return _merge_pre(chunks)


def _merge_pre(chunks):
    """Adjacent 'pre' pieces (the 'Izdoti saskaņā ar' line, then the sentence that introduces the points) are one
    preamble."""
    out = []
    for c in chunks:
        if out and c['path'] == ['pre'] and out[-1]['path'] == ['pre'] and not c.get('head_role') \
                and not out[-1].get('head_role'):
            out[-1]['eb'] = c['eb']
            continue
        out.append(c)
    return out


LV2_BLOCK = re.compile(rb'<table\b[^>]*>.*?</table>|<h[1-6]\b[^>]*>.*?</h[1-6]>|<p\b[^>]*>.*?</p>'
                       rb'|<div\s+class="TV\d+[^"]*"[^>]*>.*?</div>', re.S | re.I)
LV2_NUM = re.compile(r'^(?:Ministru\s+kabineta|MK)\s+(?:noteikumi|rīkojums|instrukcija|ieteikumi|lēmums)\b[^\n]{0,40}?Nr\.?\s*\d', re.I)
LV2_DATE = re.compile(r'^Rīgā\b')
LV2_IZD = re.compile(r'^Izdot[si]\b', re.I)
LV2_POINT = re.compile(r'^(\d{1,3})\.(?=\s|$)')
LV2_APP = re.compile(r'^(?:(\d{1,2})\.\s*)?pielikums\b', re.I)
LV2_ZIP = re.compile(r'^(?:\d{1,2}\.\s*[-–]\s*\d{1,2}\.\s*)?pielikum[si]\b[^.]{0,40}?\b(?:ZIP|DOC|PDF|Word)\b', re.I)
LV2_EDIT = re.compile(r'^(?:Redakcijas\s+piebilde|Redakcijas\s+piezīme)', re.I)


LV_SUB = re.compile(rb'(?:<br\s*/?>\s*)+(?=(?:&nbsp;|\xc2\xa0|[ \t]|<(?:b|i|strong|font|span|u)\b[^>]*>)*\d{1,3}\.(?:\s|&nbsp;|\xc2\xa0|<))'
                    rb'|<p\b[^>]*>(?=(?:\s|&nbsp;|\xc2\xa0|<(?:b|i|strong|font|span|u)\b[^>]*>)*\d{1,3}\.(?:\s|&nbsp;|\xc2\xa0|<))', re.I)


def lv_sub(data, a, b):
    """Starts of the paragraphs inside one block (a TV text div, or a <p> whose paragraphs are separated by <br>)
    that open with a printed number 'N.': after a run of <br>, or at an inner <p>. Only candidates: the caller
    keeps those that continue the act's point series outside quotations."""
    out, tables = [], [t.span() for t in re.finditer(rb'<table\b.*?</table>', data[a:b], re.S | re.I)]
    for m in LV_SUB.finditer(data, a, b):
        x = m.start() if m[0][:2].lower() == b'<p' else m.end()
        if a < x < b and not any(t0 <= x - a < t1 for t0, t1 in tables):   # a numbered row of a table is no point
            out.append(x)
    return out


def _lv2_text(b):
    t = re.sub(rb'<[^>]*>', b' ', b).decode('utf-8', 'replace')
    t = t.replace('&nbsp;', ' ').replace('\xa0', ' ').replace('&quot;', '"')
    return ' '.join(t.split())


def lv_chunks2(s, lines, j):
    """Cabinet regulations in the older Latvijas Vēstnesis layouts that lv_chunks does not read (number and date
    in right-aligned paragraphs or a TV206 block, the title in an h3, a TV207 block or bold text, 'Izdoti
    saskaņā ar' in italics or a TV900 block; points in <p>, <p align=...> or TV213 blocks; chapters in h4 or
    TV212; signers in right-aligned paragraphs or TV216; attachments after the signers): the same pieces as
    lv_chunks (instrument number, date, title, preamble, points par:N, chapter headings, signatures, annexes),
    instead of one text provision (FX3, gazette class 'whole regulation in one provision')."""
    data = s.encode()
    b0 = sum(len(ln.encode()) + 1 for ln in lines[:j])
    # lv_chunks reads the lik_* header when the signers are lik_paraksts; when it declines (signers in right-aligned
    # paragraphs), the same blocks are read here. The old right-aligned header (LV_OLD) stays lv_chunks' alone: its
    # signers must be two italic lines (test_legacy_edition), never guessed here.
    if LV_OLD.match(data, b0):
        return None
    m0 = re.match(rb'<div\s+class="docContent"\s*>', data[b0:])
    end = LV_END.search(data, b0)
    if not m0 or not end:
        return None
    z = end.start()
    segs, a = [], b0 + m0.end()
    for m in lv_blocks(LV2_BLOCK, data, a, z):
        if _lv2_text(data[a:m.start()]):
            segs.append((a, m.start(), b'', _lv2_text(data[a:m.start()])))
        segs.append((m.start(), m.end(), m[0][:12].lower(), _lv2_text(m[0])))
        a = m.end()
    if _lv2_text(data[a:z]):
        segs.append((a, z, b'', _lv2_text(data[a:z])))
    segs = [g for g in segs if g[3]]
    if len(segs) < 4:
        return None
    # header: number (with the date in a TV206 block), date, title, 'Izdoti saskaņā ar'
    k = 0
    if not LV2_NUM.match(segs[0][3]):
        return None
    num, date = segs[0], None
    k = 1
    if 'Rīgā' in num[3] and not LV2_DATE.match(num[3]):
        r = data.find('Rīgā'.encode(), num[0], num[1])
        num, date = (num[0], r, b'', ''), (r, num[1], b'', '')
    elif LV2_DATE.match(segs[1][3]):
        date = segs[1]
        k = 2
    if date is None or k >= len(segs) or LV2_IZD.match(segs[k][3]) or LV2_POINT.match(segs[k][3]):
        return None
    title = segs[k]
    k += 1
    izd = None
    if k < len(segs) and LV2_IZD.match(segs[k][3]):
        izd = segs[k]
        k += 1
    body = []
    for g in segs[k:]:
        cut = lv_sub(data, g[0], g[1]) if g[2].startswith(b'<p') or (g[2].startswith(b'<div') and not re.search(
            rb'TV21[26]', data[g[0]:g[0] + 30])) else []
        for x, y in zip([g[0]] + cut, cut + [g[1]]):
            body.append(g if not cut else (x, y, g[2] if x == g[0] else data[x:x + 12].lower(), _lv2_text(data[x:y]), x > g[0]))
    stop = next((i for i, g in enumerate(body) if b'TV216' in data[g[0]:g[0] + 30]), len(body))
    # top-level points numbered 1, 2, 3 ... outside quotations
    points, want, quoted, inq = [], 1, False, set()
    for i, g in enumerate(body):
        if quoted:
            inq.add(i)
        m = LV2_POINT.match(g[3])
        if not quoted and m and int(m[1]) == want and not g[2].startswith((b'<h', b'<table')) \
                and i < stop:
            points.append(i)
            want += 1
        if g[2].startswith(b'<table'):
            if quoted and re.search(r'["”]\s*[.;,]?\s*$', g[3]):
                quoted = False
        elif (g[3].count('"') + g[3].count('“') + g[3].count('”') + g[3].count('„')) % 2 \
                and g[3].count('“') + g[3].count('„') != g[3].count('”') or g[3].count('"') % 2:
            quoted = not quoted
    last = points[-1] if points else -1
    def is_app(g):                                # 'N. pielikums', or a TV218 'pielikums' block with text
        return LV2_APP.match(g[3]) or b'TV218' in data[g[0]:g[0] + 30]
    app0 = next((i for i in range(last + 1, len(body)) if i not in inq and is_app(body[i])), len(body))

    def sig_like(g):
        al = re.match(rb'<p\b[^>]*align="?right', g[2] + data[g[0]:g[0] + 40], re.I) if g[2].startswith(b'<p') else None
        return ((al or b'TV216' in data[g[0]:g[0] + 30] or b'lik_paraksts' in data[g[0]:g[0] + 30]) and len(g[3]) < 200
                and not re.match(r'^[\d"“„(]', g[3]) and not LV2_IZD.match(g[3]))
    e = app0
    # a closing table that only links the attachments (Pielikumi 1-6 ZIP 114 kb) follows the signers
    while e > last + 1 and body[e - 1][2].startswith(b'<table') and LV2_ZIP.match(body[e - 1][3]):
        e -= 1
    while e > last + 1 and LV2_EDIT.match(body[e - 1][3]):
        e -= 1
    sgn = e
    while sgn > last + 1 and sig_like(body[sgn - 1]):
        sgn -= 1
    if sgn == e:
        # signers in a TV216 block followed by matter that is no 'pielikums' line (the agreement a regulation
        # approves, a link to the attachments): the TV216 block closes the act, the rest follows it
        sgn = stop if last < stop < len(body) else None
        if sgn is None:
            return None
        e = sgn + 1
        app0 = next((i for i in range(e, len(body)) if i not in inq and is_app(body[i])), e)
    chunks = []

    def piece(a, b, step='lead', **kw):
        if not data[a:b].strip():
            return
        if not _lv2_text(data[a:b]):              # tags only ('<b>', '</font>'): markup, as before the header
            step, kw = 'lead', dict(note_role='markup')
        chunks.append(_chunk([step], j, j, sb=a, eb=b, **kw))

    piece(b0, num[0], note_role='markup')
    piece(num[0], num[1], head_role='instrument_number')
    piece(date[0], date[1], note_role='date')
    piece(date[1], title[0], note_role='markup')
    piece(title[0], title[1], head_role='title')
    a = title[1]
    if izd:
        a += len(data[a:izd[1]]) - len(data[a:izd[1]].lstrip())
        piece(a, izd[1], 'pre')
        a = izd[1]
    step = 'text'
    for i, g in enumerate(body[:sgn]):
        if g[2].startswith((b'<h4', b'<h5', b'<h6', b'<h3')) or b'TV212' in data[g[0]:g[0] + 30] \
                or i not in inq and g[1] - g[0] < 400 and LV_ROMAN_P.match(data, g[0], g[1]):
            piece(a, g[0], ('pre' if not points or i < points[0] else 'text') if step == 'text' else step)
            piece(g[0], g[1], head_role='division_heading')
            a, step = g[1], 'text'
            continue
        if i in points:
            piece(a, g[0], ('pre' if i == points[0] else 'text') if step == 'text' else step)
            a, step = g[0], 'par:' + LV2_POINT.match(g[3])[1]
    sig0 = body[sgn][0]
    piece(a, sig0, step if points else 'text')
    for g in body[sgn:e]:
        piece(g[0], g[1], 'sign')
    a = body[e - 1][1]
    if e < app0:
        piece(a, body[app0 - 1][1], note_role='editorial_note')
        a = body[app0 - 1][1]
    ordinal = 0
    apps = [i for i in range(app0, len(body)) if i not in inq and is_app(body[i])]
    for n, i in enumerate(apps):
        ordinal += 1
        hi = body[apps[n + 1]][0] if n + 1 < len(apps) else z
        piece(body[i][0], hi, 'annex:' + str(ordinal))
        lab = LV2_APP.match(body[i][3])
        if lab and lab[1]:
            chunks[-1]['label_raw'] = lab[1] + '.'
    if not apps and a < z:
        piece(a, z, note_role='after_signature', lead_mark=True)
    piece(z, len(data), note_role='markup')
    return _merge_pre(chunks)


# Plain-text acts of numbered points (Ukrainian resolutions, Azerbaijani decrees, Uzbek decrees): signer lines,
# the end of the signature block, and attachment openings, per country
PT_SIGN = {
    'ua': re.compile(r"^(?:(?:Перший\s+)?(?:Віце-)?[Пп]рем[’'ʼ`]?єр-міністр\s+України|Президент\s+України|Голова\s+Верховної\s+Ради\s+України)"
                     r"(?:\s+[А-ЯІЇЄҐ]\.\s?[А-ЯІЇЄҐ][А-ЯІЇЄҐ’'ʼ-]+)?\s*$"),
    'az': re.compile(r"^(?:İlham|Ilham|İLHAM)\s+(?:ƏLİYEV|ƏLIYEV|ӘLİYEV|ALIYEV|Əliyev)\b"
                     r"|^[A-ZƏÖÜİÇŞĞ][a-zəöüıçşğ]+\s+[A-ZƏÖÜİÇŞĞ]{3,},?(?:\s+Azərbaycan\s+Respublikasının\s+\S.{0,60})?\s*$"),
    'uz': re.compile(r"^(?:(?:Ўзбекистон|O[‘'ʻ`]zbekiston)\s+Республикаси(?:нинг)?\s+)?(?:Президенти|Prezidenti)\b|^(?:Ш\.\s?МИРЗИЁЕВ|Sh\.\s?MIRZIYOYEV)\b"),
    # Mongolian government resolutions: a signer's title in capitals ending in САЙД/ДАРГА/... and the initial and
    # surname on the same line ('ЕРӨНХИЙ САЙД   Л.ОЮУН-ЭРДЭНЭ'); the first line of the title is above it
    'mn': re.compile(r"^(?:[А-ЯӨҮЁ][А-ЯӨҮЁ,\s-]*\s)?(?:САЙД|ДАРГА|ХАРИУЦАГЧ|ГҮЙЦЭТГЭГЧ|ТЭРГҮҮЛЭГЧ)\s+"
                     r"[А-ЯӨҮЁ]\.\s?[А-ЯӨҮЁ][А-ЯӨҮЁ-]+\s*$"),
}
PT_SIGN_END = {
    'ua': None,
    'az': re.compile(r"^Bakı\s+şəhəri\b"),
    'uz': re.compile(r"^(?:Тошкент|Toshkent)\s+(?:ш\.|sh\.|шаҳри|shahri)"),
}
PT_SIGN_TAIL = {
    'az': re.compile(r"^(?:Azərbaycan\s+Respublikası(?:nın)?\s+\S.{0,60}|Bakı\s+şəhəri\b.*)$"),
    'uz': re.compile(r"^(?:(?:Ўзбекистон|O[‘'ʻ`]zbekiston)\s+Республикаси(?:нинг)?\s+Президенти\b.{0,40}|(?:Ш\.\s?МИРЗИЁЕВ|Sh\.\s?MIRZIYOYEV)\b.*"
                     r"|(?:Тошкент|Toshkent)\s+(?:ш\.|sh\.|шаҳри|shahri).*|\d{4}\s+(?:йил|yil)\b.{0,30})$"),
    'mn': re.compile(r"^[А-ЯӨҮЁ][А-ЯӨҮЁ,\s-]{0,60}?(?:\s+[А-ЯӨҮЁ]\.\s?[А-ЯӨҮЁ][А-ЯӨҮЁ-]+)?$"),
}
PT_NUMBER_LINE = re.compile(r"^(?:№|N°|No\.)\s*\S+|^(?:ЎРҚ|O[‘'ʻ]RQ|ПФ|PF|ПҚ|PQ)-\d+")
PT_ANNEX = {
    'ua': re.compile(r"^(?:ЗАТВЕРДЖЕН[ОІИА]\b|Додаток\b|ДОДАТОК\b)"),
    'az': re.compile(r"(?:TƏSDİQ\s+EDİLMİŞDİR|təsdiq\s+edilmişdir)|^Əlavə\b|^ƏLAVƏ\b"),
    'uz': re.compile(r"(?:ТАСДИҚЛАНГАН|тасдиқланган|TASDIQLANGAN|tasdiqlangan)|илова\s*$|ИЛОВА\b|ilova\s*$|ILOVA\b"),
    # 'Засгийн газрын 2022 оны 296 дугаар' / 'тогтоолын 1 дүгээр хавсралт' (the line above is the heading)
    'mn': re.compile(r"(?:^|\s)тогтоолын\s+(?:\d+\s+д[үу]г(?:ээ|аа)р\s+)?хавсралт\s*$|^(?:\d+\s+д[үу]г(?:ээ|аа)р\s+)?хавсралт\s*$"),
}
# Mongolian gazette page furniture between a signature and an attachment: a folio, the running head of
# 'Төрийн мэдээлэл' (also as mis-decoded Latin-1 letters)
MN_FURNITURE = re.compile(r"^(?:\d{1,5}|ТӨРИЙН\s+МЭДЭЭЛЭЛ|[\u00aa\u00ba\u00c0-\u00ff][\u00aa\u00ba\u00c0-\u00ff ]{3,}"
                          r"|\d{4}\s+(?:он|[\u00c0-\u00ff]{2})\s+(?:№|\u00b9)\s?\d+/\d+/?)$")   # '2023 он №20/1268/' (issue)
PT_POINT = re.compile(r"^(\d{1,3})\.(?:\s+\S|[\"“«„]|[^\W\d_])")   # 'N. Text', 'N."Quoted', 'N.Text' (never 'N.M.')
# AZ: a point number glued to an ordinal ('2.19-1-ci hissə ...' = point 2, part 19-1), read only as the next point of a
# series already open (FX18, AZ 365845)
PT_POINT_GLUED_AZ = re.compile(r"^(\d{1,3})\.\d+(?:-\d+)*-(?:c[iıuü]|[iıuü]nc[iıuü])\b")
# AZ: a numbered line with a column gap ('1. Mütəxəssis olduğu sahədə təcrübəsi    0 – 55') is a table row, never a point
PT_TABLE_ROW_AZ = re.compile(r"^\d{1,3}\.\s*\S.*\S(?: {3,}|\t)\S")
# AZ: enacting words run on into the instruction on one line ('... Nazirlər Kabineti qərara alır: Azərbaycan ...')
PT_ENACT_RUN_AZ = re.compile(r"(?:qərara\s+alıram|qərara\s+alır|QƏRARA\s+ALIR)\s*:\s*\S")
PT_ENACT = {
    'ua': re.compile(r"(?:постановляє|ухвалює|вирішив|вирішила)\s*:\s*$"),
    'az': re.compile(r"(?:qərara\s+alıram|qərara\s+alır|QƏRARA\s+ALIR)\s*:\s*$"),
    'uz': re.compile(r"(?:қарор\s+қиламан|qaror\s+qilaman|қарор\s+қилади|qaror\s+qiladi)\s*:\s*$"),
    'mn': re.compile(r"(?:ТОГТООХ|тогтоох|ЗАХИРАМЖЛАХ|захирамжлах)\s+нь\s*:\s*$"),
}


def _pt_series(lines, lo, hi, want, cc):
    """Line-initial top-level points want, want+1, ... in lines[lo:hi]: [(line, number)]."""
    pts = []
    for i in range(lo, hi):
        t = lines[i].strip()
        m = PT_POINT.match(t)
        if not m and cc == 'az' and pts:
            m = PT_POINT_GLUED_AZ.match(t)
        if not m or (cc == 'az' and PT_TABLE_ROW_AZ.match(t)):
            continue
        n = int(m[1])
        if n == want or (pts and n == want + 1 and any(
                re.search(r"[.;:]\s+%d\.(?:\s|[\"“«„])" % want, lines[j]) for j in range(pts[-1][0], i))):
            # a point whose number the source ran on after the previous sentence ('... etsin. 3. "..."') stays
            # in the point before it; the series goes on at the next line-initial point
            pts.append((i, n))
            want = n + 1
    return pts


def point_series(lines, a, cc):
    """A whole act held as one text whose source prints top-level points '1. ', '2. ', ... (numbered from 1, in
    order, before the signer line): the title block and enacting words before point 1 are its preamble, each point a
    provision (par:N), the signer lines a signature, and each attachment after them ('ЗАТВЕРДЖЕНО ...') an annex;
    anything else after the signature stays a marked residue. None when there is no signer line or no point 1
    before it (FX3, gazette class 'whole act in one provision')."""
    sre = PT_SIGN.get(cc)
    if not sre:
        return None
    sig = next((i for i in range(a, len(lines)) if sre.match(lines[i].strip())), None)
    if sig is None:
        return None
    pb = next((i for i in range(sig - 1, a, -1) if lines[i].strip()), None)
    if pb is not None and re.match(r"^(?:Ўзбекистон|O[‘'ʻ`]zbekiston)\s+(?:Республикаси|Respublikasi)(?:нинг|ning)?\s*$",
                                   lines[pb].strip()):
        sig = pb                                  # 'Ўзбекистон Республикаси' / 'Президенти Ш. МИРЗИЁЕВ' on two lines
    if cc == 'mn' and pb is not None and re.fullmatch(r"[А-ЯӨҮЁ][А-ЯӨҮЁ,\s-]{2,40}", lines[pb].strip()):
        sig = pb                                  # 'МОНГОЛ УЛСЫН' / 'ЕРӨНХИЙ САЙД   Л.ОЮУН-ЭРДЭНЭ'
    pts = _pt_series(lines, a, sig, 1, cc)
    lead = None
    if cc in ('az', 'ua'):
        # text after the enacting words and before point 1 ('... Fərmanında aşağıdakı dəyişikliklər edilsin:') is the
        # operative instruction the points belong to, never preamble (60 AZ decrees); when that instruction runs its
        # first points on ('... edilsin: 1.Həmin ...'), the line-initial series goes on from the next number and the
        # run-on points stay in the instruction (FX18, AZ 2026-02-23-47, 2026-04-06-95)
        end = pts[0][0] if pts else sig
        k = next((i for i in range(end - 1, a - 1, -1) if PT_ENACT[cc].search(lines[i].strip())), None)
        if k is not None and any(t.strip() for t in lines[k + 1:end]):
            ins, pos, run = '\n'.join(lines[k + 1:end]), 0, 0
            while True:
                m = re.compile(r"[.;:][ \t]+%d\.(?=\s|[\"“«„]|[^\W\d_])" % (run + 1)).search(ins, pos)
                if not m:
                    break
                run, pos = run + 1, m.end()
            if run:
                pts = _pt_series(lines, k + 1, sig, run + 1, cc)
            if pts:
                lead = k + 1
    one = None
    if not pts:
        # one instruction, no points: the title block and enacting words are the preamble, the instruction one
        # provision, then the signer
        k = next((i for i in range(a, sig) if PT_ENACT[cc].search(lines[i].strip())), None)
        if k is None and cc == 'az':
            # the enacting words run on into the instruction on one line: that line is the provision and the title
            # block above it (title, issuer, number, place and date) the preamble, so the signer is never held in the
            # provision (FX18, 35 AZ cabinet decisions, e.g. 2026/155)
            k2 = next((i for i in range(a, sig) if PT_ENACT_RUN_AZ.search(lines[i].strip())), None)
            if k2 is not None and any(t.strip() for t in lines[a:k2]):
                one = k2
        if one is None:
            if k is None or not any(t.strip() for t in lines[k + 1:sig]) or not any(t.strip() for t in lines[a:k]):
                return None
            one = k + 1
    elif not any(t.strip() for t in lines[a:pts[0][0]]):
        return None
    e = sig + 1
    tre = PT_SIGN_TAIL.get(cc)
    while tre is not None:
        # the signer's title, the place and date line and the number line that close the signature block
        nb = next((i for i in range(e, min(e + 3, len(lines))) if lines[i].strip()), None)
        if nb is None or not (tre.match(lines[nb].strip()) or PT_NUMBER_LINE.match(lines[nb].strip())
                              or sre.match(lines[nb].strip())):
            break
        e = nb + 1
    out = [_chunk(['pre'], a, lead if lead is not None else pts[0][0] if pts else one)]
    if one is not None:
        out.append(_chunk(['text'], one, sig))
    if lead is not None:
        out.append(_chunk(['text'], lead, pts[0][0]))
    for k, (i, n) in enumerate(pts):
        out.append(_chunk(['par:%d' % n], i, pts[k + 1][0] if k + 1 < len(pts) else sig))
    out.append(_chunk(['sign'], sig, e))
    are = PT_ANNEX.get(cc)
    rest = [i for i in range(e, len(lines)) if lines[i].strip()]
    if rest:
        starts, lo = [], e
        for m in (i for i in rest if are.search(lines[i].strip())):
            if starts and m < starts[-1] + 2:
                continue
            if cc == 'ua' and starts:
                # an appendix of the amended act quoted in the changes ('... додатком 4 такого змісту: «Додаток 4 ...')
                # stays in the attachment that quotes it (FX18, UA 2024-08-09-925, 2025-04-15-436, 2026-04-22-558)
                q = ''.join(lines[starts[0]:m])
                if q.count('«') > q.count('»'):
                    continue
            k = m
            for _ in range(3 if cc == 'mn' else 2):   # the attachment's heading lines above its marker ('... Фармонига', '1-ИЛОВА')
                q = next((i for i in range(k - 1, lo - 1, -1) if lines[i].strip()), None)
                t = lines[q].strip() if q is not None else ''
                if q is None or len(t) >= 90 or t.endswith(('.', ';', ':')):
                    break
                k = q
            starts.append(k)
            lo = m + 1
        if starts and cc == 'mn' and starts[0] != rest[0] and all(       # a folio / running head opens it
                MN_FURNITURE.match(lines[i].strip()) for i in rest if i < starts[0]):
            starts[0] = rest[0]
        if cc == 'mn' and all(MN_FURNITURE.match(lines[i].strip()) for i in rest):
            out.append(_chunk(['cont'], rest[0], len(lines)))   # only the last page's folio and running head
        elif starts and starts[0] == rest[0]:
            for n, i in enumerate(starts):
                out.append(_chunk(['annex:%d' % (n + 1)], i, starts[n + 1] if n + 1 < len(starts) else len(lines)))
        else:
            out.append(_chunk(['lead'], rest[0], len(lines), note_role='after_signature', lead_mark=True))
    return out


_FR_WRAP = re.compile(r"^#{1,6}\s*(?:(?:Article\s+)?Annexes?|Article|Articles|Art\.?)?\s*$", re.I)
_FR_SPACED_GROUP = re.compile(r"^A +N +N +E +X +E +S\s*$")


def fr_annexes(lines, chunks):
    """JORF annexes printed as a bare wrapper ('## Annexe', '## Article Annexe') and then '### Article' and a
    letter-spaced caption ('A N N E X E', 'A N N E X E A'): the wrapper and the caption are one annex, addressed and
    labelled from the caption at emit (none for an unnumbered one, which keeps the wrapper's address); a
    letter-spaced group caption ('A N N E X E S') after a wrapper is the heading of the annexes that follow, not an
    annex; a letter-spaced caption read with a provisional address (ann:uN) is re-read from the caption; and an
    unnumbered annex whose counted address is the printed number of a sibling ('ANNEXE' ann:1 beside 'ANNEXE 1')
    is addressed as unnumbered (FX3, registry classes fr-letter-spaced-annex-caption-split, two sibling annexes)."""
    def plain(c):
        return not ('sb' in c or c.get('head_role') or c.get('note_role') or c.get('quoted_by'))

    def nonblank(c):
        return [lines[i].strip() for i in range(c['a'], min(c['b'], len(lines))) if lines[i].strip()]

    def caption(c):
        t = next((x for x in nonblank(c) if not x.startswith('#')), '')
        m = _ANN_CAP.fullmatch(t) or _ANN_CAP_LETTER.fullmatch(t)
        return t, (re.sub(r"\s", "", m.group('n')).upper() if m and m.group('n') else None), bool(m)

    def is_annex(c):
        return plain(c) and c['path'] and _kind(c['path']) == 'annex'
    out, i = [], 0
    while i < len(chunks):
        c = chunks[i]
        nx = chunks[i + 1] if i + 1 < len(chunks) else None
        if (nx is not None and is_annex(c) and is_annex(nx) and nonblank(c) and all(_FR_WRAP.match(t) for t in nonblank(c))
                and c['b'] <= nx['a'] and not any(t.strip() for t in lines[c['b']:nx['a']])):
            body = [t for t in nonblank(nx) if not _FR_WRAP.match(t)]
            if body and _FR_SPACED_GROUP.match(body[0]) and len(body) == 1:
                out.append(_chunk(['lead'], c['a'], nx['b'], c['context'], head_role='division_heading'))
                i += 2
                continue
            if body and body[0].startswith('A N N E X E') and caption(nx)[2]:
                out.append(dict(nx, a=c['a'], path=list(c['path']), label_raw=None))
                i += 2
                continue
        if (is_annex(c) and (c.get('label_raw') or '').startswith('A N N E X E')
                and str(c['path'][-1]).startswith('ann:u') and caption(c)[1]):
            c = dict(c, label_raw=None)
        out.append(c)
        i += 1
    numbered = {'ann:' + caption(c)[1] for c in out if is_annex(c) and caption(c)[1]}
    for k, c in enumerate(out):
        if (is_annex(c) and not c.get('label_raw') and caption(c)[2] and not caption(c)[1]
                and str(c['path'][-1]) in numbered and len(c['path']) == 1):
            out[k] = dict(c, path=['ann:u%d' % (k + 1)])
    tops = [k for k, c in enumerate(out) if is_annex(c) and len(c['path']) == 1]
    if len(tops) == 1:
        c = out[tops[0]]
        old = str(c['path'][0])
        if (not c.get('label_raw') and old.startswith('ann:u') and not caption(c)[1]
                and not any(x['path'] and str(x['path'][0]) == 'ann:1' for x in out)):
            # the act's only annex, unnumbered: counted ann:1 like every other sole unnumbered annex, not addressed
            # by its chunk position (ann:u2, ann:u11; FX3b, class fr-letter-spaced-annex-caption-split residue)
            out = [dict(x, path=['ann:1'] + list(x['path'][1:])) if x['path'] and str(x['path'][0]) == old else x
                   for x in out]
    return out


VN_ROLES = {
    'TM. CHÍNH PHỦ': (('THỦ TƯỚNG',), ('KT. THỦ TƯỚNG', 'PHÓ THỦ TƯỚNG')),
    'KT. BỘ TRƯỞNG': (('THỨ TRƯỞNG',),),
    'KT. THỐNG ĐỐC': (('PHÓ THỐNG ĐỐC',),),
    'BỘ TRƯỞNG': ((),),
}


def vn_signatures(lines, chunks):
    """A detached role sequence and a short signing line close the article.
    Do not assign later pages to the signature or silently extend the article."""
    out = []
    for c in chunks:
        a, b = c['a'], c['b']
        if ('sb' in c or c.get('quoted_by') or not c['path'] or not c['path'][-1].startswith(('art:', 'ann:'))):
            out.append(c)
            continue
        data = '\n'.join(lines[a:b]).encode()
        cut, reason = close_span(data, 0, len(data), headings=(), trailing=tuple(VN_ROLES))
        if not reason:
            out.append(c)
            continue
        start = a
        # close_span gives the earliest candidate (possibly including blanks).
        # Confirm the whole role sequence before accepting that boundary.
        for i in range(max(a + 1, a + data[:cut].count(b'\n')), b):
            marker = lines[i].strip()
            if marker not in VN_ROLES or i < start:
                continue
            block = []
            for k in range(i + 1, b):
                if lines[k].strip():
                    block.append((k, lines[k].strip()))
                    if len(block) == 3:
                        break
            for roles in VN_ROLES[marker]:
                if len(block) <= len(roles) or tuple(x for _, x in block[:len(roles)]) != roles:
                    continue
                last, text = block[len(roles)]
                if not (2 <= len(text.split()) <= 7 and text[0].isupper() and text.split()[-1][0].isupper()
                        and all(w.replace('-', '').isalpha() for w in text.split())):
                    continue
                if start == a:
                    out.append(dict(c, b=i))
                elif start < i:
                    out.append(_chunk(['lead'], start, i, note_role='after_signature', lead_mark=True))
                start = last + 1
                out.append(_chunk(['sign'], i, start))
                break
        if start == a:
            out.append(c)
        elif start < b:
            out.append(_chunk(['lead'], start, b, note_role='after_signature', lead_mark=True))
    return out


# In the JORF export a missing number is printed as an empty Article
# wrapper. It can introduce a printed number, a title, or a text in its
# own right. There is no minimum number of published articles.
JORF_ANN = re.compile(r'^#{2,6}\s+(?:Article\s+)?Annexe\b', re.I)
JORF_NOTE = re.compile(r'^Nota\s*(?:[.:-]|$)', re.I)
JORF_FOOT = re.compile(r'^\(\d{1,3}\)')
JORF_SIGN = tuple(t + ' ' for t in trailing_for('fr') if t.startswith(('Fait ', 'Donné '))) + ('Fait ',)
JORF_HEADS = headings_for('fr', default=False)


def jorf_marks(lines, start):
    """Return publisher boundaries, independently of the numbered-label pass.

    For signatures use the publisher rule, not a cap on line lengths or the
    number of signers. A 'Fait à' inside a published agreement is not that
    rule. Parenthesized numbers can be operative lists outside the closing.
    """
    marks = {}
    signed = False
    prev = None
    for i in range(start, len(lines)):
        t = lines[i].strip()
        if not t:
            continue
        if t.startswith('#'):
            signed = False
            if JORF_ANN.match(t):
                marks[i] = 'annex'
            elif MD_ART_EMPTY.match(t):
                j = i + 1
                while j < len(lines) and not lines[j].strip():
                    j += 1
                nxt = lines[j].strip() if j < len(lines) else ''
                if ENACTING.fullmatch(nxt) and j < len(lines):
                    k = j + 1
                    while k < len(lines) and not lines[k].strip():
                        k += 1
                    if k < len(lines) and re.match(r'^#{2,6}\s+Article\s+\S', lines[k].strip()):
                        marks[i] = 'enactment'
                        continue
                if (SPACED_ANNEX.match(nxt) or re.fullmatch(r'ANNEXE(?: (?:[IVXL]+|\d+))?(?: \(\*\))?', nxt)
                        or _published_instrument(lines, i, len(lines))):
                    marks[i] = 'annex'
                elif PLAIN_ART.match(nxt):
                    marks[i] = 'number'
                elif nxt and nxt[0] in 'CTSsLl#':
                    # The title can occur just beyond the labelled chunk's
                    # end. Bind the wrapper forward, never to the old title.
                    raw = ('\n' + t + '\n' + nxt).encode()
                    pos, why = close_span(raw, 0, len(raw), headings=JORF_HEADS, trailing=(),
                                          strip_md=True, bind_forward=(MD_ART_EMPTY,))
                    marks[i] = 'division' if why == 'heading' and pos == 1 else 'article'
                else:
                    marks[i] = 'article'
        elif prev is not None and lines[prev].strip() == '---' and t.startswith(JORF_SIGN):
            marks[prev], marks[i] = 'separator', 'signature'
            signed = True
        elif ((SPACED_ANNEX.match(t) or t.startswith('A N N E X E') and _ANNEX_MARK.fullmatch(t))
              and marks and marks[max(marks)] == 'note'):
            # a letter-spaced annex caption after an annex's 'Nota.' opens the
            # next annex; the note does not run on into it (B1.3, W3 18 Dec)
            marks[i] = 'annex'
        elif JORF_NOTE.match(t) or (signed and JORF_FOOT.match(t)):
            marks[i] = 'note'
        prev = i
    return marks


def _attached_text(lines, start):
    """An untitled publisher article enclosing an instrument with its own
    title sequence and repeated level-three article/number pairs. Do not
    merge across a peer article, editorial rule, or quotation."""
    if lines[start].strip() != '## Article':
        return False
    seen = set()
    caption = nested = False
    for i in range(start + 1, len(lines)):
        t = lines[i].strip()
        if not t:
            continue
        if t.startswith(('## Article', '«', '---', '“')) or (not seen and not caption and t.endswith(':')):
            return False
        if t.startswith('## TITRE ') and NEXT_FR.match(t):
            caption = t
        elif caption and nested and PLAIN_ART.match(t):
            seen.add(caption)
            if len(seen) >= 2:
                return True
            caption = False
        nested = t == '### Article'
    return False


def jorf_parts(lines, start, chunks):
    marks = jorf_marks(lines, start)
    first = chunks[0]
    if first['path'] in (['text'], ['pre']):
        # A short initial series can fall entirely inside the introduction
        # if the publisher switches wrapper depth or numbering conventions.
        # Require corroboration where an existing series has a preamble.
        prev = None
        for i in range(start, first['b']):
            if marks.get(i) == 'annex':
                break
            t = lines[i].strip()
            if not t:
                continue
            if t.startswith(('## Article ', '### Article ')):
                before = lines[prev].strip() if prev is not None else ''
                title = before.startswith('## ') and NEXT_FR.match(before)
                decision = re.search(r'\b(?:décid(?:e|ent)|arrêt(?:e|ent))\s*:$', before, re.I)
                if title or decision or (first['path'] == ['text'] and t.startswith('## ')):
                    d = classify_line(t)
                    if d and d[0] == 'art' and not d[2]:
                        marks[i] = 'single'
                        if title:
                            marks[prev] = 'division'
            prev = i
    # JORF uses an empty Article wrapper for the promulgation formula
    # too. A wrapper carrying that formula before a real article is not
    # an additional (unnumbered) provision.
    lo = next((i for i in range(start, first["b"]) if lines[i].strip()), None)
    if marks.get(lo) == "article":
        end = min(len(lines), lo + 30)
        for j in range(lo + 1, end):
            if lines[j].startswith('## '):
                if lines[j].startswith('## Article ') and any(
                    re.fullmatch(r'Le Président de la République promulgue la loi dont la teneur suit\s*:',
                                 t.strip(), re.I) for t in lines[lo+1:j]
                ):
                    marks[lo] = 'enactment'
                break
    if not marks:
        return chunks
    marks = dict(sorted(marks.items()))
    attached = [i for i in marks if marks[i] == 'article' and _attached_text(lines, i)]
    for i in attached:
        marks[i] = 'annex'
        stop = next((j for j in marks if j > i and not lines[j].startswith('###')), len(lines))
        before = [c for c in chunks if c['a'] < i]
        if before and before[-1]['b'] > i:
            before[-1] = dict(before[-1], b=i)
        chunks = (before + [_chunk(['ann:u%d' % (len(before) + 1)], i, stop)] +
                  [c for c in chunks if c['a'] >= stop])
    # Markers can occur in the middle of a long region that the first
    # splitter skipped before a later labelled article. Do not reinterpret
    # a run of empty wrappers just before that next label as new articles.
    stream = []
    for n, c in enumerate(chunks):
        stream.append(c)
        if n + 1 == len(chunks) or 'sb' in c:
            continue
        lo, hi = c['b'], chunks[n + 1]['a']
        if hi <= lo:
            continue
        body = [i for i in range(lo, hi) if lines[i].strip()]
        if not body:
            continue
        if ((marks.get(hi) == 'number' or
             lines[body[0]].strip().startswith('### ') and re.match(r'#### Article \d', lines[hi])) and
                NEXT_FR.match(lines[body[0]].strip()) and
                all(_caption_line(lines[i]) for i in body[1:])):
            stream.append(_chunk(['lead'], lo, hi, c['context'], head_role='division_heading'))
        elif any(marks.get(i) in ('note', 'separator', 'signature', 'annex') or
                 (marks.get(i) == 'article' and j + 1 < len(body) and
                  not lines[body[j + 1]].strip().startswith('#')) for j, i in enumerate(body)):
            stream[-1] = dict(c, b=hi)
    chunks = stream
    out = []
    for n, c in enumerate(chunks):
        # The final labelled chunk can stop well before the last byte. Its
        # effective end in the emitter, and thus for publisher marks, is EOF.
        a = c['a']
        b = c['b'] if n + 1 < len(chunks) else len(lines)
        cur = c
        if 'sb' in c:
            out.append(c)
            continue
        for i in range(a, b):
            kind = marks.get(i)
            if not kind:
                continue
            # Preserve annex ownership of a nested ### Article, and of
            # published instruments which refine already recognized.
            if _kind(cur['path']) == 'annex' and (i == cur['a'] or
                    (lines[i].startswith('###') and kind in ('article', 'annex', 'number'))):
                continue
            if kind in ('division', 'number') and not any(x.strip() for x in lines[i+1:b]):
                # Splitter read the number/title on the next line. Its gap
                # will supply the title or prefix the printed designation.
                b = i
                break
            if any(x.strip() for x in lines[max(start, cur['a']):i]):
                if cur['path'] == ['text'] and kind in ('article', 'number', 'division', 'single'):
                    cur = dict(cur, path=['pre'])
                out.append(dict(cur, b=i))
            if kind == 'annex':
                cur = _chunk(['ann:u%d' % (len(out) + 1)], i, b)
            elif kind == 'enactment':
                cur = _chunk(['pre'], i, b)
            elif kind == 'note':
                cur = _chunk(['lead'], i, b, note_role='publication_note')
            elif kind == 'separator':
                cur = _chunk(['cont'], i, b)
            elif kind == 'signature':
                cur = _chunk(['sign'], i, b)
            elif kind == 'division':
                cur = _chunk(['lead'], i, b, c['context'], head_role='division_heading')
            else:
                cur = _chunk(['gap:%d' % (len(out) + 1)], i, b, c['context'])
                if kind in ('single', 'number'):
                    label = next(t.strip() for t in lines[i + (kind == 'number'):b] if t.strip())
                    label = label.lstrip('#').strip()
                    if (d := classify_line(label)) and d[0] == 'art':
                        cur['path'] = ['art:' + d[1]]
                        cur['label_raw'] = (label[:-len(d[2])] if d[2] else label).strip()
        if b > cur['a']:
            out.append(dict(cur, b=b))
    return out or chunks


BG_DATE = (r'^(?:\d+\s+)?Bundesgesetzblatt Jahrgang \d{4} Teil I{1,2} Nr\.\s*\d+,\s*'
           r'ausgegeben (?:zu|in) .+? am \d{1,2}\. \w+ \d{4}')
_BG_DATE = re.compile(BG_DATE)


def bg_folio(t):
    m = _BG_DATE.match(t)
    if not m:
        return False
    tail = t[m.end():].strip()
    # A single OCR-damaged token after the complete dated masthead.
    return not tail or PAGE_NO.fullmatch(tail) or re.fullmatch(r"[.,·]?\s*[\d.naJsoTB'_,&-]{1,6}|1 nJ", tail)


BG_FUSED = re.compile(BG_DATE + r'(?=\s+\S)')
ISSUANCE = re.compile(r'^#{2,6}\s+Authority and Issuance\s*$', re.I)


def bgbl_word(t):
    """A line holding only the masthead word 'Bundesgesetzblatt' as the text layer reads it: letter-spaced,
    a few OCR-damaged letters ('B n nclesgesetzbla tt', 'B t111d esgesetzblatt'), a stray quote or bar after it."""
    c = re.sub(r"[\s|”“‘’\"'`.,:;·]+", "", t)
    if not 13 <= len(c) <= 21 or c[0] != 'B' or re.fullmatch(r'(?i)bundesgesetzbl[aä]tt(?:es|s|er|ern)', c):
        return False
    return c == 'Bundesgesetzblatt' or difflib.SequenceMatcher(None, c.lower(), 'bundesgesetzblatt').ratio() >= 0.8


_MAST_AUSG = re.compile(r'(?i)g\s*e\s*[bh]\s*e\s*n\s+zu\s+\S+\s+am\b|ausgegeben\s+am\b|Tag der Ausgabe')
_MAST_TEIL = re.compile(r'Teil\s*(?:II|11|ll|Il|lI|I|1|l)(?![\w])')


def _mast(t):
    """The kind of one line in the column of an issue masthead (part, print code, year, issue date or number,
    page, the contents header) as the text layer reads it; None for any other line."""
    t = ' '.join(t.split())
    if not t:
        return 'blank'
    c = t.replace(' ', '')
    if re.fullmatch(r'[Z2]\d{4,5}[A-Z]?', c):
        return 'z'
    if (m := _MAST_TEIL.match(t)):
        rest = t[m.end():].replace(' ', '')
        return 'teil' if len(rest) <= 10 and not re.search(r'[a-z]{3}', rest) else None
    if re.match(r'(?:19|20)\d{2}\b', t):
        rest = t[4:].strip()
        return 'year' if not rest else 'ausg' if _MAST_AUSG.search(rest) else None
    if _MAST_AUSG.search(t) and len(t) <= 90:
        return 'ausg'
    if re.fullmatch(r'\d{1,4}', c):
        return 'page'
    if re.fullmatch(r'Nr\.?\d{1,3}[,.]?', c):
        return 'nr'
    letters = re.sub(r'[^0-9a-z]', '', t.lower())
    if re.fullmatch(r'(?:tag|tau|ltg|tg)?(?:inhalt|inha1t|inh\w{0,4}|1nh\w{0,4})(?:seite|seit|eite)?', letters):
        return 'head'
    if len(c) <= 3:
        return 'junk'
    return None


def issue_sheet(lines, start, end):
    """One issue masthead with its column of year, part and print codes, up to the contents header.
    The word 'Bundesgesetzblatt' alone on its line, then the part ('Teil I/II') and at least one more masthead
    line (print code, year, issue date or number, page, contents header) among blank or stray short lines.
    A citation to a gazette, part or year is insufficient on its own."""
    if not bgbl_word(lines[start]):
        return None
    # a citation runs through the word ('Fundstelle:', 'Bekanntmachung im' / 'Bundesgesetzblatt' / 'Teil II' /
    # '1969' / 'angezeigt.'): no field label ('Fundstelle:') precedes the masthead and no sentence runs on after it
    prev = next((lines[i].strip() for i in range(start - 1, max(-1, start - 4), -1) if lines[i].strip()), '')
    if prev.endswith(":"):
        return None
    part = strong = 0
    last = None
    for i in range(start + 1, min(start + 18, end)):
        k = _mast(lines[i])
        if k is None:
            break
        if k in ('blank', 'junk'):
            continue
        if k == 'teil':
            part += 1
        else:
            strong += 1
        last = i + 1
    if last is not None:
        nxt = next((lines[i].strip() for i in range(last, min(last + 4, end)) if lines[i].strip()), '')
        if re.match(r"[a-zäöüß]{3,}", nxt):
            return None
    return last if part == 1 and strong else None


_DATE_ENTRY = re.compile(r'^\s*\d{1,2}\s*\.\s*\d{1,2}\s*\.\s*(?:19|20)?\d{2}\b')
_VOM = re.compile(r'^\s*Vom\s+\d{1,2}\s*\.\s*\S+\s+\d{4}\s*$')
_FNA = re.compile(r'^\s*(?:neu:\s*)?\d[\d\s\-–,;:]*$|^\s*(?:FNA|GESTA)\b')
_LEADER = re.compile(r'(?:\.\s*){4,}\S{0,8}\s*$')


def issue_contents(lines, start, end):
    """The issue's contents list after its masthead: dated entries (date, title, dot leaders and page, FNA
    numbers) up to the printed title of the first text, which a 'Vom <date>' line closes. None unless the
    list opens with a dated entry and that title is found."""
    i = start
    while i < end and not lines[i].strip():
        i += 1
    if i >= end or not _DATE_ENTRY.match(lines[i]):
        return None
    v = next((k for k in range(i + 1, min(end, i + 150)) if _VOM.match(lines[k])), None)
    if v is None:
        return None
    while v > i + 1 and not lines[v - 1].strip():
        v -= 1
    t = v
    while (t > i and v - t < 8 and lines[t - 1].strip() and not _DATE_ENTRY.match(lines[t - 1])
           and not _FNA.match(lines[t - 1]) and not _LEADER.search(lines[t - 1])):
        t -= 1
    if t <= i or t == v:
        return None
    return t


_PAGE_ONLY = re.compile(r'\s*(?:<!-- Seite \d+ -->|\d{1,4})?\s*')
OLD_HEAD = re.compile(r'(?:\d{1,4}\s+)?Bundesgesetzblatt,?\s+Jahrgang\s+\d{4},?\s+Teil\s*(?:II|11|ll|I|1|l)(?:\s+\d{1,4})?')
ISSUE_DAY = re.compile(r'(?:\d{1,4}\s+)?Nr\.\s*\d+\s*[-–—]+\s*Tag der Ausgabe:\s*Bonn,?\s+den\s+\d{1,2}\.\s*\w+\s+'
                       r'\d{4}(?:\s+\d{1,4})?')


def printed_lines(lines, chunks):
    """A page header and an issuance caption each own just their line.
    Material continuing across a page is not a second printed designation.
    """
    out = []
    # A structure line can take its entire surroundings out of the
    # numbered chunks. Recover pages in those gaps too. Leave ambiguous
    # mixed regions readable as held, without inventing designations.
    stream = []
    last = 0
    ctx = []
    for item in [*chunks, None]:
        stop = item['a'] if item else len(lines)
        # The plain-text front splitter can stop at the first line
        # of a title sheet. Take its remainder only from unclaimed space.
        if (last < stop and stream and 'sb' not in stream[-1] and last and
                bgbl_word(lines[last-1]) and (end := issue_sheet(lines, last-1, stop))):
            stream[-1] = dict(stream[-1], b=end)
            last = end
        if any(ISSUANCE.fullmatch(ln.strip()) or
               ('Bundesgesetzblatt Jahrgang' in ln and (bg_folio(ln.strip()) or BG_FUSED.match(ln.strip())))
               for ln in lines[last:stop]):
            stream.append(_chunk(['lead'], last, stop, ctx, note_role='page_gap', lead_mark=True))
        if item:
            stream.append(item)
            last, ctx = item['b'], item['context']
    off = None
    for c in stream:
        if 'sb' in c:
            out.append(c)
            continue
        cur = c
        for i in range(c['a'], c['b']):
            if i < cur['a']:
                continue
            t = lines[i].strip()
            fused = None
            if ISSUANCE.fullmatch(t):
                mark = _chunk(['lead'], i, i + 1, c['context'], head_role='issuance')
            elif bgbl_word(t) and (stop := issue_sheet(lines, i, c['b'])):
                mark = _chunk(['cont'], i, stop, c['context'])
                if (k := issue_contents(lines, stop, c['b'])):
                    fused = _chunk(['lead'], stop, k, c['context'], note_role='issue_contents')
            elif (bg_folio(t) or (t.startswith('Seite ') and PAGE_NO.fullmatch(t)) or OLD_HEAD.fullmatch(t)
                  or ISSUE_DAY.fullmatch(t)):
                mark = _chunk(['cont'], i, i + 1, c['context'])
            elif (m := BG_FUSED.match(t)):
                # The held line joins the next caption onto the date.
                if off is None:
                    off = line_offsets(lines)
                pos = off[i] + len(lines[i].encode())
                cut = pos - len(lines[i][lines[i].index(t) + m.end():].encode())
                mark = _chunk(['cont'], i, i + 1, c['context'], sb=off[i], eb=cut)
                step = 'ann:u%d' % (i + 1) if t[m.end():].strip().startswith('Anhang ') else 'lead'
                extra = {} if step != 'lead' else {'head_role': 'caption'}
                fused = _chunk([step], i, i + 1, c['context'], sb=cut, eb=pos, **extra)
            else:
                continue
            if (mark['path'] == ['cont'] and 'sb' not in mark and cur['a'] < i and
                    all(_PAGE_ONLY.fullmatch(x) for x in lines[cur['a']:i])):
                mark = dict(mark, a=cur['a'])
            if any(x.strip() for x in lines[cur['a']:mark['a']]):
                out.append(dict(cur, b=mark['a']))
                if not cur.get('note_role') and _kind(cur['path']) == 'provision':
                    cur = _chunk(['gap:%d' % len(out)], i, c['b'], c['context'])
            out.append(mark)
            if fused:
                out.append(fused)
            cur = dict(cur, a=(fused or mark)['b'])
        if cur is c or any(x.strip() for x in lines[cur['a']:c['b']]):
            out.append(cur)
    return out




def joint_sheet(lines, i):
    """The opposite part's masthead under a running year header. The
    spaced line between them is sometimes unreadable in the text layer."""
    return (i+4 < len(lines) and
            re.fullmatch(r'\d+\s+Bundesgesetzblatt, Jahrgang \d{4}, Teil II?', lines[i].strip()) and
            8 <= len(lines[i+1].strip()) <= 56 and re.fullmatch(r'Teil II?', lines[i+2].strip()) and
            re.fullmatch(r'Nr\.\s*\d+,\s*ausgegeben am \d{1,2}\.\s*\w+ \d{4}', lines[i+3].strip()) and
            ''.join(lines[i+4].split()) in ('TagInhaltSeite', 'TagInha1tSeite'))


def date_tail(lines, a, b, lang):
    # A horizontal rule or minister's office alone does not suffice for
    # these layouts. Require the shared place/date on the shared boundary.
    if b-a < 2 or not any(place_date_line(t.strip(), [lang]) for t in lines[max(a+1,b-12):b]):
        return None
    k = signature_start(lines, max(a, b-13), b, langs=[lang])
    if k and place_date_line(lines[k].strip(), [lang]):
        return k


def treaty_title(lines, j, stop):
    return (lines[j].strip() in ('Vertrag', 'Abkommen', 'Vereinbarung', 'Übereinkommen') and
            j+1 < stop and lines[j+1].strip().startswith(('zwischen ', 'über ')))


def column_cells(lines, off, chunks):
    """Whole-line captions and new dated notices printed inside a column
    cell. Do not assign the column continuation to either adjacent act."""
    from bisect import bisect_left
    result = []
    pats = headings_for('de', default=False)
    for c in chunks:
        a, b = c['sb'], c['eb']
        start, stop = bisect_left(off,a), min(bisect_left(off,b),len(lines))
        # A shared tail cut can run from the first Bonn dateline
        # through another dated notice on the same printed page.
        if c['path'] == ['cont'] or c.get('head_role') or stop <= start:
            result.append(c)
            continue
        cuts = {}
        for j in range(start, stop):
            t = lines[j].strip()
            if off[j] > a and treaty_title(lines, j, stop):
                cuts[j] = 'interleaved_body'
            elif off[j] > a and notice_title(lines, j, stop) and (a < off[start] or any(x.strip() for x in lines[start:j])):
                cuts[j] = 'adjacent_notice'
            elif (c['path'][0].startswith(('art:', 'par:')) and off[j] > a and len(t) < 60 and
                  t[:1].isupper() and shared_heading(t,pats) and (d := classify_line(t)) and not d[2]):
                cuts[j] = 'division_heading'
        if c['path'] != ['sign'] and c.get('note_role') in (None, 'adjacent_notice'):
            for end in list(cuts)+[stop]:
                if (k := date_tail(lines,start,end,'de')) and not any(q < k for q in cuts):
                    cuts[k] = 'sign'
                    break
        if not cuts:
            result.append(c)
            continue
        marks = sorted(cuts)
        if a < off[marks[0]]:
            result.append(dict(c,eb=off[marks[0]]))
        for n,j in enumerate(marks):
            role = cuts[j]
            end = off[marks[n+1]] if n+1 < len(marks) else b
            if role == 'sign':
                result.append(_chunk(['sign'],j,j,sb=off[j],eb=end))
                continue
            if role == 'division_heading':
                e = min(end,off[j+1]) if j+1 < len(off) else end
                result.append(_chunk(['lead'],j,j,sb=off[j],eb=e,head_role=role))
                if e < end:
                    result.append(_chunk(['lead'],j,j,sb=e,eb=end,note_role='interleaved_body',lead_mark=True))
            else:
                result.append(_chunk(['lead'],j,j,sb=off[j],eb=end,note_role=role,lead_mark=True))
    return result


def printed_dates(lines, chunks, cc):
    out = []
    for n,c in enumerate(chunks):
        if 'sb' in c or c.get('head_role') or c.get('note_role') or c['path'] in (['sign'], ['cont']):
            out.append(c)
            continue
        a, b = c['a'], c['b']
        if (cc == 'DE' and n and chunks[n-1]['path'] == ['cont'] and
                c['path'][-1] == 'art:1' and chunks[n-1]['b']+2 < a):
            j = next((k for k in range(max(chunks[n-1]['b'],a-5),a)
                      if lines[k].strip().startswith('Der Bundestag hat das folgende ')), None)
            if j and ''.join(lines[j:a]).rstrip().endswith('schlossen:'):
                out.append(_chunk(['pre'], j,a))
        if (cc == 'FR' and (not c['path'][-1].startswith('ann:') or n+1 < len(chunks)) or
                cc == 'CG' and n+1 < len(chunks)):
            out.append(c)
            continue
        if cc == 'DE':
            for j in range(a+1, b):
                if treaty_title(lines, j, b) and any(s.strip() for s in lines[a:j]):
                    out.append(dict(c, b=j))
                    c = _chunk(['pre'], j, b, c['context'])
                    a = j
        k = date_tail(lines,a,b,'de' if cc == 'DE' else 'fr')
        if k and not any(x.strip() == '---' for x in lines[max(a,k-2):k]):
            out += [dict(c,b=k), _chunk(['sign'],k,b)]
        else:
            out.append(c)
    return out


def column_parts(s, lines, chunks):
    """Partition byte-addressed column spans, including unsplit notices.

    A printed page number can be on either margin. A continuation after a
    page header has no new designation: keep the mixed body unread. Never
    infer reading order across the two columns.
    """
    from compiler.frontends.common.boundaries import split_points, partition
    data = s.encode()
    off = line_offsets(lines)
    pos = lambda i: off[i] if i < len(lines) else len(data)
    pages = []
    for i, ln in enumerate(lines):
        if 'Tag der Ausgabe:' in ln and ISSUE_DAY.fullmatch(ln.strip()):
            pages.append((pos(i), pos(i + 1)))
            continue
        if 'Bundesgesetzblatt' not in ln and not bgbl_word(ln):
            continue
        if joint_sheet(lines, i):
            pages.append((pos(i), pos(i+5)))
        elif bg_folio(ln.strip()) or OLD_HEAD.fullmatch(ln.strip()):
            pages.append((pos(i), pos(i + 1)))
        elif stop := issue_sheet(lines, i, len(lines)):
            pages.append((pos(i), pos(stop)))
    out, p = [], 0
    for i, c in enumerate(chunks):
        a, b = c.get('sb', pos(c['a'])), c.get('eb', pos(c['b']))
        while p < len(pages) and pages[p][1] <= a:
            p += 1
        while p < len(pages) and a <= pages[p][0] and pages[p][1] <= b:
            h, e = pages[p]
            p += 1
            if h - a < 96 and re.fullmatch(rb'(?:\s|<!-- Seite \d+ -->|\d)*', data[a:h].strip()):
                h = a
            if data[a:h].strip():
                out.append(dict(c, sb=a, eb=h))
                if not c.get('note_role'):
                    c = _chunk(['lead'], c['a'], c['b'], note_role='interleaved_body', lead_mark=True)
            out.append(_chunk(['cont'], c['a'], c['b'], sb=h, eb=e))
            a = e
        if a >= b or not data[a:b].strip():
            continue
        if i + 1 < len(chunks) or c.get('note_role'):
            out.append(dict(c, sb=a, eb=b))
            continue
        text = data[a:b].decode()
        points = split_points(text, 'de', 'DE', last=True)
        if any(p.kind not in ('signature', 'annex') for p in points):
            points = ()
        for l, r, kind in partition(text, points):
            if kind == 'provision':
                out.append(dict(c, sb=a + l, eb=a + r))
            else:
                step = 'sign' if kind == 'signature' else 'ann:1'
                out.append(_chunk([step], c['a'], c['b'], sb=a + l, eb=a + r))
    return column_cells(lines, off, out)


_REPEATED_LABEL = re.compile(r'#{2,6}\s+(第[一二三四五六七八九十百千〇0-9０-９]+条)')


def repeated_labels(lines, start):
    """The extracted article designation is printed again at the beginning
    of the text block. Require a series and exact echo, not a citation.
    Bind intervening chapter titles to their own lines, not to the article."""
    body = [i for i in range(start, len(lines)) if lines[i].strip()]
    marks = []
    for k, i in enumerate(body):
        label = _REPEATED_LABEL.fullmatch(lines[i].strip())
        if not label:
            continue
        if k + 1 == len(body) or not lines[body[k + 1]].strip().startswith(label[1]):
            return None
        if k:
            j = body[k - 1]
            title = lines[j].strip()
            if title.startswith('第') and not re.search('[。！？；：]', title):
                raw = ('\n' + title).encode()
                if close_span(raw, 0, len(raw), trailing=())[1] == 'heading':
                    marks.append((j, None))
        marks.append((i, label[1]))
    if len({word for _, word in marks if word}) < 2:
        return None
    out = [_chunk(['pre'], start, marks[0][0])] if body[0] < marks[0][0] else []
    for n, (a, label) in enumerate(marks):
        b = marks[n + 1][0] if n + 1 < len(marks) else len(lines)
        if label:
            out.append(dict(_chunk(['art:' + label], a, b), label_raw=label, echo=True))
        else:
            out.append(_chunk(['lead'], a, b, head_role='division_heading'))
    return out


def ordinance_series(lines, start):
    """Bind the journal's caption to each provision in a supplementary
    series. Keep the amending schedule before the series as a single body.
    Refuse partial runs, including uncaptioned intervening ordinals."""
    from compiler.frontends.common.boundaries import resplit_unlabelled, unlabelled_marker
    while start < len(lines) and not lines[start].strip():
        start += 1
    if start == len(lines) or ''.join(lines[start].split()) != '条例':
        return None
    text = '\n'.join(lines[start:])
    parts = resplit_unlabelled(text, 'ja', 'JP')
    if len(parts) < 3 or any(kind != 'provision' for _, _, kind in parts):
        return None
    data = text.encode()
    # Convert exact byte cuts to source rows once; the shared partition
    # includes the left-bound captions, not just the ordinal lines.
    at = start
    blocks = []
    for n, (a, b, _) in enumerate(parts):
        if n:
            if data[a-1:a] != b'\n':
                return None
            body = data[a:b].decode()
            label = unlabelled_marker(body)
            if (not label.startswith('第') or not label.endswith('条') or not label[1:-1].isdecimal()
                    or len(label) > 8 or int(label[1:-1]) != n):
                return None
            if [unlabelled_marker(line) for line in body.splitlines() if line.strip().startswith('第')] != [label]:
                return None
            blocks.append((at, label))
        at += data.count(b'\n', a, b)
    cap = blocks[0][0] - 1
    while cap > start and not lines[cap].strip():
        cap -= 1
    if cap <= start or ''.join(lines[cap].split()) != '附則':
        return None
    out = [_chunk(['text'], start, cap), _chunk(['lead'], cap, blocks[0][0], head_role='division_heading')]
    for i, (a, label) in enumerate(blocks):
        b = blocks[i + 1][0] if i + 1 < len(blocks) else len(lines)
        out.append(dict(_chunk(['art:' + label], a, b), label_raw=label))
    return out


def locator_only(lines, a, fm):
    """No transcription: the entire body is a PDF reference, possibly
    preceded by a verbatim copy of the catalogue title and issue number."""
    if fm.get('text_quality') == 'facsimile_only_do_not_index':
        text = ('Official Gazette facsimile. Consult the entire issue for related tables, annexes or corrections. '
                'The native text layer is unsuitable for indexing.')
        if '\n'.join(lines[a:]).strip() == text:
            return [('note', a, len(lines), {'role': 'facsimile_locator'})]
    body = '\n'.join(lines[a:]).strip()
    if (re.fullmatch(r"<!--\s*Official Gazette facsimile only;[^<>]*-->", body)
            or re.fullmatch(r"\[Official (?:Cyrillic )?Gazette PDF retained in originals\.[^\[\]]*\]", body)):
        # the body is the publisher's statement that only the facsimile holds the text (Lebanon, Mongolia): no
        # law text is transcribed, so nothing is a provision (gazette class lb-facsimile-stub, MN whole-act stubs)
        return [('note', a, len(lines), {'role': 'facsimile_locator'})]
    if a+3 >= len(lines) or lines[a].strip() != fm.get('title') or lines[a+1].strip() != fm.get('number'):
        return None
    if not (fm.get('source_pdf') or fm.get('transcription_status')) or lines[a+2].strip():
        return None
    ref = '\n'.join(lines[a+3:]).strip()
    if re.fullmatch(r'[^\s。]{1,16}報原本：pdf/[A-Za-z0-9_-]+\.pdf(?:、\[[0-9, ]+\]|（[0-9–,、 -]+頁）)。', ref):
        return [('heading', a, a+2, {'role': 'title'}), ('note', a+3, len(lines), {'role': 'facsimile_locator'})]


def shared_heading(t, pats):
    data = ('\n' + t).encode()
    return close_span(data, 0, len(data), headings=pats, trailing=(), strip_md=True, heading_max=320)[1] == 'heading'


def register_subparts(lines, chunks):
    """Subparts can fall in the same gap as a part's authority instruction.
    Revisit the gaps after direction recovery. Keep contents lists out of
    authority citations; require a printed title plus instruction, contents
    opener or terminal reservation, not a bare reference to a subpart.
    """
    out = []
    for c in chunks:
        a, b = c['a'], c['b']
        if ('sb' in c or c.get('head_role') or c.get('note_role') or
                _kind(c['path']) != 'provision' or b <= a + 1):
            out.append(c)
            continue
        ctx = c['context']
        piece = c
        for i in range(a + 1, b):
            h = lines[i].strip()
            if not (SUB_MARK.match(h) or SUBPART_LINE.match(h) and NEXT_US.match(h)):
                continue
            j = next((k for k in range(i + 1, b) if lines[k].strip()), b)
            first = lines[j].strip() if j < b else ''
            listing = first == 'Sec.' or re.match(r'^\*\*\d+\.\d+[a-z]?\*\*$', first)
            direction = INSTR_LINE.match(first)
            before = next((k for k in range(i - 1, piece['a'], -1) if lines[k].strip()), None)
            cue = lines[before].strip() if before else ''
            sub = INSTR_LINE.match(cue) and 'subpart ' in cue.lower() and cue.endswith('as follows:')
            if j == b:
                if not (sub or h.endswith('[Reserved]') or piece['path'][-1].startswith('amend:')):
                    continue
            elif not (direction or listing and sub):
                continue
            if sub:
                out.append(dict(piece, b=before))
                piece = _chunk(_dir_path(cue, ctx), before, i, ctx)
            out.append(dict(piece, b=i))
            out.append(_chunk(['lead'], i, j, ctx, head_role='division_heading'))
            if j == b:
                piece = None
                break
            if listing:
                piece = _chunk(['lead'], j, b, ctx, note_role='contents')
                break
            piece = _chunk(_dir_path(first, ctx), j, b, ctx)
        if piece:
            out.append(piece)
    return out



US_AUTH = re.compile(r"^#{1,6}\s+Authority\s*:\s*$")


def auth_cut(A: bytes, s0: int, e0: int):
    """Byte offset of the '## Authority:' line that the direction opening at s0 sets out ('1. The authority
    citation for part 594 reads as follows:'), else None (US Federal Register Markdown)."""
    seg = A[s0:e0].decode("utf-8", "replace")
    ls = seg.split("\n")
    k = next((i for i in range(1, len(ls)) if US_AUTH.match(ls[i])), None)
    if k is None or not any(t.strip() for t in ls[k + 1:]):
        return None
    cue = " ".join(" ".join(ls[:k]).split())
    if not (_DIRECTION.match(cue) and "authority citation" in cue.lower() and cue.endswith(":")):
        return None
    return s0 + len("\n".join(ls[:k]).encode("utf-8")) + 1


US_PART = re.compile(r"^#{1,6}\s+PART\s+(\d+[A-Z]?)\s*[\u2014\u2013-]")
US_SUBPART = re.compile(r"^#{1,6}\s+Subpart\s+[A-Z0-9]+\b")
_TOC_NUM = re.compile(r"^\*\*(?:§\s*)?\d+[A-Za-z]?\.\d+[0-9A-Za-z.]*(?:\s*[\u2013\u2014-]+\s*\d+[A-Za-z]?\.\d+[0-9A-Za-z.]*)?\*\*\s*$")
_TOC_LINE = re.compile(r"^(?:\*\*[^*\n]+\*\*|\[Reserved\]|#{1,6}\s+\S.*)\s*$")


def cfr_contents(lines, chunks):
    """A new or revised CFR part printed in full ('## PART 309—DEBT COLLECTION') opens with its table of
    contents (subpart headings and bold section numbers and captions) and its '## Authority:' (and '## Source:')
    lines before the first subpart heading or section. When those lines lie between chunks, before a section
    whose context is that part, they are the part's heading, a contents note, an authority note and the first
    subpart's heading, inside the part, instead of a gap the emitter reads as text and divisions (FX3)."""
    out, prev_b = [], 0
    for idx, c in enumerate(chunks):
        a = c['a']
        ctx = c.get('context') or []
        if a > prev_b and len(ctx) == 1 and str(ctx[0]).startswith('part:') and not c.get('head_role'):
            i = next((k for k in range(prev_b, a) if US_PART.match(lines[k])), None)
            if i is not None and 'part:' + US_PART.match(lines[i])[1] == ctx[0] \
                    and not any(t.strip() for t in lines[prev_b:i] if not US_PART.match(t)):
                k = i + 1
                nums = 0
                while k < a and (not lines[k].strip() or (_TOC_LINE.match(lines[k]) and not US_AUTH.match(lines[k]))):
                    nums += bool(_TOC_NUM.match(lines[k]))
                    k += 1
                if k < a and US_AUTH.match(lines[k]) and nums >= 2:
                    m = k + 1
                    while m < a and not (re.match(r"^#{1,6}\s+(?!Source\s*:)", lines[m]) or BOLD_SEC.match(lines[m])):
                        m += 1
                    rest = [t for t in lines[m:a] if t.strip()]
                    if not rest or (len(rest) == 1 and US_SUBPART.match(rest[0])):
                        t0 = next(j for j in range(i + 1, k) if lines[j].strip())
                        out.append(_chunk(['lead'], i, i + 1, ctx, head_role='division_heading'))
                        out.append(_chunk(['lead'], t0, k, ctx, note_role='contents'))
                        out.append(_chunk(['lead'], k, m, ctx, note_role='authority'))
                        if rest:
                            h = next(j for j in range(m, a) if lines[j].strip())
                            out.append(_chunk(['lead'], h, h + 1, ctx, head_role='division_heading'))
        out.append(c)
        prev_b = max(prev_b, c['b'])
    return out


def fr_md_parts(lines, chunks):
    """US Federal Register text in Markdown ('[FR Doc' closing): a '## ' heading line inside a preamble chunk
    ('## AGENCY:', '## SUMMARY:', '## Background' in the supplementary information, '## Adoption of the
    Amendment' after the List of Subjects) is a heading of its own and the words after it the next preamble
    piece, not a line inside one preamble; and the '## Authority:' block that a numbered direction sets out
    ('1. The authority citation for part 39 continues to read as follows:') is the text it quotes, not words
    of the direction (FX3, gazette US)."""
    def plain(c):
        return not ('sb' in c or c.get('head_role') or c.get('note_role') or c.get('quoted_by'))

    def unmarked(c):
        return plain(c) and len(c['path']) == 1 and re.match(r'^(?:text|gap:\d+(?:\.\d+)?)$', str(c['path'][0]))

    # every piece before the first 'List of Subjects' heading is discussion ('Paragraph (c) of § 29.100
    # describes ...' is not a provision): the regulatory text follows the list
    ls0 = next((i for i, ln in enumerate(lines) if LIST_SUBJ.match(ln)), None)
    if ls0 is not None:
        chunks = [dict(c, path=['pre'], label_raw=None)
                  if c['b'] <= ls0 and plain(c) and not c.get("context") and c['path'] not in (['sign'], ['cont'])
                  else c for c in chunks]
    # the discussion the splitter cut into unmarked pieces ('text', 'gap:N') before the regulatory text (the
    # first part, section, direction or appendix; else, when the text has a 'List of Subjects' heading, the
    # signature) is preamble, as with the plain-text register (fr_preamble)
    reg = next((i for i, c in enumerate(chunks) if plain(c) and not unmarked(c) and c['path'] not in (['pre'], ['sign'], ['cont'])),
               None)
    if reg is None and any(LIST_SUBJ.match(ln) or re.match(r"^#{1,6}\s+SUPPLEMENTARY INFORMATION:?\s*$", ln)
                           for ln in lines):
        reg = next((i for i, c in enumerate(chunks) if c['path'] in (['sign'], ['cont'])), len(chunks))
    if reg is not None:
        chunks = [dict(c, path=['pre'], label_raw=None) if i < reg and unmarked(c) and not c.get("context") else c
                  for i, c in enumerate(chunks)]
    chunks = cfr_contents(lines, chunks)
    out = []
    for c in chunks:
        a, b = c['a'], c['b']
        if not plain(c) or a >= b:
            out.append(c)
            continue
        if c['path'] == ['pre']:
            heads = [j for j in range(a, b) if MDH.match(lines[j])]
            if not heads:
                out.append(c)
                continue
            k = a
            for j in heads:
                if any(t.strip() for t in lines[k:j]):
                    out.append(dict(c, a=k, b=j))
                out.append(_chunk(['lead'], j, j + 1, c['context'], head_role='division_heading'))
                k = j + 1
            if any(t.strip() for t in lines[k:b]):
                out.append(dict(c, a=k, b=b))
            continue
        if c['path'] and _kind(c['path']) == 'provision' and c['path'][-1] != 'cont':
            j = next((i for i in range(a + 1, b) if US_AUTH.match(lines[i])), None)
            cue = ' '.join(' '.join(lines[a:j]).split()) if j is not None else ''
            if (j is not None and _DIRECTION.match(cue) and 'authority citation' in cue.lower() and cue.endswith(':')
                    and any(t.strip() for t in lines[j + 1:b])):
                out.append(dict(c, b=j))
                out.append(_chunk(['replacement'], j, b, c['context'], quoted_by=list(c['path'])))
                continue
        out.append(c)
    return out


def register_peers(lines, chunks):
    """Separate publisher captions and display titles in replacement instructions."""
    out = []
    chunks = register_subparts(lines, chunks)
    for c in chunks:
        a, b = c['a'], c['b']
        if 'sb' in c or a >= b:
            out.append(c)
            continue
        if c.get('head_role'):
            if lines[a].startswith('## ') and shared_heading(lines[a], CFR_HEADS):
                for j in range(a + 1, b):
                    if lines[j].startswith('## '):
                        out.append(dict(c, a=a, b=j))
                        a = j
            out.append(dict(c, a=a))
            continue
        if not c['path'][-1].startswith('amend:') and not c.get('quoted_by'):
            out.append(c)
            continue
        if 'Chapter ' in lines[a] and _DIRECTION.match(lines[a].strip()):
            for j in range(a + 1, min(a + 7, b - 1)):
                if not lines[j].startswith('CHAPTER ') or not shared_heading(lines[j], headings_for()):
                    continue
                cue = ' '.join(' '.join(lines[a:j]).split())
                d = classify_line(lines[j])
                if (d and d[0] == 'chap' and f'Chapter {d[1]} of ' in cue and cue.endswith('to read as follows:')
                        and any(t.strip() for t in lines[j + 1:b])):
                    out.append(dict(c, b=j))
                    out.append(_chunk(['lead'], j, j + 1, c['context'], head_role='division_heading'))
                    c = _chunk(['replacement'], j + 1, b, c['context'], quoted_by=c['path'])
                    break
        # SFAR replacement sections have unbolded labels, including
        # the first inline section which can be absent from the series.
        for j in range(a, b):
            if not lines[j].startswith('## Special Federal Aviation Regulation '):
                continue
            mark = re.match(r'## Special Federal Aviation Regulation (\d+)\b', lines[j])
            i = next((k for k in range(j - 1, max(-1, j - 4), -1) if lines[k].strip()), None)
            if (not mark or i is None or not _DIRECTION.match(lines[i]) or
                    f'Amend SFAR {mark[1]} by ' not in lines[i] or not lines[i].endswith('to read as follows:')):
                continue
            owner = c.get('quoted_by') if j == a else _dir_path(lines[i], c['context'])
            sections = [k for k in range(j + 1, b) if lines[k].startswith('Section ') and
                        (d := classify_line(lines[k])) and d[0] == 'sec' and d[3] == '.']
            if not sections or not owner or (j > a and i < a):
                continue
            if j > a:
                if i > a:
                    out.append(dict(c, b=i))
                out.append(_chunk(owner, i, j, c['context']))
            out.append(_chunk(['lead'], j, sections[0], c['context'], head_role='division_heading'))
            for k, end in zip(sections, sections[1:] + [b]):
                c = _chunk(['replacement'], k, end, c['context'], quoted_by=owner)
                c['label_raw'] = lines[k].partition('.')[0]
                if end != b:
                    out.append(c)
            break
        out.append(c)
    return out



def page_front(lines):
    """A publisher page-by-page list can exceed the metadata reader's limit."""
    fm, a = read_frontmatter(lines)
    if not a and lines[0] == '---' and 'page_extraction:' in lines[:78]:
        j = lines.index('page_extraction:')
        small, _ = read_frontmatter(lines[:j] + ['---'])
        k = j + 1
        while k < len(lines) and lines[k].startswith('- '):
            k += 1
        if k > j+1 and k < len(lines) and lines[k] == '---' and small.get('jurisdiction') == 'GY':
            return small, k + 1
    return fm, a


MX_FORMULA = re.compile(r'^(?:DECRETO|ACUERDO|DECRETA|ACUERDA|RESUELVE|SE RESUELVE|D\s?E\s?C\s?R\s?E\s?T\s?O|'
                        r'A\s?C\s?U\s?E\s?R\s?D\s?O)\s*:?\s*$')
_MX_U = r'(?:PRIMER[OA]|SEGUND[OA]|TERCER[OA]|CUART[OA]|QUINT[OA]|SEXT[OA]|S[ÉE]PTIM[OA]|OCTAV[OA]|NOVEN[OA])'
_MX_T = r'(?:D[ÉE]CIM[OA]|VIG[ÉE]SIM[OA]|TRIG[ÉE]SIM[OA]|CUADRAG[ÉE]SIM[OA])'
MX_ORDINAL = re.compile(r'^(' + _MX_T + r'(?:\s?' + _MX_U + r')?|' + _MX_U + r'|UND[ÉE]CIM[OA]|DUOD[ÉE]CIM[OA])'
                        r'\s*(?:\.\s*[-\u2013\u2014]|\.|[-\u2013\u2014]|:)\s*\S')
MX_GIVEN = re.compile(r'^(?:Dado en|Expedido en|Ciudad de México, a \d|México, D\.\s?F\.,? a \d)')


def _mx_ordinal_value(word):
    import unicodedata
    from .desig import _es_value
    w = unicodedata.normalize('NFKD', word).encode('ascii', 'ignore').decode().lower()
    w = ' '.join(x[:-1] + 'o' if x.endswith('a') else x for x in w.split())
    try:
        return int(_es_value(w))
    except ValueError:
        return None


def mx_ordinals(lines, start):
    """A DOF decree or agreement whose operative part is a series of ordinal articles after its formula line
    ('DECRETO' / 'ACUERDO' alone, then 'PRIMERO. Se expropia ...', 'SEGUNDO. ...'): the title block, recitals
    (RESULTANDO, CONSIDERANDO) and the formula are the preamble, each ordinal in order (1, 2, 3 ...) opens an
    article, and the closing ('Dado en ...', 'Ciudad de México, a ...') is the signature. Transitional articles
    stay in the last article, where the transitional series is read. None unless the formula is followed by
    PRIMERO and at least one more ordinal in order (V15 MX class: ordinal articles held whole)."""
    f = next((i for i in range(start, len(lines)) if MX_FORMULA.match(lines[i].strip())
              and (k := next((x for x in range(i + 1, min(i + 4, len(lines))) if lines[x].strip()), None)) is not None
              and (m := MX_ORDINAL.match(lines[k].strip())) and _mx_ordinal_value(m[1]) == 1), None)
    if f is None:
        return None
    starts, want, trans = [], 1, False
    for i in range(f + 1, len(lines)):
        t = lines[i].strip()
        if TRANS_HEAD.fullmatch(t) or t.upper().startswith('TRANSITORIO'):
            trans = True
            break
        m = MX_ORDINAL.match(t)
        if m and _mx_ordinal_value(m[1]) == want:
            starts.append((i, m))
            want += 1
    if len(starts) < 2:
        return None
    last = starts[-1][0]
    sign = None if trans else next((i for i in range(last + 1, len(lines)) if MX_GIVEN.match(lines[i].strip())), None)
    out = [_chunk(['pre'], start, starts[0][0])]
    ends = [x[0] for x in starts[1:]] + [sign if sign is not None else len(lines)]
    for (i, m), e in zip(starts, ends):
        c = _chunk(['art:%d' % _mx_ordinal_value(m[1])], i, e)
        c['label_raw'] = lines[i].strip()[:m.end(1)] + '.'
        out.append(c)
    if sign is not None:
        out.append(_chunk(['sign'], sign, len(lines)))
    return out


def wrapped_sole(lines, start):
    for i in range(start, len(lines)-1):
        first = lines[i].strip()
        if not first or ' ' in first:
            continue
        title = lines[i].lstrip() + '\n' + lines[i+1]
        m = SOLE.match(title)
        if m and '\n' in m[0]:
            d = classify_line(' '.join(title.split()))
            if not d or d[0] != 'art':
                continue
            stop = next((k for k in range(i+2, len(lines)) if SIGN_HEAD.match(lines[k])), len(lines))
            p = _chunk(['art:'+d[1]], i, stop)
            p['label_raw'] = m[0]
            return ([_chunk(['pre'], start, i)] if i > start else []) + [p] + (
                [_chunk(['sign'], stop, len(lines))] if stop < len(lines) else [])


def shared_tail(t):
    data = ('\n'+t).encode()
    return close_span(data, 0, len(data), headings=())[1] == 'trailing'


def chapter_blocks(lines, c):
    """Repeated chapter, caption, numbered text in a single Article wrapper."""
    a, b = c['a'], c['b']
    ix = [j for j in range(a, b) if lines[j].strip()]
    if (len(ix) >= 3 and shared_heading(lines[ix[0]].strip(), JORF_HEADS) and
            not lines[ix[0]].startswith('#') and len(lines[ix[0]]) < 55 and
            len(lines[ix[1]]) < 150 and len(lines[ix[2]]) > 230):
        return [dict(c, b=ix[2]), _chunk(['text'], ix[2], b, c['context'])]
    if len(ix) < 4 or not re.fullmatch(r'#+\s+Article', lines[ix[0]].strip()):
        return [c]
    marks = []
    for n,j in enumerate(ix[1:-2],1):
        s = lines[j].strip()
        if (len(s) <= 80 and (d := classify_line(s)) and d[0] == 'chap' and not d[2] and
                shared_heading(s, JORF_HEADS) and re.match(r'^\d+[.)]\s', lines[ix[n+2]].strip())):
            marks.append((j, ix[n+2]))
    if len(marks) < 2 or marks[0][0] != ix[1]:
        t = lines[ix[1]].strip()
        if not shared_heading(t, JORF_HEADS):
            return [c]
        # Either a label with a run-in caption or a bare designation
        # followed by a caption of its own. Preserve both printed lines.
        run_in = re.search(r'\s[-–—:]\s', t)
        k = ix[2] if run_in else ix[3]
        if (len(lines[ix[2]]) > 230 and not run_in or
                k == ix[-1] and not lines[k].strip().endswith(('.', ';', ':', '»'))):
            return [c]
        return [dict(c, b=k), _chunk(['text'], k, b, c['context'])]
    out = []
    for n,(j,k) in enumerate(marks):
        end = marks[n+1][0] if n+1 < len(marks) else b
        out += [dict(c,a=j if n else a,b=k), _chunk(['text'], k, end, c['context'])]
    return out


_ANNEX_MARK = re.compile(r'A\s*N\s*N\s*E\s*X\s*E\s+(?:[IVXLCDM](?:\s*[IVXLCDM])*|\d+)(?:\s*\(\*+\))?')
_ANNEX_ART = re.compile(r'Article\s+(?:1er|\d+(?:[-.]\d+)*)(?:\s+(?:bis|ter))?\.?')


def caption_runs(lines, chunks, cc):
    """Apply shared markers in publisher order. A repeated series can occur
    *inside* a schedule or a replacement. Keep unnumbered bodies unaddressed.
    A lone marker needs a following article or a corroborating peer.
    """
    out = []
    pats = {'GY': headings_for(), 'MX': headings_for('es_ord', default=False)}.get(cc, JORF_HEADS)
    for c in chunks:
        a, b = c['a'], c['b']
        if cc == 'FR' and 'sb' not in c and c.get('head_role') and b-a >= 5:
            out.extend(chapter_blocks(lines, c))
            continue
        if ('sb' in c or c.get('head_role') or c.get('note_role') or
                c['path'] in (['cont'], ['sign']) or c.get('quoted_by')):
            out.append(c)
            continue
        indices = [j for j in range(a, b) if lines[j].strip()]
        marks, heads, tails, annex = {}, [], [], []
        for pos, j in enumerate(indices):
            t = lines[j].strip()
            if (cc == 'FR' and pos and _kind(c['path']) == 'annex' and
                    re.match(r'^#{2,6} (?:TITRE|CHAPITRE|SECTION|Article)\s+\S', t)):
                # A bare '### Article' wrapper (no denomination) is export furniture
                # inside the annex, not a division: the annex keeps its body.
                marks[j] = ('lead', j+1)
                continue
            if len(t) > 320 or not t[0].isupper():
                continue
            rest = len(indices)-pos-1
            if cc == 'FR':
                if j > a and lines[j-1].strip() or j+1 < b and lines[j+1].strip():
                    continue
                if (_kind(c['path']) == 'annex' and pos and
                        (_ANNEX_ART.fullmatch(t) or pos > 1 and t.startswith('A N') and _ANNEX_MARK.fullmatch(t))):
                    marks[j] = ('ann:u%d' % (j+1), b)
                    continue
                d = classify_line(t)
                if d and d[0] == 'ann' and t.isupper() and shared_tail(t):
                    annex.append((j, d[1]))
                elif d and not d[2] and shared_heading(t, pats):
                    heads.append((pos, d[0]))
                elif t.startswith(('E','F','D')) and shared_tail(t):
                    tails.append((pos, t))
            elif cc == 'GY' and t.isupper() and shared_heading(t, pats):
                heads.append((pos, 'part'))
            elif cc == 'CG' and 0 < pos and rest <= 1:
                joined = ' '.join(lines[k].strip() for k in indices[pos:])
                if shared_heading(joined, pats) and (d := classify_line(joined)) and d[0] == 'sec':
                    marks[j] = ('lead', b)
            elif cc == 'MX' and pos and rest <= 2 and t.isupper() and shared_heading(t, pats):
                k = next((k for k in range(b, min(len(lines), b+3)) if lines[k].strip()), None)
                if k and shared_heading(lines[k].strip(), pats) and all(lines[x].isupper() for x in indices[pos+1:]):
                    marks[j] = ('lead', b)
        for n,(pos,kind) in enumerate(heads):
            j = indices[pos]
            tail = cc == 'FR' and len(indices)-pos <= 3 and b < len(lines)
            if not tail and sum(k == kind for _,k in heads) < 2:
                continue
            stop = heads[n+1][0] if n+1 < len(heads) else len(indices)
            end = min(stop, pos + (1 if cc == 'GY' else 2))
            if tail and stop == len(indices) and (end == stop or len(lines[indices[end]]) <= 230):
                end = stop
            if cc == 'FR' and pos + 1 < end and len(lines[indices[pos+1]]) > 230:
                end = pos + 1
            marks[j] = ('lead', indices[end] if end < len(indices) else b)
        if len(annex) >= 2 and [k for _,k in annex[:2]] == ['i','ii']:
            for n,(j,_) in enumerate(annex):
                if n or not c['path'][-1].startswith('ann:'):
                    marks[j] = ('ann:u%d' % (j+1), b)
        for (p,t),(q,u) in zip(tails,tails[1:]):
            if q == p+1 and t[:1] == 'E' and u[:1] == 'F' and any(k > indices[q] for k in marks):
                marks[indices[p]] = ('sign', indices[q+1])
        if not marks:
            out.append(c)
            continue
        cuts = sorted(marks)+[b]
        if any(j < cuts[0] for j in indices):
            out.append(dict(c,b=cuts[0]))
        for j,k in zip(cuts,cuts[1:]):
            step,end = marks[j]
            end = min(end,k)
            piece = _chunk([step], j, end, c['context'])
            if step == 'lead':
                piece['head_role'] = 'division_heading'
            if step.startswith('ann:') and cc == 'FR' and lines[j].strip().startswith(('Article ', 'A N')):
                piece['label_raw'] = lines[j].strip()
                piece['annex_art'] = lines[j].strip().startswith('Article ')
            out.append(piece)
            if end < k and any(x.strip() for x in lines[end:k]):
                out.append(_chunk(['gap:%d' % (end+1)], end, k, c['context']))
    return out


# A numbered direction after a citation is a sibling, not part of the citation.
_REGISTER_PAR = re.compile(r'^Par\.\s+(\d+)\.\s+')
_REGISTER_HEAD = re.compile(r'^#{2,6}\s+(?:[IVXLCDM]+\.\s|SUPPLEMENTARY INFORMATION:|List of Subjects\b|Table of Contents\b)')
_BGB_TITLE = re.compile(r'^(?:Entscheidung des Bundesverfassungsgerichts|Verordnung|Bekanntmachung|Gesetz)$')
_THAI_DIV = re.compile(r'^(?:(?:หมวด|ลักษณะ|ภาค|ส่วนที่)\s+\d+|บทเฉพาะกาล)$')


def _publication_edges(s, lines):
    """Verified line starts, each with an exclusive stop. A running head must
    not take the rest of the interrupted provision with it."""
    marks = {}
    n = len(lines)
    if 'ราชกิจจานุเบกษา' in s and 'หน้า' in s:
        for i, t in enumerate(lines):
            if thai_page(t):
                j = next((x for x in range(i+1, min(i+5,n)) if lines[x].strip()
                          and not _THAI_STRAY.fullmatch(lines[x].strip())), None)
                if j and lines[j].lstrip().startswith('เล่ม') and 'ราชกิจจานุเบกษา' in lines[j]:
                    marks[i] = ('cont', j+1)
                elif '(' not in t and i and lines[i-1].strip():
                    # a page number alone on its line inside running text (the
                    # masthead was not reprinted): page furniture, not provision text
                    marks[i] = ('cont', i+1)
            elif _THAI_DIV.fullmatch(t.strip()):
                # Title and page break occur in either order before an article.
                for j in range(i+1, min(i+6,n)):
                    if thai_page(lines[j]) or lines[j].startswith('มาตรา ') or _TH_DESIG.match(lines[j]):
                        marks[i] = ('lead', j)
                        break
                    if len(lines[j]) > 110 or lines[j].startswith(('(', 'หมวด ', 'ส่วนที่ ')):
                        break
    if 'ราชกิจจานุเบกษา' in s:
        desig = [i for i, t in enumerate(lines) if _TH_DESIG.match(t)]
        for i, line in enumerate(lines):
            t = line.strip()
            if i in marks or not _TH_DATE_LINE.fullmatch(t):
                continue
            if t.startswith('ให้ไว้') and not (desig and desig[0] < i):
                continue                      # an act's date line heads it, before its first section
            end = i + 1
            while (end < n and lines[end].strip() and len(lines[end].strip()) <= 90
                   and end - i <= 5 and not thai_page(lines[end])
                   and not lines[end].lstrip().startswith(_TH_NOT_SIGNER)):
                end += 1
            marks[i] = ('sign', end)
            k = next((x for x in range(end, n) if lines[x].strip() and not thai_page(lines[x])
                      and not _THAI_STRAY.fullmatch(lines[x].strip())
                      and not (lines[x].lstrip().startswith('เล่ม') and 'ราชกิจจานุเบกษา' in lines[x])), None)
            if k is not None and k not in marks and lines[k].lstrip().startswith('หมายเหตุ'):
                marks[k] = ('note', n)
            elif (k is not None and k not in marks and not thai_page(lines[k])
                    and not lines[k].lstrip().startswith(('หมายเหตุ', 'ประกาศ ณ'))):
                marks[k] = ('ann:u%d' % (k+1), n)
    if 'ราชกิจจานุเบกษา' in s:
        i0 = next((i for i, t in enumerate(lines[:80]) if t.strip().startswith(_TH_INSTR)
                   and not t.strip().startswith(_TH_CLOSING) and i not in marks), None)
        if i0 is not None:
            end = i0 + 1
            while (end < n and end - i0 <= 6 and len(lines[end].strip()) <= 120
                   and not lines[end].strip().startswith(_TH_BODY) and not thai_page(lines[end])
                   and lines[end].strip()):
                end += 1
            if end < n and lines[end].strip().startswith(_TH_BODY):
                marks[i0] = ('pre', end)
    if 'legifrance.gouv.fr' in s:
        # A letter-spaced JORF annex caption ('A N N E X E I I') on its own line starts
        # its annex wherever it falls: after a bare '## Article' wrapper or after a
        # 'Nota.' of the previous annex, it belongs to neither (B1.3, W3 18 Dec).
        for i, line in enumerate(lines):
            t = line.strip()
            if (i and not lines[i-1].strip() and t.startswith('A N N E X E')
                    and _ANNEX_MARK.fullmatch(t)):
                k = next((x for x in range(i-1, -1, -1) if lines[x].strip()), None)
                w = lines[k].strip() if k is not None else ''
                if re.match(r'^#{1,6}\s*(?:Article\s+)?Annexes?\b', w):
                    continue                  # the annex wrapper already opens it
                marks[i] = ('ann:u%d' % (i+1), n)
    if ('\f' in s or '                ' in s) and re.search('[ぁ-ヿ]', s):
        pages = []
        page = 0
        for t in lines:
            page += t.count('\f')
            pages.append(page)
        for i in running_furniture(lines, pages):
            if (PAGE_NO.fullmatch(lines[i]) and i and not lines[i-1].strip() and
                    lines[i].startswith(' '*12) and (i+1 == n or not lines[i+1].strip() or '\f' in lines[i+1])):
                marks[i] = ('cont', i+1)
    if 'THE OFFICIAL GAZETTE' in s:
        for i, t in enumerate(lines):
            prefix, sep, issue = t.strip().partition('THE OFFICIAL GAZETTE')
            if sep and (not prefix or PAGE_NO.fullmatch(prefix)) and ('Supplement' in issue or re.search(r'\b\d{4}\b', issue)):
                k = next((j for j in range(i+1,min(n,i+4)) if lines[j].strip()), None)
                marks[i] = ('cont', k+1 if k and PAGE_NO.fullmatch(lines[k]) else i+1)
            elif t.startswith('Made this ') and ' day of ' in t:
                marks[i] = ('sign', i+1)
    if '[FR Doc' in s:
        for i, line in enumerate(lines):
            t = line.strip()
            if not t or (i and lines[i-1].strip() not in ('','0')):
                continue
            par = _REGISTER_PAR.match(t)
            if par or DIRECTION_OPEN.match(t):
                marks[i] = ('amend:'+ (par[1] if par else t.split('.')[0]), n)
            elif t == '## SUPPLEMENTARY INFORMATION:' and '## FOR FURTHER INFORMATION CONTACT:' not in s:
                continue
            elif SUBPART_LINE.match(t) and NEXT_US.match(t) and any(
                    ln.lstrip().startswith(('Sec. ', '§ ')) for ln in lines[i+1:i+5]):
                marks[i] = ('lead', i+1)
            elif _REGISTER_HEAD.match(t) or t == 'Discussion of Comments':
                marks[i] = ('lead', i+1)
    if 'Dado en la residencia del' in s:
        for i, t in enumerate(lines[:-1]):
            if SIGN_HEAD.match(t) and 'Poder Ejecutivo Federal' in ' '.join(lines[i:i+2]):
                marks[i] = ('sign', n)
    if 'Bundesgesetzblatt' in s:
        toc = False
        for i, line in enumerate(lines):
            t = line.strip()
            if re.fullmatch(r'Ta[gy]\s+Inhalt\s+Sei[tl]e', t):
                toc = True
            elif _BGB_TITLE.fullmatch(t) and (t.startswith('Entscheidung') or (
                    toc and i+1 < n and lines[i+1].startswith(('über ', 'zur ', 'zum ')))):
                end = i+1
                if toc and end < n and lines[end].startswith(('über ', 'zur ', 'zum ')):
                    end += 1
                marks[i] = ('lead', end)
                toc = False
            elif t.startswith(('Bonn, den ', 'Berlin, den ')) and place_date_line(t.rstrip('.'), ('de',)):
                marks[i] = ('sign', i+1)
    return marks


def layout(s: str, us: bool = False, cc: str = ''):
    """Lines, front part and chunks of one text; us: a US Federal Register unit (2:us-fr-*), read with
    fr_md_parts as well; cc: the unit's country when it has a point_series reading (ua, az, uz)."""
    lines, fm, front, chunks, whole = _cut_layout(s)
    if not whole and "JORFTEXT" in s[:5000] and "- Nature" in s[:5000]:
        chunks = fr_annexes(lines, chunks)
    if (whole and cc in PT_SIGN and len(chunks) == 1 and chunks[0]['path'] == ['text'] and 'sb' not in chunks[0]
            and not chunks[0].get('abstain') and (parts := point_series(lines, chunks[0]['a'], cc))):
        return lines, fm, front, parts, False
    if (us and not whole and "[FR Doc" in s and fm.get('jurisdiction') in (None, 'US')
            and sum(1 for ln in lines if ln.startswith("#")) >= 3):
        chunks = fr_md_parts(lines, chunks)
    return lines, fm, front, chunks, whole


def _cut_layout(s: str):
    lines, fm, front, chunks, whole = _layout(s)
    marks = _publication_edges(s, lines)
    if not marks:
        return lines, fm, front, chunks, whole
    thai = 'ราชกิจจานุเบกษา' in s
    off = line_offsets(lines)
    out = []
    changed = False
    for c in chunks:
        a, b = c['a'], c['b']
        if c.get('head_role') or c.get('note_role') or c.get('quoted_by') or c['path'] in (['sign'], ['cont']):
            out.append(c)
            continue
        cuts = [j for j in range(a,b) if j in marks and
                ('sb' not in c or c['sb'] <= off[j] < c['eb']) and
                not (j == a and marks[j][0].startswith('amend:')) and
                not (marks[j][0].startswith('ann:') and _kind(c['path']) == 'annex' and
                     all(not t.strip() or t.lstrip().startswith('#') for t in lines[a:j]))]
        if thai and _kind(c['path']) == 'provision' and 'sb' not in c:
            cuts = [j for j in cuts if marks[j][0] != 'cont']
        if thai and c['path'] == ['pre']:
            cuts = [j for j in cuts if marks[j][0] != 'pre']
        if not cuts:
            out.append(c)
            continue
        changed = True
        pieces = []
        if any(t.strip() for t in lines[a:cuts[0]]):
            pieces.append(dict(c, b=cuts[0]))
        for j, k in zip(cuts, cuts[1:]+[b]):
            step, stop = marks[j]
            end = min(stop, k)
            piece = _chunk([step], j, end, c['context'])
            if step == 'note':
                piece = _chunk(['lead'], j, end, c['context'], note_role='explanatory_note')
            if step == 'lead':
                piece['head_role'] = 'division_heading'
            elif step.startswith('amend:'):
                t = lines[j].strip()
                piece['label_raw'] = re.match(r'(?:Par\.\s+)?\d+\.', t)[0]
            pieces.append(piece)
            if any(t.strip() for t in lines[end:k]):
                path = (['cont'] if thai and all(not t.strip() or thai_page(t) or _thai_volume(t) or
                                                  _THAI_STRAY.fullmatch(t.strip()) for t in lines[end:k]) else
                        ['pre'] if c['path'] == ['pre'] else
                        list(pieces[-2]['path']) if (thai and step == 'cont' and len(pieces) >= 2
                                                     and _kind(pieces[-2]['path']) == 'annex')
                        else ['gap:%d' % (end+1)])
                pieces.append(_chunk(path, end, k, c['context']))
        if 'sb' in c:
            # Line ranges may overlap in column reconstructions. Keep the exact
            # byte boundaries of the original column at both outer edges.
            for idx, p in enumerate(pieces):
                p['sb'] = off[p['a']] if idx else c['sb']
                p['eb'] = off[pieces[idx+1]['a']] if idx+1 < len(pieces) else c['eb']
                if c.get('abstain') and p['path'][0].startswith('gap:'):
                    p['abstain'] = c['abstain']
        out.extend(pieces)
    return lines, fm, front, out, whole and not changed


def _layout(s: str):
    """Front part and chunks of one text, with 0-based line ranges [a, b) on s.split("\\n")."""
    lines = s.split("\n")
    fm, body0 = page_front(lines)
    front, a = [], body0
    if body0:
        front.append(("note", 0, body0, {"role": "front_matter"}))
    while a < len(lines) and not lines[a].strip():
        a += 1
    if fm and (pointer := locator_only(lines, a, fm)):
        return lines, fm, front + pointer, [], False
    if a < len(lines) and re.match(r"^#\s", lines[a]):
        front.append(("heading", a, a + 1, {"role": "title"}))
        a += 1
    k = a
    while k < len(lines) and not lines[k].strip():
        k += 1
    j = k
    while j < len(lines) and KEYLIST.match(lines[j]):
        j += 1
    if j > k:
        front.append(("note", k, j, {"role": "publisher_key_list"}))
    abstain = None
    m_ = j
    while m_ < len(lines) and not lines[m_].strip():
        m_ += 1
    if j > k and m_ < len(lines) and BODY_HEAD.match(lines[m_]):
        front.append(("heading", m_, m_ + 1, {"role": "body_heading"}))
        m_ += 1
        while m_ < len(lines) and not lines[m_].strip():
            m_ += 1
        if m_ < len(lines) and INTERLEAVED.search(lines[m_]) and not EXTRACTED.match(lines[m_]):
            front.append(("note", m_, m_ + 1, {"role": "extraction_note"}))
            abstain = "interleaved_columns"
            j = m_ + 1
        elif m_ < len(lines) and EXTRACTED.match(lines[m_]):
            front.append(("note", m_, m_ + 1, {"role": "extraction_note"}))
            a = j = m_ + 1
    if abstain:
        chunks = notice_page(lines, j, abstain) or interleaved_chunks(s, lines, j, abstain)
        if not chunks:
            chunks = [dict(path=["text"], label_raw=None, context=[], a=j, b=len(lines), abstain=abstain)]
        parts = column_parts(s, lines, chunks)
        whole = len(parts) == 1 and parts[0]['path'] == ['text']
        return lines, fm, front, parts, whole
    if 'lik_paraksts' in s or '<div class="docContent">' in s:
        chunks = lv_chunks(s, lines, m_) or lv_chunks2(s, lines, m_)
        if chunks:
            return lines, fm, front, chunks, False
    if '# 第' in s and '条' in s:
        parts = repeated_labels(lines, j)
        if parts:
            return lines, fm, front, parts, False
    md = sum(1 for ln in lines if ln.startswith("#")) >= 3
    ch = split_text(lines[a:], first_line=a + 1, md_only=md)
    if not ch or len(ch) < 2:
        # one section line only ('**§ 165.T08-0912**' after the amending words): the words before it are a
        # preamble chunk, the section a provision
        one = split_text(lines[a:], first_line=a + 1, md_only=False, allow_one=True)
        if one and len(one) >= 2 and sum(1 for c in one if c["path"] != ["pre"]) == 1:
            ch = one
        elif md and one:
            run = replacement_run(lines, one, a)
            if run:
                return lines, fm, front, run, False
    elif not md:
        run = replacement_run(lines, ch, a)
        if run:
            return lines, fm, front, run, False
    if md and _bold_collapsed(lines, a, ch):
        # Markdown discussion headings ('## SUPPLEMENTARY INFORMATION:') over a body of bold section lines
        # ('**§ 17.1000**'): the sections are read from the section lines, not from the '#' headings (B1.3)
        alt = split_text(lines[a:], first_line=a + 1, md_only=False)
        if not alt or sum(1 for c in alt if c["path"] != ["pre"]) < 2 or _bold_collapsed(lines, a, alt):
            # the discussion holds lines the splitter reads as marks ('Section (d)(1) of the Act states'): read
            # from the 'List of Subjects' heading before the first section line (else that line); the words
            # before it are the preamble
            b0 = next(i for i in range(a, len(lines)) if BOLD_SEC.match(lines[i]))
            k = next((i for i in range(b0 - 1, a, -1) if LIST_SUBJ.match(lines[i])), b0)
            alt = split_text(lines[k:], first_line=k + 1, md_only=False)
            if alt and alt[0]["path"] == ["pre"]:
                alt[0] = dict(alt[0], line_start=a + 1)
            elif alt:
                alt = [dict(path=["pre"], context=[], line_start=a + 1, line_end=k)] + alt
        if alt and sum(1 for c in alt if c["path"] != ["pre"]) >= 2 and not _bold_collapsed(lines, a, alt):
            ch = alt
    if md:
        fenced = _fence(lines, a, ch)
        if fenced:
            ch = fenced
    if ch and len(ch) >= 2:
        chunks = [register_chunk(c, lines) for c in ch]
        whole = False
        if not md:
            chunks = fr_preamble(lines, a, chunks)
        chunks, _ = refine(lines, chunks)
        chunks = fr_tail(lines, chunks)
        chunks = chunk_tails(lines, chunks)
        if not md:
            chunks = fr_directions(lines, a, chunks)
            chunks = fr_end_direction(lines, a, chunks)
        if md:
            chunks = bold_quotes(lines, chunks)
            chunks = struct_tails(lines, chunks)
        if md or '[FR Doc' in s:
            chunks = subpart_tails(lines, chunks)
        if not ("JORFTEXT" in s[:5000] and "- Nature" in s[:5000]):
            chunks = next_heads(lines, chunks)
        if "ผู้รับสนองพระราชโองการ" in s:
            chunks = countersignature(lines, chunks)
        if any(marker in s for marker in VN_ROLES):
            chunks = vn_signatures(lines, chunks)
        if md:
            chunks = margin_heads(lines, chunks)
    else:
        if '則' in s and '条' in s and (parts := ordinance_series(lines, max(a, j))):
            return lines, fm, front, parts, False
        series = part_series(lines, max(a, j))
        if series:
            return lines, fm, front, register_peers(lines, printed_lines(lines, series)), False
        if 'AGENCY:' in s and '[FR Doc' in s and (parts := notice_preface(lines, max(a, j))):
            return lines, fm, front, printed_lines(lines, parts), False
        chunks = [dict(path=["text"], label_raw=None, context=[], a=max(a, j), b=len(lines))]
        whole = True
    if "JORFTEXT" in s[:5000] and "- Nature" in s[:5000]:
        chunks = caption_runs(lines, next_heads(lines, jorf_parts(lines, j, chunks)), "FR")
        chunks = printed_dates(lines, chunks, 'FR')
        whole = len(chunks) == 1 and chunks[0]["path"] == ["text"]
    elif "Bundesgesetzblatt" in s or "authority and issuance" in s.lower():
        chunks = printed_lines(lines, chunks)
        if 'Bundesgesetzblatt' in s:
            chunks = printed_dates(lines, chunks, 'DE')
        whole = len(chunks) == 1 and chunks[0]["path"] == ["text"]
    if "[FR Doc" in s or "## Subpart " in s:
        chunks = register_peers(lines, chunks)
    cc = fm.get('jurisdiction')
    if cc in ('MX','GY','CG'):
        if cc == 'MX' and whole and (run := wrapped_sole(lines, j)):
            chunks = run
        elif cc == 'MX' and whole and (run := mx_ordinals(lines, j)):
            chunks = run
        chunks = caption_runs(lines, chunks, cc)
        if cc == 'CG':
            chunks = printed_dates(lines, chunks, cc)
        whole = len(chunks) == 1 and chunks[0]['path'] == ['text']
    return lines, fm, front, chunks, whole




MIXED_CELLS = re.compile(r'\S[ \t]{3,}\S')


def interleaved_chunks(s: str, lines, j: int, abstain: str):
    """Chunks for a text whose columns are interleaved: the lead-in words before the first provision anchor
    (one note), then one provision per anchor up to the next anchor (byte ranges sb..eb; their words belong to
    the provision only in part). Detach spans with mixed cells as unread notes. No split under two anchors."""
    an = anchors(s, start_line=j)
    if len(an) < 2:
        return None
    b0 = len("\n".join(lines[:j]).encode("utf-8")) + (1 if j else 0)
    pos, done, byt = 0, 0, []
    for off, sym, num in an:                     # character offsets to byte offsets, in one pass
        done += len(s[pos:off].encode("utf-8"))
        pos = off
        byt.append(done)
    end = len(s.encode("utf-8"))
    chunks = [dict(path=["lead"], label_raw=None, context=[], a=j, b=j, sb=b0, eb=byt[0], note_role="lead_in")]
    # designation cells in the lead-in (the other symbol's run, e.g. the approving act's 'Artikel N' before the
    # treaty's paragraphs): the lead's inner structure was not read, so the note is marked as not read
    lead = s.encode("utf-8")[b0:byt[0]].decode("utf-8", "replace")
    if MIXED_CELLS.search(lead) or any(ANCHOR.fullmatch(cell) for ln in lead.split("\n") for _c0, cell in CELLS(ln)):
        chunks[0]["lead_mark"] = True
        # Where a later page already contains mixed body text before the
        # first anchor, do not attach it to the contents on the opening page.
        raw = lead.lstrip().encode()
        cut, reason = close_span(raw, 0, len(raw), headings=(), trailing=("<!-- Seite ",))
        if reason and MIXED_CELLS.search(raw[cut:].decode()):
            split = byt[0] - len(raw) + cut
            chunks[0]["eb"] = split
            chunks.append(_chunk(["lead"], j, j, sb=split, eb=byt[0], note_role="interleaved_body", lead_mark=True))
    for i, (off, sym, num) in enumerate(an):
        step = ("par:" if sym == "§" else "art:") + num
        limit = byt[i + 1] if i + 1 < len(an) else end
        stop = limit
        # In a mixed span only the first designation cell is secure.
        # The conflicting column may start on the same line as the label.
        span = s[off:an[i + 1][0] if i + 1 < len(an) else len(s)]
        _, label = next(CELLS(span.partition("\n")[0]))
        if MIXED_CELLS.search(span):
            stop = byt[i] + len(label.encode("utf-8"))
        chunks.append(dict(path=[step], label_raw=label, context=[], a=j, b=j, sb=byt[i],
                           eb=stop, abstain=abstain))
        if stop < limit:
            chunks.append(_chunk(["lead"], j, j, sb=stop, eb=limit, note_role="interleaved_body", lead_mark=True))
    return chunks


def _kind(path):
    st = path[0] if path else ""
    u = st.split(":", 1)[0].lower()
    if path and path[-1] == "cont":
        return "furniture"
    if st == "pre":
        return "preamble"
    if u in ANNEX:
        return "annex"
    return "provision"


def acquisition_rows(out, rec, data):
    """source, acquisition (one per held path and revision: never shared across paths, revisions or twins), text."""
    add = lambda t, r: out.setdefault(t, []).append(r)
    blobs = out.setdefault("_blobs", {})
    seen = out.setdefault("_seen", {"source": set(), "text": set()})
    h = sha(data)
    if h not in seen["source"]:
        seen["source"].add(h)
        blobs[h] = data
        add("source", dict(source_sha256=h, bytes=len(data)))
    aid = "acq:" + sha("|".join((h, rec["unit"], rec["path"], rec.get("commit") or rec.get("release") or rec.get("retrieved_at") or "")).encode())[:16]
    acq = dict(acquisition_id=aid, source_sha256=h, media_type=MEDIA, holding=rec["holding"], path=rec["path"],
               robots_state=rec.get("robots_state") or "not_recorded",
               licence=rec.get("licence") or "not_recorded", authority=rec.get("authority") or "third_party")
    for f in ("retrieved_from", "commit", "release", "retrieved_at", "observed_on", "official_url", "retrieval_basis",
              "retrieval_gap"):
        if rec.get(f):
            acq[f] = rec[f]
    add("acquisition", acq)
    A = as_text(data)
    th = sha(A)
    if th not in seen["text"]:
        seen["text"].add(th)
        blobs[th] = A
        add("text", dict(text_sha256=th, acquisition=aid, source_sha256=h, extractor=PARSER,
                         offset_unit="utf8-bytes", method="as_received"))
    return h, aid, A, th


def emit(out: dict, rec: dict, data: bytes, keys, run: str) -> tuple[str, dict]:
    """emit_rows; a unit index with a line reading (META line_shim) is refused."""
    if rec.get("line_shim"):
        # no gazette unit's index was built with a line reading; refuse rather than read lines differently
        raise ValueError("line_shim %r not supported by the gazette adapter" % rec["line_shim"])
    return emit_rows(out, rec, data, keys, run)


def emit_rows(out: dict, rec: dict, data: bytes, keys, run: str) -> tuple[str, dict]:
    """Append the rows of one file to out. rec: unit, act, path (relative to the corpus root), work,
    expression, holding, licence, authority, robots_state, retrieved_from / commit / release,
    observed_on, print_derived (bool: words read from a print text layer upstream)."""
    h, aid, A, th = acquisition_rows(out, rec, data)
    work, expr = rec["work"], rec["expression"]
    if getattr(keys, "CORE", False):              # identity core contract (idkeys.py)
        if not expr.startswith("x:"):             # provisional expression name, one per work
            expr = work + "#" + expr
        rend = keys.rendition_id(expr, th, PARSER)
        digests = keys.build_spec_digests(IMPL, PARSER, RULE_FILES, LABEL_SPEC)
        if rec.get("line_shim"):                  # a per-file line reading is part of the rules
            digests = dict(digests, rules=sha((digests["rules"] + "\0" + rec["line_shim"]).encode()))
        spec = {"expression": expr, "work": work, "digests": digests,
                "file": rec["unit"] + "/" + rec["path"], "key_spec": keys.REF_SPEC}
    else:                                         # reference profile glc-s1-ref-v1 (family tests)
        rend = "r:" + sha((work + "|" + expr + "|" + th).encode())[:24]
        digests = {"text": th, "parser": PARSER, "implementation": IMPL, "file": rec["unit"] + "/" + rec["path"]}
        if rec.get("line_shim"):
            digests["line_reading"] = rec["line_shim"]
        spec = {"expression": expr, "digests": digests}
    out.setdefault("rendition", []).append(dict(rendition_id=rend, work=work, expression=expr, text=th))
    tid = keys.tree_id(work, expr, rend, digests)
    tree = dict(tree_id=tid, acquisition=aid, rendition=rend, root_key=None, origin="built", first_run=run,
                build_spec=spec)
    out.setdefault("tree", []).append(tree)
    qual = "print_derived" if rec.get("print_derived") else "ok"
    pcc = rec["unit"].split(":")[-1][:3]
    lines, fm, front, chunks, whole = (layout(A.decode("utf-8"), True) if rec["unit"].startswith("2:us-fr")
                                       else layout(A.decode("utf-8"), False, pcc[:2]) if pcc in ("ua-", "az-", "uz-", "mn-")
                                       else layout(A.decode("utf-8")))
    off = line_offsets(lines)
    bpos = lambda i: len(A) if i >= len(lines) else min(off[i], len(A))
    nodes, nxt = [], {}

    def child(kind, parent, s0, e0, basis="file_layout", **kw):
        pk = parent["node_key"] if parent else None
        p = (parent["_p"] if parent else []) + [nxt.get(pk, 0) + 1]
        nxt[pk] = p[-1]
        n = dict(tree_id=tid, node_key=keys.node_key(tid, p), parent_key=pk, ord=p[-1], ord_source="file_order",
                 kind=kind, segments=[[th, s0, e0, None]], basis=basis, state_printed="text", quality=qual, _p=p)
        n.update(kw)
        nodes.append(n)
        return n

    root = child("instrument", None, 0, len(A), ext={"unit": rec["unit"], "act": rec["act"], "file": rec["path"]})
    cur = 0                                       # first byte not yet owned
    for kind, a, b, ext in front:
        r = trim(A, max(bpos(a), cur), bpos(b))
        if r:
            child(kind, root, r[0], r[1], ext=dict(ext, editorial_by="publisher"), label_source="counted")
            cur = r[1]
    stack, pk_seen = [], {}
    ann_host, hosted = [None], set()               # the annex open for its printed articles
    ann_path = [None]                              # the address of the last annex
    counts = dict(provision=0, preamble=0, annex=0, division=0, furniture=0, repealed=0, unmarked=0, quote=0,
                  transitional=0, sole=0)
    expl = [None]                                 # the explanatory division, once its head was read
    sole = [None, None]                           # (provision, parent) of a sole article ('Artículo Único')
    quote, trans = [None], [None]                 # its amended-text quote node; the transitional division
    closed = [None]                               # the division context the transitional series closed
    amend = [None, None, None]                    # (ordinal amending article, its parent, its quote node)

    def keyp(n, path):
        if any(str(x).split(".")[0].startswith("gap:") for x in path):
            # a counted gap rank ('gap:3') is a position, not a printed address: the bytes and the counted boundary
            # stay, the provision identity waits for the registry (FLAG-10237)
            n["ext"]["identity_pending"] = "positional_gap"
            return
        base = sha((work + "|" + "/".join(path)).encode())[:20]
        first = pk_seen.setdefault(base, n)
        if first is n:
            n["provision_key"] = "p:" + rec["unit"].replace("/", "-") + "-" + base
        else:
            first.pop("provision_key", None)
            for x in (first, n):
                x["ext"]["identity_pending"] = "address_collision"
    def transitional(t, e):
        """The transitional series after a sole article: a division (role transitional) with its heading, one
        provision per ordinal head ('Único.-', 'Primero.-'), and the closing signature block."""
        seg = A[t:e].decode("utf-8")
        d = child("division", sole[1] or root, t, t, ext={"step": "trans", "role": "transitional"},
                  label_source="counted")
        counts["division"] += 1
        pos, starts, sig = 0, [], None
        for ln in seg.splitlines(keepends=True):
            b0 = t + len(seg[:pos].encode("utf-8"))
            if sig is None and SIGN_HEAD.match(ln):
                sig = b0
            elif sig is None and ORD_HEAD.match(ln):
                starts.append(b0)
            pos += len(ln)
        end = sig if sig is not None else e
        h = trim(A, t, starts[0] if starts else end)
        if h:
            child("heading", d, h[0], h[1], label_source="counted")
        for k, b0 in enumerate(starts):
            r = trim(A, b0, starts[k + 1] if k + 1 < len(starts) else end)
            if r:
                word = ORD_HEAD.match(A[r[0]:r[1]].decode("utf-8")).group(1)
                n = child("provision", d, r[0], r[1], ext={"path": ["trans", "art:" + _fold(word)]},
                          label_raw=word, label_source="text")
                counts["provision"] += 1
                counts["transitional"] += 1
                keyp(n, n["ext"]["path"])
        r = trim(A, end, e) if sig is not None else None
        if r:
            child("signature", root, r[0], r[1], label_source="counted")
        # the signature closes the series: text after it (a second instrument in the same file) is not
        # reattached to the closed division (FLAG-10242)
        return d if sig is None else None

    def close_open():
        """A transitional series opened inside the last article of a division closes the divisions still open
        below its parent: what follows sits in the series, not in the chapter (Coach 1003b, MX DOF)."""
        anchor = trans[0]["node_key"] if trans[0] is not None else None
        k = surviving_depth((n["node_key"] for _, n in stack), anchor,
                            {n["node_key"]: n.get("parent_key") for n in nodes})
        closed[0] = [st_ for st_, _ in stack[k:]]
        del stack[k:]

    terminal = max((j for j, x in enumerate(chunks) if whole or _kind(x["path"]) == "provision"), default=-1)
    for i, c in enumerate(chunks):
        nxa = bpos(chunks[i + 1]["a"]) if i + 1 < len(chunks) else len(A)
        if "sb" in c:                             # byte-addressed chunk (interleaved columns)
            a = max(c["sb"], cur)
            e = max(c["eb"], a)
        else:
            a = max(bpos(c["a"]), cur)
            e = len(A) if i + 1 == len(chunks) else max(min(bpos(c["b"]), nxa), a)
        if sole[0] is not None:                   # amended text quoted by a sole article, up to 'Transitorio(s)'
            seg = A[cur:e].decode("utf-8")
            m = TRANS_HEAD.search(seg)
            t = cur + len(seg[:m.start()].encode("utf-8")) if m else e
            r = trim(A, cur, t)
            if r and quote[0] is None:
                quote[0] = child("quote", sole[1], r[0], r[1], ext={"role": "amended_text",
                                 "quoted_by": sole[0]["ext"]["path"]}, label_source="counted")
                counts["quote"] += 1
            elif r:
                quote[0]["segments"][0][2] = r[1]
            cur = max(cur, t)
            if m:
                sole[0] = None
                trans[0] = transitional(t, e)
                close_open()
                cur = e
            continue
        ctx = c["context"]
        if closed[0] and list(ctx[:len(closed[0])]) == closed[0]:
            # the splitter still reports the chapter the series closed: the chunk is inside the series, or after
            # it (annexes after the signature belong to the instrument, not to the closed chapter)
            ctx = ctx[len(closed[0]):]
        else:
            closed[0] = None
        if trans[0] is not None:
            # DOF decrees may enact several laws. An enacting article or a fresh
            # division ends the previous law's transitional series permanently.
            line = A[a:min(a + 500, e)].decode("utf-8", "ignore").lstrip()
            if ctx or (AMEND_ORD.match(line) and ENACTS.search(line)):
                trans[0] = None
        keep = 0
        while keep < len(stack) and keep < len(ctx) and stack[keep][0] == ctx[keep]:
            keep += 1
        gap = trim(A, cur, a)                     # lines between the last owned piece and this chunk
        post = None
        if len(ctx) > keep and gap:
            lead, orphan, gap = split_gap(A, gap)
            hf = (head_first(A, (lead[0] if lead else orphan[0], orphan[1]), ctx[-1])
                  if orphan and not gap and len(ctx) == keep + 1 else
                  head_first(A, gap, ctx[-1], instr=True) if gap and not orphan and not lead and len(ctx) == keep + 1
                  else None)
            if hf:
                # 'PART 33--AIRWORTHINESS STANDARDS' then the amending words: the structure line the splitter
                # read as the new division's context is its heading; the words after it are inside the division
                gap, post, orphan = hf[0], hf[1], None
            if orphan:
                # text before the marker lines that the splitter did not mark: a provision; its own '#' marker
                # opens a division beside the new one ('## Section 27' over 'Artikel 27'), else it stays in the
                # division still open
                # the splitter did not mark it ('Artikel 2 presentiegeld en reiskosten': lower-case or long title):
                # its structure lines open divisions, its article lines are provisions, an annex head an annex
                region = (lead[0] if lead else orphan[0], orphan[1])
                base_par = stack[-1][1] if stack else (expl[0] or root)
                lst, ncount, tcount = [], 0, 0           # local divisions: (level, node)
                pieces = orphan_pieces(A, region)
                if not any(p_[0] in ("art", "annex", "expl") for p_ in pieces):
                    # no article, annex or explanation head inside: the text stays one provision (its '#' lead
                    # lines still open a division)
                    pieces = [p_ for p_ in pieces if p_[1] < orphan[0] and p_[0] != "text"] + [
                        ("text", orphan[0], orphan[1], None)]
                for kind_, s1, e1, info in pieces:
                    lvl_of = {"struct": 0, "sec": 1, "head": 1}
                    if kind_ == "expl":
                        od = child("division", root, s1, s1, ext={"step": "expl", "role": "explanatory",
                                   "boundary": "unmarked"}, label_source="counted")
                        counts["division"] += 1
                        child("heading", od, s1, e1, label_source="counted")
                        expl[0] = od
                        lst = [(-1, od)]
                        continue
                    if kind_ in lvl_of:
                        lv = lvl_of[kind_]
                        while lst and lst[-1][0] >= lv:
                            lst.pop()
                        ncount += 1
                        step = ("%s:%s" % ("sect-group" if kind_ == "sec" else info[0], info[1]) if kind_ != "head"
                                else "h:%d" % ncount)
                        od = child("division", lst[-1][1] if lst else base_par, s1, s1,
                                   ext={"step": step, "boundary": "unmarked"}, label_source="counted")
                        counts["division"] += 1
                        child("heading", od, s1, e1, label_source="counted")
                        lst.append((lv, od))
                        continue
                    opar = lst[-1][1] if lst else base_par
                    if kind_ == "annex":
                        counts["annex"] += 1
                        # nested in the division still open, so it never straddles a sibling (FLAG-10227)
                        child("annex", base_par, s1, e1, ext={"path": ["ann:u%d" % (counts["annex"])],
                              "boundary": "unmarked"}, label_source="counted")
                        lst = []
                        continue
                    if kind_ == "art":
                        opath = ["art:%s" % info[1]]
                    else:
                        opath = in_part(gap_path(A, (s1, e1), i)[0], stack[-1][0] if stack else None)
                        tcount += 1
                        if tcount > 1 and opath[0].startswith("gap:"):
                            opath = ["%s.%d" % (opath[0], tcount)]
                    if expl[0] is not None:
                        opath = ["expl"] + opath
                    n = child("provision", opar, s1, e1, ext={"path": opath, "boundary": "unmarked"},
                              label_source="counted")
                    counts["provision"] += 1
                    counts["unmarked"] += 1
                    keyp(n, opath)
                cur = orphan[1]
        del stack[keep:]
        if len(ctx) > keep:
            # new divisions open: the gap lines are the marker lines the splitter read as their context
            heads = marker_groups(A, gap, len(ctx) - keep) if gap else None
            for j, step in enumerate(ctx[keep:]):
                par = stack[-1][1] if stack else (expl[0] or root)
                at = heads[j][0] if heads else gap[0] if gap else a
                d = child("division", par, at, at, ext={"step": step}, label_source="counted")
                counts["division"] += 1
                stack.append((step, d))
                if heads and j < len(ctx) - keep - 1:
                    # several divisions open at once ('Titre IV' then 'Chapitre Ier'): each marker line and
                    # its title is the heading of its own division
                    child("heading", d, heads[j][0], heads[j][1], label_source="counted")
                elif gap and j == len(ctx) - keep - 1:
                    if heads:
                        gap = heads[j]
                    for left, right in heading_spans(A, gap):
                        child("heading", d, left, right, label_source="counted")
                    cur = gap[1]  # consumed even if the next division starts before any body text
                    for pr in (direction_pieces(A, post) if post else []):
                        # A printed subpart between directions in the same gap
                        # belongs to neither numbered provision.
                        piece = A[pr[0]:pr[1]].decode("utf-8")
                        if (SUB_MARK.match(piece) or
                                (SUBPART_LINE.match(piece) and NEXT_US.match(piece) and
                                 len(piece) <= 240 and all(x.strip() for x in piece.splitlines()))):
                            child("heading", d, pr[0], pr[1], label_source="counted",
                                  ext={"role": "division_heading"})
                            cur = pr[1]
                            continue
                        ppath = in_part(gap_path(A, pr, i)[0], step)
                        ac = auth_cut(A, pr[0], pr[1]) if rec["unit"].startswith("2:us-fr") else None
                        n = child("provision", d, pr[0], trim(A, pr[0], ac)[1] if ac else pr[1],
                                  ext={"path": ppath, "boundary": "unmarked"}, label_source="counted")
                        counts["provision"] += 1
                        counts["unmarked"] += 1
                        keyp(n, ppath)
                        if ac:
                            # the authority block the direction sets out is the text it quotes (FX3)
                            child("quote", d, ac, pr[1], ext={"role": "amended_text", "quoted_by": ppath},
                                  label_source="counted")
                            counts["quote"] += 1
                        cur = pr[1]
            gap = None
        elif gap:
            a = gap[0]                            # e.g. a "## Article" marker line: part of this chunk
        par = stack[-1][1] if stack else (trans[0] or expl[0] or root)
        tcut = None
        if not whole and trans[0] is None and _kind(c["path"]) == "provision" and e > a:
            # 'TRANSITORIO' inside an article's span (the last article, or a sole article that quotes
            # nothing): the article ends there and the transitional series follows (b1r3, Mexico DOF)
            seg = A[a:e].decode("utf-8", "replace")
            m = TRANS_HEAD.search(seg, seg.find("\n") + 1 if "\n" in seg else len(seg))
            if m and any(ORD_HEAD.match(x) for x in seg[m.end():].splitlines()):
                tcut = (a + len(seg[:m.start()].encode("utf-8")), e)
                e = tcut[0]
        scut = None
        if not whole and trans[0] is None and _kind(c["path"]) in ("provision", "annex") and e > a:
            # the closing of a JORF text inside the last article's (or annex's) span: '---', then 'Fait le/à ...' and
            # the signatories; the article ends before the separator and the closing is a signature
            scut = _closing(A, a, e)
            if scut:
                e = scut[0]
        r = trim(A, a, e)
        if not r:
            continue
        if c.get("note_role"):
            host = par if c["note_role"] in ("page_gap", "contents", "authority") else root
            nn = child("note", host, r[0], r[1], ext={"role": c["note_role"]}, label_source="counted")
            if c.get("lead_mark"):
                nn["quality"] = "parse_partial"
                out.setdefault("notread", []).append(dict(document=tid, span=[th, r[0], r[1]],
                                                          reason="layout_unrecognised"))
            cur = r[1]
            continue
        if c.get("head_role") and not whole:
            for left, right in heading_spans(A, r):
                child("heading", par, left, right, ext={"role": c["head_role"]}, label_source="counted")
            cur = r[1]
            continue
        if c["path"] == ["sign"] and not whole:
            child("signature", root, r[0], r[1], label_source="counted")
            counts["signature"] = counts.get("signature", 0) + 1
            cur = r[1]
            # the closing ends the open divisions: what follows (an attachment) is not inside them,
            # else a division would widen over this root-level signature (C03 overlap, W3 18 Dec)
            del stack[:]
            trans[0] = None                # the transitional division is closed by it as well
            continue
        k = "provision" if whole else _kind(c["path"])
        if c.get("quoted_by"):
            n = child("quote", par, r[0], r[1], ext={"role": "amended_text", "quoted_by": c["quoted_by"]},
                      label_source="counted")
            if c.get('label_raw') and c['label_raw'].encode() in A[r[0]:r[1]]:
                n.update(label_raw=c['label_raw'], label_source='text')
            counts["quote"] += 1
            cur = r[1]
            continue
        if amend[0] is not None and (k != "provision" or whole or trans[0] is not None or par is not amend[1]
                                     or AMEND_ORD.match(A[r[0]:r[1]].decode("utf-8", "replace").lstrip())
                                     or not ART_NUM.match(A[r[0]:r[1]].decode("utf-8", "replace").lstrip())):
            amend[0] = amend[2] = None
        if amend[0] is not None:
            # a numbered article after an ordinal amending article ('Artículo Primero.- ... para quedar como
            # sigue:'): the amended text it quotes, one quote node per amending article (B1.7 #26)
            # A heading printed between quoted articles already owns its
            # bytes. Continue in a new quote after any intervening node.
            if amend[2] is None or amend[2] is not nodes[-1]:
                amend[2] = child("quote", par, r[0], r[1], ext={"role": "amended_text",
                                 "quoted_by": amend[0]["ext"]["path"]}, label_source="counted")
                counts["quote"] += 1
            else:
                amend[2]["segments"][0][2] = r[1]
            cur = r[1]
            if scut:
                child("furniture", root, scut[0], scut[1], label_source="counted")
                counts["furniture"] += 1
                child("signature", root, scut[2], scut[3], label_source="counted")
                counts["signature"] = counts.get("signature", 0) + 1
                cur = scut[3]
                del stack[:]
            if tcut:
                amend[0] = amend[2] = None
                trans[0] = transitional(*tcut)
                close_open()
                cur = tcut[1]
            continue
        shared = []
        if k == "provision" and not (scut or tcut or c.get("abstain")) and expl[0] is trans[0] is None:
            from compiler.frontends.common.boundaries import partition, split_points
            text = A[r[0]:r[1]].decode("utf-8")
            pts = split_points(text, rec.get("lang", ""), rec["unit"].split(":")[-1][:2].upper(), i == terminal)
            # Echoed designations have already had titles isolated. A
            # punctuated reference at the end of the article is not one.
            if c.get("echo"):
                pts = [p for p in pts if p.kind != 'heading']
            if pts and all(p.kind in ("signature", "annex", "heading", "note") for p in pts):
                shared = [(k_, r[0]+a_, r[0]+b_) for a_, b_, k_ in partition(text, pts)[1:]]
                r = trim(A, r[0], shared[0][1])
        counts[k] += 1
        cpath = (["expl"] + list(c["path"])) if expl[0] is not None else c["path"]
        if trans[0] is not None and k == "provision":
            cpath = ["trans"] + list(c["path"])
            counts["transitional"] += 1
        if k == "annex" and not c.get("label_raw"):
            cap = annex_caption(A, r[0], r[1], rec["unit"].startswith("2:fr-jo"))
            if cap:
                c = dict(c, label_raw=cap[0])
                if cpath and cpath[-1].startswith("ann:"):
                    cpath = list(cpath[:-1]) + ["ann:" + cap[1]]
        host = ann_host[0] if (k == "annex" and c.get("annex_art")) else None
        if host is not None and next((x for x in reversed(nodes)
                                      if x.get("parent_key") == host.get("parent_key")), None) is not host:
            host = None          # a sibling was emitted after the annex: widening it would overlap it
        if host is None and k == "annex" and c.get("annex_art") and ann_path[0] is not None:
            # an annex article after a heading of the annexed text: a provision addressed under its annex
            k = "provision"
            counts["annex"] -= 1
            counts["provision"] += 1
            num = re.sub(r"^Article\s+", "", (c.get("label_raw") or "").strip()).rstrip(".").strip()
            cpath = list(ann_path[0]) + ["art:" + num]
        if host is not None:
            if host["node_key"] not in hosted:
                hs = host["segments"][0]
                cut = _caption_end(A, hs[1], hs[2])
                hd = trim(A, hs[1], cut)
                if hd:
                    child("heading", host, hd[0], hd[1], label_source="counted", ext={"role": "annex_head"})
                rest = trim(A, cut, hs[2])
                if rest:
                    child("provision", host, rest[0], rest[1], label_source="counted",
                          ext={"path": list((host.get("ext") or {}).get("path") or []) + ["intro"],
                               "role": "annex_introduction"})
                    counts["provision"] += 1
                hosted.add(host["node_key"])
            k, par = "provision", host
            counts["annex"] -= 1
            counts["provision"] += 1
            num = re.sub(r"^Article\s+", "", (c.get("label_raw") or "").strip()).rstrip(".").strip()
            cpath = list((host.get("ext") or {}).get("path") or []) + ["art:" + num]
        n = child(k, par, r[0], r[1], ext={"path": cpath})
        if host is not None:
            host["segments"] = [[th, host["segments"][0][1], max(host["segments"][0][2], r[1]), None]]
        elif k == "annex":
            ann_host[0] = n
            ann_path[0] = list(cpath)
        elif k != "furniture":
            ann_host[0] = None
        if c.get("abstain") and whole:
            n["ext"]["split"] = "abstained:" + c["abstain"]
            n["quality"] = "parse_partial"
        elif c.get("abstain"):
            n["ext"]["reading_order"] = c["abstain"]
            n["quality"] = "parse_partial"
        if c.get("abstain"):
            # the span is held whole in the node, but its inner structure was not read: mark it
            out.setdefault("notread", []).append(dict(document=tid, span=[th, r[0], r[1]],
                                                      reason="layout_unrecognised"))
        lab = c.get("label_raw")
        if lab and lab.encode("utf-8") in A[r[0]:r[1]]:
            n["label_raw"], n["label_source"] = lab, "text"
        else:
            n["label_source"] = "counted"
        if k == "provision":
            body = A[r[0]:r[1]].decode("utf-8").strip()
            if lab and lab in body:
                body = body.split(lab, 1)[1]
            body = re.sub(r"^#+\s*\S*\s*", "", body.strip()) if body.startswith("#") else body
            if len(body) < 80 and REPEALED.match(body.replace("\n", " ")):
                n["state_printed"] = "repealed_marker"
                counts["repealed"] += 1
            keyp(n, cpath)
            if (not whole and trans[0] is None and sole[0] is None and AMEND_ORD.match(
                    A[r[0]:r[1]].decode("utf-8").strip()) and AS_FOLLOWS.search(A[r[0]:r[1]].decode("utf-8"))
                    and not ENACTS.search(A[r[0]:r[1]].decode("utf-8"))):
                amend[0], amend[1], amend[2] = n, par, None
            if (not whole and trans[0] is None and counts["provision"] == 1    # the first article only
                    and SOLE.match(A[r[0]:r[1]].decode("utf-8").strip())):
                counts["sole"] += 1               # the label prints the operative total: one article
                if i + 1 < len(chunks) and chunks[i+1]['path'] != ['sign']:
                    sole[0], sole[1] = n, par
        cur = r[1]
        for k_, a_, b_ in shared:
            child(k_, par, *trim(A, a_, b_), label_source="counted")
            counts[k_] = counts.get(k_, 0) + 1
            cur = b_
        if scut:
            child("furniture", root, scut[0], scut[1], label_source="counted")
            counts["furniture"] += 1
            child("signature", root, scut[2], scut[3], label_source="counted")
            counts["signature"] = counts.get("signature", 0) + 1
            cur = scut[3]
            del stack[:]                  # nothing after a root-level closing nests in a division before it
        if tcut:
            if sole[0] is n:
                sole[0] = None
            trans[0] = transitional(*tcut)
            close_open()
            cur = tcut[1]
    tail = trim(A, cur, len(A))
    if tail:
        child("furniture", root, tail[0], tail[1], label_source="counted")
        counts["furniture"] += 1
    if THAI_GZ in A:
        parents = {x["parent_key"] for x in nodes}
        for n in list(nodes):
            if n["kind"] != "provision" or n["node_key"] in parents or len(n["segments"]) != 1:
                continue
            s0, e0 = n["segments"][0][1], n["segments"][0][2]
            fs = [f for f in thai_page_spans(A, s0, e0) if s0 <= f[0] and f[1] <= e0]
            if not fs:
                continue
            cuts = [s0] + [x for f in fs for x in f] + [e0]
            own = []
            for i in range(0, len(cuts), 2):
                if trim(A, cuts[i], cuts[i + 1]):
                    role = ("lead_in" if i == 0 else "closing" if i == len(cuts) - 2 else "between")
                    own.append([th, cuts[i], cuts[i + 1], role])
            if not own:
                # the whole span is a page pair: furniture, not a provision
                n["kind"] = "furniture"
                n["ext"] = dict(n.get("ext") or {}, role="page_break")
                n.pop("label_raw", None)
                n["label_source"] = "counted"
                counts["provision"] -= 1
                counts["furniture"] += 1
                continue
            n["segments"] = own
            for f0, f1 in fs:
                child("furniture", n, f0, f1, label_source="counted", ext={"role": "page_break"})
                counts["furniture"] += 1
    # page numbers and running heads printed inside a provision (common/page_furniture.py), held as furniture
    # inside it like the Thai page lines above
    counts["furniture"] += page_furniture.carve(nodes, A, th, child, trim)
    hull = {}
    for n in reversed(nodes):                     # children come after their parents
        if n["kind"] == "division" and n["node_key"] in hull:
            n["segments"] = [[th, hull[n["node_key"]][0], hull[n["node_key"]][1], None]]
        s0, e0 = min(g[1] for g in n["segments"]), max(g[2] for g in n["segments"])
        pk = n["parent_key"]
        if pk and s0 < e0:
            a0, b0 = hull.get(pk, (s0, e0))
            hull[pk] = (min(a0, s0), max(b0, e0))
    for n in nodes:
        _printed(n, A)
    if rec["unit"].startswith("2:us-fr"):
        # a US part or subpart division carries the label its heading prints ('PART 39', 'Subpart C')
        first = {}
        for n in nodes:
            if n["parent_key"] and n["parent_key"] not in first:
                first[n["parent_key"]] = n
        for n in nodes:
            h = first.get(n["node_key"])
            if (n["kind"] == "division" and not n.get("label_raw") and h is not None and h["kind"] == "heading"
                    and h.get("label_raw") and h["segments"][0][1] == n["segments"][0][1]
                    and re.match(r"(?i)(?:sub)?part\s", h["label_raw"])):
                n.update(label_raw=h["label_raw"], label_source="text")
    for n in nodes:
        del n["_p"]
    tree["root_key"] = root["node_key"]
    out.setdefault("node", []).extend(nodes)
    st = dict(nodes=len(nodes), provisions=counts["provision"], whole_text=whole, references=0,
              unparsed=0, divisions=counts["division"], annexes=counts["annex"], preamble=counts["preamble"],
              repealed_marker=counts["repealed"], unmarked_provisions=counts["unmarked"], front_matter=bool(fm),
              abstained=(chunks[0].get("abstain") if whole and chunks else None),
              quotes=counts["quote"], transitional=counts["transitional"],
              printed=({"basis": "sole_article_label", "series": "operative", "stated": 1,
                        "got": counts["provision"] - counts["transitional"]} if counts["sole"] == 1 else None),
              partial_order=next((c["abstain"] for c in chunks if c.get("abstain") and not whole), None))
    if not chunks and front and front[-1][3].get('role') == 'facsimile_locator':
        st['locator_only'] = True
    return tid, st


MDH = re.compile(r"^(#{1,6})\s+\S")
# a decree with a sole article quotes the amended text after it, then its transitional series (Mexico DOF)
SOLE = re.compile(r"(?i)^art[ií]culo\s+[úu]nico\b")
TRANS_HEAD = re.compile(r"(?im)^[ \t\xa0]*transitorios?[ \t\xa0]*$")
_ORD = r"([úu]nico|primero|segundo|tercero|cuarto|quinto|sexto|s[ée]ptimo|octavo|noveno|d[ée]cimo)"
ORD_HEAD = re.compile(r"(?i)^[ \t\xa0]*(?:art[ií]culo[ \t\xa0]+)?" + _ORD + r"[ \t\xa0]*(?:transitorio)?[ \t\xa0]*(?:\.-|,-|\.|-)")
# an ordinal amending article (not 'Único': a sole article is read above) and the numbered articles it quotes
AMEND_ORD = re.compile(r"(?i)^art[ií]culo[ \t\xa0]+(primero|segundo|tercero|cuarto|quinto|sexto|s[ée]ptimo|octavo|"
                       r"noveno|d[ée]cimo|und[ée]cimo|duod[ée]cimo|vig[ée]simo)\b")
AS_FOLLOWS = re.compile(r"(?i)como sigue[ \t\xa0]*[:.][ \t\xa0]*\Z")
ART_NUM = re.compile(r"(?i)^art[ií]culo[ \t\xa0]+\d")
# an ordinal article that enacts a new law ('Se expide la Ley ..., para quedar como sigue:'): the articles after it
# are the enacted law's own provisions, not a quoted amended text
ENACTS = re.compile(r"(?i)\bse[ \t\xa0]+(expiden?|aprueban?|emiten?)\b")
SIGN_HEAD = re.compile(r"(?i)^[ \t\xa0]*(ciudad de m[ée]xico,|m[ée]xico, d\. ?f\.|dado en |en cumplimiento de lo dispuesto)")


CLOSING = re.compile(r"(?m)^---[ \t]*\n(?:[ \t]*\n)*(?=Fait (?:le|à|a) )")


def _closing(A: bytes, a: int, e: int):
    """(separator start, separator end, closing start, closing end) when [a, e) ends with '---' and a 'Fait le/à' line
    followed only by short signature lines; None otherwise (text after the closing stays in the span)."""
    seg = A[a:e].decode("utf-8", "replace")
    ms = list(CLOSING.finditer(seg))
    if not ms:
        return None
    m = ms[-1]
    rest = [l for l in seg[m.end():].splitlines() if l.strip()]
    if not rest or len(rest) > 40 or any(len(l) > 160 or l.lstrip().startswith("#") for l in rest[1:]):
        return None
    s0 = a + len(seg[:m.start()].encode("utf-8"))
    r = trim(A, a + len(seg[:m.end()].encode("utf-8")), e)
    return (s0, s0 + 3, r[0], r[1]) if r else None


def _fold(w: str) -> str:
    return unicodedata.normalize("NFKD", w).encode("ascii", "ignore").decode().lower()


ANNEX_HEAD = re.compile(r"^#{1,6}\s*(?:article\s+)?(bijlage|anexo|anexos|annex|annexe|anlage|anhang|za[łl][aą]cznik|schedule|appendix|"
                        r"lampiran|allegato|p[řr][íi]loha|liite|mell[ée]klet|anex[aă]|prilog|bilaga|bilag)\b", re.I)


FURNITURE = re.compile(r"^\s*(?:\[FR Doc\.|BILLING CODE|Filed \d)", re.I)


def _furniture_only(lines, a, b):
    """True when lines[a:b] hold only publication furniture or nothing."""
    for l in lines[a:min(b, len(lines))]:
        if l.strip() and not FURNITURE.match(l):
            return False
    return True


ENACTING = re.compile(r"^\s*(?:arr[êe]tent|arr[êe]te|d[ée]cr[èe]te|d[ée]cr[èe]tent|d[ée]cide|d[ée]cident|ordonne)\s*:?\s*$", re.I)


def _enacting_next(lines, a, b):
    """True when the first text line after a head is an enacting formula ('Arrêtent:'): the head is a
    mislabelled line before the articles, not an annex."""
    for l in lines[a:min(b, len(lines))]:
        if l.strip():
            return bool(ENACTING.match(l))
    return False


PUBLISHED_INSTR = re.compile(r"^\s*(?:\*\*)?(?:ACCORD|ACCORD-CADRE|CONVENTION|PROTOCOLE|AVENANT|TRAIT[ÉE]|ARRANGEMENT|"
                             r"M[ÉE]MORANDUM|AMENDEMENT|[ÉE]CHANGE DE LETTRES|CHARTE|STATUTS)\b")


def _published_instrument(lines, i, b):
    """True when lines[i] is an empty '## Article' head that opens the text of a published instrument: the first text
    line after it is the instrument's title in capitals ('ACCORD ENTRE LE GOUVERNEMENT ...', 'PROTOCOLE 24 ...',
    'AVENANT DU 6 MAI 2011 ...') and the line before it is not already an annex head (B1.7 FR 565132)."""
    if not MD_ART_EMPTY.match(lines[i]):
        return False
    j = i - 1
    while j >= 0 and not lines[j].strip():
        j -= 1
    if j >= 0 and ANNEX_HEAD.match(lines[j]):
        return False
    for l in lines[i + 1:min(b, len(lines))]:
        if l.strip():
            t = l.strip()
            # Some centred captions separate every capital by a space.
            if re.fullmatch(r'[A-ZÉÈÀ](?:\s+[A-ZÉÈÀ]){4,}', t):
                t = ''.join(t.split())
            return bool(PUBLISHED_INSTR.match(t)) and sum(ch.islower() for ch in t) <= len(t) // 10
    return False


def refine(lines, chunks):
    """Markdown structure the splitter left inside chunks (used only when it gave no context):
    headings of a higher level than the article markers open divisions (their line becomes the
    division heading); annex headings start an annex chunk. Returns (chunks, pre_consumed)."""
    if any(c["context"] for c in chunks):
        # the splitter read the structure itself: only annex headings inside its chunks still cut ('## Annexe'
        # after the last article of a JORF text whose titles read as 'Titre Ier')
        art, kept = None, True
    else:
        kept = False
        lev = [len(MDH.match(lines[c["a"]]).group(1)) for c in chunks
               if c["path"] != ["pre"] and c["a"] < len(lines) and MDH.match(lines[c["a"]])]
        art = min(lev) if lev else None
    out, stack, pre_consumed, nann = [], [], 0, 0

    def push(c, a, b):
        if b > a:
            out.append(dict(c, a=a, b=b, context=c["context"] if kept else [s for _, s in stack]))
    for c in chunks:
        a = c["a"]
        cuts = []
        for i in range(c["a"] + (0 if c["path"] == ["pre"] else 1), min(c["b"], len(lines))):
            if c["path"] != ["pre"] and SPACED_ANNEX.match(lines[i]):
                # A bare Article marker introducing a letterspaced annex
                # belongs to the annex; the old division ends before it.
                j = i - 1
                while j > a and not lines[j].strip():
                    j -= 1
                cuts.append((j if j > a and MD_ART_EMPTY.match(lines[j]) else i, "annex", 0))
                continue
            m = MDH.match(lines[i])
            if not m:
                continue
            if ((ANNEX_HEAD.match(lines[i]) or (c["path"] != ["pre"] and _published_instrument(lines, i, c["b"])))
                    and c["path"][0].split(":")[0] != "ann"):
                # with the splitter's context the preamble is left whole (an amending instruction quotes
                # 'Appendix D' there), and a head followed only by publication furniture opens no annex
                if kept and (c["path"] == ["pre"] or _furniture_only(lines, i + 1, c["b"])):
                    continue
                if _enacting_next(lines, i + 1, c["b"]):
                    continue
                cuts.append((i, "annex", 0))
            elif art is not None and len(m.group(1)) < art:
                cuts.append((i, "division", len(m.group(1))))
        if not cuts:
            push(c, a, c["b"])
            continue
        cur = dict(c)
        for i, kind, lv in cuts:
            if i > a and (cur["path"] != ["pre"] or lines[a:i] and any(l.strip() for l in lines[a:i])):
                push(cur, a, i)
            elif cur["path"] == ["pre"]:
                pre_consumed = 1
            if kind == "division":
                while stack and stack[-1][0] >= lv:
                    stack.pop()
                stack.append((lv, "h%d@%d" % (lv, i)))
                # the heading line is the gap the emitter reads as the division heading
                a = i + 1
                cur = dict(c, path=list(c["path"]) + ["cont"], label_raw=None)
            else:
                nann += 1
                stack[:] = []
                a = i
                cur = dict(c, path=["ann:%d" % nann], label_raw=None, context=[])
        if cur["path"] == ["pre"] and not any(l.strip() for l in lines[a:c["b"]]):
            continue
        if cur["path"][-1:] == ["cont"] and not any(l.strip() for l in lines[a:c["b"]]):
            continue
        push(cur, a, c["b"])
    return out, pre_consumed


_ANN_CAP = re.compile(r"(?:A\s?N\s?N\s?E\s?X\s?E|ANNEXE|Annexe)"
                      r"(?:\s+(?P<n>[IVXLC](?:\s?[IVXLC])*|\d+|unique|UNIQUE))?\s*(?:\(\*+\))?")
_ANN_NUM = re.compile(r"(?:[IVXLC](?:\s?[IVXLC])*|\d+)\s*(?:\(\*+\))?")
_ANN_CAP_LETTER = re.compile(r"(?:A\s?N\s?N\s?E\s?X\s?E|ANNEXE|Annexe)\s+(?P<n>(?!S\b)[A-Z])\s*(?:\(\*+\))?")


def _caption_end(A, s, e):
    """End of an annex's caption lines at the start of A[s:e]: publisher wrappers ('## Annexe', '### Article'),
    the printed caption ('ANNEXE I', 'A N N E X E', 'ANNEXES') and short upper-case title lines."""
    pos = s
    for ln in A[s:e].split(b"\n"):
        t = ln.decode("utf-8", "replace").strip()
        letters = [ch for ch in t if ch.isalpha()]
        if (not t or t.startswith("#") or _ANN_CAP.fullmatch(t) or t.upper() in ("ANNEXES", "ANNEXE")
                or (len(t) <= 160 and letters and sum(ch.isupper() for ch in letters) >= 0.8 * len(letters))):
            pos += len(ln) + 1
            continue
        break
    return min(pos, e)


def _intro_kind(A, s, e):
    """The kind of an annex's own words before its first printed article: a heading when they are a few
    short caption lines, else an unlabelled provision (its introduction)."""
    ls = [x.strip() for x in A[s:e].decode("utf-8", "replace").split("\n") if x.strip()]
    return "heading" if len(ls) <= 6 and all(len(x) <= 200 for x in ls) else "provision"


def annex_caption(A, s, e, letters=False):
    """The printed caption of an annex node and its number: the first line of the span that is neither
    blank nor a markdown wrapper ('## Annexe', '### Article'), when it is 'ANNEXE II', 'A N N E X E I I',
    'Annexe 3' or 'A N N E X E' with the number alone on the next line. None otherwise (B1.3/B1.7, W3)."""
    t = A[s:e].decode("utf-8", "replace")
    pos = 0
    lines = t.split("\n")
    for i, ln in enumerate(lines):
        st = ln.strip()
        if not st or st.startswith("#"):
            pos += len(ln) + 1
            continue
        m = _ANN_CAP.fullmatch(st) or (letters and _ANN_CAP_LETTER.fullmatch(st))
        if not m:
            return None
        start = pos + ln.index(st)
        if m.group("n"):
            return st[:m.end("n")], re.sub(r"\s", "", m.group("n")).upper().replace("UNIQUE", "unique")
        j = i + 1
        end = pos + len(ln) + 1
        while j < len(lines) and not lines[j].strip():
            end += len(lines[j]) + 1
            j += 1
        if j < len(lines) and _ANN_NUM.fullmatch(lines[j].strip()):
            nl = lines[j].strip()
            stop = end + lines[j].index(nl) + len(nl)
            num = re.sub(r"[\s(*)]", "", nl).upper()
            return t[start:stop], num
        return None
    return None


RULE_FILES = [os.path.join(_HERE, f) for f in ("split.py", "desig.py", "interleaved.py")]
LABEL_SPEC = "\n".join([KEYLIST.pattern, BODY_HEAD.pattern, INTERLEAVED.pattern, " ".join(sorted(ANNEX)),
                         REPEALED.pattern, EXPL_LINE.pattern, STRUCT_LINE.pattern, ANNEX_LINE.pattern,
                         MDH.pattern, ANNEX_HEAD.pattern])
