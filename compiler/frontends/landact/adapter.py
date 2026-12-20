"""Landing per act (family F2B): one held file holds one whole act as text or markdown.

emit() turns one file into the rows of one tree. The split into provisions reuses the lint
engine splitter (lawlint.adapters.core.split_text, read only) on the same lines the legacy
index used, so tree provisions and index provisions are counted on one basis; every byte range
is recomputed here on the NFC / LF text so the tree replays exactly.

Tree shape: instrument root -> [note: front matter] [heading: title line] [note: publisher
key list] then the chunks in file order: preamble, provision (owns its words, childless),
annex; division containers from the splitter context, each with a heading leaf over its
marker lines; any other non-blank line run is a furniture leaf. Nothing is invented: every
node covers bytes of the file.
Gap (marked): keys come from the reference profile glcv.keys until compiler/ids merges."""
from __future__ import annotations

from bisect import bisect_left
import hashlib
import os
import re
import sys
import unicodedata

try:   # the pinned lint engine (compiler/frontends/LINT_ENGINE_PIN); GLC_LINT_ENGINE overrides it
    from compiler.frontends.lint_engine import engine_on_path, provision_chunks
except ImportError:   # imported with compiler/frontends, not the repository root, on sys.path
    from lint_engine import engine_on_path, provision_chunks
ENGINE = engine_on_path()
from lawlint.adapters.core import split_text, read_frontmatter, classify_line, starts_provision, STRUCT_UNITS   # noqa: E402

from . import ADAPTER_VERSION   # noqa: E402
from . import mixed, shims   # noqa: E402
from . import ports   # noqa: E402
from . import closing, formulas, display, designators, series, printed, sparse, running   # noqa: E402
from ..common import md_split   # noqa: E402
from . import merged   # noqa: E402
from . import signoff   # noqa: E402
from . import operands   # noqa: E402
from . import captions   # noqa: E402
from ..common.contents_block import find_contents, drop_inside, toc_norm, _DOTS as CB_DOTS   # noqa: E402
from ..common import marker_screen as MS, survival, nl_annex   # noqa: E402
from ..common import margin_captions as MC   # noqa: E402
from ..common import page_furniture   # noqa: E402
from . import latam   # noqa: E402
from lawlint.adapters import core as _core   # noqa: E402

PARSER = "landact/" + ADAPTER_VERSION
MEDIA = "text/markdown"
_HERE = os.path.dirname(os.path.abspath(__file__))


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _impl():
    h = hashlib.sha256()
    for f in sorted(os.listdir(_HERE)):
        if f.endswith(".py"):
            h.update(f.encode() + b"\0" + open(os.path.join(_HERE, f), "rb").read())
    for rel in ("../common/boundaries.py", "../common/survival.py", "../common/printed_label.py",
                "../common/cjk_numerals.py", "../common/label_numbers.py", "../common/nl_annex.py", "../../tests/shared/absorb.py"):
        with open(os.path.join(_HERE, rel), "rb") as f:
            h.update(rel.encode() + b"\0" + f.read())
    return h.hexdigest()


IMPL = _impl()
KEYLIST = re.compile(r"^- [^:\n]{1,48} : ")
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
    while s < e and A[s:s + 1] in (b" ", b"\n", b"\t"):
        s += 1
    while e > s and A[e - 1:e] in (b" ", b"\n", b"\t"):
        e -= 1
    return (s, e) if s < e else None


def _marker(t: str) -> bool:
    c = classify_line(t)
    if t.startswith("#") or (c and c[0] in STRUCT_UNITS) or SECT_LINE.match(t):
        return True
    return (not c and len(t) <= 120 and not t.endswith((";", ",")) and
            bool(re.match(r"^[^\W\d_]{3,}\.?\s+(\d+[a-z]?|[IVXLCDM]+)(?:[.:]|\s|$)", t)))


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
    if len(ls) > 2 and _struct(ls[0][2]) and all(x[2].isupper() for x in ls[1:]):
        return None, None, g                  # 'Rozdział 2.' over a title printed in capitals on many lines
    h, titles = len(ls), 0
    while h > 0:
        t = ls[h - 1][2]
        if _marker(t):
            titles = 0
        elif titles == 0 and h >= 2 and _marker(ls[h - 2][2]) and len(t) <= 200:
            titles = 1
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


EXPL_LINE = re.compile(r"^(algemene\s+|artikelsgewijze\s+)?(toelichting|memorie van toelichting|nota van toelichting|"
                       r"explanatory( note| memorandum)?|uzasadnienie|penjelasan)\b[\s:.]*$", re.I)
NEXT_INSTR_LINE = re.compile(r"^(UCHWAŁA|ZARZĄDZENIE|POROZUMIENIE|ROZPORZĄDZENIE|OBWIESZCZENIE|DECYZJA)(\s|$)")
STRUCT_LINE = re.compile(r"^(hoofdstuk|titel|deel|afdeling|paragraaf|bab|bagian|rozdzia[łl]|dzia[łl])\s+"
                         r"([IVXLCDM]+|\d+[a-z]?)\b[.:]?(\s|$)", re.I)   # chapter words the splitter does not read
ANNEX_LINE = re.compile(r"^(bijlage|anexo|anexos|annex|annexe|anlage|anhang|za[łl][aą]cznik|schedule|appendix|"
                        r"lampiran|allegato|p[řr][íi]loha|liite|mell[ée]klet|anex[aă]|prilog|bilaga|bilag)\b", re.I)


# A colon followed immediately by another number belongs to the address.
COMPOUND = re.compile(r"^\s*(?:#{1,6}\s*)?\**(Artikel\s+(\d+(?::\d+)+[a-z]?))(?=\s|[.,;)*]|$)", re.I)
CITATION = re.compile(r"^\s*\**[ ,]*(?:(?:eerste|tweede|derde|vierde|vijfde|zesde|zevende|achtste|"
                      r"negende|tiende|\d+e)\s+lid\b|lid\s+\d|(?:en|tot|t/m)\s+\d|jo\.|e\.v\.|"
                      r"van\s+(?:de|het)\b|regelt\b)", re.I)
# A bare list label on its own line ('b.', '2°', '(c)'): a compound line right after it is an item of an
# enumeration that cites the article ('b.' / 'Artikel 6:6, gelegenheid bieden ...'), never its heading.
LIST_LABEL = re.compile(r"^\s*\(?(?:[a-z]|\d{1,3}|[ivx]{1,5})(?:[.)]|°|º)\s*$", re.I)
# A line opening with an article number and the masculine ordinal sign U+00BA (pt, es). Group 1 ends
# before the sign; the match ends after it. The words after it open with a capital letter, a dash or a
# quote ('Art. 5º da Lei' is a reference wrapped onto a new line).
def _struct(t: str) -> bool:
    c = classify_line(t)
    return bool((c and c[0] in STRUCT_UNITS) or PLAIN_STRUCT.match(t) or SECT_LINE.match(t))


def sections(lines, chunks):
    """Section lines the shared splitter does not read ('Secção I' under 'Capítulo IX', then 'Das formalidades'):
    each opens a division one level below the chapter the splitter read, until the next section line or until
    the chapter changes. A section line inside a chunk ends that chunk there; its lines become the gap that the
    emitter reads as the section heading."""
    def hit(i):
        t = lines[i].strip()
        if not SECT_LINE.match(t) or lines[i].lstrip().startswith(("#", '"', "\u201c", "«")):
            return None
        m = SECT_LINE.match(t)
        nx = next((x.strip() for x in lines[i + 1:i + 4] if x.strip()), "")
        if nx[:1].islower():
            return None
        return (2 if m.group(1) else 1), "sect-group:" + m.group(3).lower()
    if not any(hit(i) for i in range(len(lines)) if "ec" in lines[i][:12] or "EC" in lines[i][:12]):
        return chunks
    out, sect, base, prev_b = [], [], None, None
    for c in chunks:
        if tuple(c["context"]) != base:
            sect, base = [], tuple(c["context"])
        lo = c["a"] if prev_b is None else min(prev_b, c["a"])
        for i in range(lo, c["a"]):
            h = hit(i)
            if h:
                sect = [x for x in sect if x[0] < h[0]] + [h]
        cuts = [i for i in range(c["a"] + 1, min(c["b"], len(lines))) if hit(i)]
        a = c["a"]
        for i in cuts:
            if i > a:
                out.append(dict(c, a=a, b=i, context=list(c["context"]) + [x[1] for x in sect]))
            h = hit(i)
            sect = [x for x in sect if x[0] < h[0]] + [h]
            j = i + 1
            while j < c["b"] and not lines[j].strip():
                j += 1
            j = min(j + 1, c["b"])                # the section line and its one title line
            c = dict(c, path=list(c["path"]) + ["cont"], label_raw=None)
            a = j
        if a < c["b"] and any(x.strip() for x in lines[a:c["b"]]):
            out.append(dict(c, a=a, b=c["b"], context=list(c["context"]) + [x[1] for x in sect]))
        prev_b = c["b"]
    return out


_TITLE_LINKS = {"oraz", "dla", "lub", "und", "del", "des", "der", "los", "las", "and", "the", "of"}


def _cap_title(s):
    """A title line in capitals: every word of three or more letters is upper case, short links and the
    conjunctions in _TITLE_LINKS may be lower case ('CELE i ZADANIA'), and one word at least is upper case."""
    ws = re.findall(r"[^\W\d_]+", s)
    if not ws or not any(w.isupper() and len(w) > 1 for w in ws):
        return False
    return all(w.isupper() or len(w) <= 2 or w in _TITLE_LINKS for w in ws)


def _sk_part_title(m, t):
    """A Slovak part line ('Časť II.') over its title in sentence case ('Definície', 'Úvodné ustanovenia') (F10)."""
    return bool(m and m.group(1).lower() == "časť" and 2 < len(t) <= 80 and t[0].isupper()
                and t[-1] not in ".;,:" and not re.match(r"[#§\d]", t) and len(t.split()) <= 8)


def plain_structs(lines, chunks):
    """Structure lines printed as plain, often indented lines that the splitter did not read when it read no
    division at all ('Rozdział 7.' over 'INNE WYMAGANIA ...' in capitals, between '## § 10.' and '## § 11.'): each
    ends the chunk it falls in; the line and the capital title lines after it become the gap that the emitter
    reads as the division heading, and the chunks after it carry the division as context. Only a line whose title
    lines run to the next provision (the chunk's end or a marker heading) is one: an outline printed inside an
    article ('BAB V', 'PENUTUP', then the list and '(2) ...') stays the article's text."""
    if any(c["context"] for c in chunks):
        return chunks
    second_language = [any(x.lstrip("# ").startswith(("Neni ", "VENDIM")) for x in lines)]

    def hit(i):
        t = lines[i].strip()
        m = PLAIN_STRUCT.match(t)
        if not m:
            m = BUDGET_PART.match(t)
            nx = next((x.strip() for x in lines[i + 1:i + 4] if x.strip()), "")
            if not m or not nx.startswith("#") or second_language[0]:
                return None                       # (a budget printed again in Albanian is read by its own rule)
            return ("part", 0), m.group(1).lower()
        nx = next((x.strip() for x in lines[i + 1:i + 4] if x.strip()), "")
        if not (_cap_title(nx) or nx.startswith("#") or _sk_part_title(m, nx)):
            return None
        return PLAIN_LEVEL.get(m.group(1).lower(), ("chap", 1)), m.group(2).lower()
    if not any(hit(i) for i in range(len(lines)) if lines[i].strip()[:1].isalpha()):
        return chunks
    out, stack = [], []
    for c in chunks:
        a = c["a"]
        for i in range(c["a"] + (0 if c["path"] == ["pre"] else 1), min(c["b"], len(lines))):
            h = hit(i)
            if not h:
                continue
            j = i + 1
            sk = _sk_part_title(PLAIN_STRUCT.match(lines[i].strip()), next((x.strip() for x in lines[i + 1:i + 4]
                                                                           if x.strip()), ""))
            while j < c["b"] and (not lines[j].strip() or _cap_title(lines[j].strip())
                                  or sk and _sk_part_title(PLAIN_STRUCT.match(lines[i].strip()), lines[j].strip())):
                j += 1
            if j < c["b"] and not lines[j].lstrip().startswith("#"):
                continue                          # 'BAB V' / 'PENUTUP' in a printed outline, then '(2) ...': text
            if i > a and any(x.strip() for x in lines[a:i]):
                out.append(dict(c, a=a, b=i, context=[x[1] for x in stack]))
            (unit, lv), num = h
            stack = [x for x in stack if x[0] < lv] + [(lv, "%s:%s" % (unit, num))]
            c = dict(c, path=(list(c["path"]) + ["cont"]) if c["path"][-1:] != ["cont"] else c["path"],
                     label_raw=None)
            a = j
        if a < c["b"] and any(x.strip() for x in lines[a:c["b"]]):
            out.append(dict(c, a=a, b=c["b"], context=[x[1] for x in stack]))
    return out


def gap_groups(A: bytes, g):
    """The marker groups of a heading gap: each marker line ('Capítulo IX', 'Secção I', '## TITULO PRIMERO')
    with the title lines after it, as trimmed byte ranges in print order."""
    s0, e0 = g
    out, p = [], s0
    for ln in A[s0:e0].split(b"\n"):
        t = ln.decode("utf-8", "replace").strip()
        if t:
            if _marker(t) or not out:
                out.append([p, p + len(ln)])
            else:
                out[-1][1] = p + len(ln)
        p += len(ln) + 1
    return [r for r in (trim(A, a, b) for a, b in out) if r]


# Section lines the shared splitter does not read ('Secção I', 'Seção II', 'Sección 1', 'Subsecção I').
SECT_LINE = re.compile(r"^(Sub)?(Sec[çc][ãa]o|Se[çc][ãa]o|Secci[óo]n)\s+([IVXLCDM]+|\d+[a-z]?|[ÚUúu]nica)\.?"
                       r"(?:\s*[-–—]\s+\S.{0,150})?$", re.I)
# A structure line printed alone on a plain line inside a chunk ('Rozdział 7.', indented, over its title).
PLAIN_STRUCT = re.compile(r"^(hoofdstuk|titel|deel|afdeling|paragraaf|bab|bagian|rozdzia[łl]|dzia[łl]|časť)\s+"
                          r"([IVXLCDM]+|\d+[a-z]?)[.:]?$", re.I)
# The two parts of a municipal budget decision (me, rs): 'I - OPŠTI DIO' / 'II - POSEBNI DIO' ('I – ОПШТИ ДИО') printed
# on a plain line before the next article ('## Član 16'): a part heading (F10)
BUDGET_PART = re.compile(r"^([IVX]{1,4})\.?\s*[-–—]?\s*(?:OPŠTI|OPĆI|POSEBNI|ОПШТИ|ПОСЕБНИ)\s+(?:DIO|DEO|ДИО|ДЕО)\.?$")
PLAIN_LEVEL = {"titel": ("part", 0), "deel": ("part", 0), "časť": ("part", 0), "dział": ("part", 0), "dzial": ("part", 0),
               "hoofdstuk": ("chap", 1), "bab": ("chap", 1), "rozdział": ("chap", 1), "rozdzial": ("chap", 1),
               "afdeling": ("sect-group", 2), "paragraaf": ("sect-group", 2), "bagian": ("sect-group", 2)}


def _repeat_context(A, gap, step):
    """The layout supplied both a structural gap and a context. A new
    printed occurrence can have exactly the same step as its predecessor.
    Require one complete marker group matching the incoming final step.
    """
    a, b = gap
    if b-a > 1200 or len(gap_groups(A, gap)) != 1 or split_gap(A, gap)[1]:
        return False
    t = A[a:b].decode().splitlines()[0].strip()
    info = classify_line(t)
    if info and info[0] in STRUCT_UNITS:
        return step == f'{info[0]}:{info[1]}'
    if m := PLAIN_STRUCT.match(t):
        return step == PLAIN_LEVEL.get(m[1].lower(), ('',0))[0] + ':' + m[2].lower()
    if m := SECT_LINE.match(t):
        return step == 'sect-group:' + m[3].lower()
    return False


ORD_ART = re.compile(r"^(\s*(?:#{1,6}\s*)?(?:\*\*\s*)?(?i:Art)(?:igo|\.)?\s{0,3}(\d+))(?:\s?[\u00ba\u00b0⁰]|o(?=[\s\-\u2013.]|$))"
                     r"(?:\s?-\s?([A-Z]{1,2})\b)?\.?")

# 'Art. 1o Fica aberto ...' (br-originais): the ordinal printed as a letter o right after the number.
ORD_O = re.compile(r"^\s*(?:\*\*\s*)?Art(?:igo|\.)?\s?\d+o(?=[\s\-\u2013.]|$)")


def line_label(line, m):
    """The printed label of an ORD_ART line: 'Art. 1º' (marks and a closing point left out)."""
    return line[:m.end()].strip().lstrip("#*").strip().rstrip(".")


# 'Artikel 2 Ter beschikking gestelde auto' (Dutch 'ter', 'at the'): a capitalised 'Ter' before a lower-case word
# opens the title, it is no number suffix ('Artikel 2 ter', 'Artikel 2bis', 'Artículo 4 Bis Objeto' keep theirs).
TITLE_SUFFIX = re.compile(r"^\W*Artikel\s+(\d+[a-z]?)\s+(?=Ter\s+[a-z])")


def article_line(line):
    m = COMPOUND.match(line)
    if not m:
        c = classify_line(line)
        t = TITLE_SUFFIX.match(line) if c and c[0] == "art" else None
        if t and c[1].lower() == (t[1] + line[t.end():].split()[0]).lower():
            return 'art', t[1], " " + line[t.end():], ''
        return c
    rest = line[m.end():]
    if not CITATION.match(rest):
        return 'art', m[2], rest, ''


def article_label(piece, info):
    """The printed label of an article line the splitter did not mark: its first line up to the number
    ('Artikel 6 onvrijwillig ontslag' -> 'Artikel 6', '**Artikel 6.** Titel' -> 'Artikel 6'); None when the line
    does not carry the number read for it."""
    if not info or info[0] != "art":
        return None
    line = piece.lstrip().split("\n", 1)[0].strip().lstrip("#").strip()
    rest = info[2] or ""
    head = line[:len(line) - len(rest)] if rest and line.endswith(rest) else line
    head = head.strip().strip("*_").strip().rstrip(".:-*_ ").strip()
    return head if head and head.endswith(str(info[1])) else None


def _annex_caption(t):
    if not ANNEX_LINE.match(t):
        return False
    if not re.match(r"bijlage\b", t, re.I):
        return True
    if nl_annex.notice(t) or re.match(r"bijlage\s*:", t, re.I):
        return False
    return (nl_annex.caption(t, loose=True) or display._ATTACH["nl"].fullmatch(t) or
            re.match(r"(?:BIJLAGE|Bijlage) (?:behorende bij |bij .+:$)", t))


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
            elif (_annex_caption(t.lstrip("#*_ ")) and len(t) <= 300 and not t.endswith((";", ",")) and
                  not re.match(r"^[#*_ ]*\w+\s*:", t)):         # 'bijlage: de bij ...' is a defined term
                kind, in_annex = "annex", True
            elif not in_annex:
                c = article_line(t.lstrip("#").strip())
                if t.startswith("#") and not heading_text_ok(t):
                    kind = None                   # a table row or OCR figures behind '#': body text
                elif t.startswith("#"):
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


def gap_path(A: bytes, r, n):
    """Path and label of an orphan piece: the first line naming an article, else a counted gap number."""
    first = True
    for ln in A[r[0]:r[1]].decode("utf-8", "replace").split("\n"):
        c = article_line(ln.strip())
        if c and c[0] == "art" and not ln.lstrip().startswith("#"):
            # the label as printed when the piece opens with that line, else none (the piece is counted)
            return ["art:%s" % c[1]], (article_label(ln, c) if first else None)
        if ln.strip():
            first = False
    return ["gap:%d" % n], None


INL_ART = re.compile(r"\bArt\.?\s?(\d+)\s?[º°o]?\s?(?:-\s?([A-Z]{1,2})\b)?(?:\s?[-–.])?\s")
INL_ENACT = re.compile(r"\b(?:O GOVERNADOR|A GOVERNADORA|A MESA DIRETORA|O PREFEITO|A PREFEITA|O PRESIDENTE DA|"
                       r"A ASSEMBL[ÉE]IA|A C[ÂA]MARA MUNICIPAL)\b")
INL_CLOSE = re.compile(r"\b(?:Assembl[ée]ia Legislativa|Pal[áa]cio|PAL[ÁA]CIO|Gabinete|Sala das Sess[õo]es)[^.\n]{0,90}?,"
                       r"\s*(?:(?:em|de)\s+)?\d{1,2}\s+de\s+[^\W\d_]+\s+de\s+\d{4}")


def inline_body(line):
    """A '#' title line that holds the whole act ('# LEI Nº ... Faço saber ... Art. 1º ... Art. 2º ...'):
    character offsets of its parts, or None. The title runs to the enacting words (else to the first
    article); each article runs to the next article marker printed outside quotation marks, so an
    article quoted inside an amending article ('“Art. 114. ...”') stays in the amending article's words;
    the signing place and date after the last article close the act."""
    if len(line) < 300:
        return None
    depth, arts, i, last = 0, [], 0, None
    # quotation marks left open ('“Art. 12.....' never closed) cannot scope: the number sequence alone then reads
    paired = line.count("\u201c") == line.count("\u201d") + line.count('"')
    for m in INL_ART.finditer(line):
        seg = line[i:m.start()]
        depth = max(0, depth + seg.count("\u201c") - seg.count("\u201d"))
        i = m.start()
        n, x = int(m.group(1)), m.group(2)
        nxt = (n == 1 and last is None) or (last is not None and (n == last[0] + 1 and not x or
                                                                   n == last[0] and x and x != last[1]))
        before = line[max(0, m.start() - 4):m.start()]
        # an outer article is the next number in sequence, printed outside quotation marks: either no
        # quotation is open, or one closes just before it ('... assinatura." Art. 2º')
        if nxt and "\u201c" not in before and (depth == 0 or not paired or "\u201d" in before or '"' in before):
            arts.append((m.start(), m.group(1) + ("-" + x if x else "")))
            last, depth = (n, x), 0
    if not arts or arts[0][1] != "1":
        return None
    me = INL_ENACT.search(line, 0, arts[0][0])
    pre = me.start() if me else None
    mc = None
    for mc in INL_CLOSE.finditer(line, arts[-1][0]):
        break
    return dict(preamble=pre, articles=arts, close=mc.start() if mc else None)


MD_ECHO = re.compile(r"^\s*(?i:Art)(?:igo|\.)?\s?(\d+)")


def md_par_inside_articles(scan):
    """'## Art. 1' headings over 'Art. 1º ...' bodies, with '## § 1' headings over '§ 1º ...' lines: the
    articles are the provisions and the paragraph headings stay inside them. The engine's markdown reading takes
    the most frequent heading unit as the provision, so where paragraph headings outnumber the article headings
    the articles were lost (BR municipal files). Paragraph headings are hidden from the splitter only (the line
    ranges, never the text, are used). Unchanged where the article headings are not repeated in their bodies
    ('## Art. 12.' over 'ust. 1 pkt 1': references set as headings, PL)."""
    arts, echo, pars = 0, 0, []
    for i, ln in enumerate(scan):
        if not ln.startswith("#"):
            continue
        c = classify_line(ln)
        if not c:
            continue
        if c[0] == "art":
            arts += 1
            nx = next((y for y in scan[i + 1:i + 4] if y.strip()), "")
            m = MD_ECHO.match(nx)
            echo += bool(m and m[1] == c[1])
        elif c[0] == "par":
            pars.append(i)
    if not pars or echo < 2 or 2 * echo < arts:
        return scan
    out = list(scan)
    for i in pars:
        out[i] = "_" + out[i]
    return out


# '§ 22 ln-Kraft-Treten' / '§ 9 lnkrafttreten': a print-read lower-case 'l' for the capital 'I' of 'In-Kraft-Treten'
OCR_LN = re.compile(r"^(\s*\u00a7\s*\d+[a-z]?\.?\s+)ln(?=-?\s?[Kk]raft)")


_POST_CONTENTS = re.compile(r'^\s*índice de materias\s*$', re.I)
_POST_ENTRY = re.compile(r'([1-9]\d{0,2})\.\s+([A-ZÁÉÍÓÚ].+)')
_POST_FIRST = re.compile(r'Art[ií]culo 1')
_POST_MARK = re.compile(r'(Art[ií]culo ([1-9]\d{0,2}))(?: {32,}(\S{1,4}))?')


def postal_start(lines, start):
    """Table numbered '1. Objeto ...', body 'Artículo 1' then 'Objeto ...'.

    Require a restart of both the instrument title and the first caption.
    Restrict to the front list; never drop an article or change its bytes.
    """
    def key(line):
        t = line.strip()
        return '1' if re.match(r'1\.\s+[A-ZÁÉÍÓÚ]', t) or _POST_FIRST.fullmatch(t) else None

    run = find_contents(lines, key, start=start, window=16, head_re=_POST_CONTENTS, max_heads=0)
    if not run:
        return
    entry = _POST_ENTRY.fullmatch(lines[run.first].strip())
    title = next((s.strip() for s in reversed(lines[start:run.head]) if s.strip()), '')
    if not entry or not title.startswith(('Acuerdo ', 'Convenio ')) or len(title) < 15:
        return
    repeat = next((i for i in range(run.first + 1, len(lines)) if lines[i].strip() == title), None)
    if not repeat or not any(s.strip() == 'Art.' for s in lines[run.head:run.first]):
        return
    if any(re.match(r'(?:#+\s*)?Art[ií]culo \d', s.strip(), re.I) for s in lines[start:repeat]):
        return
    body = next((i for i in range(repeat + 1, len(lines)) if _POST_FIRST.fullmatch(lines[i].strip())), None)
    if not body or body + 1 == len(lines) or lines[body + 1].strip() != entry[2]:
        return
    captions = {}
    for line in lines[run.first:repeat]:
        if (m := _POST_ENTRY.fullmatch(line.strip())) and m[1] not in captions:
            captions[m[1]] = m[2]
    if not {'1', '2', '3'} <= captions.keys():
        return
    return run.head, repeat, captions


def postal_margin(scan, captions):
    """Accept only a matching numbered caption between two plain displays."""
    marks = [(i, m) for i, s in enumerate(scan) if (m := _POST_MARK.fullmatch(s.strip()))]
    for (_, prev), (i, m), (_, nxt) in zip(marks, marks[1:], marks[2:]):
        if (m[3] and not prev[3] and not nxt[3] and int(prev[2]) + 1 == int(m[2]) == int(nxt[2]) - 1
                and captions.get(m[2]) == scan[i + 1].strip()):
            scan[i] = m[1]


_PAR_REGISTER = re.compile(r'§ ([1-9]\d{0,3}) [A-ZÄÖÜ].+')


def paragraph_contents(lines, chunks, start):
    """A plain numbered register with matching marked paragraphs in order."""
    def key(line):
        m = _PAR_REGISTER.fullmatch(line.strip().removeprefix('## '))
        return m[1] if m else None

    run = find_contents(lines, key, start=start, window=12)
    if not run or lines[run.head].strip().lower() not in ('inhaltsübersicht', 'inhaltsverzeichnis'):
        return chunks
    if any(c['path'] != ['pre'] and c['a'] < run.body_start for c in chunks):
        return chunks
    entries = [(i, key(lines[i])) for i in range(run.first, run.body_start) if key(lines[i])]
    if (len(entries) < 3 or [int(k) for _, k in entries] != list(range(1, len(entries) + 1))
            or any(lines[i].lstrip().startswith('#') for i, _ in entries)):
        return chunks
    body = [c for c in chunks if c['a'] >= run.body_start][:len(entries)]
    if len(body) < len(entries):
        return chunks
    matches = 0
    for (i, k), c in zip(entries, body):
        t = lines[c['a']].strip()
        if c['path'] != ['par:' + k] or not t.startswith('## § ') or key(t) != k:
            return chunks
        matches += toc_norm(lines[i]) == toc_norm(t[3:])
    if matches < 0.8 * len(entries):
        return chunks
    end = entries[-1][0] + 1
    if any(s.strip() for s in lines[end:run.body_start]):
        return chunks
    new = [dict(path=['contents'], label_raw=None, context=[], a=run.head, b=end)]
    if any(s.strip() for s in lines[end:body[0]['a']]):
        new.append(dict(path=['pre'], label_raw=None, context=[], a=end, b=body[0]['a']))
    return drop_inside(chunks, run.head, end, new)


def layout(s: str, country=""):
    """Front part and chunks of one text, with 0-based line ranges [a, b) on s.split("\\n")."""
    lines = s.split("\n")
    fm, body0 = read_frontmatter(lines)
    front, a = [], body0
    if body0:
        front.append(("note", 0, body0, {"role": "front_matter"}))
    while a < len(lines) and not lines[a].strip():
        a += 1
    if a < len(lines) and re.match(r"^#\s", lines[a]):
        ib = inline_body(lines[a]) if not any(x.strip() for x in lines[a + 1:]) else None
        front.append(("heading", a, a + 1, {"role": "title", "inline_body": ib} if ib else {"role": "title"}))
        a += 1
    k = a
    while k < len(lines) and not lines[k].strip():
        k += 1
    j = k
    while j < len(lines) and KEYLIST.match(lines[j]):
        j += 1
    if j > k:
        front.append(("note", k, j, {"role": "publisher_key_list"}))
    marked = display.sections(lines, j)
    if marked:
        return lines, fm, front, marked, False
    md = sum(1 for ln in lines if ln.startswith("#")) >= 3
    if shims.ACTIVE[0] == "ja":                   # reiki: '## 第1条' headings beside plain '附　則' lines
        md = False
    # Suppress only the boundary on citation lines. The adapter uses the
    # splitter's line ranges, never its body text, to slice the original bytes.
    post = (country == 'upu' and not md and shims.ACTIVE[0] is None and postal_start(lines, j))
    if post:
        # Start the classifier afresh: register titles must not become
        # ancestors of operative articles, even in the gap reader.
        a = j = post[1]
    scan = lines[a:]
    if post:
        postal_margin(scan, post[2])
    if shims.ACTIVE[0] == "ko":
        # Some local exports mark only the first addendum or only live articles.
        # Supply display marks to the classifier, never to the source bytes.
        # The intact run gives the common reader quote and insertion
        # context, including supplements *before* the next display article.
        from ..common.boundaries import split_points
        cuts = {p.offset for p in split_points("\n".join(scan), "ko", "KR", last=False)
                if p.kind == "annex"}
        last, offset, comparison = "", 0, False
        for i, line in enumerate(scan):
            text = line.strip()
            approved = offset in cuts and shims._KO_ADD.match("## " + text)
            offset += len(line.encode()) + 1
            comparison |= bool(_KO_SIDE.fullmatch(text))
            if not text:
                continue
            if not comparison and text != last and (approved or _KO_DATED.match(text) or (_KO_OMIT.fullmatch(text)
                    and not last.startswith(text.split()[0]))):
                scan[i] = "## " + text
            last = text.lstrip("#").strip() if text.startswith("#") else ""
    marker_lines = lines
    if country in ('icj', 'cjeu', 'caricom', 'upu') and shims.ACTIVE[0] is None:
        for i in range(1, len(scan)):
            if designators.wrapped(scan[i], lines[a+i-1].rstrip(), country):
                scan[i] = '_' + scan[i]
                if marker_lines is lines:
                    marker_lines = list(lines)
                marker_lines[a+i] = scan[i]
    compounds = {}
    ords = {}
    prev = ""
    # '## Art. 1º' headings over 'Art. 1º ...' bodies are the index's own line reading (pt_md): left to it.
    plain_ord = shims.ACTIVE[0] is None and not any(ln.startswith("#") and ORD_ART.match(ln) for ln in scan)
    if shims.ACTIVE[0] is None:                   # 'Arto. 1.-', 'Art. 4ª.', plain 'Neni 39 – a' between '## Neni' heads
        scan = merged.prepare(scan, a, ords, classify_line)
    for i, line in enumerate(scan):
        if plain_ord and ("\u00ba" in line[:24] or "\u00b0" in line[:24] or "⁰" in line[:24] or ORD_O.match(line)):
            m = ORD_ART.match(line)               # 'Art. 1º A venda': the engine reads no 'Art. 1º' and no long 'Art. 1° Text'
            cl = classify_line(line) if m else None
            r = line[m.end():].strip() if m else ""
            pe = MD_ECHO.match(prev.lstrip().lstrip("#").strip()) if prev.lstrip().startswith("#") else None
            if pe and m and pe[1] == m[2]:
                m = None                          # '## Art. 1' over 'Art. 1º. A rua ...': the body of that heading
            if m and m[3] and re.search(r'\s- (?:A|O|AS|OS)$', m[0]) and r[:1].islower():
                # Spaced dash introducing a sentence, not an inserted article suffix.
                m = ORD_ART.match(line[:line.index('-', m.end(1))].rstrip())
                r = line[m.end():].strip()
            veto = re.fullmatch(r'\((?:vetad[oa]|revogad[oa])\)\.?', r, re.I) if m else None
            if m and (veto or not r or not (r[0].islower() or r[0] in ",;(")):
                if veto:
                    scan[i] = line = line[:m.end(1)] + ". Texto."
                elif cl is None or not starts_provision(line, cl):
                    scan[i] = line = line[:m.end(1)] + "." + line[m.end():]
                ords[a + i] = (line_label(lines[a + i], m), m[2] + ("-" + m[3] if m[3] else ""))
        scan[i] = designators.classify_as(line, classify_line)
        m = OCR_LN.match(line)
        if m:                                     # '§ 22 ln-Kraft-Treten': print-read 'ln' for 'In' (Inkrafttreten)
            scan[i] = line = line[:m.end(1)] + "I" + line[m.end(1) + 1:]
        m = COMPOUND.match(line)
        if m:
            if CITATION.match(line[m.end():]) or LIST_LABEL.match(prev):
                scan[i] = "_" + line
            else:
                compounds[a + i] = m
        if line.strip():
            prev = line
    if md and shims.ACTIVE[0] is None:
        scan = merged.inserted(scan, a, ords)
    if md and shims.ACTIVE[0] is None:
        scan = md_par_inside_articles(scan)
    labels = {}
    if shims.ACTIVE[0] is None:
        for i, reading, label in series.read(scan, country, md):
            scan[i] = reading
            if label is not None:
                labels[a + i] = label
    listed = None
    if shims.ACTIVE[0] is None:
        if country == 'pt':
            listed = display.article_list(lines, a)
            if listed:
                lo, hi, _ = listed
                scan[lo-a:hi-a] = [''] * (hi-lo)
        if country == 'nl':
            listed = display.section_list(lines)
    sk_heads = merged.sk_heads(lines, a) if country == "sk" and shims.ACTIVE[0] is None else []
    if sk_heads:                                  # the attachments are read apart from the act's own text
        scan = scan[:sk_heads[0][0] - a] + [""] * (len(scan) - (sk_heads[0][0] - a))
    ch = provision_chunks(split_text(scan, first_line=a + 1, md_only=md))
    nadd = 0
    for c in ch or []:                            # Korean addenda blocks (reading ko): numbered 1.. in file order
        if c["path"] and c["path"][0] == "sch:" + shims.KO_ADDENDA:
            nadd += 1
            c["path"] = ["sch:%d" % nadd] + list(c["path"][1:])
    if ch and len(ch) >= 2:
        # A final bare label can have a synthetic empty body in the splitter.
        # Physical line consumers must not scan beyond the actual source.
        chunks = [dict(path=c["path"], label_raw=c.get("label_raw"), context=list(c.get("context") or []),
                       a=c["line_start"] - 1, b=min(len(lines), c["line_end"])) for c in ch]
        for c in chunks:
            if c["a"] in labels and c["path"][0].startswith(("art:", "par:", "reg:")):
                c["label_raw"] = labels[c["a"]]
            if c["a"] in ords and c["path"][0].startswith("art:"):
                c.update(label_raw=ords[c["a"]][0], path=["art:" + ords[c["a"]][1]] + list(c["path"][1:]))
            if shims.ACTIVE[0] == "ja" and c["path"][0].startswith("art:"):
                line = lines[c["a"]]
                ja = shims._JA.match(line)
                if ja and ja[2]:  # Keep printed branch numbers alongside the normalised path.
                    c["label_raw"] = line[line.index("第"):ja.end(3 if ja[3] else 2)]
            m = compounds.get(c["a"])
            if m and c["path"][0].startswith("art:"):
                c.update(path=["art:" + m[2]], label_raw=m[1])
        # Consecutive same-number annex chunks with a continuation page marker
        # are running heads. Extend the byte owner, keeping the printed header.
        joined = []
        for c in chunks:
            i = c["a"]
            if (joined and c["path"] == joined[-1]["path"] and c["path"][0].startswith("ann:")
                    and joined[-1]["context"] == c["context"] and not any(x.strip() for x in lines[joined[-1]["b"]:i])
                    and i + 1 < c["b"]
                    and re.fullmatch(r"ANNEX [0-9]+", lines[i].strip())
                    and lines[i].strip() == lines[joined[-1]["a"]].strip()
                    and re.fullmatch(r"Page (?:[2-9]|[1-9][0-9]+)", lines[i + 1].strip())):
                joined[-1]["b"] = c["b"]
            else:
                joined.append(c)
        chunks = joined
        whole = False
        if shims.ACTIVE[0] == "ja":
            for c in chunks:
                group = shims._JA_DELETE.fullmatch(lines[c["a"]])
                if group and c["path"][0].startswith("art:"):
                    c.update(label_raw=group[1], deletion_group=True)
        if country == 'br' and shims.ACTIVE[0] is None:
            chunks = series.br_articles(lines, chunks)
            chunks = series.replacement(lines, chunks)
        if country == 'id' and not md and shims.ACTIVE[0] is None:
            chunks = series.unnumbered(lines, chunks)
        chunks, _ = refine(lines, chunks)
        if shims.ACTIVE[0] is None:
            chunks = mixed.expand(lines, chunks)
        if shims.ACTIVE[0] != "ja":
            chunks = sections(lines, plain_structs(lines, chunks))
        if listed and any(c['a'] == listed[2] and c['path'][0].startswith('art:') for c in chunks):
            lo, hi, _ = listed
            chunks = drop_inside(chunks, lo, hi, [dict(path=['contents'], a=lo, b=hi, label_raw=None, context=[])])
        # CVDR: a plain chapter title immediately before a marked Section
        # belongs to the heading gap, not to the preceding text.
        chapter = None
        for prev_chunk, cur_chunk in zip(chunks, chunks[1:]):
            if not cur_chunk["context"] or not cur_chunk["context"][0].startswith("sect-group:"):
                chapter = None
                continue
            chapter = display.chapter(lines, prev_chunk, cur_chunk, chapter)
            if chapter:
                cur_chunk["context"].insert(0, chapter)
        chunks = cut_explanation(lines, chunks, pl=country == 'pl' and shims.ACTIVE[0] is None)
        if shims.ACTIVE[0] == "ja":
            chunks = ja_captions(lines, chunks)
        else:
            chunks = contents_chunks(lines, join_wrapped_refs(lines, chunks), max(a, j))
        if not any(_kind(c["path"]) == "provision" for c in chunks):
            nb = nb_layout(lines, max(a, j))      # only annex heads were marked ('Schedule 1'): a print-file act
            chunks = nb or chunks
    else:
        ie = ie_layout(lines, max(a, j), fm)
        nb = None if ie else nb_layout(lines, max(a, j))
        if ie:                                    # an instrument printed with a contents list and numbered body
            front += ie[0]
            chunks, whole = ie[1], False
        elif nb:                                  # a print-file act: contents list, enacting words, numbered body
            chunks, whole = nb, False
        elif shims.ACTIVE[0] != "ja" and (mk := (mixed.regulation(lines, max(a, j), marker_layout)
                                                    or marker_layout(marker_lines, max(a, j)))):
            chunks, whole = mk, False             # numbered article lines the splitter did not open
        else:
            chunks = [dict(path=["text"], label_raw=None, context=[], a=max(a, j), b=len(lines))]
            whole = True
    if country == 'ng' and shims.ACTIVE[0] is None:
        from .side_titles import regulations as gazetted
        if run := gazetted(lines, max(a, j)):
            chunks, whole = run, False
    if country == 'au' and shims.ACTIVE[0] is None:
        from .ordinals import bylaw
        if run := bylaw(lines, max(a, j)):
            chunks, whole = run, False
    if country == 'ie' and shims.ACTIVE[0] is None:
        if mc := ie_marked_contents(lines, max(a, j), fm):
            front += mc[0]
            chunks, whole = mc[1], False
        elif run := scheduled_regulations(lines, max(a, j), fm):
            chunks, whole = run, False
    if country in ('in', 'pk') and shims.ACTIVE[0] is None:
        from .ordinals import regulations
        if run := regulations(lines, max(a, j)):
            chunks, whole = run, False
    if country == 'in' and shims.ACTIVE[0] is None and (whole or all(
            c['path'] == ['pre'] or (c.get('label_raw') or '').startswith('section ')
            or re.match(r'SI\. +Name of the +', c.get('label_raw') or '') for c in chunks)):
        if run := series.indian(lines, max(a, j)):
            chunks, whole = run, False
    # An exact consecutive enacted run can be partly read by the generic
    # scanner (e.g. it stops before the º of the final Argentine article).
    if (country == 'ar' and not whole and shims.ACTIVE[0] is None
            and not any(c.get('context') for c in chunks)):
        if run := series.argentina(lines, max(a, j)):
            chunks, whole = run, False
    if whole and country == 'gb' and shims.ACTIVE[0] is None:
        from .witness import chaptered
        if run := chaptered(lines, chunks[0]['a']):
            chunks, whole = run, False
    if whole and country == 'de' and shims.ACTIVE[0] is None:
        from .ordinals import amendment
        if run := amendment(lines, chunks[0]['a']):
            chunks, whole = run, False
    if whole and country == 'ms' and shims.ACTIVE[0] is None:
        paired = series.paired_sections(lines, chunks[0]['a'])
        if paired:
            chunks, whole = paired, False
    if whole and shims.ACTIVE[0] is None and (paired := series.enacted(lines, chunks[0]['a'], country)):
        chunks, whole = paired, False
    # Numbered markdown headings ('## 1.', '## Članak 1', '## 1-modda.') the readers above did not open (F1).
    # BR (FX1): markdown article headings ('## ART.1º', '## Art. 2') over a whole act open its articles before
    # the sparse reader, which reads plain designations only where no heading counts them.
    if (whole and shims.ACTIVE[0] is None and (country not in sparse.COUNTRIES or country == 'br')
            and not _corroborated(lines, country, chunks[0])
            and (run := md_split.whole(lines, chunks[0]['a'], ANNEX_LINE.match))):
        chunks, whole = refine(lines, run)[0], False
    # Latin American Spanish acts (FX1): '## Art.1º' over plain 'Art 2º).- ...' lines, one count (latam.py).
    if whole and shims.ACTIVE[0] is None and country in latam.COUNTRIES and not _corroborated(lines, country, chunks[0]) \
            and (run := latam.mixed_whole(lines, chunks[0]['a'], ANNEX_LINE.match)):
        chunks, whole = refine(lines, run)[0], False
    if whole and (single := formulas.sole(lines, chunks[0]['a'])
                  or (shims.ACTIVE[0] is None and merged.sole(lines, chunks[0]['a']))):
        chunks, whole = single, False
    # Without a numbered article the splitter can return nothing, including
    # when there are separately dated supplementary blocks after the main text.
    if whole and shims.ACTIVE[0] == 'ja':
        start = chunks[0]['a']
        heads = [i for i in range(start, len(lines)) if shims._JA_ADD.fullmatch(lines[i])]
        if (heads and any(x.strip() for x in lines[start:heads[0]])
                and not any(''.join(x.lstrip('#').split()) == '目次' for x in lines[start:heads[0]])):
            chunks[0]['b'] = heads[0]
            whole = False
            for num, (i, end) in enumerate(zip(heads, heads[1:] + [len(lines)]), 1):
                chunks.append(dict(path=['sch:%d' % num], label_raw=lines[i].lstrip('#').strip(),
                                   context=[], a=i, b=end))
    if any(x[3].get("inline_body") for x in front):
        chunks, whole = [], False                 # the act is printed inside its title line: emit_rows reads it
    if post:
        if whole:
            front.extend([('note', k, post[0], {'role': 'front_matter'}),
                          ('note', post[0], a, {'role': 'contents'})])
        else:
            chunks[:0] = [dict(path=['pre'], label_raw=None, context=[], a=k, b=post[0]),
                          dict(path=['contents'], label_raw=None, context=[], a=post[0], b=a)]
    if not whole and country == 'de' and md and shims.ACTIVE[0] is None:
        from .registers import registered
        chunks = registered(lines, chunks, j) or paragraph_contents(lines, chunks, j)
    if shims.ACTIVE[0] == "ko" and not whole:
        # The fallback line reader can open provisions inside the two
        # columns even when the shim has passed over those lines.
        side = next((i for i, t in enumerate(lines[:-1]) if _KO_SIDE.fullmatch(t.strip())
                     and "".join(lines[i + 1].split()) == "현행개정안"), None)
        if side is not None:
            for n, c in enumerate(chunks):
                if c["a"] < side < c["b"] and _kind(c["path"]) == "provision":
                    c.update(b=len(lines), comparison=side)
                    del chunks[n+1:]
                    break
    if not whole and shims.ACTIVE[0] is None:   # a provision heading left inside the provision before it (F1)
        chunks = md_split.missed(lines, chunks, lambda p: _kind(p) == "provision" and bool(_NUMBERED.match(p[0])))
    if not whole:
        if country == 'br' and shims.ACTIVE[0] == 'pt_md':
            chunks = series.decree_echo(lines, chunks)
        if country == 'br':                       # the next article printed as a plain line (FX1)
            from .brnext import successors
            chunks = successors(lines, chunks)
        if country in ('br', 'nl'):
            chunks = display.attachments(lines, chunks, country)
        if country in ('nl', 'id') and shims.ACTIVE[0] is None:
            from .leads import divisions
            chunks = divisions(lines, chunks, country)
        display.terminal(lines, chunks, country)
        display.superheadings(lines, chunks, country)
        if country == 'vn':
            display.vbpl(lines, chunks)
            display.vbpl_enclosures(lines, chunks)
        if country == 'hk':
            display.part_notes(lines, chunks)
        chunks = display.charter(lines, chunks, country) or chunks
        if country == 'ro' and shims.ACTIVE[0] is None:
            from .attachments import council_rules
            chunks = council_rules(lines, chunks)
        if country == 'es' and shims.ACTIVE[0] is None:
            from .attachments import approved
            chunks = approved(lines, chunks)
        if country == 'un' and shims.ACTIVE[0] is None:
            from .attachments import parallel
            chunks = parallel(lines, chunks)
        if country == 'nl' and shims.ACTIVE[0] is None:
            chunks = display.titled_notes(lines, chunks)
            from .attachments import restarted_articles, tariff_sheet
            chunks = restarted_articles(lines, chunks)
            chunks = tariff_sheet(lines, chunks)
            from .nota import signed_notes
            chunks = signed_notes(lines, chunks)
        if country == "pl" and shims.ACTIVE[0] is None:   # an annex with its own '## § 1' series (statutes)
            from .attachments import pl_restarted
            chunks = pl_restarted(lines, chunks)
        if country in ("br", "pt"):
            chunks = series.replacements(lines, chunks)
        if country in ("me", "mk") and shims.ACTIVE[0] is None:   # '## Član 7 mijenja se i glasi:'
            chunks = operands.quoted_articles(lines, operands.operand_heads(lines, operands.echoes(lines, chunks)))
        elif country == "sk" and shims.ACTIVE[0] is None:          # '6. Článok 10 vrátane nadpisu znie:'
            chunks = operands.quoted_articles(lines, operands.echoes(lines, chunks))
        if shims.ACTIVE[0] is None:               # quoted new wording after an amending instruction
            chunks = merged.quoted(lines, chunks, country)
        if country == "me" and shims.ACTIVE[0] is None:   # the Albanian text after the signature (Tuzi, Ulcinj)
            chunks = signoff.second_text(lines, chunks)
        section_captions(lines, chunks)
        margin_captions(lines, chunks)
    if whole and len(chunks) == 1 and country in ("lt", "es", "is", "sh", "bd"):
        from .corroborated import series as printed_series
        parts = printed_series(lines, country, chunks[0])
        if parts:
            chunks, whole = parts, False
    if country == "lt" and shims.ACTIVE[0] is None:   # documents approved by the act, after its signer
        chunks, whole = merged.attached(lines, chunks, whole, fm)
        chunks = merged.lt_decision(lines, chunks)
        whole = whole and chunks[0]["path"] == ["text"]
    if country == "sk" and whole and shims.ACTIVE[0] is None:   # the preamble of a VZN held as one text
        chunks = merged.sk_decision(lines, chunks)
        whole = chunks[0]["path"] == ["text"]
    if sk_heads:
        chunks, whole = merged.sk_attached(lines, chunks, sk_heads)
    return lines, fm, front, chunks, whole


def section_captions(lines, chunks):
    """English section displays led by a detached short-title caption before section one."""
    active = False
    for prev, c in zip(chunks, chunks[1:]):
        a = c['a']
        if not (2 < a < len(lines) and re.fullmatch(r'## Section [1-9]\d*\.', lines[a].strip())):
            active = False
            continue
        if lines[a - 1].strip() or not lines[a - 2].strip():
            continue
        i = a - 2
        while i > prev['a'] and lines[i - 1].strip():
            i -= 1
        if i <= prev['a'] or prev['b'] < i or a - i > 4:
            continue
        title = ' '.join(t.strip() for t in lines[i:a - 1])
        if lines[a].strip() == '## Section 1.':
            active = bool(re.fullmatch(r'Short title(?: and commencement)?', title, re.I))
        if active and re.fullmatch(r"[A-Z][A-Za-z0-9 ,’'()-]{2,150}[a-zA-Z)]", title):
            prev['b'] = i
            c.update(a=i, caption=i, caption_end=a - 1)


def margin_captions(lines, chunks):
    """Margin headings set apart from their section number (common.margin_captions), read as a series: a
    caption printed on its own just before the number line moves from the end of the previous chunk to the
    start of its section, and one printed on its own after a number line with text is that section's
    (attribute caption, as section_captions); a side note beside the first body line, with any words of it
    detached before the number line or set on a line of their own after it, is the section's caption
    (attribute margins)."""
    ks = [k for k in range(1, len(chunks)) if _kind(chunks[k]["path"]) == "provision"
          and "caption" not in chunks[k] and "margins" not in chunks[k]
          and _kind(chunks[k - 1]["path"]) in ("provision", "preamble")
          and chunks[k - 1]["b"] <= chunks[k]["a"] < len(lines)
          and not any(t.strip() for t in lines[chunks[k - 1]["b"]:chunks[k]["a"]])
          and MC.NUMBER_HEAD.match(lines[chunks[k]["a"]].strip())]
    if len(ks) < 2:
        return
    units = []
    for k in ks:
        prev, c = chunks[k - 1], chunks[k]
        own = _kind(prev["path"]) == "provision" and MC.NUMBER_HEAD.match(lines[prev["a"]].strip())
        units.append((c["a"], c["b"], prev["a"] + 1 if own else prev["a"]))
    total = sum(1 for c in chunks if _kind(c["path"]) == "provision" and c["a"] < len(lines)
                and MC.NUMBER_HEAD.match(lines[c["a"]].strip()))
    found = MC.series(lines, units, total)
    for k in ks:
        c, prev = chunks[k], chunks[k - 1]
        got = found.get(c["a"])
        if not got:
            continue
        if got[0] == "detached":
            _, i, j = got
            prev["b"] = i
            c.update(a=i, caption=i, caption_end=j)
        elif got[0] == "after":
            c.update(caption=got[1], caption_end=got[1] + 1)
        else:
            _, pieces, first = got
            prev["b"] = min(prev["b"], first)
            c.update(a=first, margins=pieces)




MD_KEY = re.compile(r"^#{1,6}\s*(.{1,40}?)\s*$")
NB_ENACT = re.compile(r"^\s*(?:The Parliament of Australia enacts|HER MAJESTY, by and with the advice and consent)")
NB_KEY = re.compile(r"^\s*(\d+(?:\.\d+)?[A-Z]*)(?:\t|\s*$| +(?=[A-Z]))")
NB_SEC = re.compile(r"^(?:\t(\d+)(\.\d+)?\t|(\d+)([A-Z]*) (?=[A-Z]))")
NB_DIV = re.compile(r"^(Part|PART|Division|DIVISION|Chapter|CHAPTER)\s+(\d+[A-Z]?|[IVXLC]+)\s*(?:[—–-]|$)")
NB_SCHED = re.compile(r"^Schedule\s+\d+[A-Z]?\s*—")
PAGE_NO = re.compile(r"\S\s{3,}[ivxlc\d]+\s*$")
WRAP_REF = re.compile(r"^[A-ZÄÖÜ][A-Za-zÄÖÜäöüß]{0,8}G\b\s+[a-zäöüß]")
# Indonesian: 'sebagaimana dimaksud dalam' / '## Pasal 6' / 'ayat (4) dapat ...' or 'huruf a merupakan ...'.
WRAP_REF_ID = re.compile(r"^(?:ayat\s*\(\d+[a-z]?\)|huruf\s+[a-z]\b|angka\s+\d+)")
WRAP_PREV_ID = re.compile(r"\b(?:dalam|pada|oleh|dan|atau)$")


def md_key(ln):
    """The label of a markdown marker line ('## § 1' gives '§ 1'), else None."""
    m = MD_KEY.match(ln)
    return toc_norm(m[1]) if m and re.search(r"\d", m[1]) else None


def entries_end(lines, run, key):
    """The line after the last contents entry: the last line in the run that holds a label, dot leaders or a
    page number, and the caption line printed after an entry that holds only its label ('3' then 'Power to ...')."""
    last = max(i for i in range(run.first, run.body_start)
               if key(lines[i]) is not None or CB_DOTS.search(lines[i]) or PAGE_NO.search(lines[i]))
    if key(lines[last]) is not None and not CB_DOTS.search(lines[last]):
        nx = next((i for i in range(last + 1, run.body_start) if lines[i].strip()), None)
        if (nx is not None and key(lines[nx]) is None and len(lines[nx].strip()) <= 120
                and not NB_ENACT.match(lines[nx])):
            last = nx
    return min(last + 1, run.body_start)


PL_MD_PAR = re.compile(r"#{1,6}\s*§\s*\d+[a-z]?\.?")
# the rest of a Polish amending instruction after its operand § 7 (otrzymuje brzmienie:, ust. 2 pkt 3 ...)
PL_OPERAND = re.compile(r"(?:otrzymuje|przyjmuje|dodaje\s+się|skreśla\s+się|uchyla\s+się|ust\.|pkt|lit\.|"
                        r"w\s+(?:ust\.|pkt|lit\.)|zdanie)\b")


def join_wrapped_refs(lines, chunks):
    """A marker line that is a wrapped cross-reference ('nach Maßgabe des' / '## § 15' / 'FwG von der ...'): the
    line before it ends in a word with no closing punctuation and the line after it goes on with a statute
    abbreviation and lower-case words. It is not a provision; its lines stay with the chunk before it."""
    out = []
    for c in chunks:
        if out and c["path"] and c["path"][0].startswith(("par:", "art:")) and md_key(lines[c["a"]]):
            p = next((i for i in range(c["a"] - 1, -1, -1) if lines[i].strip()), None)
            q = next((i for i in range(c["a"] + 1, len(lines)) if lines[i].strip()), None)
            if (p is not None and q is not None and re.search(r"[a-zäöüß]$", lines[p].rstrip())
                    and WRAP_REF.match(lines[q].strip())):
                out[-1] = dict(out[-1], b=max(out[-1]["b"], c["b"]))
                continue
        if out and c["path"] and c["path"][0].startswith("par:") and PL_MD_PAR.fullmatch(lines[c["a"]].strip()):
            # Polish: '... stawki opłaty określonej w' / '## § 2' / 'niniejszej uchwały.': a reference the export
            # wrapped onto a line of its own and marked as a heading; the sentence goes on in lower case (FX2)
            p = next((i for i in range(c["a"] - 1, -1, -1) if lines[i].strip()), None)
            q = next((i for i in range(c["a"] + 1, len(lines)) if lines[i].strip()), None)
            if (p is not None and q is not None and p >= out[-1]["a"]
                    and lines[q].strip()[:1].islower()
                    and (re.search(r"[a-ząćęłńóśźż]$", lines[p].rstrip())
                         or lines[p].rstrip().endswith(":") and not lines[c["a"]].rstrip().endswith(".")
                         and PL_OPERAND.match(lines[q].strip()))):
                out[-1] = dict(out[-1], b=max(out[-1]["b"], c["b"]))
                continue
        if out and c["path"] and c["path"][-1].startswith("art:") and re.match(r"^#+\s*[Pp]asal\s", lines[c["a"]]):
            p = next((i for i in range(c["a"] - 1, -1, -1) if lines[i].strip()), None)
            q = next((i for i in range(c["a"] + 1, len(lines)) if lines[i].strip()), None)
            pv, nx = (lines[p].rstrip(), lines[q].strip()) if p is not None and q is not None else ("", "")
            if p is not None and q is not None and p >= out[-1]["a"] and (
                    WRAP_PREV_ID.search(pv) and WRAP_REF_ID.match(nx)
                    or re.search(r"\bdimaksud\s+(?:dalam|pada)$", pv) and nx[:1].islower()):
                out[-1] = dict(out[-1], b=max(out[-1]["b"], c["b"]))
                continue
        out.append(c)
    return out


def contents_chunks(lines, chunks, a):
    """A printed contents list before a markdown body ('Inhaltsverzeichnis', then '## § 1' ... '## § 18' with
    their titles, then the body from '## § 1' again): one chunk with path ['contents'] (a note, role contents),
    the lines between its last entry and the body's first chunk a preamble; chunks inside it are dropped.
    Used only when two or more entries are listed and at least 80% of them are printed again in the body."""
    run = find_contents(lines, md_key, start=a, window=12)
    if run is None or run.how != "restart":
        return chunks
    keys = [k for k in (md_key(lines[i]) for i in range(run.first, run.body_start)) if k is not None]
    after = {md_key(ln) for ln in lines[run.body_start:]}
    if len(keys) < 2 or sum(k in after for k in keys) < 0.8 * len(keys):
        return chunks
    if any(len(lines[i]) > 250 for i in range(run.head, run.body_start)):
        return chunks
    e = entries_end(lines, run, md_key)
    nxt = min([c["a"] for c in chunks if c["a"] >= e] + [len(lines)])
    new = [dict(path=["contents"], label_raw=None, context=[], a=run.head, b=e)]
    if any(lines[i].strip() for i in range(e, nxt)):
        new.append(dict(path=["pre"], label_raw=None, context=[], a=e, b=nxt))
    return drop_inside(chunks, run.head, e, new)


def nb_key(ln):
    m = NB_KEY.match(ln)
    return m[1] if m else None


_KO_DATED = re.compile(r"^부\s*칙\s*[〈<（(]\s*(?:\d{4}|조례|규칙)")
_KO_OMIT = re.compile(r"(제(\d+)조(?:\s*[~∼]\s*제(\d+)조)?)\s*(?:생\s*략|삭\s*제)(?:\s*[〈<][^>〉]*[>〉])?\.?$")
_KO_SIDE = re.compile(r"신\s*[․·ㆍ.]?\s*구\s*조문\s*대비표")


def addendum_layout(lines, lang):
    """Explicit headings in excerpts need not be consecutive. Plain repeats below
    a display heading are its body. Omission ranges have one printed designation."""
    starts = []
    for i, line in enumerate(lines):
        t = line.strip()
        if lang == "ja":
            m = shims._JA.match(t)
            if not m or not t.startswith("#"):
                continue
            num = "-".join(shims.ja_int(g) for g in m.groups()[:3] if g)
            lab = t[t.index("第"):m.start(4) if m[4] else None].strip()
        else:
            marker = _KO_OMIT.fullmatch(t.lstrip("#").strip())
            if marker:
                lab = marker[1]
                num = marker[2] + ("-to-" + marker[3] if marker[3] else "")
                if starts and starts[-1][2] == num:
                    continue
            elif m := shims._KO.match(t):
                num = m[1] + ("-" + m[2] if m[2] else "")
                lab = t[t.index("제"):m.start(3)].strip()
            else:
                continue
        starts.append((i, lab, num))
    if not starts:
        chunks = marker_layout(lines, 0)
    else:
        chunks = marker_chunks(lines, 0, starts)
    return ja_captions(lines, chunks) if chunks and lang == "ja" else chunks


_ML_PATS = [re.compile(p) for p in MS.DEFAULT_MARKERS]


def marker_layout(lines, a):
    """A text the splitter read as one piece although it prints numbered article lines ('## Art.1º' over a
    '- text' line, '## Điều 1. text', '## Члан 1.' over its body, 'Điều 1. text' without marks): the
    provisions are the lines whose marker continues the count 1, 2, 3 ... (a lettered or sub-numbered
    repeat such as 'Art. 2º-A' continues the number before it; the same number again is that article's
    body). The text before article 1 is the preamble. Returns chunks, or None when fewer than 2 articles."""
    starts, want, last = [], 1, None
    for i in range(a, len(lines)):
        ln = lines[i]
        body = ln[MS._PREFIX.match(ln).end():]
        first = re.match(r"Article premier(?=\s*:)", body) if not starts else None
        m = first or next((x for x in (p.match(body) for p in _ML_PATS) if x), None)
        if not m and starts and ln.startswith("## Điều ") and lines[starts[-1][0]].startswith("## Điều "):
            # Display without the usual stop, not plain text in a wrapped reference.
            m = re.fullmatch(r"Điều [0-9]{1,4}\s*", body)
        if not m:
            continue
        n = (1, 0) if first else MS.marker_number(m.group(0))
        if n is None or n == last:
            continue
        if (starts and n == (want + 1, 0) and shims.ACTIVE[0] is None
                and mixed.bridged(lines, starts[-1][0], i, want)):
            want += 1  # expand() cuts the preceding line at its embedded label
        if n[0] == want and n[1] == 0 or (last is not None and n[0] == last[0] and n > last):
            tail = body[m.end():].strip()
            if tail[:1].islower() and not ln.lstrip().startswith("#"):
                continue                          # 'Art. 3 da Lei ...' at a wrapped line start: a citation
            lab = m.group(0).strip().rstrip(".:-\u2013").strip()
            starts.append((i, lab, "%d" % n[0] + ("-%d" % n[1] if n[1] else "")))
            want, last = n[0] + 1, n
    if len(starts) < 2:
        return None
    chunks = marker_chunks(lines, a, starts)
    return mixed.expand(lines, chunks) if shims.ACTIVE[0] is None else chunks


def marker_chunks(lines, a, starts):
    chunks = [dict(path=["pre"], label_raw=None, context=[], a=a, b=starts[0][0])] if starts[0][0] > a else []
    for k, (i, lab, num) in enumerate(starts):
        chunks.append(dict(path=["art:" + num], label_raw=lab, context=[], a=i,
                           b=starts[k + 1][0] if k + 1 < len(starts) else len(lines)))
    return chunks


_BC_RANGE = re.compile(r"([1-9]\d{0,4})\s*[-–]\s*([1-9]\d{0,4})")
_BC_PLAIN = re.compile(r"^(\d{1,5})(?:[ \t]+(?=\(1\)(?:\s|$))|\t(?=[A-Z]))")


def nb_contents(lines, run):
    """Labels in the numbered contents, independent of the body section count.

    AU: the first schedule ends the list of main sections. In particular a year
    on a line by itself in the following running title is not an entry.
    BC: the list may compress successive amendments as one bare range. Reject
    a malformed or unbounded run instead of returning a partial count.
    """
    enacted = lines[run.body_start].strip()
    bc = enacted.startswith('HER MAJESTY, by and with the advice and consent')
    au = enacted.startswith('The Parliament of Australia enacts')
    labels = []
    for i in range(run.first, run.body_start):
        t = lines[i].strip()
        if au and NB_SCHED.match(t):
            break
        if bc and re.fullmatch(r'\d+\s*[-–]\s*\d+', t):
            pair = _BC_RANGE.fullmatch(t)
            if not pair or not labels or not labels[-1].isdigit():
                return []
            lo, hi = map(int, pair.groups())
            if lo != int(labels[-1]) + 1 or not 0 < hi - lo <= 1000:
                return []
            labels.extend(str(n) for n in range(lo, hi + 1))
        elif label := nb_key(lines[i]):
            labels.append(label)
    return labels


def nb_layout(lines, a):
    """An act printed from its print file without markdown marks (used only where the splitter found no
    provisions): a contents list ('Contents'), then the body from the enacting words ('The Parliament of
    Australia enacts:', 'HER MAJESTY, by and with the advice and consent ... enacts as follows:'). The provisions
    are the body's numbered lines that continue the count 1, 2, 3 ... ('1 Short title', or a tab before and after
    the number: '<tab>1<tab>(1)<tab>On or before ...'; '2.1' and '16A' continue the number before them), up to the
    first 'Schedule N—' line; each schedule from there is an annex. A tab-numbered provision's caption is the line
    printed just before it ('Minister to publish report'). Part, Division and Chapter lines open divisions. Page
    furniture printed inside a provision (running heads, 'No. 83, 2007') stays in it. Returns chunks, or None."""
    run = find_contents(lines, nb_key, start=a, window=12, enacting_re=NB_ENACT)
    if run is None or not NB_ENACT.match(lines[run.body_start]):
        return None
    si = run.body_start
    bc = lines[si].lstrip().startswith('HER MAJESTY,')
    listed = set(nb_contents(lines, run)) if bc else set()
    captions = {t.strip() for t in lines[run.first:si]} if bc else set()
    stops = [i for i in range(si + 1, len(lines)) if NB_SCHED.match(lines[i])]
    end = stops[0] if stops else len(lines)
    starts, want = [], 1
    for i in range(si + 1, end):
        m = NB_SEC.match(lines[i])
        if m:
            num, suf, tab = (int(m[1]), m[2] or "", True) if m[1] else (int(m[3]), m[4], False)
        elif bc and (extra := _BC_PLAIN.match(lines[i])) and extra[1] in listed:
            # The same BC run can have '1 Title', '2 (1)\t...' and '3\tSection ...'.
            num, suf, tab = int(extra[1]), "", False
        else:
            continue
        if num == want and not suf or num == want - 1 and suf:
            starts.append((i, "%d%s" % (num, suf.lower()), tab))
            want = num + 1
    if len(starts) < 2:
        return None
    divs = [i for i in range(si + 1, end) if NB_DIV.match(lines[i])]
    chunks = [dict(path=["pre"], label_raw=None, context=[], a=a, b=run.head),
              dict(path=["contents"], label_raw=None, context=[], a=run.head, b=si),
              dict(path=["pre"], label_raw=None, context=[], a=si)]
    ctx, di, prev = [], 0, si
    for i, lab, tab in starts:
        while di < len(divs) and divs[di] < i:
            dm = NB_DIV.match(lines[divs[di]])
            w = dm[1].lower()
            ctx = [x for x in ctx if w == "division" and not x.startswith("div:")] + ["%s:%s" % (
                {"part": "part", "division": "div", "chapter": "chap"}[w], dm[2].lower())]
            di += 1
        c0 = next((j for j in range(i - 1, prev, -1) if lines[j].strip()), None)
        t = lines[c0].strip() if c0 is not None else ""
        cap = c0 if ((tab or t in captions) and t and t[0].isupper() and len(t) <= 120 and not NB_DIV.match(t)
                     and not NB_SEC.match(lines[c0]) and not t.endswith((";", ",", ":", "."))) else None
        chunks.append(dict(path=["sec:%s" % lab], label_raw=lab, context=list(ctx),
                           a=cap if cap is not None else i, caption=cap))
        prev = i
    bounds = [c["a"] for c in chunks[3:]] + [end]
    chunks[2]["b"] = min([chunks[3]["a"]] + [d for d in divs if d < chunks[3]["a"]])
    for c, nxt in zip(chunks[3:], bounds[1:]):
        c["b"] = min([nxt] + [d for d in divs if c["a"] < d < nxt])
    for j, i in enumerate(stops):
        chunks.append(dict(path=["sch:%d" % (j + 1)], label_raw=None, context=[], a=i,
                           b=stops[j + 1] if j + 1 < len(stops) else len(lines)))
    return [c for c in chunks if c["b"] > c["a"]]



JA_CAPTION = re.compile(r"^\s*[（(][^）)]{1,40}[）)]\s*$")
JA_NOTE = re.compile(r"(?:改正|追加|削除|全改|旧第|繰下|繰上)[^）)]*[）)]\s*$")


def ja_captions(lines, chunks):
    """Reading ja: the bracketed caption line printed just before an article line ('（趣旨）' then '第1条') is the
    article's caption; it moves from the end of the preceding chunk to the start of the article (attribute
    caption). An amendment note in brackets ('（令4条例28・一部改正）') is not a caption and stays where it is."""
    out = [dict(c) for c in chunks]
    for k in range(len(out)):
        c, p = out[k], (out[k - 1] if k else None)
        if not (c["path"] and c["path"][0].startswith("art:")):
            continue
        lo = p["a"] + 1 if p else 0              # the caption may sit in the previous chunk or in the gap before
        if p and p["path"] == ["pre"]:
            lo = p["a"]                          # first caption alone, no preamble words
        i = c["a"] - 1                           # (a chapter line between chunks)
        while i >= lo and not lines[i].strip():
            i -= 1
        if i >= lo and JA_CAPTION.match(lines[i]) and not JA_NOTE.search(lines[i]):
            if p and p["b"] > i:
                p["b"] = i
            c["a"], c["caption"] = i, i
    return [c for c in out if c["path"] != ["pre"] or c["b"] > c["a"]]


def _next_issue(lines, start, end):
    """Require the journal masthead, contents and a numbered council act.

    The previous explanation can quote a resolution or a publication reference;
    neither alone licenses closing the division inside its first chunk.
    """
    header = None
    for i in range(start, end - 1):
        row = lines[i].strip()
        if row == 'DZIENNIK URZĘDOWY' and series.issue(lines[i:min(end, i + 50)]):
            header = i
        if (header is not None and re.fullmatch(r'UCHWAŁA N[Rr] [IVXLCDM]+/\d+/\d+', row)
                and lines[i + 1].strip().startswith('RADY ') and lines[i + 1].isupper()):
            return header


def cut_explanation(lines, chunks, *, pl=False):
    """An explanation head line ('Toelichting', 'Explanatory note') inside a body chunk ends the body: the chunk is
    cut at that line and every later chunk is explanation. The first explanation chunk carries expl_head (the
    head's line); the emitter puts the explanation chunks under one explanatory division with paths 'expl/...'."""
    out, on = [], False
    for c in chunks:
        if on:
            # a later instrument's head ('UCHWAŁA NR ...' in a printed journal issue) ends the explanation: its
            # head and preamble lines are a preamble, its articles provisions again
            y = next((i for i in range(c["a"], min(c["b"], len(lines))) if NEXT_INSTR_LINE.match(lines[i].strip())),
                     None)
            if y is None:
                out.append(dict(c, context=[], expl=True))
                continue
            if any(ln.strip() for ln in lines[c["a"]:y]):
                out.append(dict(c, b=y, context=[], expl=True))
            out.append(dict(c, path=["pre"], label_raw=None, context=[], a=y, b=c["b"], expl_end=y))
            on = False
            continue
        x = None
        if c["path"] != ["pre"]:
            for i in range(c["a"] + 1, min(c["b"], len(lines))):
                if EXPL_LINE.match(lines[i].lstrip("#*_ ").strip()):
                    x = i
                    break
        if x is None:
            out.append(c)
            continue
        if any(ln.strip() for ln in lines[c["a"]:x]):
            out.append(dict(c, b=x))
        stop = _next_issue(lines, x + 1, min(len(lines), c["b"])) if pl else None
        out.append(dict(c, path=["text"], label_raw=None, context=[], a=x + 1, b=stop or c["b"],
                        expl=True, expl_head=x))
        on = stop is None
        if not on:
            out.append(dict(c, path=["pre"], label_raw=None, context=[], a=stop, expl_end=stop))
    return out


def _shared_tail(A, r, lang, country, *, allow_head=False, allow_annex=False, terminal=False,
                 caption_end=None, quote_state=None, intact_end=None):
    """Turn homogeneous common cuts on one intact article into sibling spans.

    A chapter requires a following article. Multiple attachments require a
    terminal East Asian layout or the common parallel-table match.
    No resume can silently become a separate provision.
    """
    from ..common.boundaries import _quotes, partition, split_points
    from compiler.tests.shared.absorb import match_line
    text = A[r[0]:r[1]].decode()
    pts = split_points(text, lang, country, last=False)
    if not pts:
        return r, []
    if allow_head and all(p.kind == 'heading' for p in pts):
        kind = 'head'
    elif (allow_annex and all(p.kind == 'annex' for p in pts)
          and (len(pts) == 1 or terminal and (shims.ACTIVE[0] in ('ja', 'ko')
                                             or country == 'tc' and len(pts) == 2))):
        if shims.ACTIVE[0] == 'ko' and any(_KO_SIDE.fullmatch(t.strip()) for t in text.splitlines()):
            return r, []
        kind = 'annex'
    else:
        return r, []
    if intact_end is not None and pts != split_points(A[r[0]:intact_end].decode(), lang, country, last=False):
        return r, []
    cut = r[0] + pts[0].offset
    before = trim(A, caption_end if caption_end is not None else r[0], cut)
    if not before:
        return r, []
    if caption_end is not None and kind == 'annex':
        # A detached caption and display alone are not the preceding body.
        first, *rest = A[before[0]:before[1]].decode().splitlines()
        if first.startswith('## ') and not any(t.strip() for t in rest):
            return r, []
    if any(hit[0] == 'annex' for line in A[r[0]:cut].decode().splitlines()
           if (hit := match_line(line.strip()))):
        return r, []
    # The common reader checks quotations on this leaf. Also veto a cut if
    # the preceding article left a quotation open. Read each prefix once.
    if quote_state is not None:
        for line in A[quote_state[0]:r[0]].decode().splitlines():
            _quotes(quote_state[1], line)
        quote_state[0] = r[0]
        if quote_state[1]:
            return r, []
    spans = [trim(A, r[0] + a, r[0] + b) for a, b, _ in partition(text, pts)]
    if not all(spans):
        return r, []
    return spans[0], [(kind, *span, {}) for span in spans[1:]]


_NUMBERED = re.compile(r"(?:art|par|sec|reg|rule):[0-9]")


def _corroborated(lines, country, block):
    """The printed series reader below (lt, es, is, sh) reads this whole text: it keeps precedence over F1."""
    if country not in ("lt", "es", "is", "sh"):
        return False
    from .corroborated import series as printed_series
    return bool(printed_series(lines, country, dict(block)))


_ID_PAGE = re.compile(rb'[ \t]*-[ \t]*\d{1,3}[ \t]*-[ \t]*(?=\n|\Z)')
_ID_REP = re.compile(rb'[ \t]*REP\w{4,6} INDONES[TI]A[ \t]*\n')
_ID_OVER = re.compile(rb'(?m)^[ \t]*([A-Za-z][A-Za-z ]{2,28}[A-Za-z])[ \t]*\n\s*\Z')
_ID_HEAD = re.compile(rb'[ \t]*[A-Z][A-Za-z ]{2,28}[A-Za-z][ \t]*\n\s*REP\w{4,6} INDONES[TI]A[ \t]*\n')
_ID_SK = re.compile(rb'(?m)^[ \t]*SK No *\d+ *[A-Z]?[ \t]*\n\s*\Z')


def _id_pres_start(A: bytes, lo: int, x: int) -> int:
    """Start of the letterhead over a 'REPUBLIK INDONESIA' line at x (FX16): the office line straight above it
    ('PRESIDEN', misread 'FRESIDEN' / 'PRESIDE N', 'MENTERI SEKRETARIS NEGARA'; letters only, no lower-case
    word) and the 'SK No 124955 A' sheet number over that; else x."""
    if _ID_REP.match(A, x):
        m = _ID_OVER.search(A, max(lo, x - 160), x)
        if m and m.end() == x and re.search(rb'[A-Z]', m.group(1)) and not re.search(rb'[a-z]{4}', m.group(1)):
            x = m.start()
    elif not _ID_HEAD.match(A, x):
        return x
    k = _ID_SK.search(A, max(lo, x - 160), x)
    return k.start() if k and k.end() == x else x


def _id_year_folio(A: bytes, x: int, y: int) -> bool:
    """A bare number line that cannot be a page of this Indonesian instrument (FX1c): a year of a cited law
    whose legal basis is laid out one word per line ('Nomor' / '6' / 'Tahun' / '2014' / 'tentang'), a number
    above the pages the document can have (one page per 300 bytes, plus 50)."""
    t = A[x:y].strip()
    return t.isdigit() and int(t) > len(A) // 300 + 50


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


def normalisation(data: bytes, A: bytes):
    """What as_text changed in the received bytes: None when the text is the file itself, else the steps
    ("crlf_to_lf", "nfc") that made the text from it; offsets point into the text, not into the file."""
    if A == data:
        return None
    s = data.decode("utf-8")
    lf = s.replace("\r\n", "\n").replace("\r", "\n")
    steps = (["crlf_to_lf"] if lf != s else []) + (["nfc"] if unicodedata.normalize("NFC", lf) != lf else [])
    return steps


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
    # a file held from neither a commit nor a release: the unit's recorded retrieval time keys the row (table 31)
    when = None if rec.get("commit") or rec.get("release") else rec.get("retrieved_at")
    rev = rec.get("commit") or rec.get("release") or when or ""
    aid = "acq:" + sha("|".join((h, rec["unit"], rec["path"], rev)).encode())[:16]
    acq = dict(acquisition_id=aid, source_sha256=h, media_type=MEDIA, holding=rec["holding"], path=rec["path"],
               robots_state=rec.get("robots_state") or "not_recorded",
               licence=rec.get("licence") or "not_recorded", authority=rec.get("authority") or "third_party")
    for f in ("retrieved_from", "commit", "release", "observed_on", "official_url"):
        if rec.get(f):
            acq[f] = rec[f]
    if when:
        acq["retrieved_at"] = when
        acq["ext"] = {"retrieved_at_basis": rec.get("retrieved_at_basis") or "unit record"}
    if rec.get("path_basis"):                 # the held file's name differs from the index path
        acq.setdefault("ext", {})["path_basis"] = rec["path_basis"]
    add("acquisition", acq)
    A = as_text(data)
    th = sha(A)
    if th not in seen["text"]:
        seen["text"].add(th)
        blobs[th] = A
        t = dict(text_sha256=th, acquisition=aid, source_sha256=h, extractor=PARSER,
                 offset_unit="utf8-bytes", method="as_received")
        steps = normalisation(data, A)
        if steps is not None:         # the text differs from the file: say how, so nobody slices the file
            t["ext"] = {"normalised": steps, "offsets_into": "text"}
        add("text", t)
    return h, aid, A, th


_COLGAP = re.compile(r"(\S) {5,}(\S)")
_COLWORD = re.compile(r"[^\W\d_]{3,}")


def column_lines(lines):
    """(gap lines, non-empty lines): a gap line holds two runs of words set side by side, as a print
    text layer gives two printed columns (or a bilingual page) read across: a gap of five or more spaces
    with at least 25 characters and three words before it and three words after it, and no dot leaders."""
    g = ne = 0
    for ln in lines:
        s = ln.strip()
        if not s:
            continue
        ne += 1
        m = _COLGAP.search(s)
        if not m or "...." in s or "\u2026" in s:
            continue
        left, right = s[:m.start() + 1], s[m.end() - 1:]
        if len(left) >= 25 and len(_COLWORD.findall(left)) >= 3 and len(_COLWORD.findall(right)) >= 3:
            g += 1
    return g, ne


def columns_interleaved(lines):
    """True when the text reads as print columns set side by side: at least 30 gap lines and at least a
    tenth of the non-empty lines. Its provision order and spans then cannot be read from line order."""
    g, ne = column_lines(lines)
    return g >= 30 and g >= 0.10 * max(1, ne)


def emit(out: dict, rec: dict, data: bytes, keys, run: str) -> tuple[str, dict]:
    """emit_rows under the unit's line reading (rec["line_shim"], from the index META.json), if any."""
    import sys as _sys
    me = _sys.modules[__name__]
    # Some Brazilian municipal indexes omit the state reading. Require the
    # same ordinal twice (display then body); record the effective reading.
    if (not rec.get("line_shim") and rec["unit"].startswith(("l:br-", "s:br-"))
            and re.search(rb"(?m)^## (Art[.] [0-9]+(?:\xc2\xba|\xc2\xb0))[ \t]*\r?\n(?:[ \t]*\r?\n)*\1[ \t]", data)):
        rec = dict(rec, line_shim="pt_md")
    # Local reiki exports may arrive without index metadata on replay.
    if (not rec.get("line_shim") and rec["unit"].startswith("l:jp-")
            and any(line.startswith("## 第") and (m := shims._JA.match(line)) and m[2]
                    for line in data.decode("utf-8", "replace").splitlines())):
        rec = dict(rec, line_shim="ja")
    with shims.fast_lines(_core, me), shims.using(rec.get("line_shim"), _core, me):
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
                "file": rec["unit"] + "/" + rec["path"]}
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
    country = rec["unit"].split(":")[-1].split("-")[0]
    quote_state = [0, []]
    lines, fm, front, chunks, whole = layout(A.decode("utf-8"), country)
    chunks = designators.complete(lines, chunks, rec["unit"], shims.ACTIVE[0])
    cols = columns_interleaved(lines)
    if cols:                                      # side-by-side print columns: spans held, order not read
        qual = "parse_partial"
    off = line_offsets(lines)
    bpos = lambda i: len(A) if i >= len(lines) else min(off[i], len(A))
    nodes, nxt = [], {}
    journal = []
    page_rows = set()
    pf_spans = None
    if cols and country == 'pl' and shims.ACTIVE[0] is None:
        for i in series.issue_pages(lines):
            journal.append(trim(A, bpos(i), bpos(i+2)))
            page_rows.update(trim(A, bpos(j), bpos(j+1))[0] for j in (i, i+1))

    if country in ('de', 'ro'):
        for c in chunks:
            for a, b in c.get('register_pages', ()):
                journal.append(trim(A, bpos(a), bpos(b)))
                page_rows.update(trim(A, bpos(i), bpos(i+1))[0] for i in range(a, b))

    def folios(s, e):
        # Only entire page blocks inside one owner. Never cut a label
        # or reach across a column partition.
        a, b = bisect_left(journal, (s,)), bisect_left(journal, (e,))
        return [(x, y) for x, y in journal[a:b] if y <= e]

    def only_pages(s, e):
        if not journal or s not in page_rows:
            return []
        spans = folios(s, e)
        if not spans or spans[0][0] != s or spans[-1][1] != e:
            return []
        return [] if any(trim(A, x[1], y[0]) for x, y in zip(spans, spans[1:])) else spans

    def aligned(cut):
        # A wide gap on the second row may look like facing prose, or
        # its Poz. suffix like the prefix of the next instrument. Move
        # that boundary back to include the complete running head.
        j = bisect_left(journal, (cut,))
        if j and cut < journal[j-1][1]:
            return journal[j-1][0]
        return cut

    def raw_child(kind, parent, s0, e0, basis="file_layout", **kw):
        pk = parent["node_key"] if parent else None
        p = (parent["_p"] if parent else []) + [nxt.get(pk, 0) + 1]
        nxt[pk] = p[-1]
        n = dict(tree_id=tid, node_key=keys.node_key(tid, p), parent_key=pk, ord=p[-1], ord_source="file_order",
                 kind=kind, segments=[[th, s0, e0, None]], basis=basis, state_printed="text", quality=qual, _p=p)
        n.update(kw)
        nodes.append(n)
        return n

    counts = dict(caption=0, provision=0, preamble=0, annex=0, division=0, furniture=0, repealed=0, unmarked=0,
                  explanatory=0)
    child = raw_child
    if journal:
        def child(kind, parent, s0, e0, basis="file_layout", **kw):
            if (kind not in {'unparsed', 'preamble', 'note', 'annex', 'provision', 'furniture'}
                    or kw.get('ext', {}).get('role') == 'folio' or not (cuts := folios(s0, e0))):
                return raw_child(kind, parent, s0, e0, basis, **kw)
            words = []
            left = s0
            for a, b in cuts + [(e0, e0)]:
                if piece := trim(A, left, a):
                    role = 'lead_in' if left == s0 else 'closing' if a == e0 else 'between'
                    words.append([th, *piece, role if kind == 'provision' else None])
                left = b
            if not words:
                return raw_child(kind, parent, s0, e0, basis, **kw)
            # Only provisions can contain both children and own words.
            # Otherwise the disjoint leaf and each page are siblings;
            # preserve their order even when the page comes first.
            n = None
            for a, b in cuts:
                if n is None and (kind == 'provision' or words[0][1] < a):
                    n = raw_child(kind, parent, s0, e0, basis, segments=words, **kw)
                owner = n if kind == 'provision' else parent
                raw_child('furniture', owner, a, b, ext={'role': 'folio'}, label_source='counted')
                counts['furniture'] += 1
            return n or raw_child(kind, parent, s0, e0, basis, segments=words, **kw)

    root = child("instrument", None, 0, len(A), ext={"unit": rec["unit"], "act": rec["act"], "file": rec["path"]})
    cur = 0                                       # first byte not yet owned
    pend = None
    for kind, a, b, ext in front:
        r = trim(A, max(bpos(a), cur), bpos(b))
        if r and ext.get("inline_body"):
            pend = (ext["inline_body"], lines[a], bpos(a), r)   # read once keyp is defined (no later lines)
            continue
        if r:
            child(kind, root, r[0], r[1], ext=dict(ext, editorial_by="publisher"), label_source="counted")
            cur = r[1]
    stack, pk_seen, occ = [], {}, []
    expl = [None]                                 # the explanatory division, once its head was read

    def keyp(n, path, span=None, omit=(), *, label_omitted=False):
        """One occurrence row per provision for the identity core's resolver (KEYS_PIN keys/1): the node
        key, the address, the key of its enacted words (own label left out) and the printed label. The
        parser never makes a provision key; a repeated address in one tree is flagged for the resolver."""
        s0, e0 = span or (min(g[1] for g in n["segments"]), max(g[2] for g in n["segments"]))
        lab = n.get("label_raw") if n.get("label_source") == "text" else None
        a0 = s0
        if lab and not label_omitted:
            j = A.find(lab.encode("utf-8"), s0, e0)
            if j >= 0:
                a0 = j + len(lab.encode("utf-8"))
        if journal:
            omit = sorted([*omit, *folios(a0, e0)])
        addr = "/".join(path)
        first = pk_seen.setdefault(addr, n)
        if first is not n:
            for x in (first, n):
                x["ext"]["identity_pending"] = "address_collision"
        if hasattr(keys, "occurrence"):           # the reference profile (tests) has no resolver input
            occ.append(dict(keys.occurrence(n["node_key"], addr, keys.pexpr_span(th, A, a0, e0, omit), lab),
                            tree_id=tid))
    def inline_rows(ib, line, base, r):
        """The parts of a title line holding the whole act (inline_body): title heading, enacting words,
        articles in print order, signing lines. Returns the first byte not owned."""
        bo = lambda ch: base + len(line[:ch].encode("utf-8"))
        arts = ib["articles"]
        ends = [bo(x[0]) for x in arts[1:]] + [bo(ib["close"]) if ib["close"] else r[1]]
        cut = bo(ib["preamble"]) if ib["preamble"] is not None else bo(arts[0][0])
        t = trim(A, r[0], cut)
        if t:
            child("heading", root, t[0], t[1], ext={"role": "title", "editorial_by": "publisher"},
                  label_source="counted")
        p_ = trim(A, cut, bo(arts[0][0])) if ib["preamble"] is not None else None
        if p_:
            child("preamble", root, p_[0], p_[1], ext={"path": ["pre"], "boundary": "inline"}, label_source="counted")
            counts["preamble"] += 1
        for (ch, num), e1 in zip(arts, ends):
            q = trim(A, bo(ch), e1)
            if not q:
                continue
            path = ["art:%s" % num]
            n = child("provision", root, q[0], q[1], ext={"path": path, "boundary": "inline"})
            lab = re.match(r"Art\.?\s?\d+\s?[º°o]?(?:\s?-\s?[A-Z]{1,2}\b)?", line[ch:])
            n["label_raw"], n["label_source"] = lab.group(0), "text"
            counts["provision"] += 1
            keyp(n, path, q)
        f_ = trim(A, ends[-1], r[1]) if ib["close"] else None
        if f_:
            child("furniture", root, f_[0], f_[1], label_source="counted")
            counts["furniture"] += 1
        return r[1]

    if pend:
        cur = inline_rows(*pend)
    if (whole and not pend and not cols and shims.ACTIVE[0] is None and len(chunks) == 1
            and chunks[0]['path'] == ['text'] and country in sparse.COUNTRIES):
        r = trim(A, max(cur, bpos(chunks[0]['a'])), len(A))
        plan = sparse.plan(A, r, country, rec.get('lang') or '') if r else None
        if plan:
            parents = [root]
            containers = {x.parent for x in plan if x.parent}
            for idx, spec_ in enumerate(plan, 1):
                kind, up, start, stop, lab, path, role = spec_
                ext = {'boundary': 'line'}
                if path:
                    ext['path'] = path
                if role:
                    ext['role'] = role
                n = child(kind, parents[up], start, stop, ext=ext, label_source='text' if lab else 'counted')
                parents.append(n)
                if idx in containers:
                    if kind == 'annex':
                        child('heading', n, start, stop, label_source='counted')
                    elif kind == 'paragraph':
                        n['segments'][0][-1] = 'lead_in'
                    elif kind == 'provision':
                        n['segments'][0][-1] = 'closing'
                if lab:
                    n['label_raw'] = lab
                if kind in counts:
                    counts[kind] += 1
                if kind == 'provision':
                    keyp(n, path, (start, stop))
                elif role == 'caption':
                    counts['caption'] += 1
            # An annex with children is a container, including the cover
            # heading, all chapters and any subordinate annexes.
            ends = [0]+[x.stop for x in plan]
            for idx in range(len(plan), 0, -1):
                up = plan[idx-1].parent
                ends[up] = max(ends[up], ends[idx])
                if parents[idx]['kind'] == 'annex':
                    parents[idx]['segments'][0][2] = ends[idx]
            cur, chunks, whole = len(A), [], False
    for i, c in enumerate(chunks):
        nxa = (bpos(chunks[i + 1]["a"]) + chunks[i + 1].get("inline_start", 0)
               if i + 1 < len(chunks) else len(A))
        a = max(bpos(c["a"]) + c.get("inline_start", 0), cur)
        e = len(A) if i + 1 == len(chunks) else max(min(bpos(c["b"]), nxa), a)
        ctx = c["context"]
        if c.get("expl_end") is not None:
            expl[0], stack = None, []             # a later instrument begins: the explanation is closed
        if c.get("expl_head") is not None:
            # the explanation head: one explanatory division under the root, its head line the heading
            hr = trim(A, max(bpos(c["expl_head"]), cur), bpos(c["expl_head"] + 1))
            if hr:
                tl = trim(A, cur, hr[0])
                if tl:                            # lines before the head the chunk cut left (blank lines only)
                    cur = tl[1]
                od = child("division", root, hr[0], hr[0], ext={"step": "expl", "role": "explanatory"},
                           label_source="counted")
                counts["division"] += 1
                child("heading", od, hr[0], hr[1], label_source="counted")
                expl[0] = od
                cur = hr[1]
                stack = []
                a = max(bpos(c["a"]) + c.get("inline_start", 0), cur)
        # Printed contexts select the anchor. A repeated chapter number
        # after a change of part cannot select the old chapter. Close by
        # actual node ancestry, as for a detached transitional division.
        anchor = expl[0] or root
        for (step, division), incoming in zip(stack, ctx):
            if step != incoming:
                break
            anchor = division
        keep = survival.surviving_depth((d['node_key'] for _, d in stack), anchor['node_key'],
                                        {d['node_key']: d['parent_key'] for _, d in stack}) if stack else 0
        gap = trim(A, cur, a)                     # lines between the last owned piece and this chunk
        if (gap and ctx and keep == len(ctx) and not c.get('display_head')
                and _kind(c['path']) == 'provision' and _repeat_context(A, gap, ctx[-1])):
            keep -= 1
        if len(ctx) > keep and gap and not c.get("display_head"):
            lead, orphan, gap = split_gap(A, gap)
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
                        # The new root child supersedes every enacted ancestor,
                        # even when the next marker repeats a chapter number.
                        keep, base_par = 0, od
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
                        # A chapter change can keep an enclosing part open across
                        # this gap. The detached piece belongs beside the chapters,
                        # not beside (and inside the span of) their common part.
                        shared = stack[keep - 1][1] if keep else (expl[0] or root)
                        child("annex", shared, s1, e1, ext={"path": ["ann:u%d" % (counts["annex"])],
                              "boundary": "unmarked"}, label_source="counted")
                        lst = []
                        continue
                    glab = None
                    if kind_ == "art":
                        opath = ["art:%s" % info[1]]
                    else:
                        opath, glab = gap_path(A, (s1, e1), i)
                        tcount += 1
                        if tcount > 1 and opath[0].startswith("gap:"):
                            opath = ["%s.%d" % (opath[0], tcount)]
                    if expl[0] is not None:
                        # an article explained under the explanation head is a note on that article, not one
                        opath = ["expl"] + opath
                        child("note", opar, s1, e1, ext={"path": opath, "boundary": "unmarked",
                              "role": "explanatory"}, label_source="counted")
                        counts["explanatory"] += 1
                        continue
                    n = child("provision", opar, s1, e1, ext={"path": opath, "boundary": "unmarked"},
                              label_source="counted")
                    if kind_ == "art":
                        m = COMPOUND.match(A[s1:e1].decode("utf-8"))
                        if m:
                            n.update(label_raw=m[1], label_source="text")
                        else:
                            lab_ = article_label(A[s1:e1].decode("utf-8", "replace"), info)
                            if lab_:                  # 'Artikel 6 onvrijwillig ontslag': the label as printed
                                n.update(label_raw=lab_, label_source="text")
                    elif glab:                    # a long article title the boundary rule did not take
                        n.update(label_raw=glab, label_source="text")
                    counts["provision"] += 1
                    counts["unmarked"] += 1
                    keyp(n, opath)
                cur = orphan[1]
        del stack[keep:]
        if len(ctx) > keep:
            # new divisions open: the gap lines are the marker lines the splitter read as their context
            nlev = len(ctx) - keep
            grp = gap_groups(A, gap) if gap else []
            if nlev == 2 and gap and 'inner_head' in c:
                mid = bpos(c['inner_head'])
                heads = [trim(A, gap[0], mid), trim(A, mid, gap[1])]
            elif nlev > 1 and len(grp) >= nlev:     # 'TITULO PRIMERO' then 'CAPITULO PRIMERO': one heading each
                k0 = len(grp) - nlev + 1
                heads = [(grp[0][0], grp[k0 - 1][1])] + grp[k0:]
            else:
                heads = [None] * (nlev - 1) + [gap]
            for j, step in enumerate(ctx[keep:]):
                par = stack[-1][1] if stack else (expl[0] or root)
                hd = heads[j]
                at = hd[0] if hd else (gap[0] if gap else a)
                if j == 0 and c.get('version'):   # the act printed again in a second language: one part
                    d = child('annex', par, at, at, label_source='counted',
                              ext={'path': [step], 'role': 'language_version', 'lang': c['version']})
                    counts['annex'] += 1
                elif j == 0 and c.get('counted_annex') == step:   # an approved document read into its points (LT)
                    if c.get('annex_label'):     # an appendix inside it, read into its own chapters and points
                        d = child('annex', par, at, at, label_source='text', label_raw=c['annex_label'],
                                  ext={'path': c['annex_path']})
                    else:
                        d = child('annex', par, at, at, label_source='counted', ext={'path': [step]})
                    counts['annex'] += 1
                elif j == 0 and 'attachment' in c and hd:
                    d = child('annex', par, at, at, ext={'path': [step]},
                              label_source='text', label_raw=c['attachment'])
                    counts['annex'] += 1
                else:
                    d = child("division", par, at, at, ext={"step": step}, label_source="counted")
                    counts["division"] += 1
                stack.append((step, d))
                if hd and 'cover_folio' in c:
                    split = bpos(c['cover_folio'])
                    child('heading', d, *trim(A, hd[0], split), label_source='counted')
                    child('furniture', d, *trim(A, split, hd[1]), label_source='counted', ext={'role': 'folio'})
                    counts['furniture'] += 1
                elif hd and 'cover_head' in c:    # the annex caption, then the first division line of its text (PL)
                    split = bpos(c['cover_head'])
                    if h0 := trim(A, hd[0], split):
                        child("heading", d, *h0, label_source="counted")
                    for part in display.groups(A, *trim(A, split, hd[1])):
                        child("heading", d, *part, ext={"role": "division_head", "boundary": "unmarked"},
                              label_source="counted")
                elif hd and 'cover_pre' in c:     # the annex caption, then its enabling words 'Na podstawie ...' (PL)
                    split = bpos(c['cover_pre'])
                    if h0 := trim(A, hd[0], split):
                        child("heading", d, *h0, label_source="counted")
                    child("preamble", d, *trim(A, split, hd[1]), ext={"path": [step, "pre"]}, label_source="counted")
                    counts["preamble"] += 1
                elif hd and 'part_note' in c:
                    split = bpos(c['part_note'])
                    child("heading", d, *trim(A, hd[0], split), label_source="counted")
                    child("note", d, *trim(A, split, hd[1]), label_source="counted",
                          ext={"editorial_by": "publisher"})
                elif hd:
                    child("heading", d, hd[0], hd[1], label_source="counted")
            if gap:
                cur = max(cur, gap[1])            # the heading lines are owned (a chunk with no text may follow)
            gap = None
        elif gap:
            a = gap[0]                            # e.g. a "## Article" marker line: part of this chunk
        par = stack[-1][1] if stack else (expl[0] or root)
        r = trim(A, a, e)
        if not r:
            continue
        pages_here = [r] if c.get('folio') else only_pages(*r)
        if pages_here:
            for page in pages_here:
                child('furniture', par, *page, ext={'role': 'folio'}, label_source='counted')
                counts['furniture'] += 1
            cur = r[1]
            continue
        if 'displaced' in c:
            stop = bpos(c['watermark']) if 'watermark' in c else r[1]
            child('unparsed', par, *trim(A, r[0], stop), ext={'reason': 'column_interleave'},
                  quality='parse_partial', label_source='counted')
            counts['unparsed'] = counts.get('unparsed', 0) + 1
            if 'watermark' in c:
                child('furniture', par, *trim(A, stop, r[1]), ext={'role': 'watermark'}, label_source='counted')
                counts['furniture'] += 1
            cur = r[1]
            continue
        if c['path'] == ['parallel_columns']:
            child('unparsed', par, *r, ext={'reason': 'parallel_columns'},
                  quality='parse_partial', label_source='counted')
            counts['unparsed'] = counts.get('unparsed', 0) + 1
            cur = r[1]
            continue
        if c['path'] == ['title']:
            child('heading', par, *r, ext={'role': 'title'}, label_source='counted')
            cur = r[1]
            continue
        if c['path'] == ['table']:
            child('table', par, *r, label_source='counted')
            cur = r[1]
            continue
        if c['path'] == ['subscription']:
            child('furniture', par, *r, ext={'role': 'closing'}, label_source='counted')
            counts['furniture'] += 1
            cur = r[1]
            continue
        if c["path"] in (["contents"], ["notice"], ["correction"], ["footnote"]):
            child("note", par, r[0], r[1], ext={"role": c["path"][0], "editorial_by": "publisher"},
                  label_source="counted")
            cur = r[1]
            continue
        k = "provision" if whole else _kind(c["path"])
        cpath = (["expl"] + list(c["path"])) if expl[0] is not None else c["path"]
        if "parent_attachment" in c:
            pa = c["parent_attachment"]
            cpath = (list(pa) if isinstance(pa, list) else [pa]) + cpath
        following = lines[chunks[i+1]["a"]] if i+1 < len(chunks) and chunks[i+1]["a"] < len(lines) else ""
        if k == "provision" and expl[0] is None and following and r[1] - r[0] <= 600:
            # The page break repeats the heading of the next article, not its text.
            from ..common.boundaries import is_page_carry
            args = A[r[0]:r[1]].decode("utf-8"), following.removeprefix("## "), rec["unit"]
            if is_page_carry(*args) or display.page_carry(*args):
                child("furniture", par, *r, ext={"role": "folio"}, label_source="counted")
                counts["furniture"] += 1
                cur = r[1]
                continue
        if expl[0] is not None and k == "provision":
            folio = display.folio(A, *r) if following.startswith("## Pasal ") else None
            if folio:
                r = trim(A, r[0], folio[0])
            # under the explanation head ('PENJELASAN', 'Toelichting'): the text explaining an article is a
            # note with the explanatory role; the enacted article is the one in the body
            child("note", par, r[0], r[1], ext={"path": cpath, "role": "explanatory"}, label_source="counted")
            counts["explanatory"] += 1
            cur = r[1]
            if folio:
                child("furniture", par, *folio, ext={"role": "folio"}, label_source="counted")
                counts["furniture"] += 1
                cur = folio[1]
            continue
        contents = display.contents(A, *r) if cpath == ["pre"] else None
        if contents:
            toc, heads = contents
            before = trim(A, r[0], toc[0])
            if before:
                child("preamble", par, *before, ext={"path": cpath}, label_source="counted")
                counts["preamble"] += 1
            child("note", par, *toc, ext={"role": "contents", "editorial_by": "publisher"}, label_source="counted")
            for head in heads:
                child("heading", par, *head, ext={"role": "division_head"}, label_source="counted")
            cur = r[1]
            continue
        if (k == "preamble" and cpath == ["pre"]) or (whole and cpath == ["text"]):
            formula = (max(r[0], bpos(c['verb'])), r[1]) if 'verb' in c else formulas.detached(A, *r, whole, country)
            if formula:
                before = trim(A, r[0], formula[0])
                if before:
                    child("preamble", par, *before, ext={"path": ["pre"]}, label_source="counted")
                    counts["preamble"] += 1
                words = trim(A, *formula)
                child("enacting_words", par, *words, label_source="counted")
                cur = words[1]
                r = trim(A, cur, r[1])
                if not r:
                    continue
                if not whole and r[1] - r[0] <= 500 and formulas.DIVISION.match(A[r[0]:r[1]].decode()):
                    for head in display.groups(A, *r):
                        child("heading", par, *head, ext={"role": "division_head"}, label_source="counted")
                    cur = r[1]
                    continue
        extra = []
        facing = None
        if c.get("comparison") is not None and r[0] < bpos(c["comparison"]) < r[1]:
            facing = (bpos(c["comparison"]), r[1])
            r = trim(A, r[0], facing[0])
        if cols and k in ('preamble', 'provision') and (
                following.startswith('## §') or A[r[0]:r[0]+10].startswith('## §'.encode())):
            cut = display.mixed_start(A, *r, ignore=page_rows)
            if cut is not None:
                facing = (cut, r[1])
                r = trim(A, r[0], cut)
                if not r:
                    child('unparsed', par, *facing, ext={'reason': 'column_interleave'},
                          quality='parse_partial', label_source='counted')
                    counts['unparsed'] = counts.get('unparsed', 0) + 1
                    cur = facing[1]
                    continue
        head = display.tail(A, r, following) if not facing and k in ("preamble", "provision") else None
        if head is None and not facing and k in ("provision", "preamble") and ports.on("cap", country, ("me", "mk", "sk")):
            head = captions.carry_head(A, r, following, preamble=k == "preamble")   # next part's title, caption
        if head and (head[0] > r[0] or k == "preamble"):
            r = trim(A, r[0], head[0])
            if not r:
                for part in display.groups(A, *head):
                    child("heading", par, *part, ext={"role": "division_head"}, label_source="counted")
                cur = head[1]
                continue
        else:
            head = None
        if k == "provision" and expl[0] is None:
            intact_end = r[1]
            vn_end = country == 'vn' and (i+1 == len(chunks) or _kind(chunks[i+1]['path']) == 'annex')
            r, extra = closing.close_provision(A, r, vn_end=vn_end,
                                               ordinance=c.get('ordinance') and i+1 == len(chunks),
                                               ie_last=country == 'ie' and i + 1 == len(chunks))
            if country in ("is", "bi", "es") and not extra and i + 1 == len(chunks):
                from .corroborated import closing_start
                cut = closing_start(A, r, country)
                if cut is not None:
                    extra = [("trailing", cut, r[1], None)]
                    r = trim(A, r[0], cut)
            if (country == "lt" and (not extra or extra[0][0] == "trailing" and extra[0][1] >= r[1])
                    and (i + 1 == len(chunks) or _kind(chunks[i + 1]["path"]) == "annex"
                         or chunks[i + 1].get("counted_annex"))):
                cut = merged.lt_signer(A, r)          # the signer lines before an approved document or the end
                if cut is not None:                   # (also above a closing read after them: it opens there, F14)
                    extra = ([("trailing", cut, *extra[0][2:])] + extra[1:]) if extra else [("trailing", cut, r[1], None)]
                    r = trim(A, r[0], cut)
            if (country == "br" and (not extra or extra[0][0] == "trailing")
                    and (i + 1 == len(chunks) or _kind(chunks[i + 1]["path"]) == "annex")):
                from .brnext import closing_start as br_closing   # place-date, office, signer lines (FX1)
                cut = br_closing(A, r)
                if cut is not None and (not extra or cut < extra[0][1]):
                    extra = ([("trailing", cut, *extra[0][2:])] + extra[1:]) if extra else [("trailing", cut, r[1], None)]
                    r = trim(A, r[0], cut)
            if (country in latam.COUNTRIES and (not extra or extra[0][0] == "trailing")
                    and (i + 1 == len(chunks) or _kind(chunks[i + 1]["path"]) == "annex")):
                cut = latam.closing_start(A, r)                   # '----- DADA EN SALA DE SESIONES ...' (FX1)
                if cut is not None and (not extra or cut < extra[0][1]):
                    extra = ([("trailing", cut, *extra[0][2:])] + extra[1:]) if extra else [("trailing", cut, r[1], None)]
                    r = trim(A, r[0], cut)
            if (ports.on("sign", country, ("me", "sk", "mk")) and (not extra or extra[0][0] == "trailing")
                    and (i + 1 == len(chunks) or _kind(chunks[i + 1]["path"]) == "annex"
                         or chunks[i + 1].get("version"))):
                cut = signoff.signoff_start(A, r)     # number, place and date, office, signature, posting record
                if cut is not None:
                    extra = ([("trailing", cut, *extra[0][2:])] + extra[1:]) if extra else [("trailing", cut, r[1], None)]
                    r = trim(A, r[0], cut)
                elif not extra and (sp := signoff.signoff_split(A, r)) is not None:
                    extra = [("trailing", *trim(A, *sp), None), ("annex", *trim(A, sp[1], r[1]), None)]
                    r = trim(A, r[0], sp[0])          # the matter after the signature is an attachment
            # A terminal subscription may follow the attachment. Require the
            # same common cut with and without that block and keep both. Do
            # not reopen continuations, columns, mixed cuts or explanations.
            terminal = i + 1 == len(chunks)
            subscription = (terminal and c.get('label_raw') and len(extra) == 1 and extra[0][0] == 'trailing')
            if not (cols or head) and (not extra or subscription):
                caption_end = (bpos(c.get("caption_end", c["caption"] + 1))
                               if c.get("caption") is not None else None)
                r, cuts = _shared_tail(
                    A, r, rec.get("lang", ""), country,
                    allow_head=bool(following and _kind(chunks[i+1]["path"]) == "provision"),
                    allow_annex=caption_end is None or terminal, terminal=terminal,
                    caption_end=caption_end, quote_state=quote_state,
                    intact_end=intact_end if extra else None)
                extra = cuts + extra
                if (extra and extra[0][0] == 'head' and shims.ACTIVE[0] == 'ja'
                        and e == nxa and chunks[i+1]["context"]
                        and (chunks[i+1]["context"] != ctx[:len(chunks[i+1]["context"])])
                        and not chunks[i+1].get("expl_head")):
                    # The following article opens a recognised division. Leave its
                    # printed chapter line in the heading gap, not the old parent.
                    extra = []
            elif (shims.ACTIVE[0] == 'ko' and not (cols or head) and following
                  and _kind(chunks[i+1]['path']) == 'provision' and c.get('caption') is None
                  and len(extra) == 1 and extra[0][0] == 'head'):
                # A detached live chapter can follow a deleted chapter. Use
                # only the common pair with the exact same final heading.
                body, cuts = _shared_tail(A, (r[0], intact_end), rec.get('lang', ''), country,
                                          allow_head=True, quote_state=quote_state)
                if len(cuts) == 2 and cuts[-1] == extra[0]:
                    r, extra = body, cuts
        if (k == "annex" and country == "ie" and not extra and not facing and all(   # the last attachment:
                not x.get("label_raw") and _kind(x["path"]) != "annex" for x in chunks[i + 1:])):   # notes after it
            cut = closing.ie_schedule_close(A, r)    # seal, signer and note after the last schedule (FX1c)
            if cut is not None:
                r, extra = cut
        if facing:
            extra.append(('mixed', *facing, {}))
        if head:
            extra.append(("head", *head, {}))
        if k == "annex" and shims.ACTIVE[0] == "ko":
            # A paired current / revised comparison is not a series of enacted articles.
            for j_ in range(c["a"] + 1, min(c["b"], len(lines) - 1)):
                if (_KO_SIDE.fullmatch(lines[j_].strip())
                        and "".join(lines[j_ + 1].split()) == "현행개정안" and r[0] < bpos(j_) < r[1]):
                    extra.append(("mixed", bpos(j_), r[1], {}))
                    r = trim(A, r[0], bpos(j_))
                    break
            if (i + 1 == len(chunks) and not extra and not cols and expl[0] is None
                    and not c.get("attached_vn")):
                # A supplement has its own numbering. Inspect only its final
                # article, never the parent hull. Shorten both before keying.
                sub = A[r[0]:r[1]].decode().split("\n")
                mk = addendum_layout(sub, "ko")
                if mk and mk[-1].get("label_raw") and mk[-1]["b"] == len(sub):
                    start = r[0] + sum(len(t.encode()) + 1 for t in sub[:mk[-1]["a"]])
                    body, extra = _shared_tail(A, (start, r[1]), rec.get("lang", ""), country,
                                               allow_annex=True, terminal=True, quote_state=quote_state)
                    r = r[0], body[1]
        if journal and extra:
            # A split chosen inside close_provision can also separate the
            # two rows. Change only adjacent, non-empty partitions.
            for j, (kx, q0, q1, info) in enumerate(extra):
                a = aligned(q0)
                if a == q0:
                    continue
                left, right = extra[j-1][1:3] if j else r
                if left < a < right and (rest := trim(A, left, a)):
                    if j:
                        prev = extra[j-1]
                        extra[j-1] = (prev[0], *rest, prev[3])
                    else:
                        r = rest
                    extra[j] = (kx, a, q1, info)
        if k == "preamble" and country == "id" and not journal and (m_ := _ID_PAGE.match(A, r[0])):
            # the first page number ('-1-') heading the preamble: furniture before it (FX16)
            if rest := trim(A, m_.end(), r[1]):
                child("furniture", par, *trim(A, r[0], m_.end()), ext={"role": "folio"}, label_source="counted")
                counts["furniture"] += 1
                r = rest
        counts[k] += 1
        n = child(k, par, r[0], r[1], ext={"path": cpath})
        lab = c.get("label_raw")
        if lab and lab.encode("utf-8") in A[r[0]:r[1]]:
            n["label_raw"], n["label_source"] = lab, "text"
        else:
            n["label_source"] = "counted"
        if k == "preamble" and country == "id" and not journal:
            # Indonesian considerations and legal bases run over pages: the page numbers ('-2-', '- 3 -') and the
            # running letterhead inside the preamble are furniture there too (FX2 272b28f5, redone by FX16). A
            # preamble is a container: it keeps its words as disjoint segments without roles and each page line is
            # a furniture node after it under the same parent, as journal pages are (never a child of the preamble:
            # C02_content_model, C02_roles); a year of a cited law laid out on its own line is no page (FX1c).
            if pf_spans is None:
                pf_spans = page_furniture.spans(A)
            rs = sorted(running.spans(country, A, r[0], r[1]))
            fp = sorted([(x, y) for x, y in rs if r[0] < x and y <= r[1]]
                        + [(x, y) for x, y, _ in page_furniture.inside(pf_spans, r[0], r[1])
                           if r[0] < x and y <= r[1] and not _id_year_folio(A, x, y)
                           and not any(a < y and x < b for a, b in rs)])
            # the office line over 'REPUBLIK INDONESIA' belongs to the letterhead (one furniture node); the
            # letterhead heading the first page stays the head of the preamble, as printed
            fp, ext_ = [], sorted((_id_pres_start(A, r[0], x), y) for x, y in fp)
            for x, y in ext_:
                if fp and x < fp[-1][1]:
                    fp[-1] = (fp[-1][0], max(fp[-1][1], y))
                elif A[r[0]:x].strip() and (A[r[0]:x].strip().upper() != b'SALINAN' or _ID_PAGE.match(A, x)):
                    fp.append((x, y))
            words, left = [], r[0]
            for x, y in fp + [(r[1], r[1])]:
                if piece := trim(A, left, x):
                    words.append([th, *piece, None])
                left = max(left, y)
            if fp and words:
                n["segments"] = words
                for x, y in fp:
                    child("furniture", par, x, y, ext={"role": "folio"}, label_source="counted")
                    counts["furniture"] += 1
        if k == "annex" and (shims.ACTIVE[0] in ("ko", "ja") or c.get("attached_vn")):
            # '부칙' / '附則' blocks: their numbered articles ('제1조(시행일)', '第2条') are provisions of the block
            sub = A[r[0]:r[1]].decode("utf-8").split("\n")
            mk = marker_layout(sub, 0) if c.get("attached_vn") else addendum_layout(sub, shims.ACTIVE[0])
            owner = n
            if mk and c.get("attached_vn"):
                mixed.chapters(sub, mk)
            if mk:
                offs, p_ = [], r[0]
                for ln_ in sub:
                    offs.append(p_)
                    p_ += len(ln_.encode("utf-8")) + 1
                for c2 in mk:
                    q = trim(A, offs[c2["a"]], offs[c2["b"]] if c2["b"] < len(offs) else r[1])
                    if not q:
                        continue
                    if "chap" in c2:
                        step, pos = c2["chap"]
                        hd = trim(A, offs[pos], q[0])
                        owner = child("division", n, hd[0], hd[0], ext={"step": step}, label_source="counted")
                        counts["division"] += 1
                        child("heading", owner, *hd, label_source="counted")
                    if c2["path"] == ["pre"]:
                        if c.get("attached_vn"):
                            child("heading", n, *q, label_source="counted")
                            continue
                        # the block's head line ('## 부칙(조례 제2406호)', '附　則') is its heading; any words
                        # printed between it and the first article are a provision of the block
                        nl = A.find(b"\n", q[0], q[1])
                        h1 = trim(A, q[0], q[1] if nl < 0 else nl)
                        child("heading", n, h1[0], h1[1], label_source="counted")
                        rest = trim(A, h1[1], q[1])
                        if rest:
                            pp = list(cpath) + ["text"]
                            pn = child("provision", n, rest[0], rest[1], ext={"path": pp, "boundary": "line"},
                                       label_source="counted")
                            counts["provision"] += 1
                            keyp(pn, pp, rest)
                        continue
                    pp = list(cpath) + c2["path"]
                    pn = child("provision", owner, q[0], q[1], ext={"path": pp, "boundary": "line"},
                               label_raw=c2["label_raw"], label_source="text")
                    counts["provision"] += 1
                    keyp(pn, pp, q)
                    if "caption" in c2:
                        h = trim(A, q[0], offs[c2["caption"] + 1])
                        child("heading", pn, *h, label_source="counted", ext={"role": "caption"})
                        counts["caption"] += 1
                        pn["segments"] = [[th, *trim(A, h[1], q[1]), "closing"]]
        if k == "provision":
            body = A[r[0]:r[1]].decode("utf-8").strip()
            if lab and lab in body:
                body = body.split(lab, 1)[1]
            body = re.sub(r"^#+\s*\S*\s*", "", body.strip()) if body.startswith("#") else body
            if c.get("deletion_group") or (len(body) < 80 and REPEALED.match(body.replace("\n", " "))):
                n["state_printed"] = "repealed_marker"
                counts["repealed"] += 1
            h = None
            margins = [(bpos(i)+a, bpos(i)+b) for i, a, b in c.get('margins', ())]
            if margins:
                # One caption, laid out in a narrow column beside the text.
                child('heading', n, *margins[0], label_source='counted', ext={'role': 'caption'},
                      segments=[[th, a, b, None] for a, b in margins])
                counts['caption'] += 1
            elif 'register_caption' in c:
                line, offset, after = c['register_caption']
                h = trim(A, max(r[0], bpos(line)+offset), min(r[1], bpos(after)))
            elif c.get("caption") is not None:     # the caption line printed before the number (IE layout)
                h = trim(A, max(bpos(c["caption"]), r[0]), min(bpos(c.get("caption_end", c["caption"] + 1)), r[1]))
            elif n["label_source"] == "text" and not cols:
                h = caption_line(A, r[0], r[1], lab)
                if h and ports.on("cont", country, ("me", "mk", "sk")) and captions.continues(A, h, r[1]):
                    h = None                      # the article's first sentence, wrapped: not a caption
            elif not lab and not cols:
                h = lead_caption(A, r[0], r[1])
            if h:
                # the caption is the provision's heading; its own words stay its segments, marked by role
                child("heading", n, h[0], h[1], label_source="counted", ext={"role": "caption"})
                counts["caption"] += 1
            pages = []
            interruptions = [(i, i+1, 'furniture') for i in c.get('pages', ())]
            interruptions.extend((a, b, 'furniture') for a, b in c.get('body_pages', ()))
            interruptions.extend((a, b, 'note') for a, b in c.get('editorial', ()))
            for first, stop, kind in sorted(interruptions):
                if bpos(first) < (h[1] if h else r[0]) or bpos(first) >= r[1]:
                    continue
                if span := trim(A, bpos(first), min(r[1], bpos(stop))):
                    if kind == 'furniture':
                        child(kind, n, *span, ext={'role': 'folio'}, label_source='counted')
                        counts['furniture'] += 1
                    else:
                        child(kind, n, *span, label_source='counted',
                              ext={'role': 'editorial', 'editorial_by': 'publisher'})
                    pages.append(span)
            existing = ([h] if h else margins) + pages + folios(*r)
            # Omit only interruptions after the printed address, never an
            # editorial/caption span or a folio a layout reader already cut.
            floor = r[0]
            if lab:
                loc = A.find(lab.encode(), floor, r[1])
                if loc >= 0:
                    floor = loc + len(lab.encode())
            if 'echo_label' in c:
                floor = max(floor, bpos(c['echo_label'][1]+1))
            # country page patterns, then the page numbers and running heads any print source keeps
            # (common/page_furniture.py: whole lines only, evidence from the whole document)
            if pf_spans is None:
                pf_spans = page_furniture.spans(A)
            rs = sorted(running.spans(country, A, floor, r[1]))     # a country span wins over a line inside it
            found = [(x, y, 'folio') for x, y in rs]
            found += [f for f in page_furniture.inside(pf_spans, floor, r[1])
                      if not any(a < f[1] and f[0] < b for a, b in rs)
                      and not (country == "id" and _id_year_folio(A, f[0], f[1]))]
            for x, y, role in sorted(found):
                if any(a < y and x < b for a, b in existing) or x == r[0]:
                    continue
                child('furniture', n, x, y, ext={'role': role}, label_source='counted')
                counts['furniture'] += 1
                pages.append((x, y))
                existing.append((x, y))
            pages.sort()
            if h or margins or pages:
                # A printed folio can interrupt the text even mid-sentence.
                # Keep all continuations, including between consecutive breaks.
                cuts = sorted(existing)
                n['segments'] = []
                starts = [r[0]] + [b for a, b in cuts]
                ends = [a for a, b in cuts] + [r[1]]
                for x, y in zip(starts, ends):
                    role = 'lead_in' if x == r[0] else 'closing' if y == r[1] else 'between'
                    if piece := trim(A, x, y):
                        n['segments'].append([th, *piece, role])
            omit = list(pages)
            both = False
            if lab and margins and 'number_offset' in c:
                start = bpos(c['a']) + c['number_offset']
                omit = sorted([*margins, *pages, (start, start+len(lab.encode()))])
                both = True
            elif lab and 'echo_label' in c:
                # Keep any preceding caption. Only the publisher's marker
                # and its printed echo are outside the enacted words.
                marker, line = c['echo_label']
                start = max(bpos(marker), r[0])
                echo = A.find(lab.encode() + b' ', bpos(line), min(bpos(line+1), r[1]))
                if start < echo and not A[bpos(line):echo].strip():
                    omit.insert(0, (start, echo + len(lab.encode())))
                    both = True
            keyp(n, cpath, r, omit, label_omitted=both)
        cur = r[1]
        for kx, q0, q1, info in extra:          # under the provision's parent: sibling text partitions
            if kx == "disp":                      # 'Disposición final primera.-': a provision of its own
                dn = child("provision", par, q0, q1, ext={"path": info["path"], "boundary": "line"},
                           label_raw=info["label"], label_source="text")
                counts["provision"] += 1
                keyp(dn, info["path"], (q0, q1))
            elif kx == "note":
                child("note", par, q0, q1, ext={"role": "editorial", "editorial_by": "publisher"},
                      label_source="counted")
            elif kx == "mixed":
                child("unparsed", par, q0, q1, ext={"reason": "column_interleave"},
                      quality="parse_partial", label_source="counted")
                counts["unparsed"] = counts.get("unparsed", 0) + 1
            elif kx == "head":                    # 'Rozdział 8.' / 'Postanowienia końcowe'
                for part in display.groups(A, q0, q1):
                    child("heading", par, *part, ext={"role": "division_head", "boundary": "unmarked"},
                          label_source="counted")
            elif kx == "annex":
                counts["annex"] += 1
                child("annex", par, q0, q1, ext={"path": ["ann:c%d" % counts["annex"]], "boundary": "line"},
                      label_source="counted")
            elif kx == "instr":                   # the next instrument printed in the same journal issue
                child("preamble", par, q0, q1, ext={"path": ["pre"], "role": "next_instrument"},
                      label_source="counted")
                counts["preamble"] += 1
            else:                                 # place and date, office, signatures
                child("furniture", par, q0, q1, ext={"role": "closing"}, label_source="counted")
                counts["furniture"] += 1
            cur = q1
    tail = trim(A, cur, len(A))
    if tail:
        child("furniture", root, tail[0], tail[1], label_source="counted")
        counts["furniture"] += 1
    hull = {}
    for n in reversed(nodes):                     # children come after their parents
        container = n["kind"] == "annex" and n["segments"][0][1] == n["segments"][0][2]
        if (n["kind"] == "division" or container) and n["node_key"] in hull:
            n["segments"] = [[th, hull[n["node_key"]][0], hull[n["node_key"]][1], None]]
        segs = [(g[1], g[2]) for g in n["segments"] if g[1] < g[2]]
        if n["node_key"] in hull:                 # its children's bytes (a caption before the own words)
            segs.append(hull[n["node_key"]])
        pk = n["parent_key"]
        if pk and segs:
            s0, e0 = min(x for x, _ in segs), max(y for _, y in segs)
            a0, b0 = hull.get(pk, (s0, e0))
            hull[pk] = (min(a0, s0), max(b0, e0))
    printed.apply(A, nodes, rec.get("lang"))
    for n in nodes:
        del n["_p"]
    tree["root_key"] = root["node_key"]
    out.setdefault("node", []).extend(nodes)
    if occ:
        out.setdefault("occurrence", []).extend(occ)
    st = dict(nodes=len(nodes), provisions=counts["provision"], whole_text=whole, references=0,
              unparsed=counts.get("unparsed", 0), divisions=counts["division"], annexes=counts["annex"], preamble=counts["preamble"],
              repealed_marker=counts["repealed"], unmarked_provisions=counts["unmarked"], front_matter=bool(fm),
              captions=counts["caption"], explanatory_notes=counts["explanatory"],
              print_columns=cols)
    return tid, st


MDH = re.compile(r"^(#{1,6})\s+\S")
_WORDY = re.compile(r"[^\W\d_]{3,}|[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]")


def heading_text_ok(t):
    """A '#' line is a heading only when its text reads as one: a table row ('# | Delete whichever is
    inapplicable.') or an OCR line of figures and stray letters ('# TK33.0353..1015') is not."""
    t = t.lstrip("#").strip()
    return bool(t) and not t.startswith("|") and bool(_WORDY.search(t))


def mdh(line):
    """MDH.match for a line whose text reads as a heading, else None."""
    m = MDH.match(line)
    return m if m and heading_text_ok(line) else None
ANNEX_HEAD = re.compile(r"^#{1,6}\s*(bijlage|anexo|anexos|annex|annexe|anlage|anhang|za[łl][aą]cznik|schedule|appendix|"
                        r"lampiran|allegato|p[řr][íi]loha|liite|mell[ée]klet|anex[aă]|prilog|bilaga|bilag)\b", re.I)


def refine(lines, chunks):
    """Markdown structure the splitter left inside chunks (used only when it gave no context):
    headings of a higher level than the article markers open divisions (their line becomes the
    division heading); annex headings start an annex chunk. Returns (chunks, pre_consumed)."""
    if any(c["context"] for c in chunks):
        return chunks, 0
    lev = [len(MDH.match(lines[c["a"]]).group(1)) for c in chunks
           if c["path"] != ["pre"] and c["a"] < len(lines) and MDH.match(lines[c["a"]])]
    art = min(lev) if lev else None
    out, stack, pre_consumed, nann = [], [], 0, 0

    def push(c, a, b):
        if b > a:
            out.append(dict(c, a=a, b=b, context=[s for _, s in stack]))
    for c in chunks:
        a = c["a"]
        cuts = []
        for i in range(c["a"] + (0 if c["path"] == ["pre"] else 1), min(c["b"], len(lines))):
            m = mdh(lines[i])
            if not m:
                continue
            if ANNEX_HEAD.match(lines[i]) and c["path"][0].split(":")[0] != "ann":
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
                cur = dict(c, path=["ann:%d" % nann], label_raw=None)
        if cur["path"] == ["pre"] and not any(l.strip() for l in lines[a:c["b"]]):
            continue
        if cur["path"][-1:] == ["cont"] and not any(l.strip() for l in lines[a:c["b"]]):
            continue
        push(cur, a, c["b"])
    return out, pre_consumed



IE_CONTENTS = re.compile(r"^(Arrangement of [A-Z][a-z]+|ARRANGEMENT OF [A-Z]+|CONTENTS|Contents)\.?$")
# the column head over a contents list that carries the markers ('Regulation' / '## 1.' / '1. Citation.') (FX2)
IE_COLHEAD = re.compile(r"(?:Regulation|Article|Rule|Paragraph|Bye-law|Byelaw)s?\.?")
IE_SI = re.compile(r"^S\.I\. No\. \d+ of \d{4}\.?$")
IE_NUM = re.compile(r"^(\d+)([A-Z]?)\.(?:\s+\S)")
IE_MARK = re.compile(r"^#{1,6}\s*(\d+)([A-Z]?)\.\s*$")
IE_DIV = re.compile(r"^(PART|Part|CHAPTER|Chapter)\s+([IVXLC]+|\d+[A-Z]?)$")
# the same line with its title after the number, in a listed instrument's body (FX2): 'PART IV Documentation and Record
# Keeping'; a sentence ('Part 2 shall not apply') goes on in lower case and is not one
IE_DIV_TITLED = re.compile(r"^(PART|Part|CHAPTER|Chapter)\s+([IVXLC]+|\d+[A-Z]?)\s+[A-Z][^.;:,]{2,150}$")
IE_ENACT = re.compile(r"\bin exercise of the powers? conferred\b", re.I)   # the enabling words that open the body
IE_SCHED = re.compile(r"^(?:(?:FIRST|SECOND|THIRD|FOURTH|FIFTH|SIXTH|SEVENTH|EIGHTH|NINTH|TENTH) )?SCHEDULE(?: \d+)?$")


def ie_front(fm):
    """The front matter names Ireland or the Irish Statute Book."""
    f = fm or {}
    return f.get("jurisdiction") == "IE" or "irishstatutebook.ie" in str(f.get("official_url", ""))


def ie_marked_contents(lines, a, fm):
    """An Irish instrument whose contents list ('ARRANGEMENT OF REGULATIONS', 'CONTENTS') carries the '## N.' marker
    lines while the body below it prints its numbered provisions without them ('1. These Regulations may be cited
    ...'): the markers are the list's entries, not provisions (FX2). Read as ie_layout reads a listed instrument, from
    the contents line; the lines before it (the 'S.I. No.' line and the title) are the title. None when not so printed."""
    if not ie_front(fm):
        return None
    k = next((i for i in range(a, min(len(lines), a + 80)) if IE_CONTENTS.match(lines[i].strip())
              or IE_COLHEAD.fullmatch(lines[i].strip()) and (j := next((x for x in range(i + 1, len(lines))
                                                                       if lines[x].strip()), None)) is not None
              and IE_MARK.match(lines[j].strip())), None)
    if k is None:
        return None
    si = next((i for i in range(k + 1, len(lines)) if IE_SI.match(lines[i].strip())), None)
    if si is None:
        si = next((i for i in range(k + 1, len(lines)) if IE_ENACT.search(lines[i])), None)
    if si is None:
        return None
    marks = [i for i in range(a, len(lines)) if IE_MARK.match(lines[i].strip())]
    if len(marks) < 2 or not all(k < i < si for i in marks):
        return None
    if not any((m := IE_NUM.match(lines[i].strip())) and m[1] == "1" for i in range(si + 1, len(lines))):
        return None
    ie = ie_layout(lines, k, fm, colhead=True)
    if not ie or not ie[0] or len(ie[1]) < 3:
        return None
    front, chunks = ie
    if any(x.strip() for x in lines[a:k]):
        front = [("heading", a, k, {"role": "title"})] + list(front)
    return front, chunks


def scheduled_regulations(lines, a, fm):
    """In a signed Irish instrument the Schedule may list bare Article references.

    Prefer the numbered regulations only when each marker echoes its body,
    all precede the schedules and a dated seal confirms the subscription.
    Preserve the first printed schedule number even if a map is absent.
    """
    if not ie_front(fm) or 'regulation' not in str(fm.get('title', '')).lower():
        return
    from ..common.boundaries import _quotes
    marks, schedules, q = [], [], []
    seal = None
    for i in range(a, len(lines)):
        t = lines[i].strip()
        if not t:
            continue
        if m := IE_MARK.match(t):
            if q or schedules or m[2] or m[1] != str(len(marks)+1):
                return
            j = next((k for k in range(i+1, min(i+5, len(lines))) if lines[k].strip()), None)
            if j is None or not lines[j].strip().startswith(m[1]+'. '):
                return
            marks.append((i, j))
        elif m := re.fullmatch(r'Schedule ([1-9]\d{0,2})', t):
            if (q or len(marks) < 2 or seal or lines[i-1].strip()
                    or schedules and int(m[1]) != schedules[-1][1]+1):
                return
            schedules.append((i, int(m[1])))
        elif t.lower().startswith('given under ') and 'official seal' in t.lower():
            if q or not schedules or seal or not closing._execution(list(enumerate(lines)), i, t):
                return
            seal = i
        _quotes(q, t)
    if not seal or not any(IE_ENACT.search(t) for t in lines[a:marks[0][0]]):
        return
    body = ie_layout(lines[:schedules[0][0]], a, fm)
    if not body or body[0] or len(body[1]) != len(marks)+1:
        return
    chunks = body[1]
    for c, (i, j) in zip(chunks[1:], marks):
        if not c['a'] <= i < j < c['b']:
            return
        c['echo_label'] = (i, j)
    for k, (i, num) in enumerate(schedules):
        end = schedules[k+1][0] if k+1 < len(schedules) else seal
        chunks.append(dict(path=['sch:'+str(num)], label_raw=lines[i].strip(), context=[], a=i, b=end))
    chunks.append(dict(path=['cont'], label_raw=None, context=[], a=seal, b=len(lines)))
    return chunks


IE_CAP_VERB = re.compile(r"\b(?:means?|has the (?:same )?meanings?|have the (?:same )?meanings?|includes?|shall|may|must|"
                         r"is|are|was|were|will)\b")
IE_CAP_MADE = re.compile(r"^(?:Rules|Regulations|Orders?|Scheme|Bye-?laws)\s+(?:made|given)\s+(?:by|under)\b")


def ie_caption_text(t):
    """A line that can be a provision's printed caption in an instrument without a contents list (FX15): up to 100
    characters, or up to 200 with no verb ('Amendment of Regulation 4 of the Principal Regulations (Authorisation of
    electronic communications networks and services).'); quote marks only balanced and not a definition or the end
    of a quoted amendment ('\u201cPrincipal Regulations\u201d defined.' is a caption, '\u201cAct\u201d means ...' and
    '... 2003.\u201d' are not); never the 'Iris Oifigi\u00fail' notice line."""
    if len(t) > 200 or len(t) > 100 and (IE_CAP_VERB.search(t) or IE_CAP_MADE.search(t)) or "Iris Oifigi" in t:
        return False
    if IE_ENACT.search(t) or re.search(r"\bhereby\b|[:;,]\s*[\u2014\u2013-]*$|[\u2014\u2013]$", t):
        return False                              # the enabling words ('... hereby order as follows:\u2014')
    if "\u201d" in t or '"' in t or "\u201c" in t:
        if t.count("\u201c") != t.count("\u201d") or t.count('"') % 2 or IE_CAP_VERB.search(t):
            return False
        if t.rstrip(" .;,").endswith(("\u201d", '"')) and t.startswith(("\u201c", '"')) or t.startswith(("\u201c(", '"(')):
            return False
    return True


IE_NOTE_HEAD = re.compile(r"EXPLANATORY (?:NOTE|MEMORANDUM)\.?|Explanatory (?:Note|Memorandum)\.?")


IE_NOTE_NOT_PART = re.compile(r"\bnot (?:form )?part of the (?:Instrument|Order|Regulations|Rules)\b", re.I)


def ie_layout(lines, a, fm, colhead=False):
    """An instrument printed as the Irish Statute Book prints it (used only where the splitter found no
    provisions): a contents list ('Arrangement of Regulations', 'CONTENTS') before the line 'S.I. No. N of YYYY',
    (or, when no such line is printed and the front matter names Ireland or the Irish Statute Book, the line with
    the enabling words 'in exercise of the powers conferred'),
    then the body: PART and Chapter lines each with a title line, each provision a caption line and its number
    ('1. (1) These ...', in some files after a '## 1.' marker line), the schedules from a 'SCHEDULE' line on.
    The provisions are the body's marker lines when it has three or more, else the numbered lines that continue
    the count 1, 2, 3 ... (a quoted '“58. The ...' in an amendment starts with a quote mark and is not one).
    Without a contents list (only in a file whose front matter names Ireland or the Irish Statute Book) the
    preamble is everything before the first provision and the provisions are the body's '## N.' marker lines when
    it has two or more (after the line 'S.I. No. N of YYYY' when one is printed before the first marker, else after
    the enabling words 'in exercise of the powers conferred' when they are), and a caption is never the instrument's title line, an upper-case line, a
    line with a closing quote mark (the end of a quoted amendment) or a line over 100 characters; a caption may start with its own number ('1 Citation.').
    Returns (front, chunks) with 0-based line ranges, or None when the file is not so printed."""
    nb = lambda i, d, lo, hi: next((j for j in (range(i + 1, hi) if d > 0 else range(i - 1, lo - 1, -1))
                                    if lines[j].strip()), None)
    k = nb(a - 1, 1, a, len(lines))
    listed = k is not None and (IE_CONTENTS.match(lines[k].strip()) or colhead and IE_COLHEAD.fullmatch(lines[k].strip()))
    if listed:
        si = next((i for i in range(k + 1, len(lines)) if IE_SI.match(lines[i].strip())), None)
        if si is None and ie_front(fm):           # no 'S.I. No.' line: the body opens at the enabling words
            si = next((i for i in range(k + 1, len(lines)) if IE_ENACT.search(lines[i])), None)
        if si is None:
            return None
    else:                                         # no contents list: the body's '## N.' marker lines alone
        if not ie_front(fm):
            return None
        m1 = next((i for i in range(a, len(lines)) if IE_MARK.match(lines[i].strip())), len(lines))
        si = next((i for i in range(a, m1) if IE_SI.match(lines[i].strip())), a - 1)
        if si == a - 1:                           # a contents list before the enabling words is no body
            si = next((i for i in range(a, m1) if IE_ENACT.search(lines[i])), a - 1)
    word = ((lines[k] if listed else "") + " " + str((fm or {}).get("title", ""))).lower()
    step = "reg" if "regulation" in word else "rule" if "rule" in word else "art"
    stops = [i for i in range(si + 1, len(lines)) if IE_SCHED.match(lines[i].strip())]
    end = stops[0] if stops else len(lines)
    marks = [(i, IE_MARK.match(lines[i].strip())) for i in range(si + 1, end) if IE_MARK.match(lines[i].strip())]
    starts = marks if len(marks) >= (3 if listed else 2) else []
    if not listed:
        if not starts:
            return None
        marks = starts
    if not starts:
        want = 1
        for i in range(si + 1, end):
            m = IE_NUM.match(lines[i].strip())
            if m and (int(m[1]) == want and not m[2] or int(m[1]) == want - 1 and m[2]):
                starts.append((i, m))
                want = int(m[1]) + 1
    if len(starts) < 2:
        return None
    divs = [i for i in range(si + 1, end) if IE_DIV.match(lines[i].strip())
            or listed and IE_DIV_TITLED.match(lines[i].strip())]
    titles = {nb(i, 1, si, end) for i in divs if IE_DIV.match(lines[i].strip())}
    chunks, ctx, di, prev = [], [], 0, si
    # after the enabling words ('... hereby make the following Regulations:') the next line is no title: it can be
    # the first provision's caption ('Citation.', 'Citation and commencement') (FX15, TRIAGE4 46337938)
    enact = not listed and 0 <= si < len(lines) and bool(IE_ENACT.search(lines[si])) and not IE_SI.match(lines[si].strip())
    for i, m in starts:
        while di < len(divs) and divs[di] < i:
            dm = IE_DIV.match(lines[divs[di]].strip()) or IE_DIV_TITLED.match(lines[divs[di]].strip())
            if dm[1].lower() == "part":
                ctx = ["part:%s" % dm[2].lower()]
            else:
                ctx = [x for x in ctx if x.startswith("part:")] + ["chap:%s" % dm[2].lower()]
            di += 1
        c0 = nb(i, -1, prev + 1, i)
        t = lines[c0].strip() if c0 is not None else ""
        own = re.match(r"^%s%s\s+(?=[A-Z])" % (m[1], m[2]), t)   # '1 Citation.' before the '## 1.' marker
        cap = c0 if (t and c0 not in titles and not IE_DIV.match(t) and len(t) <= 160
                     and (t[0].isupper() or own and not listed or not listed and t[0] in "\u201c\"" and t[1:2].isupper())
                     and not t.endswith((";", ",", ":")) and (marks is starts or not t.endswith("."))
                     and (listed or ((c0 != nb(si, 1, si, end) or enact) and not t.isupper() and ie_caption_text(t)))
                     or listed and own and t and c0 not in titles and not IE_DIV.match(t) and len(t) <= 160
                     and not t.endswith((";", ",", ":"))) else None
        if cap is not None and not listed and prev != si and (ld := nb(cap, -1, prev + 1, cap)) is not None \
                and re.search(r":\s*[\u2014\u2013-]?$", lines[ld].rstrip()):
            cap = None                            # the item a line ending in a colon introduces ('... deletion of:')
        chunks.append(dict(path=["%s:%s%s" % (step, m[1], m[2].lower())], label_raw="%s%s." % (m[1], m[2]),
                           context=list(ctx), a=cap if cap is not None else i, caption=cap))
        prev = i
    pre_b = min([chunks[0]["a"]] + [d for d in divs if d < chunks[0]["a"]])
    chunks.insert(0, dict(path=["pre"], label_raw=None, context=[], a=si if listed else a))
    bounds = [c["a"] for c in chunks[1:]] + [end]
    for c, nxt in zip(chunks, bounds):           # a chunk ends where the next one or its division lines start
        c["b"] = min([nxt] + [d for d in divs if c["a"] < d < nxt])
    chunks[0]["b"] = pre_b
    # an 'EXPLANATORY NOTE' ('(This note is not part of the Instrument ...)') printed before the first schedule ends
    # the last provision: a note of its own, the schedules after it close it again (FX15, TRIAGE4 1981/316)
    note = None
    if stops and len(chunks) > 1:
        last = chunks[-1]
        note = next((x for x in range(last["a"] + 1, last["b"]) if IE_NOTE_HEAD.fullmatch(lines[x].strip())
                     and any(IE_NOTE_NOT_PART.search(lines[y]) for y in range(x + 1, min(x + 6, last["b"])))), None)
        if note is not None:
            chunks.append(dict(path=["text"], label_raw=None, context=[], a=note + 1, b=last["b"], expl=True,
                               expl_head=note))
            last["b"] = note
    for j, i in enumerate(stops):
        chunks.append(dict(path=["sch:%d" % (j + 1)], label_raw=lines[i].strip(), context=[], a=i,   # printed head (FX2)
                           b=stops[j + 1] if j + 1 < len(stops) else len(lines)))
        if note is not None and j == 0:
            chunks[-1]["expl_end"] = i
    return ([("note", k, si, {"role": "contents"})] if listed else []), chunks


def lead_caption(A: bytes, s: int, e: int):
    """An unnumbered provision opened by a markdown caption heading ('## Vedtak' over the decision's words):
    the heading line is the provision's heading when body text follows it; its byte range, else None."""
    nl = A.find(b"\n", s, e)
    if nl < 0:
        return None
    if not MC.lead_heading(A[s:nl].decode("utf-8", "replace").strip()) or not A[nl:e].strip():
        return None
    return trim(A, s, nl)


def caption_line(A: bytes, s: int, e: int, lab):
    """The caption printed on its own line right after a label line that holds only the label ('Artigo 8.º' then
    'Fiscal Único', '§ 3' then 'Geltungsbereich'), when body text follows it: its byte range, else None. A label
    line with body text after the label ('Art. 2º O Anexo ...') has no caption line."""
    if not lab:
        return None
    ls, p = [], s
    for ln in A[s:e].split(b"\n"):
        # bytes.strip() retains non-breaking spaces. Count decoded text, advance by original bytes.
        if visible := ln.decode("utf-8", "replace").strip():
            ls.append((p, p + len(ln), visible))
        p += len(ln) + 1
    i = 1 if len(ls) > 1 and ls[0][2].startswith("#") and lab not in ls[0][2].lstrip("# ") else 0
    if len(ls) < i + 3 or lab not in ls[i][2]:
        return None
    rest = ls[i][2].split(lab, 1)[1].strip(" *_")
    if rest not in ("", "º", ".º", "°", ".°", "º.", "°.", "."):
        return None
    t = ls[i + 1][2]
    if re.search(r'\b(?:doivent|doit|sont tenus de|est tenu de)\s+\w+', t) and len(t) >= 50:
        return None                 # obligation continued after a page break
    if re.match(r'Traci moc uchwała\b', t, re.I):
        return None
    if t.startswith(lab) or ORD_ART.match(t) or article_line(t):
        return None                               # the body line repeating the number ('Art.4º É de ...')
    adj = A[ls[i + 1][1]:ls[i + 2][0]].count(b"\n") == 1
    if adj and WRAP_SPACES.search(ls[i + 2][2]):
        return None                               # the next line is printed in columns: t opens a sentence
    if (len(t) > 120 or not t[0].isupper() or t.endswith((";", ",", ":", ".", "–", "—")) or t.startswith("#")
            or classify_line(t) or re.match(r"^[IVXLC]+\s*[-–.)]", t)):
        return None
    if wrapped_line(t, ls[i + 2][2], A[ls[i + 1][1]:ls[i + 2][0]].count(b"\n") == 1):
        return None
    r = trim(A, ls[i + 1][0], ls[i + 1][1])
    return r


WRAP_SPACES = re.compile(r"\S {3,}\S")
SUB_START = re.compile(r"^(\(?\d+[a-z]?[.)]|\(?[a-z][.)]|\([ivx]+\)|[-–•*]\s)")


def wrapped_line(t: str, nxt: str, adjacent: bool) -> bool:
    """A line printed as the first line of a wrapped sentence, not a caption: the next line follows with no blank
    line between and starts in lower case ('... sebesar 4% (empat' / 'puluh persen)'), or the line is long (60
    characters or more) and the next line, again with no blank line, is not a numbered sub-unit ('O każdym
    wniesieniu ... informuje Radę Gminy' / 'Lubenia na najbliższej sesji ...'), or the line carries a run of three
    or more spaces between words (justified print: 'Dengan       berlakunya')."""
    if WRAP_SPACES.search(t):
        return True
    if not adjacent:
        return False
    if nxt[:1].islower():
        return True
    return len(t) >= 60 and not SUB_START.match(nxt)


RULE_FILES = [os.path.join(os.path.dirname(os.path.abspath(split_text.__code__.co_filename)), f)
              for f in ("core.py", "families.py")] + [os.path.join(_HERE, "shims.py"),
                                                       os.path.join(_HERE, "closing.py"),
                                                       os.path.join(_HERE, "formulas.py"),
                                                       os.path.join(_HERE, "display.py"),
                                                       os.path.join(_HERE, "nota.py"),
                                                       os.path.join(_HERE, "leads.py"),
                                                       os.path.join(_HERE, "attachments.py"),
                                                       os.path.join(_HERE, "registers.py"),
                                                       os.path.join(_HERE, "designators.py"),
                                                       os.path.join(_HERE, "series.py"),
                                                       os.path.join(_HERE, "ordinals.py"),
                                                       os.path.join(_HERE, "witness.py"),
                                                       os.path.join(_HERE, "side_titles.py"),
                                                       os.path.join(_HERE, "sparse.py"),
                                                       os.path.join(_HERE, "printed.py"),
                                                       os.path.join(_HERE, "mixed.py"),
                                                       os.path.join(_HERE, "merged.py"),
                                                       os.path.join(_HERE, "signoff.py"),
                                                       os.path.join(_HERE, "operands.py"),
                                                       os.path.join(_HERE, "captions.py")] + [
    os.path.join(os.path.dirname(_HERE), 'common', f) for f in ('span_close.py', 'heading_sets.py', 'furniture.py', 'page_furniture.py', 'latin_ordinals.py',
                                                               'execution_formula.py', 'md_series.py', 'md_split.py')]
LABEL_SPEC = "\n".join([KEYLIST.pattern, " ".join(sorted(ANNEX)), REPEALED.pattern, EXPL_LINE.pattern,
                         STRUCT_LINE.pattern, ANNEX_LINE.pattern, COMPOUND.pattern, CITATION.pattern,
                         MDH.pattern, ANNEX_HEAD.pattern, IE_CONTENTS.pattern, IE_SI.pattern, IE_ENACT.pattern,
                         IE_NUM.pattern, IE_MARK.pattern, IE_DIV.pattern, IE_SCHED.pattern,
                         WRAP_SPACES.pattern, SUB_START.pattern, SECT_LINE.pattern, PLAIN_STRUCT.pattern, designators._ES.pattern,
                         designators._ECHO.pattern])
