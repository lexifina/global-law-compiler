"""Post-passes over the splitter's chunks (repo-act layout). Each pass reads only the file's own
lines and moves chunk boundaries or adds chunks at marker lines printed in the text; nothing is
invented. Chunks are dicts path, label_raw, context, a, b (0-based line range [a, b)) and an
optional col (character column on line a where a mid-line marker starts).

Passes, in order:
  contents_runs   a printed table of contents (header line + entries, restarting at the first
                  entry's number) becomes one furniture chunk; marker chunks inside it are dropped.
  tr_madde        Turkish 'MADDE n -' lines start provisions (outside an open quotation); a short
                  heading line just above a MADDE line moves into that provision.
  dash_marks      a line-start article mark whose number is followed by a dash standing apart
                  ('المادة 1- …') opens that article even on a long line, in strict sequence only.
  amend_body      lines quoted by an amending provision ending in ':' stay in it when the next
                  provision continues the sequence; divisions opened by the quoted lines are dropped.
  ocr_section     an OCR-damaged 'SECTION 1' line ('SICCTION L') starts sec:1 when sec:2 follows.
  cz_midline      upper-case 'ČLÁNEK n -' printed mid-line starts that article (documents with
                  line-start ČLÁNEK articles only).
  cz_part_mid     upper-case 'ČÁST <roman>.' printed mid-line after a sentence end opens that part
                  (same documents as cz_midline).
  gr_ordinal      Greek ordinal articles ('Άρθρο πρώτο'); arabic articles after the first ordinal
                  body article are embedded text of the ordinal article.
  im_flat         consolidated acts printed as running paragraphs ('Received Royal Assent:' head
                  or an 'Endnotes ENDNOTES' marker): 'N Title' tokens in strict sequence open
                  sections; SCHEDULE n after the last section opens an annex, endnotes a note.
  numbered        after an enacting formula, numbered sections '1.', '2.' … in strict sequence,
                  when the splitter found fewer; SCHEDULE headings start annex chunks.
  signature_tail  in the last provision, a rule line followed only by unmarked lines ends the
                  provision there (the rest is furniture: signatures, promulgation block).
"""
from __future__ import annotations

import re
import unicodedata

from .lines import kr_list_label
from . import editions
from ..common.heading_sets import headings_for
from ..common.span_close import close_span
from ..common import furniture as _furniture
from ..common import page_furniture as _page_furniture
from ..common import label_numbers as _label_numbers

UNP = "unp"              # path step prefix read by adapter._kind as unparsed (reason after the colon)
FURN = "furn"            # path step prefix read by adapter._kind as furniture
_TRAIL = _furniture.trailing_for(*_furniture._TRAILING.keys())
_FURN_LABEL = lambda t: bool(_furniture._LABEL.match(t))

CONTENTS_HEAD = re.compile(
    r"^\s*(?:#+\s*)?(?:INDICE|Indice|ÍNDICE|Índice|CONTENTS|Contents|TABLE OF CONTENTS|OBSAH(?:\s+STRANA)?|Obsah|"
    r"ARRANGEMENT OF (?:SECTIONS|REGULATIONS|RULES|CLAUSES|ARTICLES)|Arrangement of (?:Sections|Regulations|Rules)|"
    r"ΠΙΝΑΚΑΣ ΠΕΡΙΕΧΟΜΕΝΩΝ|İÇİNDEKİLER)\s*\.?\s*$")
# Take a compound ordinal in full before testing the following title delimiter.
_GR_UNITS = 'πρώτο δεύτερο τρίτο τέταρτο πέμπτο έκτο έβδομο όγδοο ένατο'.split()
_GR_TENS = 'δέκατο εικοστό τριακοστό τεσσαρακοστό πεντηκοστό εξηκοστό εβδομηκοστό ογδοηκοστό ενενηκοστό'.split()
GR_ORD = {s: i for i, s in enumerate(_GR_UNITS, 1)}
GR_ORD.update({'ενδέκατο': 11, 'δωδέκατο': 12})
GR_ORD.update({(t + ' ' + u).strip(): 10*i + j for i, t in enumerate(_GR_TENS, 1)
               for j, u in enumerate([''] + _GR_UNITS)})
GR_ORD.update({'εκατοστό ' + w: 100+n for w, n in GR_ORD.items()})
GR_ORD['εκατοστό'] = 100
_GR_UWORD = '(?:' + '|'.join(_GR_UNITS) + ')'
_GR_SUB = ('(?:' + '|'.join(_GR_TENS) + r')(?:\s+' + _GR_UWORD + ')?|ενδέκατο|δωδέκατο|' + _GR_UWORD)
_ORD = r'εκατοστό(?:\s+(?:' + _GR_SUB + '))?|' + _GR_SUB
_GR_INLINE = re.compile(r'(?<=\S )(Άρθρο)\s*(' + _ORD + r')\s*$')
MARK = re.compile(
    r"^\s*(?:#+\s*)?[“\"]?(Art\.|Art|Articolo|Article|Articulo|Artfculo|Artículo|Άρθρο|Čl\.|ČLÁNEK|Článek|MADDE|"
    r"Section|SECTION|Sec\.|Regulation|Rule)\s*(\d+(?:\.\d+)?[A-Za-z]?|" + _ORD + r")(?=[\s.:\-–]|$)")
_WORD = {"art.": "art", "art": "art", "articolo": "art", "article": "art", "articulo": "art", "artfculo": "art",
         "artículo": "art", "άρθρο": "art", "čl.": "cl", "článek": "cl", "madde": "art", "section": "sec",
         "sec.": "sec", "regulation": "reg", "rule": "rule"}


def mark_key(line):
    m = MARK.match(line)
    if not m:
        return None
    n = " ".join(m.group(2).split())
    return (_WORD.get(m.group(1).lower(), m.group(1).lower()), str(GR_ORD.get(n, n)), n in GR_ORD)


def _norm(line):
    s = unicodedata.normalize("NFC", line).strip()
    s = re.sub(r"[.\s…·_]+\S{0,6}\s*$", "", s) if re.search(r"\.{4,}|…{2,}", s) else s
    return re.sub(r"\s+", " ", s).lower()


def _furn(name, a, b):
    return dict(path=[FURN + ":" + name], label_raw=None, context=[], a=a, b=b)


def _cut(chunks, a, b, new):
    """Replace what chunks cover of lines [a, b) by `new`; chunks starting inside are dropped,
    a chunk starting before a ends at a."""
    out = []
    for c in chunks:
        if c["a"] < a:
            c = dict(c, b=min(c["b"], a))
            out.append(c)
        elif c["a"] >= b:
            out.append(c)
    out.extend(new)
    return sorted(out, key=lambda c: (c["a"], c.get("col", 0)))


_LEAD = re.compile(r"[\s.…·_]*[.…·_]{3,}[\s.…·_]*[^\s.…·_]{0,6}\s*$")
_PAGE = re.compile(r"^\s*(?:\d{1,4}|[ivxlIVXL]{1,6}|Ill|lll)\s*$")


def _tocnorm(line):
    s = unicodedata.normalize("NFC", line)
    s = _LEAD.sub("", s) if re.search(r"[.…·_]{3,}", s) else s
    return re.sub(r"\s+", " ", s).strip().lower()


def contents_runs(lines, chunks, start):
    """One printed contents run: header line, entries from the first marker (key k0) up to the
    line where k0 is printed again (the body). Body headings just above that line that repeat a
    contents line stay with the body."""
    h = next((i for i in range(start, len(lines)) if CONTENTS_HEAD.match(lines[i])), None)
    if h is None:
        return chunks
    f = next((i for i in range(h + 1, min(len(lines), h + 60)) if mark_key(lines[i])), None)
    if f is None:
        return chunks
    k0 = mark_key(lines[f])
    r = next((i for i in range(f + 1, len(lines)) if mark_key(lines[i]) == k0), None)
    if r is None:
        return chunks
    e, p, moved = r, r - 1, 0
    while p > f and moved < 3:                    # body headings printed just above the restart
        ln = lines[p]
        if not ln.strip():
            p -= 1
            continue
        if mark_key(ln) or re.search(r"[.…·_]{3,}", ln):
            break
        t = _tocnorm(ln)
        if len(t) < 6 or not any(_tocnorm(x).startswith(t) for x in lines[h + 1:p] if x.strip()):
            break
        e, p, moved = p, p - 1, moved + 1
    while e < r and not lines[e].strip():
        e += 1
    return _cut(chunks, h, e, [_furn("contents", h, e)])


TR_MADDE = re.compile(r"^(?:MADDE|Madde)\s*(\d+[A-Z]?)\s*(?:[–—-]|$)")
TR_DIV = re.compile(r"^\S.*\b(?:BÖLÜM|KISIM)\s*$")


def _containing(chunks, i):
    for j, c in enumerate(chunks):
        if c["a"] <= i < c["b"] or (c["a"] <= i and j + 1 == len(chunks)):
            return j
    return None


def _tr_head(ln):
    ln = ln.strip()
    return bool(ln) and len(ln) <= 60 and ln[-1] not in ".:;,)" and not TR_MADDE.match(ln) \
        and not TR_DIV.match(ln)


# "Madde 4-6 uyarınca": a range citation of articles, not an article mark
_TR_RANGE = re.compile(r"^\d+[A-Z]?\s*[–—-]\s*\d+[A-Z]?\s*(?:(?:inci|ıncı|üncü|uncu|nci|ncı|ncü|ncu)\s+)?"
                       r"(?:uyarınca|maddeler|gereğince|hükümler|kapsamında)")


def _tr_fold(t):
    """Turkish case folding for the cue words only (İ -> i, I -> ı)."""
    return t.replace("İ", "i").replace("I", "ı").lower()


def _tr_is_range(rest):
    """rest = the text after MADDE: a range citation ("4-6 uyarınca", "4-6 MADDELERİ")?"""
    m = re.match(r"^\d+[A-Z]?\s*[–—-]\s*\d+[A-Z]?\s*", rest)
    return bool(m) and bool(_TR_RANGE.match(rest[:m.end()] + _tr_fold(rest[m.end():])))


def _tr_range_line(lines, i):
    """line i opens with MADDE + a range citation, inline or with the range on the next line."""
    ln = lines[i].lstrip("“\"").strip()
    if ln[:5].upper() != "MADDE":
        return False
    rest = ln[5:].strip()
    if not rest and i + 1 < len(lines):
        rest = lines[i + 1].strip()
    return _tr_is_range(rest)


_TR_CONT = re.compile(r"(?:\s(?:ve|ile|veya|ya da|ile ilgili)|[,\-–])\s*$")


def _tr_after_div_title(lines, lo, top):
    """BÖLÜM / KISIM line, its title (continued while a line ends in 've', 'ile', 'veya' or a comma),
    then one or two short heading lines just above MADDE: returns the first heading line, else None.
    Only used when the title runs over more than one line (the one-line case is read below)."""
    for d in range(max(lo - 1, 0), top):
        ln = lines[d].strip()
        if not (len(ln) <= 40 and TR_DIV.match(ln) and ln == ln.upper()):
            continue
        t = d + 1 + int(d + 1 < top and lines[d + 1].strip() in ("BÖLÜM", "KISIM"))
        if (t == d + 2 and top == t + 4 and lines[t].strip() == lines[t + 2].strip()
                and lines[t].strip().isalpha() and lines[t + 3].strip()[:1].islower()):
            t += 1  # same opening word on wrapped title and following caption
        while t < top and _TR_CONT.search(lines[t].strip()):
            t += 1
        if t == d + 1:
            return None
        p = t + 1
        if 1 <= top - p <= 2 and lines[p].strip()[:1].isupper() and all(_tr_head(lines[q]) for q in range(p, top)):
            return p
        return None
    return None


def _lead_int(t):
    return int(re.match(r"\d+", t).group(0))


def tr_madde(lines, chunks, start):
    printed = lines
    lines = list(lines)
    provisional = set()
    for i in range(start, len(lines)):
        m = re.match(r'^\s*(?:GEÇİC[İI]|Geçici)\s+((?:MADDE|Madde)\b.*)$', lines[i])
        if m:
            provisional.add(i)
            lines[i] = m[1]
    for i in range(start, len(lines) - 1):        # "MADDE" alone, its number on the next line
        if (lines[i].strip() in ("MADDE", "Madde") and re.match(r"^\d+[A-Z]?\s*[–—-]", lines[i + 1].strip())
                and not _tr_is_range(lines[i + 1].strip())):
            lines[i] = "MADDE " + lines[i + 1].strip()
        # Join a wrapped ordinal and division marker in the detection copy only.
        if (lines[i + 1].strip() in ("BÖLÜM", "KISIM") and re.fullmatch(
                r"(?:BİRİNCİ|İKİNCİ|ÜÇÜNCÜ|DÖRDÜNCÜ|BEŞİNCİ|ALTINCI|YEDİNCİ|SEKİZİNCİ|DOKUZUNCU|ONUNCU)",
                lines[i].strip())):
            lines[i] = lines[i].strip() + " " + lines[i + 1].strip()
    marks = [i for i in range(start, len(lines)) if TR_MADDE.match(lines[i].lstrip("“\""))
             and not _tr_is_range(lines[i].lstrip("“\"")[5:].strip())]
    merged = []                                   # a chunk opened on a range citation joins the one before
    for c in chunks:
        if merged and c["a"] >= start and _tr_range_line(lines, c["a"]):
            merged[-1] = dict(merged[-1], b=c["b"])
        else:
            merged.append(c)
    chunks = merged
    if len(marks) < 2:
        return chunks
    depth, inside, ok, divs = 0, set(), [], []
    for i in range(start, len(lines)):
        ln = lines[i]
        if i in marks:
            n = _lead_int(TR_MADDE.match(ln.lstrip("“\"")).group(1))
            quoted = ln.lstrip().startswith(("“", "\""))
            if not quoted and i not in provisional and depth > 0 and ok and n == _lead_int(TR_MADDE.match(lines[ok[-1]]).group(1)) + 1:
                depth = 0                         # an unclosed quote ("…" closed by a straight mark) ends at the next article
            if depth > 0 or quoted:
                inside.add(i)
            else:
                ok.append(i)
        elif depth == 0 and len(ln.strip()) <= 40 and TR_DIV.match(ln.strip()) and ln.strip() == ln.strip().upper():
            divs.append(i)
        depth = max(0, depth + ln.count("“") - ln.count("”"))
    out = []
    for c in chunks:                              # a chunk opened on a quoted MADDE joins the one before
        if c["a"] in inside and out:
            out[-1] = dict(out[-1], b=c["b"])
        else:
            out.append(c)
    chunks = out
    starts = {c["a"] for c in chunks}
    for i in ok:
        if i in starts:
            continue
        j = _containing(chunks, i)
        if j is None:
            continue
        c = chunks[j]
        n = TR_MADDE.match(lines[i]).group(1)
        chunks[j:j + 1] = [dict(c, b=i), dict(path=["art:" + n], label_raw=lines[i].lstrip("“\"")[:5] + " " + n,
                                               context=list(c["context"]), a=i, b=c["b"])]
    for j, c in enumerate(chunks):
        # Detection normalizes a wrap and spacing. Preserve the actual
        # marker even when a later citation matches the normalized form.
        i = c['a']
        if i in ok and c['path'][0].startswith('art:'):
            label = re.match(r'(?:MADDE|Madde)\s*(\d+[A-Z]?)', '\n'.join(printed[i:i + 2]).lstrip())
            if label and c['path'][0] == 'art:' + label[1]:
                chunks[j] = dict(c, label_raw=label[0])
    for j, c in enumerate(chunks):                # "GEÇİCİ" on the line above MADDE n: provisional article gec:n
        i = c["a"]
        if i in ok and (i in provisional or i > start and lines[i - 1].strip().upper() in ("GEÇİCİ", "GEÇICI")):
            n = TR_MADDE.match(lines[i].lstrip("“\"")).group(1)
            # Keep the printed prefix, case, spaces and wrap in the label.
            top = i if i in provisional else i - 1
            label = re.match(r"(?:GEÇİC[İI]|Geçici)\s+(?:MADDE|Madde)\s*\d+[A-Z]?",
                             "\n".join(printed[top:i + 2]).lstrip())
            chunks[j] = dict(c, path=["gec:" + n], label_raw=label[0] if label else None, gec=True)
    for j, c in enumerate(chunks):                # a heading line or two just above MADDE belongs to it
        if j == 0 or c["a"] not in ok:
            continue
        lo = max(chunks[j - 1]["a"] + 1, start)
        a = top = c["a"] - 1 if c.get("gec") and c["a"] not in provisional else c["a"]
        hp = _tr_after_div_title(lines, lo, top)
        if hp is not None:
            chunks[j - 1] = dict(chunks[j - 1], b=min(chunks[j - 1]["b"], hp))
            chunks[j] = dict(c, a=hp, head_from=c["a"])
            continue
        for take in (2, 1):
            p = top - take
            if p < lo or not lines[p].strip()[:1].isupper() or not all(_tr_head(lines[q]) for q in range(p, top)):
                continue
            q = p - 1
            prev = lines[q].strip() if q >= 0 else ""
            # A division display followed by its own title, then a distinct article caption.
            if take == 2 and q in divs and lines[p + 1].strip()[:1].isupper() and not _TR_CONT.search(lines[p].strip()):
                continue
            if q < lo or not prev or prev[-1] in ".:;)" or TR_DIV.match(prev) or (q >= 1 and TR_DIV.match(lines[q - 1].strip())):
                a = p
                break
        if c.get("gec") and a == top and top - 1 >= lo and _tr_head(lines[top - 1]) \
                and lines[top - 1].strip()[:1].islower() and top - 2 >= lo and _tr_head(lines[top - 2]) \
                and lines[top - 2].strip()[:1].isupper():
            a = top - 2                           # a two-line heading ("Uygulamaya" / "geçiş durumu") above GEÇİCİ
        if c["a"] == ok[0] and a < top:
            # The gazette title of the instrument, sometimes wrapped just
            # after the issuing authority, is not the first article caption.
            # Retain any subsequent caption (e.g. Kuruluş or Amaç).
            for p in range(a, top):
                if re.search(r"\b(?:yönetmeliği|yönetmelik|tebliğ|tüzük|tüzüğü)$",
                             _tr_fold(lines[p].strip())):
                    a = p + 1
        if a < c["a"]:
            chunks[j - 1] = dict(chunks[j - 1], b=min(chunks[j - 1]["b"], a))
            chunks[j] = dict(c, a=a, head_from=c["a"])
    return _tr_divisions(lines, chunks, divs) if ok else chunks


def _tr_divisions(lines, chunks, divs):
    """KISIM / BÖLÜM lines outside quotations open divisions: the chunk holding the line ends there
    and the chunks after it carry the division as context (counted: part:n, chap:n within a part)."""
    if not divs or any(c["context"] for c in chunks):
        return chunks
    steps, part, chap, ctx = {}, 0, 0, []
    for d in divs:
        if lines[d].strip().endswith("KISIM"):
            part, chap = part + 1, 0
            ctx = ["part:%d" % part]
        else:
            chap += 1
            ctx = ctx[:1] if ctx and ctx[0].startswith("part:") else []
            ctx = ctx + ["chap:%d" % chap]
        steps[d] = list(ctx)
    out, cur = [], []
    for c in chunks:
        inner = [d for d in divs if c["a"] < d < c["b"]]
        if inner and not c["path"][0].startswith(FURN):
            out.append(dict(c, b=inner[0], context=list(cur)))
            cur = steps[inner[-1]]
            continue
        before = [d for d in divs if d <= c["a"]]
        if before and c["path"][0] not in ("pre",) and not c["path"][0].startswith(FURN):
            cur = steps[before[-1]]
            out.append(dict(c, context=list(cur)))
        else:
            out.append(c)
    return out


OCR_SEC = re.compile(r"^\s*S[I1l]?C+TION\s+([L1Il])[.,]?\s+\S")


def ocr_section(lines, chunks, start):
    """'SICCTION L That …' is printed where 'SECTION 1.' stands: it starts sec:1 when sec:2 is
    the first section the splitter found and no sec:1 exists."""
    secs = [c for c in chunks if c["path"] and c["path"][0].startswith("sec:")]
    if not secs or secs[0]["path"][0] != "sec:2" or any(c["path"][0] == "sec:1" for c in chunks):
        return chunks
    lim = secs[0]["a"]
    i = next((i for i in range(start, lim) if OCR_SEC.match(lines[i])), None)
    if i is None:
        return chunks
    j = _containing(chunks, i)
    c = chunks[j]
    chunks[j:j + 1] = [dict(c, b=i), dict(path=["sec:1"], label_raw=None, context=list(c["context"]), a=i, b=c["b"])]
    return [x for x in chunks if x["b"] > x["a"]]


CZ_MID = re.compile(r"(?<=\S )ČLÁNEK (\d+[a-z]?) [-–] (?=[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ])")
CZ_START = re.compile(r"^\s*ČLÁNEK (\d+[a-z]?) [-–] ")


def cz_midline(lines, chunks, start):
    if sum(1 for ln in lines[start:] if CZ_START.match(ln)) < 5:
        return chunks
    have = {c["path"][0] for c in chunks if c["path"]}
    for i in range(start, len(lines)):
        for m in CZ_MID.finditer(lines[i]):
            key = "art:" + m.group(1)
            if key in have:
                continue
            j = _containing(chunks, i)
            if j is None:
                continue
            c = chunks[j]
            if c["path"][0].startswith(FURN):
                continue
            have.add(key)
            new = dict(path=[key], label_raw="ČLÁNEK " + m.group(1), context=list(c["context"]), a=i,
                       b=c["b"], col=m.start())
            chunks[j:j + 1] = [dict(c, b=i + 1, end_col=m.start()), new]
    for i in range(start, len(lines)):
        m = CZ_START.match(lines[i])
        if not m or "art:" + m.group(1) in have:
            continue
        j = _containing(chunks, i)
        if j is None or chunks[j]["a"] == i or chunks[j]["path"][0].startswith(FURN):
            continue
        c = chunks[j]
        have.add("art:" + m.group(1))
        new = dict(path=["art:" + m.group(1)], label_raw="ČLÁNEK " + m.group(1), context=list(c["context"]),
                   a=i, b=c["b"])
        chunks[j:j + 1] = [dict(c, b=i), new]
    return chunks


_CZ_BARE = re.compile(r"\s*(?:#{1,6}\s+)?(Článek|Čl\.|ČLÁNEK) (\d{1,6})\s*$")
_CZ_END = re.compile(r"(?<=[.!?] )(Článek|Čl\.|ČLÁNEK) (\d{1,6})$")


def cz_end_number(lines, chunks, start):
    """A bare article label joined to the preceding sentence. Require matching
    neighbouring displays, a single gap of one, and a separate caption paragraph."""
    for j in range(len(chunks) - 2, -1, -1):
        p, q = chunks[j:j + 2]
        n = _num(p)
        if (not n or _num(q) != n + 2 or not p['path'][0].startswith('art:')
                or not q['path'][0].startswith('art:') or p["b"] > q["a"] or any(x.strip() for x in lines[p["b"]:q["a"]])
                or p.get('end_col') or q.get('col') or p.get('join')):
            continue
        l, r = (_CZ_BARE.fullmatch(lines[x['a']]) for x in (p, q))
        if not l or not r or l[1] != r[1]:
            continue
        hits = []
        for i in range(p['a'] + 1, p['b'] - 4):
            m = _CZ_END.search(lines[i].rstrip())
            if m and l[1] == m[1] and m[2] == str(n + 1):
                caption = lines[i + 2].strip()
                if (not lines[i + 1].strip() and not lines[i + 3].strip()
                        and 3 <= len(caption) <= 120 and caption[0].isupper()
                        and caption[-1].isalpha() and lines[i + 4].strip()):
                    hits.append((i, m))
        if len(hits) == 1:
            i, m = hits[0]
            c = dict(a=i, col=m.start(), b=p['b'], path=['art:' + m[2]],
                     label_raw=m[0], context=list(p['context']))
            chunks[j:j + 1] = [dict(p, b=i + 1, end_col=m.start()), c]
    return chunks


CZ_OCR_CL = re.compile(r"^[^\wč]{0,2}\w?\s*č[il]{1,2}\.\s*(\d+)\s+[A-ZÚČŘŠŽÁÉÍÓ]")
_DOTS = re.compile(r"^\s*[.…]{10,}\s*$")


def cz_ocr_cl(lines, chunks, start):
    """A scanned Czech text read as one whole text: 'čl. 3 Title' lines (the OCR also gives 'či.',
    'čil.', a stray mark before) at line start, with a capital after the number, at least 3 of them
    with increasing numbers, start art:n; a line of 10 or more dots after the last one ends it."""
    if len(chunks) != 1 or chunks[0]["path"] != ["text"]:
        return chunks
    c = chunks[0]
    marks, last = [], 0
    for i in range(max(c["a"], start), min(c["b"], len(lines))):
        m = CZ_OCR_CL.match(lines[i])
        if m and int(m.group(1)) > last:
            marks.append((i, m.group(1)))
            last = int(m.group(1))
    if len(marks) < 3:
        return chunks
    out = [dict(c, b=marks[0][0])]
    end = min(c["b"], len(lines))
    dots = next((i for i in range(marks[-1][0] + 1, end) if _DOTS.match(lines[i])), None)
    for k, (i, n) in enumerate(marks):
        b = marks[k + 1][0] if k + 1 < len(marks) else (dots if dots is not None else c["b"])
        label = re.search(r'č[il]{1,2}\.\s*\d+', lines[i])[0]
        out.append(dict(path=["art:" + n], label_raw=label, context=[], a=i, b=b))
    if dots is not None:
        out.append(_furn("closing", dots, c["b"]))
    return out


CZ_PART_MID = re.compile(r"(?<=[.!?] )ČÁST ([IVXLC]+)\. (?=[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ]{2})")


def cz_part_mid(lines, chunks, start):
    """Upper-case 'ČÁST <roman>.' printed mid-line after a sentence end, followed by an upper-case
    title, opens that part: the provision ends at the mark and the following provisions that the
    splitter left in the previous part move to it (documents with line-start ČLÁNEK articles and
    parts read from line-start marks only)."""
    if sum(1 for ln in lines[start:] if CZ_START.match(ln)) < 5:
        return chunks
    seen = {c["context"][0] for c in chunks if c.get("context")}
    if not any(s.startswith("part:") for s in seen):
        return chunks
    for i in range(start, len(lines)):
        for m in CZ_PART_MID.finditer(lines[i]):
            step = "part:" + m.group(1).lower()
            if step in seen:
                continue
            j = _containing(chunks, i)
            if j is None:
                continue
            c = chunks[j]
            if not c["path"] or c["path"][0].startswith(FURN) or not c.get("context") \
                    or not c["context"][0].startswith("part:") or c["b"] != i + 1:
                continue
            old = c["context"][0]
            seen.add(step)
            chunks[j] = dict(c, end_col=m.start())
            k = j + 1
            while k < len(chunks) and chunks[k].get("context") and chunks[k]["context"][0] == old:
                chunks[k] = dict(chunks[k], context=[step] + list(chunks[k]["context"][1:]))
                k += 1
    return chunks


CZ_PART_LINE = re.compile(r"^\s*ČÁST [IVXLC]+\.")


def _cz_caption(t):
    t = t.strip()
    return (3 <= len(t) <= 80 and t == t.upper() and re.fullmatch(r"[^\W\d_][^\W\d_ ,\-–]*(?:[ ,\-–]+[^\W\d_]+)*", t) is not None
            and not t.startswith(("ČLÁNEK", "ČÁST")))


def cz_part_gap(lines, chunks, start):
    """Czech statutes with line-start 'ČLÁNEK n - TITLE' articles: an upper-case caption printed
    above an article belongs to it, and text printed between a 'ČÁST <roman>.' title and the first
    article of that part is an introductory paragraph, neither the division heading nor a numbered article."""
    if sum(1 for ln in lines[start:] if CZ_START.match(ln)) < 5:
        return chunks
    out = []
    for j, c in enumerate(chunks):
        prev = out[-1] if out else None
        a = c["a"]
        if prev is None or not c["path"] or not c["path"][0].startswith("art:") or a >= len(lines) \
                or not CZ_START.match(lines[a]) or not c.get("context"):
            out.append(c)
            continue
        if prev.get("context") != c["context"]:
            gap = [i for i in range(prev["b"], a) if lines[i].strip()]
            if len(gap) >= 2 and CZ_PART_LINE.match(lines[gap[0]]):
                rest = gap[1:]
                if _cz_caption(lines[rest[-1]]):
                    c = dict(c, a=rest[-1], head_from=a)
                    rest = rest[:-1]
                if rest:
                    out.append(dict(path=["intro:1"], label_raw=None, context=list(c["context"]), a=rest[0], b=c["a"]))
        elif prev["path"] and prev["path"][0].startswith("art:") and prev["b"] <= a \
                and not any(lines[i].strip() for i in range(prev["b"], a)):
            body = [i for i in range(prev["a"] + 1, prev["b"]) if lines[i].strip()]
            if len(body) >= 2 and _cz_caption(lines[body[-1]]) and not lines[body[-1] - 1].strip():
                t = body[-1]
                out[-1] = dict(prev, b=t)
                c = dict(c, a=t, head_from=a)
        out.append(c)
    return out


CZ_PAIR = re.compile(r"^Čl\. (\d{1,5})[-–](\d{1,5}) (.{3,160}?)(?=\s*[.…]{2})")


def cz_topics(lines, chunks, start):
    """A contents range 'Čl. n-m Topic ...' can label a group of two articles.
    Confirm both body numbers and the displayed title; keep the body spelling.
    The title may share a line with the preceding text or the next article.
    """
    titles = {}
    for i in range(start, len(lines)):
        if not lines[i].startswith("Čl. "):
            continue
        m = CZ_PAIR.match(lines[i])
        if m and int(m[2]) == int(m[1]) + 1:
            titles['art:' + m[1]] = (i, 'art:' + m[2], m[3].upper())
    if not titles:
        return chunks
    for j in range(len(chunks) - 2, 0, -1):
        p, c, nxt = chunks[j - 1:j + 2]
        key = c['path'][0] if c['path'] else ''
        if key not in titles or not c.get('context') or c['context'] != nxt.get('context'):
            continue
        toc, end, title = titles[key]
        row = c.get('head_from', c['a'])
        col = c.get('col', 0)
        if (nxt['path'] != [end] or toc >= row or row >= len(lines) or p.get('context') != c['context']
                or not re.match(r'ČLÁNEK \d+ ?[-–] ', lines[row][col:])):
            continue
        # Find the last nonblank text before the body marker.
        i, prefix = row, lines[row][:col].rstrip()
        while not prefix and i > p['a']:
            i -= 1
            prefix = lines[i].rstrip()
        k = len(prefix) - len(title)
        if k < 0 or (k and not prefix[k-1].isspace()):
            continue
        text = prefix[k:]
        if not text.isupper() or (text != title and (len(title) < 16 or
                sum(a != b for a, b in zip(title, text)) != 1)):
            continue
        if i < p['a'] or (i == p['a'] and k <= p.get('col', 0)):
            continue
        if i < p['b']:
            if k:
                chunks[j - 1] = dict(p, b=i + 1, end_col=k)
            else:
                chunks[j - 1] = dict(p, b=i)
                chunks[j - 1].pop('end_col', None)
        ctx = c['context'] + ['sect:' + key[4:] + '-' + end[4:]]
        chunks[j] = dict(c, a=row, context=ctx)
        chunks[j + 1] = dict(nxt, context=ctx)
    return chunks


_LOWER_MARK = re.compile(r"^\s*(?:άρθρο|article|articolo|artículo|artigo|section|art\.)\s+(\d+)\b")


def _num(c):
    m = re.match(r"^(?:art|sec):(\d+)$", c["path"][0]) if c["path"] else None
    return int(m.group(1)) if m else None


def inline_refs(lines, chunks, start):
    """A provision opened by a lower-case marker word whose number breaks the sequence of its
    neighbours is a cross-reference starting a printed line: its lines stay with the previous chunk."""
    k = 1
    while k < len(chunks) - 1:
        c, p, q = chunks[k], chunks[k - 1], chunks[k + 1]
        n, np_, nq = _num(c), _num(p), _num(q)
        if (n is not None and np_ is not None and nq is not None and not c.get("col")
                and _LOWER_MARK.match(lines[c["a"]]) and np_ < nq and not (np_ < n < nq)
                and p["b"] == c["a"]):
            chunks[k - 1:k + 1] = [dict(p, b=c["b"], **({"end_col": c["end_col"]} if "end_col" in c else {}))]
            continue
        k += 1
    return chunks


def gr_ordinal(lines, chunks, start):
    """Ordinal articles (Άρθρο πρώτο, δεύτερο …): each is an outer provision; numbered articles
    printed between them are words of the ordinal article (a ratified text)."""
    marks = {i: m for i in range(start, len(lines)) if (m := MARK.match(lines[i]))
             and m[1] == "Άρθρο" and " ".join(m[2].split()) in GR_ORD}
    pos = list(marks)
    if not pos:
        return chunks
    mids = []
    for i in range(start, len(lines)):
        m = _GR_INLINE.search(lines[i])
        if m:
            mids.append((i, m.start(), m))
    furn = [c for c in chunks if c["path"][0].startswith(FURN)]
    body = [i for i in pos if not any(f["a"] <= i < f["b"] for f in furn)]
    if not body:
        return chunks
    a0 = body[0]
    keep = [c for c in chunks if c["a"] < a0]
    if keep and not keep[-1]["path"][0].startswith(FURN):
        keep[-1] = dict(keep[-1], b=min(keep[-1]["b"], a0))
    starts = [(i, None, marks[i]) for i in body] + [x for x in mids if x[0] > a0]
    starts.sort(key=lambda x: (x[0], x[1] or 0))
    new = []
    for n, (i, col, marker) in enumerate(starts):
        b = starts[n + 1][0] + (1 if starts[n + 1][1] is not None else 0) if n + 1 < len(starts) else len(lines)
        raw = lines[i][marker.start(1):marker.end(2)]
        c = dict(path=["art:" + str(GR_ORD[" ".join(marker[2].split())])], label_raw=raw, context=[], a=i, b=b)
        if col is not None:
            c["col"] = col
        if n + 1 < len(starts) and starts[n + 1][1] is not None:
            c["end_col"] = starts[n + 1][1]
        new.append(c)
    return keep + new


GR_DIV = re.compile(r"^\s*(ΜΕΡΟΣ|ΚΕΦΑΛΑΙΟ)\s+([Α-Ω]{1,3})[’'ʹ΄]?\s*$")
_GR_U = {"Α": 1, "Β": 2, "Γ": 3, "Δ": 4, "Ε": 5, "ΣΤ": 6, "Ζ": 7, "Η": 8, "Θ": 9}
_GR_T = {"Ι": 10, "Κ": 20, "Λ": 30, "Μ": 40}


def gr_numeral(t):
    """Greek alphabetic numeral of 1..49 ('Α', 'ΣΤ', 'ΙΑ', 'Κ'), or None."""
    n = 0
    if t and t[0] in _GR_T:
        n, t = _GR_T[t[0]], t[1:]
    if not t:
        return n or None
    return n + _GR_U[t] if t in _GR_U else None


def _apply_divs(chunks, divs, steps):
    """Division lines open divisions: the chunk holding a line ends there, the lines up to the next
    chunk are the heading, and later chunks carry the division as context."""
    out, cur = [], []
    for c in chunks:
        before = [d for d in divs if d <= c["a"]]
        body = c["path"][0] not in ("pre", "text") and not c["path"][0].startswith(FURN)
        if before and body:
            cur = steps[before[-1]]
        inner = [d for d in divs if c["a"] < d < c["b"]]
        if inner and not c["path"][0].startswith(FURN):
            out.append(dict(c, b=inner[0], context=list(cur) if body else c["context"]))
            cur = steps[inner[-1]]
            continue
        out.append(dict(c, context=list(cur)) if before and body else c)
    return out


def gr_divisions(lines, chunks, start):
    """Greek 'ΜΕΡΟΣ Α’' / 'ΚΕΦΑΛΑΙΟ Β’' lines standing alone (the contents print them with a colon
    and title) open part:n and chap:n (chapters counted within a part). Only lines that continue the
    numbering are read (ΜΕΡΟΣ n+1, ΚΕΦΑΛΑΙΟ n+1 or Α’ after a new part), so a quoted division in an
    amending article is not taken. A contents run that ends below the first such line ends there."""
    if any(c["context"] for c in chunks):
        return chunks
    divs, steps, part, chap = [], {}, 0, 0
    previous = 0
    for i in range(start, len(lines)):
        m = GR_DIV.match(lines[i])
        n = gr_numeral(m.group(2)) if m else None
        level = m.group(1) if m else None
        # Some decrees switch from an ordinal in the opening part to
        # letters later on. Require the following first chapter as anchor.
        if not m and not part and not chap and lines[i].strip() in ('ΜΕΡΟΣ ΠΡΩΤΟ', 'ΜΕΡΟΣ ΠΡΩΤΟΝ'):
            if any((h := GR_DIV.match(s)) and h.groups() == ('ΚΕΦΑΛΑΙΟ', 'Α')
                   for s in lines[i + 1:i + 6]):
                level, n = 'ΜΕΡΟΣ', 1
        if n is None:
            continue
        j = _containing(chunks, i)
        if j is not None and chunks[j]["path"] == [FURN + ":contents"]:
            c = chunks[j]
            if any(":" in x or re.match(r"^\s*Άρθρο\s*\d", x) for x in lines[i + 1:min(c["b"], len(lines))]):
                continue
        if level == "ΜΕΡΟΣ" and n == part + 1:
            part, previous, chap = n, chap, 0
            steps[i] = ["part:%d" % part]
        elif level == "ΚΕΦΑΛΑΙΟ" and (n == chap + 1 or (not chap and n == previous + 1)):
            chap = n
            steps[i] = (["part:%d" % part] if part else []) + ["chap:%d" % chap]
        else:
            continue
        divs.append(i)
    if len(divs) < 2:
        return chunks
    out = []
    for c in chunks:
        if c["path"] == [FURN + ":contents"] and any(c["a"] < d < c["b"] for d in divs):
            c = dict(c, b=next(d for d in divs if c["a"] < d < c["b"]))
        out.append(c)
    # A part title and a chapter title can precede the same article.
    # Mark only a contiguous pair of successive nesting levels in a gap.
    result = _apply_divs(out, divs, steps)
    last = start
    for c in result:
        if len(c['context']) == 2:
            gap = [i for i in divs if last <= i < c['a']]
            if len(gap) == 2 and [steps[i] for i in gap] == [c['context'][:1], c['context']]:
                c['division_marks'] = gap
        last = c['b']
    return result


KO_ADD = re.compile(r"^##\s+부\s*칙(?=\s|\(|<|$)")


KO_LIST = re.compile(r"^(?:\[별표\s*\d+\]\s+|별표_\d+_|\[별지\s*제\d+호\s*서식\])\s*\S")


def ko_lists(lines, chunks, start):
    # Detached one-line schedules and forms after the last commencement clause.
    if not chunks:
        return chunks
    c = chunks[-1]
    if c["path"] != ["text"] and _kindstep(c) != "prov":
        return chunks
    cuts = []
    for i in range(min(c["b"], len(lines)) - 1, c["a"], -1):
        if not lines[i].strip():
            continue
        if not KO_LIST.match(lines[i].strip()):
            break
        cuts.append(i)
    if not cuts or not any("시행" in x for x in lines[c["a"]:cuts[-1]]):
        return chunks
    cuts.reverse()
    return chunks[:-1] + [dict(c, b=cuts[0])] + [
        dict(path=["ann:ko%d" % n], label_raw=kr_list_label(lines[a].strip()), context=[], a=a, b=b)
        for n, (a, b) in enumerate(zip(cuts, cuts[1:] + [c["b"]]), 1)]


def ko_addenda_div(lines, chunks, start):
    """Korean '## 부 칙' (addenda) heading lines: the chunk holding one ends there and the chunks after
    the n-th carry the context add:n; the heading line and its plain repeat are the division heading."""
    if any(c["context"] for c in chunks):
        return chunks
    divs = [i for i in range(start, len(lines)) if KO_ADD.match(lines[i])]
    if not divs:
        return chunks
    steps = {d: ["add:%d" % (k + 1)] for k, d in enumerate(divs)}
    starts = sorted(c["a"] for c in chunks)
    extra = []
    for k, d in enumerate(divs):
        # an addendum with no article chunk of its own: its text (after the heading line and its
        # plain repeat) is one provision of that addendum, so consecutive addenda stay apart
        end = min([x for x in starts if x > d] + divs[k + 1:k + 2] + [len(lines)])
        s = d + 1
        head = re.sub(r"^#+\s*", "", lines[d]).strip()
        while s < end and not lines[s].strip():
            s += 1
        if s < end and lines[s].strip() and head.startswith(lines[s].strip()):
            s += 1
        while s < end and not lines[s].strip():
            s += 1
        body = [x for x in lines[s:end] if x.strip() and not x.lstrip().startswith("#")]
        if s < end and body:
            extra.append(dict(path=["add:%d" % (k + 1), "sole"], label_raw=None, context=[], a=s, b=end))
    chunks = sorted(chunks + extra, key=lambda c: c["a"])
    return _apply_divs(chunks, divs, steps)


PAGE_OF = re.compile(r"^\s*(?:Ver\.\s*[\d-]+\s+)?Pa[gaq]e \d{1,4} of \d{1,4}\s*$")


def page_lines(lines, chunks, start):
    """A 'Page 2 of 13' line inside a provision is page furniture; the provision goes on after it
    as a further segment of the same provision node (the publisher's file breaks the unit there)."""
    out = []
    for c in chunks:
        if _kindstep(c) != "prov":
            out.append(c)
            continue
        cur = c
        for i in range(c["a"] + 1, min(c["b"], len(lines))):
            if PAGE_OF.match(lines[i]) and i >= cur["a"]:
                out.append(dict(cur, b=i))
                out.append(_furn("page", i, i + 1))
                # the provision goes on after the page line: the same node, a further segment
                cur = dict(c, label_raw=None, a=i + 1, join=True)
        out.append(cur)
    return [x for x in out if x["b"] > x["a"]]


def page_furniture(lines, chunks, start):
    """Page numbers, running heads and gazette page heads printed inside a provision (common/page_furniture.py:
    whole lines, evidence from the whole document) are page furniture, as in page_lines: the provision goes on
    after them as a further segment of the same node."""
    import bisect
    found = [f for f in _page_furniture.spans("\n".join(lines).encode("utf-8")) if f[2] in ("folio", "running_head")]
    if not found:
        return chunks
    starts, p = [], 0
    for t in lines:
        starts.append(p)
        p += len(t.encode("utf-8")) + 1
    at = {bisect.bisect_right(starts, s) - 1 for s, _e, _r in found}
    out = []
    for c in chunks:
        if _kindstep(c) != "prov":
            out.append(c)
            continue
        cur = c
        for i in range(c["a"] + 1, min(c["b"], len(lines))):
            if i in at and i >= cur["a"]:
                out.append(dict(cur, b=i))
                # in the host's divisions, so that the provision going on after it stays the same node
                out.append(dict(_furn("page", i, i + 1), context=list(c.get("context") or [])))
                cur = dict(c, label_raw=None, a=i + 1, join=True)
                cur.pop("division_marks", None)     # the divisions are open already: never open them twice
        out.append(cur)
    return [x for x in out if x["b"] > x["a"]]


CMT_DATE = re.compile(r"^[A-Z .,]+,\s+[A-Z]+\s+\d{1,2},\s+\d{4}\s*$")
CMT_TO = re.compile(r"^\s*To the President and Members")


def committee_report(lines, chunks, start):
    """Last provision: a place-and-date line ('CHICAGO, JANUARY 18, 2023') followed within three text
    lines by 'To the President and Members …' starts the committee report printed after the
    ordinance; the report is a note."""
    if not chunks or _kindstep(chunks[-1]) != "prov":
        return chunks
    c = chunks[-1]
    hi = min(c["b"], len(lines))
    for i in range(c["a"] + 1, hi):
        if CMT_DATE.match(lines[i]):
            nxt = [q for q in range(i + 1, hi) if lines[q].strip()][:3]
            if any(CMT_TO.match(lines[q]) for q in nxt):
                chunks[-1] = dict(c, b=i)
                chunks.append(dict(path=["note:committee_report"], label_raw=None, context=list(c["context"]),
                                   a=i, b=c["b"]))
                return chunks
    return chunks


FI_SIGN = re.compile(r"^\s*(?:(?:Helsingissä|Naantalissa|Kultarannassa)\s+\d{1,2}\s+päivänä\s+\S+\s+\d{4}"
                     r"|Helsingfors\s+den\s+\d{1,2}\s+\S+\s+\d{4})\s*$")


FORMULA = re.compile(r"(?:hereby\s+enacted|Enacted\s+by|BE IT ENACTED|Be it enacted|make[s]?\s+the\s+following|"
                     r"following\s+(?:Regulations|Rules|Order)|hereby\s+made)", re.I)
SCHED = re.compile(r"^\s*(?:THE\s+)?(?:(?:FIRST|SECOND|THIRD|FOURTH|FIFTH|SIXTH|SEVENTH|EIGHTH|NINTH|TENTH)\s+)?"
                   r"SCHEDULE\b[^a-z]{0,40}$")
_NUM = r"(?:\(\s?1\s?\)|[A-Z\[“\"‘(—]|$)"


def _sec_re(tok):
    return re.compile(r"^\s{0,60}(?:\S[^\d\n]{0,40}?\s{2,})?\[?\s?" + tok + r"\s?\.\s*(?:\d{1,2}\s?\[|" + _NUM + ")")


def _sec_bare(tok):
    """'1 Title', '8 Offences by bodies corporate' (number, one space, a capitalised short heading line).
    A line ending in a full stop is a sentence (an amendment footnote '5 Subsection (1A) was amended by …'),
    not a heading."""
    return re.compile(r"^\s{0,3}" + tok + r" [A-Z][a-z][^\n]{0,90}?[^,;:.\s]\s*$")


def _fill(furn, a, b):
    """Furniture chunks inside [a, b) with the lines between them as preamble chunks."""
    out, cur = [], a
    for c in sorted(furn, key=lambda c: c["a"]):
        if c["a"] > cur:
            out.append(dict(path=["pre"], label_raw=None, context=[], a=cur, b=c["a"]))
        out.append(dict(c, b=min(c["b"], b)))
        cur = max(cur, c["b"])
    if cur < b:
        out.append(dict(path=["pre"], label_raw=None, context=[], a=cur, b=b))
    return out


def _formula(lines, start, span=6):
    """First enacting formula at or after start, also when printed over several short lines.
    Returns (index of the line where the formula ends, rest of that line after it)."""
    for i in range(start, len(lines)):
        first = lines[i].strip()
        if not first:
            continue
        parts, offs, pos = [], [], 0
        for j in range(i, min(i + span, len(lines))):
            t = lines[j].strip()
            offs.append((pos, j, t))
            parts.append(t)
            pos += len(t) + 1
        m = FORMULA.search(" ".join(parts))
        if m and m.start() < len(first):
            for o, j, t in offs:
                if o <= m.end() <= o + len(t):
                    return j, t[m.end() - o:]
    return None, ""


def _sec_head(tok):
    """'4. Saving for certain activities': number, full stop, a capitalised heading with no closing stop."""
    return re.compile(r"^\s{0,3}" + tok + r"\.\s+[A-Z][a-z][^\n]{0,80}?[^,;:.\s]\s*$")


_GAP_HEAD = re.compile(r"^[A-Z][a-z][^\d\n]{2,80}?(?:[^,;:.\s]|\setc\.)\s*$")


def _gap_run(lines, i, j, num):
    """Fallback for _gap_heads: the one run of heading-shaped lines inside the gap that follows a line
    ending a sentence and is followed by a body line opening with a capital letter ('Subject to …');
    the run's first line (a cross-heading above the heading, if printed) opens the missing section.
    Only when another part of the text cites the missing number ('Article 3(a) does not apply')."""
    cite = re.compile(r"\b(?:[Aa]rticle|[Ss]ection|[Rr]egulation|[Pp]aragraph)\s+" + num + r"(?![\d.])")
    if not any(cite.search(x) for x in lines[:i] + lines[j:]):
        return []
    runs, k = [], i + 1
    while k < j:
        if _GAP_HEAD.match(lines[k].strip()):
            e = k
            while e + 1 < j and _GAP_HEAD.match(lines[e + 1].strip()):
                e += 1
            prev, nxt = lines[k - 1].rstrip(), lines[e + 1].strip() if e + 1 < j else ""
            if k - 1 > i and prev.endswith((".", ";")) and re.match(r"^[A-Z][a-z]+\s+[a-z]", nxt):
                runs.append(k)
            k = e + 1
        else:
            k += 1
    return runs


def _gap_heads(lines, found):
    """Where one number is missing between two found sections (n, n+2), the one unnumbered heading
    line between them that is directly followed by a '(1)' paragraph opens section n+1."""
    out = list(found[:1])
    for (i, v), (j, w) in zip(found, found[1:]):
        if v.isdigit() and w.isdigit() and int(w) == int(v) + 2:
            cand = []
            for k in range(i + 1, j):
                if _GAP_HEAD.match(lines[k].strip()):
                    q = k + 1
                    while q < j and not lines[q].strip():
                        q += 1
                    if q < j and re.match(r"^\s*\(\s?1\s?\)\s", lines[q]):
                        cand.append(k)
            if not cand:
                cand = _gap_run(lines, i, j, str(int(v) + 1))
            if len(cand) == 1:
                out.append((cand[0], str(int(v) + 1)))
        out.append((j, w))
    return out


# Provincial acts: the layout may place a marginal caption in the left column
# and an amendment footnote between consecutive sections of the right column.
_PK_OPEN = re.compile(r'^\s*(?:Short\s+title\b[^\d\n]{0,48}?\s+)?\[?\s*(1\s*\.)\s*'
                      r'(?:Short\s+title\b[^.\d\n]{0,80}\.\s*[-—–]{1,3}\s*)?'
                      r'(?:\(\s*1\s*\)\s*)?This\s+(?:Act|Ordinance)\s+(?:may|shall)\s+be\s+called\b', re.I)
_PK_NEXT = re.compile(r'^\s*(?:[A-Z][^\d\n]{0,46}?\s{2,})?\[?\s*(([1-9]\d{0,2})(-?[A-Z])?\s*\.)'
                      r'\s*(?=\d{1,2}\s*\[|\(|[A-Z\[“"‘—]|$)')
_PK_FN = re.compile(r'(?:Subs?(?:tituted)?\b|See\s+(?:now|also)\b|(?:Inserted|Omitted|Added|Deleted|'
                    r'Repealed|Renumbered|Submitted|Amended)\s+(?:vide|by|under)\b|Add\.\s*Ibid)', re.I)


_KP_PAGE = re.compile(r'^\s*\d+\s*\|\s*P\s*a\s*g\s*e\s+(THE KHYBER PAKHTUNKHWA .+)$')


_KP_MARGINAL = re.compile(r'^(([1-9]\d{0,2})\.)\s+[A-Z].{0,95}\bPakhtunkhwa\.?\s+Act\s+No\b'
                          r'.{1,23}of (\d{4})[.,]')
_KP_ISSUE = re.compile(r'(\d+)?KHYBER.{0,42}GAZET.{1,5}E[XK]TRAORDINARY,.{0,32}?'
                       r'(\d[\dQ]\d\d)[.,](\d+)?')


def _kp_gazette(lines, chunks):
    """Repeated amendment captions in an extraordinary issue.

    Two series must agree independently: the marginal captions naming
    one Act year and the alternating page folios of the same issue year.
    Bare decimals inside a substituted table do not advance the former.
    """
    anchors = [(j, c['a']) for j, c in enumerate(chunks) if c['path'] == ['sec:1']
               and _PK_OPEN.match(lines[c['a']])]
    if len(anchors) != 1:
        return
    j, a = anchors[0]
    close = [i for i in range(a+1, len(lines)-1)
             if lines[i].strip() == 'BY ORDER OF MR. SPEAKER'
             and ' '.join(lines[i+1].split()) == 'PROVINCIAL ASSEMBLY OF KHYBER']
    if len(close) != 1:
        return
    end = close[0]
    starts = {a: ('sec:1', _PK_OPEN.match(lines[a])[1]), end: ('furn:signature', None)}
    years, issue, pages = set(), set(), []
    section = 1
    for i in range(a+1, end):
        line = ' '.join(lines[i].split())
        if m := _KP_MARGINAL.match(line):
            section += 1
            if int(m[2]) != section:
                return
            years.add(m[3])
            starts[i] = (f'sec:{section}', m[1])
        elif 'KHYBER' in line and 'GAZET' in line:
            m = _KP_ISSUE.fullmatch(line.replace(' ', ''))
            if not m or bool(m[1]) == bool(m[3]):
                return
            issue.add(m[2].replace('Q', '0'))
            pages.append((i, int(m[1] or m[3])))
        elif re.match(r'^(?:THE )?(?:SCHEDULE|Schedule)\b', line):
            return
    if section < 3 or len(years) != 1 or len(issue) != 1 or len(pages) < 2:
        return
    for k, (i, number) in enumerate(pages):
        if number != pages[0][1] + k:
            return
        starts[i] = ('furn:page', None)
        after = next((x for x in range(i+1, end) if lines[x].strip()), end)
        starts.setdefault(after, (None, None))
    return chunks[:j] + _page_series(dict(context=[]), starts, len(lines))


def _ba_amending(lines, chunks, start):
    """Assembly print with the amending section on its own line, the
    amended section in the margin, then a separate distribution list."""
    t = [' '.join(l.split()) for l in lines]
    ix = [i for i in range(start, len(t)) if t[i]]
    notices = [k for k, i in enumerate(ix) if t[i].startswith('No.PAB/Legis:')]
    if len(notices) < 2:
        return chunks
    notice = notices[1]
    if (notice < 6 or notice + 1 == len(ix) or
            not t[ix[notice + 1]].startswith('A copy is forwarded ')):
        return chunks
    secretary = notice - (2 if t[ix[notice - 1]].isdigit() else 1)
    name = ix[secretary - 1]
    if (t[ix[secretary]] != 'Secretary.' or not t[name].isupper() or
            len(lines[name]) - len(lines[name].lstrip()) < 30):
        return chunks
    hosts = [k for k in range(notices[0] + 1, secretary - 1)
             if re.fullmatch(r'[0-9]{1,3}\.', t[ix[k]])]
    if len(hosts) < 2 or not re.fullmatch(
            r'It is hereby enacted as follows:([ ]?[-—])?', t[ix[hosts[0] - 1]]):
        return chunks
    starts = {start: ('pre', None), name: (FURN + ':signature', None),
              ix[notice]: ('note:distribution', None)}
    for n, k in enumerate(hosts, 1):
        caption = r'Short title\b' if n == 1 else r'(Amendment|Substitution|Insertion) of\b'
        if t[ix[k]] != f'{n}.' or not re.match(caption, t[ix[k + 1]], re.I):
            return chunks
        starts[ix[k]] = ('sec:' + str(n), t[ix[k]])
    # The printed sheet number can interrupt a quotation or table.
    # Only split an increasing run, never an isolated numeral in a table.
    pages = [k for k in range(notices[0] + 1, len(ix)) if re.fullmatch(r'[0-9]{1,3}', t[ix[k]])]
    if len(pages) >= 2 and all(int(t[ix[k]]) == int(t[ix[pages[0]]]) + n
                               for n, k in enumerate(pages)):
        for k in pages:
            if k < secretary - 1:
                starts[ix[k]] = (FURN + ':page', None)
                if k >= hosts[0]:
                    starts.setdefault(ix[k + 1], (None, None))
                else:
                    starts.setdefault(ix[k + 1], ('pre', None))
    return _page_series(dict(context=[]), starts, len(lines))


def _kp_pages(lines, chunks):
    """Require a repeated title and parenthesized enactment number together.
    The page notation may be spaced out when the folio reaches ten.
    """
    if gazette := _kp_gazette(lines, chunks):
        return gazette
    marks = {}
    for i, line in enumerate(lines[:-1]):
        if '|' not in line or not (m := _KP_PAGE.match(line)):
            continue
        sub = lines[i+1].strip()
        if re.fullmatch(r'\(KHYBER PAKHTUNKHWA (?:ACT|ORDINANCE) NO\. [IVXLCDM]+ OF \d{4}\)', sub):
            marks[i] = (' '.join(m[1].split()), sub)
    if len(marks) < 2 or len(set(marks.values())) != 1:
        return chunks
    out = []
    for c in chunks:
        path = c['path'][0]
        if not path.startswith(('sec:', 'sch:')) or c.get('join') or c.get('end_col') is not None:
            out.append(c)
            continue
        a, b = c['a'], c['b']
        part = c
        for i in range(a + 1, b - 1):
            if i not in marks:
                continue
            if any(x.strip() for x in lines[part['a']:i]):
                out.append(dict(part, b=i))
            out.append(dict(_furn('page', i, i+2), context=c['context']))
            ann = path.startswith('sch:')
            part = dict(c, a=i+2, col=0, path=[path if ann else 'continue'],
                        label_raw=None, join=not ann, resume_annex=ann)
        if part is c or any(x.strip() for x in lines[part['a']:b]):
            out.append(part)
    return out


def pk_sections(lines, chunks, start):
    """Require an operative short title plus at least the next printed section.

    The generic splitter can otherwise number citations at wrapped 'section'
    lines or date references in the schedule. Do not overwrite a fuller run.
    """
    anchors = [(i, m) for i in range(start, len(lines)) if (m := _PK_OPEN.match(lines[i]))]
    if len(anchors) != 1:
        return chunks
    a, first = anchors[0]
    marks = [(a, '1', first[1])]
    n, stop, suffix = 1, len(lines), ''
    candidates = []
    for i in range(a + 1, len(lines)):
        if SCHED.match(lines[i]):
            stop = i
            break
        m = _PK_NEXT.match(lines[i])
        if m and not _PK_FN.match(lines[i], m.end()):
            candidates.append((i, int(m[2]), (m[3] or '').lstrip('-'), m[1]))
    for j, (i, num, sub, lab) in enumerate(candidates):
        if sub:
            if num != n or sub <= suffix:
                continue
        elif num != n + 1:
            # No synthetic section for a gap. Require support on both sides.
            if not (n >= 2 and num == n + 2 and j + 1 < len(candidates)
                    and candidates[j + 1][1] == num + 1):
                continue
        marks.append((i, str(num) + sub, lab))
        n, suffix = num, sub
    if n < 2 or len(marks) < sum(_kindstep(c) == 'prov' and c['a'] < stop for c in chunks):
        return chunks
    keep = _fill([c for c in chunks if c['path'][0].startswith(FURN) and c['a'] < a], start, a)
    for k, (i, val, lab) in enumerate(marks):
        end = marks[k + 1][0] if k + 1 < len(marks) else stop
        keep.append(dict(path=['sec:' + val], label_raw=lab, context=[], a=i, b=end))
    # Keep distinct schedules as in numbered(), not repeated page headers.
    seen, sch = set(), []
    for i in range(stop, len(lines)):
        if SCHED.match(lines[i]):
            key = ' '.join(lines[i].split()).removeprefix('THE ').rstrip('.:')
            if key not in seen:
                sch.append(i)
                seen.add(key)
    for k, (a, b) in enumerate(zip(sch, sch[1:] + [len(lines)])):
        keep.append(dict(path=['sch:' + str(k + 1)], label_raw=None, context=[], a=a, b=b))
    return keep


def _mh_sections(lines, chunks):
    """In a Bombay Act the marginal caption, number and amendment
    superscript can occupy a whole line. Require both a printed table
    and the complete remaining series (including deleted sections)."""
    secs = [c for c in chunks if c['path'][0].startswith('sec:')]
    if not secs or secs[0]['path'] != ['sec:1']:
        return chunks
    t = [l.strip() for l in lines]
    a = secs[0]['a']
    toc = [i for i in range(a) if t[i] == 'CONTENTS']
    if len(toc) != 1:
        return chunks
    i = toc[0]
    table = next((j for j in range(i + 1, min(i + 7, a)) if t[j] == 'SECTIONS.'), None)
    if table is None:
        return chunks
    seq, end = [], None
    f, _ = _formula(lines, table)
    for j in range(table + 1, f if f is not None else a):
        if not t[j] and seq:
            break
        if m := re.match(r'^(\d+A?)\.\s+(.+)', t[j]):
            seq.append((m[1], '[Deleted]' in m[2]))
            end = j + 1
    prefix = [c['path'][0][4:] for c in secs]
    if prefix != [n for n, _ in seq[:len(prefix)]]:
        return chunks
    plain = [n for n, _ in seq if n.isdigit()]
    if plain != list(map(str, range(1, len(plain) + 1))):
        return chunks
    out = []
    for c in chunks:
        if c['path'] == ['pre'] and c['a'] <= i and c['b'] >= end:
            if c['a'] < i:
                out.append(dict(c, b=i))
            out.append(dict(c, a=i, b=end, path=['note:contents']))
            if end < c['b']:
                out.append(dict(c, a=end))
            continue
        if c is secs[-1]:
            for n, deleted in seq[len(prefix):]:
                mark = re.compile(r'^(?:\D{1,40}\s{2,})?(†?)' + n + r'\.\s*(.*)$')
                hits = []
                for j in range(c['a'] + 1, c['b']):
                    if m := mark.match(t[j]):
                        if deleted:
                            if m[2].startswith('[') and 'Deleted' in m[2]:
                                hits.append(j)
                        elif not m[1] and (_sec_re(n).match(lines[j]) or (
                                m[2].isdigit() and len(m[2]) <= 2 and j+1 < c['b'] and t[j+1].startswith('['))):
                            hits.append(j)
                if len(hits) != 1:
                    return chunks
                out.append(dict(c, b=hits[0]))
                c = dict(c, a=hits[0], path=['sec:' + n], label_raw=n + '.')
        out.append(c)
    return out


def _mh_pages(lines, chunks):
    """Page-local amendment apparatus ends at the next running head
    or the terminal imprint, not necessarily at the next section."""
    out = []
    for c in chunks:
        if not c['path'][0].startswith('sec:'):
            out.append(c)
            continue
        cuts = {c['a']: (c['path'][0], c.get('label_raw'))}
        last = c['a']
        for i in range(last + 1, c['b']):
            line = lines[i].strip()
            imprint = line.startswith('PRINTED AT THE GOVERNMENT CENTRAL PRESS,')
            if not imprint and not re.fullmatch(
                    r'(?:\d{4}\s*:\s*Bom\. [IVXLC]+\]\s+Maharashtra .+ Act\s+\d+|'
                    r'\d+\s+Maharashtra .+ Act\s+\[\d{4}\s*:\s*Bom\. [IVXLC]+)', line):
                continue
            for j in range(last + 1, i - 1):
                if re.fullmatch(r'(?:[IVXL]+ of\s+)?1', lines[j].strip()) and re.match(
                        r'For Statement of Objects and Reasons|(?:Section \d+|The word|These words|This )'
                        r'.*?\b(?:was|were) (?:renumbered|substituted|inserted|amended|deleted)', lines[j+1].strip()):
                    cuts[j] = ('note:amendment', None)
                    break
            cuts[i] = (FURN + (':printer' if imprint else ':page'), None)
            if imprint:
                break
            last = next((j for j in range(i+1, c['b']) if lines[j].strip()), c['b'])
            if last < c['b'] and not (last + 1 == c['b'] and lines[last].strip().isdigit()):
                cuts[last] = (None, None)
        out.extend(_page_series(c, cuts, c['b']) if len(cuts) > 1 else [c])
    return out


def numbered(lines, chunks, start):
    """Numbered sections after the enacting formula, in strict sequence 1, 2, … (or nA after n)."""
    nprov = sum(1 for c in chunks if c["path"][0] not in ("pre", "text") and not c["path"][0].startswith(FURN))
    f, tail = _formula(lines, start)
    if f is None:
        return chunks
    found, n, last = [], 1, None
    for i in range(f, len(lines)):
        ln = lines[i]
        if i == f and not re.match(r"^[^0-9]{0,12}$", tail):
            continue
        toks = [(str(n), str(n))] + ([(re.escape(last) + "A", last + "A")] if last and not last.endswith("A") else [])
        if n == 1:
            toks.append((r"[!lI]", "1"))
        if n > 2 and found:
            toks.append((str(n + 1), str(n + 1)))     # one number lost in the print (heading form only)
        for tok, val in toks:
            if val == str(n + 1) and not _sec_head(tok).match(ln):
                continue
            if _sec_re(tok).match(ln) or _sec_bare(tok).match(ln):
                if val == str(n + 1):
                    n += 1
                found.append((i, val))
                if val.endswith("A"):
                    last = val
                else:
                    last, n = val, n + 1
                break
    if len(found) < 3 or len(found) <= 2 * nprov:
        return chunks
    found = _gap_heads(lines, found)
    a0 = found[0][0]
    keep = _fill([c for c in chunks if c["path"][0].startswith(FURN) and c["a"] < a0], start, a0)
    sch = [i for i in range(found[-1][0] + 1, len(lines)) if SCHED.match(lines[i])]
    new = []
    for k, (i, val) in enumerate(found):
        b = found[k + 1][0] if k + 1 < len(found) else (sch[0] if sch else len(lines))
        # A section can follow a marginal caption. Keep literal punctuation;
        # do not pass a normalized or interpolated OCR number off as printed.
        match = re.match(r'^\s{0,60}(?:\S[^\d\n]{0,40}?\s{2,})?\[?\s?('
                         + re.escape(val) + r'(?:\s?\.|(?=\s|$)))', lines[i])
        new.append(dict(path=["sec:" + val], label_raw=match[1] if match else None, context=[], a=i, b=b))
    for k, i in enumerate(sch):
        new.append(dict(path=["sch:" + str(k + 1)], label_raw=None, context=[], a=i,
                        b=sch[k + 1] if k + 1 < len(sch) else len(lines)))
    return keep + new


def signature_tail(lines, chunks, start):
    """Last provision: a rule line followed only by unmarked lines ends it at the rule."""
    if not chunks:
        return chunks
    c = chunks[-1]
    if c["path"][0] in ("pre", "text") or c["path"][0].startswith(FURN) or c["path"][0].split(":")[0] in ("sch", "ann"):
        return chunks
    for i in range(c["a"] + 1, min(c["b"], len(lines))):
        if re.match(r"^\s*(?:-{3,}|\*{3,}|_{3,})\s*$", lines[i]):
            rest = lines[i + 1:c["b"]]
            if any(mark_key(x) or re.match(r"^#{1,6}\s", x) for x in rest):
                return chunks
            chunks[-1] = dict(c, b=i)
            chunks.append(_furn("closing", i, c["b"]))
            return chunks
        if IT_SIGN.match(lines[i]) and not any(mark_key(x) or re.match(r"^#{1,6}\s", x) for x in lines[i + 1:c["b"]]) \
                and sum(1 for x in lines[i + 1:c["b"]] if x.strip()) <= 6:   # Italian place-and-date line, signatures
            chunks[-1] = dict(c, b=i)
            chunks.append(_furn("closing", i, c["b"]))
            return chunks
        if FI_SIGN.match(lines[i]):               # Finnish place-and-date line before the signatures
            chunks[-1] = dict(c, b=i)
            chunks.append(_furn("closing", i, c["b"]))
            return chunks
        # Do not rescan the entire suffix for every body line of a long act.
        hu = _furniture.place_date_line(lines[i].strip(), ["hu"])
        cz = CZ_DOTS.match(lines[i])
        gr = lines[i].strip().startswith("Παραγγέλλομε τη δημοσίευση του παρόντος")
        if not (hu or cz or gr):
            continue
        rest = [x.strip() for x in lines[i + 1:c["b"]] if x.strip()]
        if not rest or len(rest) > (90 if gr else 12):
            continue
        if any(mark_key(x) or re.match(r"^#{1,6}\s", x) or _FURN_LABEL(x) for x in rest):
            continue
        if hu and not all(len(x) < 110 for x in rest):
            continue
        if cz and (len(rest) > 8 or not all(len(x) < 60 for x in rest)
                   or not any(CZ_OFFICE.search(x) for x in rest)):
            continue
        if gr and not any(x.startswith(("Ο Πρόεδρος της Δημοκρατίας", "Η Πρόεδρος της Δημοκρατίας",
                                        "Οι Υπουργοί")) for x in rest):
            continue
        chunks[-1] = dict(c, b=i)
        chunks.append(_furn("closing", i, c["b"]))
        return chunks
    return chunks


CZ_OFFICE = re.compile(r"\b(?:místo)?(?:starost(?:a|ka)|primátor(?:ka)?)\b", re.I)
CZ_DOTS = re.compile(r"^\s*(?:\u2026{3,}|\.{5,})\s*$")


EXPL = re.compile(r"^\s*(?:#{1,6}\s*)?EXPLANATORY\s+NOTE\s*$")
EXPL_NOT = re.compile(r"^\s*\(?\s*This\s+note\s+is\s+not\s+part\s+of\s+the\b", re.I)


def explanatory_tail(lines, chunks, start):
    """Last provision: an 'EXPLANATORY NOTE' line whose next text line says the note is not part of
    the instrument ends the provision there; the note is furniture."""
    if not chunks or _kindstep(chunks[-1]) != "prov":
        return chunks
    c = chunks[-1]
    for i in range(c["a"] + 1, min(c["b"], len(lines))):
        if EXPL.match(lines[i]):
            q = i + 1
            while q < c["b"] and not lines[q].strip():
                q += 1
            if q < c["b"] and EXPL_NOT.match(lines[q]):
                chunks[-1] = dict(c, b=i)
                chunks.append(_furn("explanatory_note", i, c["b"]))
            return chunks
    return chunks


ES_DOTWORD = re.compile(r"^\s*(?:#{1,6}\s*)?(?:\*\*)?\s*(?:Art[íi]culo|ART[ÍI]CULO)\.\s{0,3}(\d+)\s?\.\s")


def es_dotword(lines, chunks, start):
    """'Artículo. 34. Title' (a dot after the word) starts art:34 when art:33 holds the line."""
    out = []
    for c in chunks:
        cur = c
        for i in range(c["a"] + 1, min(c["b"], len(lines))):
            m = ES_DOTWORD.match(lines[i])
            if m and cur["path"] == ["art:" + str(int(m.group(1)) - 1)]:
                out.append(dict(cur, b=i))
                cur = dict(path=["art:" + m.group(1)], label_raw=lines[i].strip().split(" ", 2)[0] + " " + m.group(1) + ".",
                           context=list(cur["context"]), a=i, b=c["b"])
                cur["label_raw"] = None
        out.append(cur)
    return out


HISTORY = re.compile(r"^\s*(?:#{1,6}\s*)?(History|HISTORY:?|Addendum)\s*$")


SOURCE = re.compile(
    r"^\s*Source:\s+(?:(?:Added|Amended|Repealed|Renumbered)\b"
    r"|(?:L\.\s*|amended )\d{4}(?: \(\d+(?:st|nd|rd|th) SS\))?,\s*c\.\s*\d+"
    r"|Enacted (?:by Stats\. )?\d{4}(?:[.,]|$)"
    r"|Sec\. \d+\. of Stats\. \d{4}, [Cc]h\. \d+)"
)
SOURCE_BARE = re.compile(r"^\s*Source:\s*$")


def history_tail(lines, chunks, start):
    """Last provision: a 'History' / 'HISTORY:' / 'Addendum' line ends it; each such line starts a note."""
    if not chunks or (_kindstep(chunks[-1]) != "prov" and chunks[-1]["path"] != ["text"]):
        return chunks
    c = chunks[-1]
    hi = min(c["b"], len(lines))
    if len(chunks) == 1 and c["path"] == ["text"]:
        ix = [i for i in range(c["a"], hi) if lines[i].strip()]
        # Public act with displayed, unnumbered sections between bill ID and approval.
        if (len(ix) >= 9 and lines[ix[0]].strip() == "## An Act"
                and re.fullmatch(r"\[H\.R\. \d+\]", lines[ix[3]].strip())
                and re.fullmatch(r"Approved [A-Z][a-z]+ \d{1,2}, \d{4}\.", lines[ix[-1]].strip())):
            heads = [j for j in range(4, len(ix) - 1) if lines[ix[j]].startswith("#")]
            if (len(heads) >= 2 and heads[0] == 4
                    and all(re.fullmatch(r"## [A-Z][A-Z -]+\.", lines[ix[j]]) for j in heads)
                    and all(k > j + 1 for j, k in zip(heads, heads[1:] + [len(ix) - 1]))):
                cuts = [ix[j] for j in heads] + [ix[-1]]
                body = [dict(c, a=a, b=b, path=["sec:%d" % n])
                        for n, (a, b) in enumerate(zip(cuts, cuts[1:]), 1)]
                return [dict(c, path=["pre"], b=cuts[0]), *body, _furn("signature", ix[-1], c["b"])]
        if (len(ix) >= 7 and lines[ix[0]].strip() == "## AN ACT"
                and re.fullmatch(r"Approved [A-Z][a-z]+ \d{1,2}, \d{4}\.", lines[ix[-1]].strip())):
            for j in range(2, min(9, len(ix) - 2)):
                if (re.fullmatch(r"\[H\. R\. \d+\]", lines[ix[j - 1]].strip())
                        and re.fullmatch(r"\[Private Law \d+\]", lines[ix[j]].strip())
                        and lines[ix[j + 1]].startswith("That ")):
                    return [dict(c, path=["pre"], b=ix[j + 1], label_raw=None),
                            dict(c, a=ix[j + 1], b=ix[-1]), _furn("signature", ix[-1], c["b"])]
    # Missouri: separator, legislative history, then an effective date.
    end = [i for i in range(max(c["a"] + 1, hi - 10), hi) if lines[i].strip()]
    if (len(end) >= 3 and re.fullmatch(r"\xad*-{5,}", lines[end[-3]].strip())
            and re.fullmatch(r"\(L\. \d{4} [SH]\.B\. .+\)", lines[end[-2]].strip())
            and re.fullmatch(r"Effective \d{1,2}-\d{2}-\d{2,4}", lines[end[-1]].strip())):
        return chunks[:-1] + [dict(c, b=end[-3]),
                              dict(c, path=["note:history"], a=end[-3], b=end[-1], label_raw=None),
                              dict(c, path=["note:effective"], a=end[-1], label_raw=None)]
    def note(label, a, b):
        return dict(path=["note:" + label], label_raw=None, context=list(c["context"]), a=a, b=b)

    # These publisher records also occur after a single unlabelled text body.
    if end and re.fullmatch(r"\[FR Doc\. (?:\d{2}|\d{4})-\d+\]?", lines[end[-1]].strip()):
        return chunks[:-1] + [dict(c, b=end[-1]), note("register", end[-1], c["b"])]
    if (len(end) >= 3 and lines[end[-3]].strip().startswith("Authorizing statute(s):")
            and lines[end[-2]].strip().startswith("Implementing statute(s):")
            and re.match(r"^History: (?:(?:TEMP, )?NEW, )?(?:\d{4} MAR p\. \d|Eff\. \d+/)", lines[end[-1]].strip())):
        return chunks[:-1] + [dict(c, b=end[-3]), note("authority", end[-3], end[-1]),
                              note("history", end[-1], c["b"])]
    tail = [i for i in range(c["a"] + 1, hi) if lines[i].strip()]
    if (len(tail) >= 9 and lines[tail[-9]].strip().startswith(
            "IN WITNESS WHEREOF, I have set my hand and caused the Great Seal of the State of Oklahoma ")
            and lines[tail[-8]].strip() == "BY THE GOVERNOR OF THE STATE OF OKLAHOMA"
            and lines[tail[-6]].strip() == "ATTEST:" and lines[tail[-4]].strip().endswith("Secretary of State")
            and lines[tail[-3]].strip() == "### Notes" and lines[tail[-2]].strip().startswith("Okla. Admin. Code § ")
            and "Ok Reg" in lines[tail[-1]]):
        return chunks[:-1] + [dict(c, b=tail[-9]), _furn("signature", tail[-9], tail[-3]),
                              note("history", tail[-3], c["b"])]
    if tail and lines[tail[-1]].strip() == "---":
        # A delimited block, entirely made up of numbered legislative citations.
        j = next((j for j in reversed(range(1, len(tail) - 2)) if lines[tail[j]].strip() == "**Notes**"), None)
        if j and lines[tail[j - 1]].strip() == "---" and all(
                re.match(r"^\d+ (?:Added|Amended|Repealed), Bill No\. \d+", lines[t].strip()) for t in tail[j + 1:-1]):
            return chunks[:-1] + [dict(c, b=tail[j - 1]), note("history", tail[j - 1], c["b"])]
    if (len(end) >= 3 and [lines[t].strip() for t in end[-2:]] == ["Addendum", "Forms (Trailing Info)"]):
        j = end[-3]
        if (len(end) >= 5 and lines[j].strip().startswith("(EXPIRED ") and lines[end[-4]].strip() == "HISTORY:"):
            j = end[-5]
        if lines[j].strip() == "History":
            return chunks[:-1] + [dict(c, b=j), note("history", j, end[-2]), note("addendum", end[-2], c["b"])]
    hits = [] if c["path"] == ["text"] else [i for i in tail if HISTORY.match(lines[i])]
    if not hits:      # closing '(G.O. 10, 2019, § 1)' history lines, standing alone after the body
        q = len(tail)
        while q > 0 and HIST_PAREN.match(lines[tail[q - 1]]):
            q -= 1
        if 0 < q < len(tail):
            at = tail[q - 1]
            inline = re.search(r'(?<=\. )\(Ord\. (?:No\. )?\d+,? § [0-9.]+ (?:\(part\), )?\d{4}\)\s*$', lines[at])
            if inline:
                return chunks[:-1] + [dict(c, b=at + 1, end_col=inline.start()),
                    dict(path=['note:history'], context=list(c['context']), label_raw=None,
                         a=at, col=inline.start(), b=c['b'])]
            chunks[-1] = dict(c, b=tail[q])
            chunks.append(dict(path=["note:history"], label_raw=None, context=list(c["context"]), a=tail[q], b=c["b"]))
            return chunks
    if not hits:                                  # a closing 'Source: Added by Stats. …' run
        src = [i for i in range(c["a"] + 1, hi) if SOURCE.match(lines[i])]
        bare = [i for i in range(c["a"] + 1, hi) if SOURCE_BARE.match(lines[i])]
        if bare and (not src or bare[0] < src[0]) and any(x.startswith("- ") for x in lines[bare[0] + 1:hi]) \
                and all(not x.strip() or x.startswith("- ") for x in lines[bare[0] + 1:hi]):
            src = bare                            # Source: alone, then a list of enactments
        elif not src or not all(not x.strip() or SOURCE.match(x) or HISTORY.match(x) for x in lines[src[0]:hi]):
            return chunks
        chunks[-1] = dict(c, b=src[0])
        chunks.append(dict(path=["note:source"], label_raw=None, context=list(c["context"]), a=src[0], b=c["b"]))
        return chunks
    chunks[-1] = dict(c, b=hits[0])
    for k, i in enumerate(hits):
        chunks.append(dict(path=["note:" + HISTORY.match(lines[i]).group(1).rstrip(":").lower()], label_raw=None,
                           context=list(c["context"]), a=i, b=hits[k + 1] if k + 1 < len(hits) else c["b"]))
    return chunks


GREEK = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff]")
LATIN = re.compile(r"[A-Za-z]")
LOOKALIKE = re.compile(r"[a-z]c;|µ")          # Greek final sigma and mu as read by a Latin-script OCR


def incorporated_gap(lines, chunks):
    """Distinguish a Greek contents-only series from the outer articles.

    Preserve the publisher count even when no article bodies are visible. The
    contents cannot supply text, labels or provision keys for missing bodies.
    """
    toc = next((c for c in chunks if c["path"] == ["furn:contents"]), None)
    if not toc:
        return
    marks = [m for t in lines[toc["a"]:toc["b"]] if (m := mark_key(t)) and m[0] == "art"]
    n = sum(not m[2] for m in marks)
    k = len(marks) - n
    outer = [('art', str(i), True) for i in range(1, k + 1)]
    if k < 2 or n < 2 or marks != outer[:1] + [('art', str(i), False) for i in range(1, n + 1)] + outer[1:]:
        return
    body = [c for c in chunks if _kindstep(c) == 'prov' and not c.get('join')]
    if [mark_key(c.get('label_raw') or '') for c in body] != outer:
        return
    if any(re.match(r'^\s*Άρθρο\s*\d', t) for t in lines[toc['b']:]):
        return
    return dict(basis='contents_only_incorporated_articles', toc_outer=k, toc_incorporated=n,
                observed_outer=k, observed_incorporated=0)


_GR_IMAGE = re.compile(r'!\[Image, official PDF p\. \d+\]\(assets/[a-f0-9]{64}\.(?:png|jpeg)\)')


def _gr_insertion(lines, chunks):
    """A ratification ending in an introduction followed by nothing but page
    images (or nothing at all). Never create a span when the insertion is empty.
    """
    if any(c.get('count_exception') for c in chunks) or not (gap := incorporated_gap(lines, chunks)):
        return chunks
    first, second = [i for i, c in enumerate(chunks) if _kindstep(c) == 'prov' and not c.get('join')][:2]
    c = chunks[first]
    if c.get('end_col') or any(not d.get('join') and d['path'] != ['furn:page'] for d in chunks[first+1:second]):
        return chunks
    cut = next((i for i in range(c['a'], c['b']) if _GR_IMAGE.fullmatch(lines[i].strip())), c['b'])
    if not re.search(r'ως\s+(?:εξής|ακολούθως):\s*$', ' '.join(lines[c['a']:cut])):
        return chunks
    spans = [dict(c, a=cut)] if cut < c['b'] else []
    spans.extend(chunks[first+1:second])
    images = []
    for d in spans:
        if d['path'] == ['furn:page']:
            images.append(d)
            continue
        if any(s.strip() and not _GR_IMAGE.fullmatch(s.strip()) for s in lines[d['a']:d['b']]):
            return chunks
        images.append(dict(d, path=[UNP + ':incorporated_image'], label_raw=None, join=False))
    out = chunks[:first] + [dict(c, b=cut)] + images + chunks[second:]
    owner = next((d for d in images if d['path'][0].startswith(UNP)), None)
    if not owner:
        owner = next(d for d in out if d['path'] == ['furn:contents'])
    owner['count_exception'] = gap
    return out


def ocr_garble(lines, chunks, start):
    """A Greek text whose page reading came out in Latin lookalikes ('Koravoriaric;', 'Aµuvoc;'):
    a run of at least 10 non-blank lines with no Greek letter, mostly Latin letters and frequent
    lookalike forms, inside a provision, is held as one unparsed span (reason on the node); the
    article it sits in keeps the lines before it. Nothing is rebuilt from the garbled bytes."""
    if sum(len(GREEK.findall(l)) for l in lines[start:]) < 200:
        return chunks
    out = []
    for c in chunks:
        if _kindstep(c) != "prov":
            out.append(c)
            continue
        i, cut, hi = c["a"] + 1, None, min(c["b"], len(lines))
        while i < hi and cut is None:
            j, nb, look = i, 0, 0
            while j < hi and not GREEK.search(lines[j]) and (not lines[j].strip()
                                                                    or len(LATIN.findall(lines[j])) >= 3):
                if lines[j].strip():
                    nb += 1
                    look += len(LOOKALIKE.findall(lines[j]))
                j += 1
            if nb >= 10 and look >= nb:
                while i < j and not lines[i].strip():
                    i += 1
                cut = (i, j)
            i = j + 1
        if cut is None:
            out.append(c)
            continue
        out.append(dict(c, b=cut[0]))
        out.append(dict(path=[UNP + ":ocr_garble_latin_lookalike"], label_raw=None, context=list(c["context"]),
                        a=cut[0], b=cut[1]))
        if c.get("label_raw") == "Άρθρο πρώτο" and (exception := incorporated_gap(lines, chunks)):
            out[-1]["count_exception"] = exception
        if cut[1] < c["b"]:
            out.append(dict(c, path=list(c["path"]) + ["cont"], label_raw=None, a=cut[1], join=False))
    return out


_CN_D = {"零": 0, "〇": 0, "○": 0, "一": 1, "二": 2, "两": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}
_CN_U = {"十": 10, "百": 100, "千": 1000}
CJK_ART = re.compile(r"^[ \t\u3000]*第([一二三四五六七八九十百千零〇○两]{1,8}|\d{1,4})条(?=$|[\u3000 \t”]|\d{1,2}(?:[.．，,]|[\u4e00-\u9fff](?<![款项条段]))|[^\d之款项])")
CJK_DIV = re.compile(r"^[ \t\u3000]*第([一二三四五六七八九十百千零〇○两]{1,6}|\d{1,3})(编|章|节)(?:$|[\u3000 \t]+\S)")
_CJK_REF = re.compile(r"^[ \t\u3000]*第[^条]{1,8}条(?:[所规的中和至或及款项第之以]|、\s*\S)")


def cn_int(t):
    """Chinese or Arabic numeral of an article mark: 四十五 -> 45, 一百零二 -> 102, 12 -> 12."""
    if t.isdigit():
        return int(t)
    total, cur = 0, 0
    for ch in t:
        if ch in _CN_D:
            cur = _CN_D[ch]
        elif ch in _CN_U:
            total += (cur or 1) * _CN_U[ch]
            cur = 0
        else:
            return None
    return total + cur


def _is_zh(lines, start):
    body = "".join(lines[start:start + 400])
    han = sum(1 for ch in body if "\u4e00" <= ch <= "\u9fff")
    return han >= 200 and han >= 0.3 * max(1, len(body.strip()))


_MFA_ART = re.compile(r'第([一二三四五六七八九十百千零〇○两]{1,8}|\d{1,4})[条條]')
_MFA_MARK = re.compile(r'第([一二三四五六七八九十百千零〇○两]{1,8}|\d{1,4}|[|I])[祭末杂親系余條条]')
_MFA_BAD = re.compile(r'[第完](\d{1,3})[祭末杂親系余]')
_MFA_PART = re.compile(r'([IVX]{1,5})[.．，、]?\s*[一-龥]{2,32}')
_MFA_DATE = re.compile(r'(?:公元|本(?:[议議協协条條][定议議約约][书書]?|[諒谅]解[备備]忘[录錄]|'
                       r'计[划劃])[^。]{0,14}[于於])?[一二三四五六七八九十零○〇O0-9]{4}年'
                       r'[^年。]{1,4}月[^。]{1,4}日')
_MFA_END = re.compile(r'(?:本[协協议議条條][议議定约約][书書]?经正式授权代表签署|'
                      r'[为為]此[，,][雙双下].{0,18}(?:代表|授[权權])|'
                      r'中[华華]人民共和[国國](?:政府)?.{0,16}(?:政府|代表)$)')


def _paired_columns(lines, chunks):
    """A merged two-column subscription may survive even in an otherwise
    unnumbered OCR record. Preserve the printed rows, not inferred columns.
    Require paired roles and marks, plus a dated execution or dateline.
    """
    meta = '\n'.join(lines[:25])
    if not chunks or 'source: "https://treaty.mfa.gov.cn/' not in meta or 'text_status: "OCR' not in meta:
        return chunks
    signature = FURN + ':signature'
    pos = len(chunks) - 1
    if pos and chunks[pos]['path'] == [signature]:
        pos -= 1
    c = chunks[pos]
    if (c.get('join') or c.get('col') or c.get('end_col') or len(c['path']) != 1 or
            not (c['path'] == ['text'] or c['path'][0].startswith('art:'))):
        return chunks
    end = chunks[-1]['b']
    t = [s.strip() for s in lines]
    ix = [i for i in range(c['a'], min(end, len(t))) if t[i]]
    for j in range(2, len(ix)-2):
        row = t[ix[j]]
        if len(row) > 60 or len(re.findall(r'代表|六表|特命全權大使', row)) < 2:
            continue
        if not re.match(r'中[華华年]人民共和[國国]', t[ix[j-1]]) or len(t[ix[j+1]]) > 60:
            continue
        if not re.fullmatch(r'[（(][^）)]{1,5}[）)]\s*[（(《][^）)]{1,5}[）)]?》?', t[ix[j+2]]):
            continue
        after = j+3
        if (j >= 4 and re.match(r'本.{1,16}[一二三四五六七八九零〇0-9]{4}年.{1,4}月.{0,4}日在',
                                t[ix[j-3]].lstrip('” .')) and
                re.search('同等(?:效力|作準)', t[ix[j-2]]) and not _MFA_ART.fullmatch(t[ix[j-4]])):
            cut = ix[j-3]
        elif after == len(ix)-1 and _MFA_DATE.match(t[ix[after]]):
            cut = ix[j-1]
            after += 1
        else:
            continue
        starts = {cut: (signature, None)}
        if after < len(ix):
            k = ix[after]
            if re.fullmatch(r'第[一二三四五六七八九十0-9]{1,4}[號号]附件', t[k]):
                starts[k] = ('ann:' + t[k], t[k])
            elif re.match(r'[编編]者[注註]', t[k]):
                starts[k] = ('note:editor', None)
            else:
                continue
        return chunks[:pos] + [dict(c, b=cut)] + _page_series(c, starts, end)
    return chunks


def _treaty_tail(t, ix, starts):
    """The date of entry into force is not a subscription. Look for
    execution language, or a date alongside paired signatories.
    """
    cut = len(ix)
    for j, i in enumerate(ix):
        if re.match(r'^[编編]者[注註]', t[i]):
            starts[i] = ('note:editor', None)
        elif re.fullmatch(r'附(?:件|表|录|錄)[“”甲乙丙丁一二三四五六0-9:：()（） ]{0,5}', t[i]):
            starts[i] = ('ann:' + str(j), t[i])
        else:
            continue
        cut = min(cut, j)
    ix = ix[:cut]
    for j, i in enumerate(ix[1:], 1):
        sigs = any(re.search(r'[签簽]字[）)]', t[k]) or t[k] == '代表代表' for k in ix[j:j+10])
        date = _MFA_DATE.match(t[i])
        # Some texts number the execution clause itself. Do not
        # detach its body or treat an expiry date as the signature.
        clause = date and not _MFA_MARK.fullmatch(t[ix[j-1]])
        if clause:
            rest = t[i][date.end():]
            if re.match(r'(?:[订訂][于於]|[签簽][字订訂]|在.{1,10}[签簽])', rest) or (
                    sigs and rest.startswith('在')):
                starts[i] = (FURN + ':signature', None)
                return
        if sigs and _MFA_END.match(t[i]):
            starts[i] = (FURN + ':signature', None)
            return


def _treaty_displays(lines, chunks):
    """In a foreign affairs treaty transcription, the first legible
    display need not be number one. A damaged mark in a gap owns an
    unparsed interval, never an inferred label. Require increasing
    isolated displays, or a separately evidenced inline decimal series.
    """
    if len(chunks) != 1 or chunks[0]['path'] != ['text']:
        return chunks
    meta = '\n'.join(lines[:25])
    if 'source: "https://treaty.mfa.gov.cn/' not in meta or 'text_status: "OCR' not in meta:
        return chunks
    c = chunks[0]
    t = [s.strip() for s in lines]
    a, end = c['a'], min(c['b'], len(lines))
    ix = [i for i in range(a, end) if t[i]]
    marks = [(i, cn_int(m[1]), m[0]) for i in ix if (m := _MFA_ART.fullmatch(t[i]))]
    inline = not marks
    damage = {}
    if inline:
        # Decimal inline marks must start at one and show at least
        # two paragraph leads (e.g. 第14条1.). A large outlier between
        # consecutive neighbours is a damaged reading, not a jump.
        seq = [(i, int(m[1]), m[0]) for i in ix if (m := _MFA_ART.match(t[i]))
               and m[1].isdigit() and not _CJK_REF.match(t[i].replace('條', '条'))
               and not re.match(r'\d+[款项條条]', t[i][m.end():])]
        if (len(seq) < 4 or seq[0][1] != 1 or sum(
                bool(re.match(r'1[.，,．]', t[i][len(raw):])) for i, n, raw in seq) < 2):
            return chunks
        prev = 0
        for j, (i, n, raw) in enumerate(seq):
            if prev < n <= prev+5:
                marks.append((i, n, raw))
                prev = n
            elif (n > prev+10 and j+1 < len(seq) and prev+1 < seq[j+1][1] <= prev+5):
                damage[i] = (UNP + ':article_mark', None)
            else:
                return chunks
    if (len(marks) < 2 or any(not n for _, n, _ in marks) or marks[0][1] > 4
            or any(left[1] >= right[1] for left, right in zip(marks, marks[1:]))):
        return chunks
    starts = {a: ('pre', None), **damage}
    prev_i, prev = a-1, 0
    for i, n, raw in marks:
        starts[i] = ('art:' + raw[1:-1], raw)
        if n > prev+1:
            for k in range(prev_i+1, i):
                m = _MFA_BAD.match(t[k]) if inline else _MFA_MARK.fullmatch(t[k])
                if m and (m[1] in ('|', 'I') or prev < (cn_int(m[1]) or 0) < n):
                    starts[k] = (UNP + ':article_mark', None)
        prev_i, prev = i, n
    _treaty_tail(t, [j for j in ix if j >= prev_i], starts)
    if inline:
        parts = [(i, m[1]) for i, k in zip(ix, ix[1:]) if k in starts and k <= prev_i
                 and (m := _MFA_PART.fullmatch(t[i]))]
        if len(parts) >= 2:
            for i, roman in parts:
                starts[i] = ('heading:part', roman)
    else:
        for k in range(prev_i+1, end):
            if k in starts:
                break
            m = _MFA_MARK.fullmatch(t[k])
            if m and prev < (cn_int(m[1]) or 0) <= prev+3:
                starts[k] = (UNP + ':article_mark', None)
                prev = cn_int(m[1])
    return _page_series(c, starts, end)


def cjk_articles(lines, chunks, start):
    """A Chinese text the splitter left whole: lines opening "第N条" (Chinese or Arabic numeral,
    followed by a full-width space, a space, a closing quote, the end of the line or the article
    text) open articles art:N as printed, but only as one ascending run from 1 in which each number
    follows the one before or skips at most three (a mark lost in the page reading stays inside the
    article before it; a misread number such as 第153条 after 第10条 is no mark);
    a line that starts with a reference ("第四条和第五条", "第三条第二款", "第一条所述") or that falls inside a
    quotation (“…”) is never a mark, except the next number in the run, which ends a quotation left
    open in a page reading. "第N编/章/节" lines outside quotations before or between the
    articles open divisions (context part:n / chap:n / sect:n, counted). The head before 第一条 is the
    preamble. Fewer than two articles: unchanged."""
    if len(chunks) != 1 or chunks[0]["path"] != ["text"] or not _is_zh(lines, start):
        return chunks
    c0 = chunks[0]
    depth, marks, divs, want = 0, [], [], 1
    for i in range(c0["a"], min(c0["b"], len(lines))):
        ln = lines[i]
        m = CJK_ART.match(ln)
        n = cn_int(m.group(1)) if m else None
        if depth > 0 and m and n == want and not _CJK_REF.match(ln):
            depth = 0                             # an unclosed quotation in a page reading ends at the next article
        if depth == 0:
            if m and not _CJK_REF.match(ln) and n is not None and (n == 1 if not marks else want <= n <= want + 3):
                marks.append((i, m.group(1)))
                want = n + 1
            elif m is None:
                d = CJK_DIV.match(ln)
                if d and len(ln.strip()) <= 60 and cn_int(d.group(1)) is not None:
                    divs.append((i, d.group(2), cn_int(d.group(1))))
        depth = max(0, depth + ln.count("“") - ln.count("”"))
    if len(marks) < 2:
        return chunks
    first, last = marks[0][0], marks[-1][0]
    divs = [d for d in divs if d[0] < last]
    ctx, steps = [], {}
    for i, u, n in divs:
        if u == "编":
            ctx = ["part:%d" % n]
        elif u == "章":
            ctx = [x for x in ctx if x.startswith("part:")] + ["chap:%d" % n]
        else:
            ctx = [x for x in ctx if not x.startswith("sect:")] + ["sect:%d" % n]
        steps[i] = list(ctx)
    lo = min([first] + [d[0] for d in divs if d[0] < first])
    out = [dict(c0, b=lo)] if lo > c0["a"] else []
    bounds = [m[0] for m in marks] + [c0["b"]]
    for k, (i, n) in enumerate(marks):
        b = bounds[k + 1]
        inner = [d for d in divs if i < d[0] < b]
        if inner:
            b = inner[0][0]
        before = [d for d in divs if d[0] < i]
        cx = steps[before[-1][0]] if before else []
        out.append(dict(path=["art:" + n], label_raw="第" + n + "条", context=list(c0["context"]) + cx, a=i, b=b))
    return out


_OCR_ISSUE_TITLE = re.compile(r"^#\s.*全文[（(]OCR[)）]\s*$")


def ocr_issue(lines, chunks, start):
    """A whole gazette issue held as one page reading (front matter with an "ocr:" line and a title
    "…全文（OCR）") binds separate instruments one after another, with the issue's contents pages and
    page numbers between them. Nothing in it is split: from the first chunk to the end it is held as one
    unparsed span (reason ocr_gazette_issue_compilation)."""
    if not chunks or start < 1 or not _OCR_ISSUE_TITLE.match(lines[start - 1]) or not lines or lines[0].strip() != "---":
        return chunks
    fm = []
    for ln in lines[1:start]:
        if ln.strip() == "---":
            break
        fm.append(ln)
    if not any(ln.startswith("ocr:") for ln in fm):
        return chunks
    a = min(c["a"] for c in chunks)
    return [dict(path=[UNP + ":ocr_gazette_issue_compilation"], label_raw=None, context=[], a=a, b=len(lines))]




_DASH_REST = re.compile(r"^\s*[-–—]\s+\S")


def dash_marks(lines, chunks, start):
    """A line-start article mark whose number is followed by a dash standing apart ('المادة 1- يسمى …',
    'Article 7 – The …') opens that article even when the line is long, when its number continues
    the strict sequence inside the chunk that holds it and stays below the next chunk's number
    (a whole text needs a run from 1 of two or more, or art 1 just before art 2; lower-case words are references; the splitter reads such long lines as text). Unchanged elsewhere."""
    from lawlint.adapters.core import classify_line
    out = []
    for k, c in enumerate(chunks):
        n0 = _num(c)
        if n0 is None and not (c["path"] and c["path"][0] in ("pre", "text")):
            out.append(c)
            continue
        cur = 0 if n0 is None else n0
        nxt = next((_num(q) for q in chunks[k + 1:] if _num(q) is not None), None)
        cuts = []
        for i in range(max(c["a"] + (0 if n0 is None else 1), start),
                       min(c["b"], len(lines))):
            ln = lines[i]
            m = classify_line(ln) if ln[:1].strip() else None
            if not m or m[0] != "art" or not m[1].isdigit() or not _DASH_REST.match(m[2] or "") \
                    or ln.lstrip()[:1].islower():
                continue
            n = int(m[1])
            if n == cur + 1 and (nxt is None or n < nxt) and i > c["a"] - (n0 is None):
                cuts.append((i, n, ln[:ln.find(m[2])].strip()))
                cur = n
        if not cuts or (n0 is None and (cuts[0][1] != 1 or (len(cuts) < 2 and nxt != 2))):
            out.append(c)
            continue
        if cuts[0][0] > c["a"]:
            out.append(dict(c, b=cuts[0][0]))
        for j, (i, n, lab) in enumerate(cuts):
            b = cuts[j + 1][0] if j + 1 < len(cuts) else c["b"]
            out.append(dict(path=["art:%d" % n], label_raw=lab, context=list(c.get("context") or []), a=i, b=b))
    return out



def amend_body(lines, chunks, start):
    """Text quoted by an amending provision ('SECTION 1. Chapter 19-4400 ... is hereby amended as follows:')
    stays in that provision: when the next numbered provision continues the sequence but the splitter
    opened divisions (title, chapter) in the unowned lines between them, those lines belong to the
    amending provision and the divisions are not opened for the provisions that follow."""
    k = 0
    while k < len(chunks) - 1:
        p, c = chunks[k], chunks[k + 1]
        n, m = _num(p), _num(c)
        pc, cc = list(p.get("context") or []), list(c.get("context") or [])
        body = [ln.strip() for ln in lines[p["a"]:p["b"]] if ln.strip()]
        if (n is not None and m == n + 1 and p["b"] < c["a"] and not c.get("col") and not p.get("end_col")
                and len(cc) > len(pc) and cc[:len(pc)] == pc and any(x.endswith(":") for x in body)
                and any(ln.strip() for ln in lines[p["b"]:c["a"]])):
            old = cc
            chunks[k] = dict(p, b=c["a"])
            for j in range(k + 1, len(chunks)):
                q = list(chunks[j].get("context") or [])
                if q[:len(old)] != old:
                    break
                chunks[j] = dict(chunks[j], context=pc + q[len(old):])
        k += 1
    return chunks


HU_CHAP = re.compile(r"^\s*([IVXL]+)\.\s+FEJEZET\s*$")


def _roman(t):
    """Upper-case Roman numeral value (common.label_numbers.roman_value, no case folding)."""
    return _label_numbers.roman_value(t, fold_case=False)


def hu_tariffs(lines, chunks, start):
    """Quoted attachments after a signature: table cells can begin with section references."""
    if not chunks or not any(line.strip() == "miniszterelnök" for line in lines):
        return chunks
    head = re.compile(r"(\d+)\. melléklet (az? \d+/\d{4}\. .+ Korm\. rendelethez)")
    cuts = [(i, m) for i, line in enumerate(lines) if (m := head.fullmatch(line.strip()))]
    if len(cuts) < 2:
        return chunks
    a, first = cuts[0]
    if (a < start + 3 or lines[a - 1].strip() != "miniszterelnök"
            or not re.fullmatch(r".{1,90}\s+s\.\s*k\.,", lines[a - 2].strip())):
        return chunks
    ends = [i for i, _ in cuts[1:]] + [len(lines)]
    for n, ((i, m), end) in enumerate(zip(cuts, ends), 1):
        body = [line.strip() for line in lines[i + 1:end] if line.strip()]
        if (m[1] != str(n) or m[2] != first[2] or not body or not body[0].startswith("„")
                or not body[-1].endswith("”")):
            return chunks
    if not any(line.startswith("A B C D") for line in lines[a:]):
        return chunks
    j = _containing(chunks, a - 3)
    if j is None or _kindstep(chunks[j]) != "prov":
        return chunks
    return chunks[:j] + [dict(chunks[j], b=a - 2), _furn("signature", a - 2, a)] + [
        dict(path=["ann:hu" + m[1]], label_raw=None, context=[], a=i, b=end)
        for (i, m), end in zip(cuts, ends)]


def hu_chapters(lines, chunks, start):
    """Hungarian VI. FEJEZET lines standing alone open chap:n when they continue the numbering
    (I., II., … in order); the line and the title line after it are the division heading."""
    if any(c["context"] for c in chunks):
        return chunks
    divs, steps, n = [], {}, 0
    for i in range(start, len(lines)):
        m = HU_CHAP.match(lines[i])
        if m and _roman(m.group(1)) == n + 1:
            n += 1
            divs.append(i)
            steps[i] = ["chap:%d" % n]
    if len(divs) < 2:
        return chunks
    return _apply_divs(chunks, divs, steps)


CZ_GAP = re.compile(r"^\s*\[strana \d+: text skenu nebyl rozpoznán")


def cz_ocr_gap(lines, chunks, start):
    """A [strana n: text skenu nebyl rozpoznán …] line inside a provision: the provision ends
    there; the marker and the rest of that chunk are held as one unparsed span (the page was not read)."""
    out = []
    for c in chunks:
        hit = None
        if _kindstep(c) == "prov":
            hit = next((i for i in range(c["a"] + 1, min(c["b"], len(lines))) if CZ_GAP.match(lines[i])), None)
        if hit is None:
            out.append(c)
            continue
        out.append(dict(c, b=hit))
        out.append(dict(path=[UNP + ":ocr_page_unread"], label_raw=None, context=list(c["context"]), a=hit, b=c["b"]))
    return out


OCR_ROM = re.compile(r"^\s*SECTION\s+([IVXHnl]{1,5})\s*(?:-{1,2}|~|—|–)\s*\S")


def ocr_roman_sec(lines, chunks, start):
    """SECTION HI --, SECTION VH -, SECTION Vn~ print the roman numerals III / VII (H and n for
    II, l for I): such a line inside sec:<r> starts the next section when its reading is r + 1."""
    out = []
    for c in chunks:
        st = c["path"][0] if c["path"] else ""
        cur = c
        if st.startswith("sec:") and _roman(st[4:].upper()):
            for i in range(c["a"] + 1, min(c["b"], len(lines))):
                m = OCR_ROM.match(lines[i])
                if not m or i <= cur["a"]:
                    continue
                tok = m.group(1)
                rd = tok.replace("H", "II").replace("n", "II").replace("l", "I")
                prev = (cur["path"][0] if cur["path"] else "")[4:].upper()
                if rd == tok or _roman(rd) is None or _roman(prev) is None or _roman(rd) != _roman(prev) + 1:
                    continue
                out.append(dict(cur, b=i))
                cur = dict(path=["sec:" + rd.lower()], label_raw="SECTION " + tok, context=list(c["context"]), a=i, b=c["b"])
        out.append(cur)
    return [x for x in out if x["b"] > x["a"]]


CLOSE_US = re.compile(r"^\s*INTRODUCED AND READ by the (?:City )?Council\b")


def closing_note(lines, chunks, start):
    """Last provision: an 'INTRODUCED AND READ by the Council ...' line closes the ordinance; it and the
    lines after it (adoption record, recording and exhibit pages) are closing furniture."""
    # A municipal register entry can explicitly say no body was supplied.
    if len(chunks) == 1 and chunks[0]["path"] == ["text"]:
        c = chunks[0]
        a = c["a"]
        if lines[a].startswith("- Gemeinde:"):
            tail = [i for i in range(a, c["b"]) if lines[i].strip()]
            cut = tail[-1]
            if (all(lines[i].startswith("- ") for i in tail[:-1])
                    and re.match(r"^- Text: nicht übernommen\b", lines[cut])):
                return [dict(c, b=cut, path=["note:register"], label_raw=None),
                        dict(c, a=cut, path=[UNP + ":body_not_supplied"], label_raw=None)]
    ks = [k for k, c in enumerate(chunks) if _kindstep(c) == "prov"]
    if not ks:
        return chunks
    k = ks[-1]
    c = chunks[k]
    i = next((i for i in range(c["a"] + 1, min(c["b"], len(lines))) if CLOSE_US.match(lines[i])), None)
    if i is None:
        return chunks
    b = max(x["b"] for x in chunks[k:])
    return chunks[:k] + [dict(c, b=i), _furn("closing", i, b)]


ANN_US = re.compile(r"^\s*(EXHIBIT|APPENDIX|Exhibit|Appendix)\s+([A-Z]|\d{1,2})\s*(?::\s*\S.*)?$")
FORM_US = re.compile(r"^\s*CITY OF CHICAGO\s*$")
FORM_US2 = re.compile(r"^\s*ECONOMIC DISCLOSURE STATEMENT\s*$")


def annex_heads(lines, chunks, start):
    """English numbered sections ('sec:'): an 'EXHIBIT A' / 'APPENDIX B' / 'Exhibit A: ...' line
    standing alone inside a section or inside the closing furniture starts an annex (to the next
    chunk; the closing record before it stays furniture); a 'CITY OF CHICAGO' line
    followed by 'ECONOMIC DISCLOSURE STATEMENT' is the title of the next printed form (furniture)."""
    if not any(c["path"] and c["path"][0].startswith("sec:") for c in chunks):
        return chunks
    out, nann = [], 0
    for c in chunks:
        closing = c["path"] == [FURN + ":closing"]
        if _kindstep(c) != "prov" and not closing and not (c["path"] and c["path"][0].startswith("ann:")):
            out.append(c)
            continue
        cur = c
        hi = min(c["b"], len(lines))
        for i in range(c["a"] + 1, hi):
            if i <= cur["a"]:
                continue
            if ANN_US.match(lines[i]):
                nann += 1
                out.append(dict(cur, b=i))
                cur = dict(path=["ann:%d" % nann], label_raw=None, context=list(c["context"]), a=i, b=c["b"])
            elif FORM_US.match(lines[i]):
                nxt = next((q for q in range(i + 1, hi) if lines[q].strip()), None)
                if nxt is not None and FORM_US2.match(lines[nxt]):
                    out.append(dict(cur, b=i))
                    cur = _furn("form_title", i, c["b"])
        out.append(cur)
    return [x for x in out if x["b"] > x["a"]]


IT_SIGN = re.compile(r"^\s*[A-Z][a-zà-ù]+(?:\s[A-Z][a-zà-ù]+)?,\s+(?:lì\s+)?\d{1,2}\s+(?:"
                     + _furniture._MONTHS["it"] + r")\s+\d{4}\s*$")
HIST_PAREN = re.compile(r"^\s*\((?:G\.O\.|Ord\.)\s*(?:No\.\s*)?\d+[^()]*\b\d{4}\b[^()]*\)\s*$")


def _kindstep(c):
    st = c["path"][0]
    if st in ("pre", "text") or st.startswith(FURN) or st.split(":")[0] in ("sch", "ann", "note", UNP):
        return "other"
    return "prov"


IM_HEAD = re.compile(r"^\s*Received Royal Assent:\s*$")
IM_END = re.compile(r"Endnotes ENDNOTES\b")
_MONTHS = _furniture._MONTHS["en"]
IM_TOK = re.compile(r"(?:^|(?<=[.;:\]\)A-Za-z\d’”] ))(?<![Ss]ection )(?<![Ss]ections )(?<!subsection )(?<!paragraph )"
                    r"(?<!Part )(?<!PART )(?<![Ss]chedule )(?<![Aa]rticle )(?<![Rr]egulation )(?<!\band )(?<!\bto )"
                    r"(?<!\bor )(?<!\bof )(?<!\bs )(?<!\bss )(?<!No )(?<!No\. )(\d{1,3}[A-Z]{0,2}) "
                    r"(?!(?:" + _MONTHS + r")\b)(?=[A-Z][a-z’'\-]|\[)")
IM_SCH = re.compile(r"(?:^|(?<=[\s.\]]))(?:SCHEDULE (\d+)|THE SCHEDULE)(?= )")


def _im_next(tok, n, last):
    """tok continues the sequence: n (n+1 when one number is lost in the print), nA after n, nB after nA."""
    if tok.isdigit():
        return int(tok) == n or (last is not None and int(tok) == n + 1)
    m = re.fullmatch(r"(\d+)([A-Z]{1,2})", tok)
    if not m or not last:
        return False
    lb = re.match(r"\d+", last).group()
    ls = last[len(lb):]
    suf = m.group(2)
    return m.group(1) == lb and ((ls == "" and suf == "A") or (len(suf) == len(ls) == 1 and ord(suf) == ord(ls) + 1))


def im_flat(lines, chunks, start):
    """Consolidated acts printed as running paragraphs (documents with the 'Received Royal Assent:'
    head or the 'Endnotes ENDNOTES' marker): a section starts where its number and a capitalised
    title follow a sentence end, a footnote number or a line start ('… effect.3 2 Defences (1)'),
    in strict sequence 1, 2, … (nA after n). 'Section N' at a line start is the page running head:
    left in the body, never a mark. Upper-case 'SCHEDULE n' after the last section opens schedule
    n; the text from 'Endnotes ENDNOTES' on is the publisher's notes."""
    head = any(IM_HEAD.match(ln) for ln in lines[:12])
    endl = next(((i, m.start()) for i, ln in enumerate(lines) for m in [IM_END.search(ln)] if m), None)
    if not head and endl is None:
        return chunks
    nprov = sum(1 for c in chunks if _kindstep(c) == "prov")
    stop = endl[0] if endl else len(lines)
    seg = lambda i: lines[i] if i < stop else lines[i][:endl[1]]
    found, n, last = [], 1, None
    for i in range(start, min(stop + 1, len(lines))):
        for m in IM_TOK.finditer(seg(i)):
            tok = m.group(1)
            if _im_next(tok, n, last):
                found.append((i, m.start(1), tok))
                last = tok
                if tok.isdigit():
                    n = int(tok) + 1
    if len(found) < 3 or len(found) <= 2 * nprov:
        return chunks
    i0, c0, _ = found[-1]
    sch, k = [], 1
    for i in range(i0, min(stop + 1, len(lines))):
        for m in IM_SCH.finditer(seg(i)):
            if (i, m.start()) > (i0, c0) and (m.group(1) is None or m.group(1).startswith(str(k))):
                sch.append((i, m.start(), str(k)))
                k += 1
    marks = [(i, c, "sec:" + t) for i, c, t in found] + [(i, c, "sch:" + t) for i, c, t in sch]
    if endl:
        marks.append((endl[0], endl[1], "note:endnotes"))
    a0, col0 = marks[0][0], marks[0][1]
    out = _fill([c for c in chunks if c["path"][0].startswith(FURN) and c["a"] < a0], start, a0 + (1 if col0 else 0))
    if col0 and out and out[-1]["path"] == ["pre"] and out[-1]["b"] == a0 + 1:
        out[-1]["end_col"] = col0
    for q, (i, c, step) in enumerate(marks):
        new = dict(path=[step], label_raw=None, context=[], a=i, b=len(lines))
        if c:
            new["col"] = c
        if q + 1 < len(marks):
            ni, nc, _ = marks[q + 1]
            new.update(b=ni + 1, end_col=nc) if nc else new.update(b=ni)
        out.append(new)
    return out



# Confirm a signer by the surrounding formula, not just an office name. A second
# instrument can start immediately after the dates, also in a nonterminal chunk.
_RU_SIGN = re.compile(r'Президент Российской Федерации (?:[А-ЯЁ]\.\s*){1,2}[А-ЯЁ][а-яё-]{2,}')
_LV_NAME = r'(?:[A-ZĀČĒĢĪĶĻŅŠŪŽ]\.\s*){1,3}[A-ZĀČĒĢĪĶĻŅŠŪŽ][^\W\d_]{2,}(?:-[^\W\d_]+)?'
_LV_PM = re.compile(r'Ministru prezidents ' + _LV_NAME)
_LV_OTHER = re.compile(r'(?=[^\d]{0,88}(?:ministr[se]|biedrs) )[\w, -]{2,108} ' + _LV_NAME)
_LV_WHEN = re.compile(r'Rīgā \d{4}\.\s*gada \d{1,2}\.\s*[a-zāčēģīķļņšūž]+(?: \(prot\..{1,55}\))?')
_LV_EARLY = re.compile(r'Latvijas Republikas Ministru Padomes priekšsēdētājs ' + _LV_NAME +
                       r' Latvijas Republikas [^\d.]{1,65} ' + _LV_NAME)
_BH_HIJRI = re.compile(r'صدر (?:بتاريخ|في|في قصر الرفاع: بتاريخ):? \d{1,2} [\u0621-\u0652 ]{2,30} \d{4}\s*ه')
_BH_CIVIL = re.compile(r'الموافق:? \d{1,2} [\u0621-\u0652 ]{2,15} \d{4}\s*م')
_BH_ART = re.compile(r'مادة\s*-\s*([1-9]\d{0,2})\s*-')


# Bahrain's older orders often omit the era letters, split the palace
# from the Hijri date, or put the office AFTER the name. Require both dates
# and a separate signing block, not just a sentence starting with صدر.
_BAHRAIN_HIJRI = r'\d{1,2}\s*[\u0621-\u0652 ]{2,30}\s*\d{4}\s*ه?\.?'
_BAHRAIN_NUM = r'\d{1,2}\s*/\s*\d{1,2}\s*/\s*(?:19|20)\d\d\s*م\.?'
_BAHRAIN_DATE = re.compile(
    r'(?:حرر في|صدر (?:بتاري[خح]|في|(?:في قصر|بقصر)\s*الرفاع\s*:?\s*بتاريخ))\s*:?\s*'
    + _BAHRAIN_HIJRI)
_BAHRAIN_EQ = re.compile(r'الموافق\s*:?\s*(?:\d{1,2}\s*[\u0621-\u0652 ]{2,20}\s*(?:19|20)\d\d\s*م?\.?|'
                         + _BAHRAIN_NUM + ')')
_BAHRAIN_REVERSE = re.compile(r'صدر في\s*:?\s*' + _BAHRAIN_NUM + r' الموافق\s*:?\s*' + _BAHRAIN_HIJRI)
_BAHRAIN_ROLE = re.compile(
    r'(?:أمير دولة البحرين|ملك مملكة البحرين|محافظ مصرف البحرين المركزي|محافظ مؤسسة نقد البحرين|'
    r'(?:النائب الأول لرئيس|نائب رئيس|رئيس) مجلس الوزراء|'
    r'(?:وزيرة?|رئيس|الرئيس التنفيذي|رئيسة) [\u0621-\u0652 ]{2,80})')
_BAHRAIN_NAME = re.compile(r'(?:(?:د\s*\.|الدكتور/|الفريق طبيب/|د\s*/)\s*)?[\u0621-\u0652]{2,}(?: [\u0621-\u0652]+){1,11}')
_BAHRAIN_CONT = re.compile(r'والشئون الإسلامية والأوقاف|والحكومة الإلكترونية|الفريق أول ركن|'
                            r'انتخاب أعضاء مجلس النواب|لصندوق التقاعد|الفريق أول|الفريق طبيب|'
                            r'سوق البحرين للأوراق المالية|الهيئة العامة لصندوق التقاعد|'
                            r'القائم بأعمال وزير السياحة|البحرية والبيئة والحياة الفطرية|'
                            r'لتنظيم المهن والخدمات الصحية')
_BAHRAIN_APPENDIX = re.compile(
    r'\(?(?:بيان بأسماء|الجدول|جدول|جداول|عقد تأسيس|اللائحة|لائحة|اتفاقية|ملخص|ملحق|الملحق|'
    r'قائمة|مرفق|نموذج|النظام الأساسي|نظام \(قانون\))(?: |$)')
_BAHRAIN_MARK = re.compile(r'مادة\s*[-–]\s*([1-9]\d{0,2})\s*[-–]')
_BAHRAIN_WORDS = {'أولى': 1, 'ثانية': 2, 'ثالثة': 3, 'رابعة': 4, 'خامسة': 5, 'سادسة': 6,
                   'سابعة': 7, 'ثامنة': 8, 'تاسعة': 9, 'عاشرة': 10}


def _bh_designation(s):
    if m := _BAHRAIN_MARK.fullmatch(s):
        return int(m[1])
    if (s.startswith('(') and s.endswith(')')) or (s.startswith('"') and s.endswith('"')):
        s = s[1:-1].strip()
    if s.startswith('المادة ال'):
        return _BAHRAIN_WORDS.get(s[len('المادة ال'):])
    if s.startswith('مادة '):
        return _BAHRAIN_WORDS.get(s[len('مادة '):])


def _bh_office(t, q):
    if _BAHRAIN_ROLE.fullmatch(t[q-1]) and _BAHRAIN_NAME.fullmatch(t[q-2]):
        return q-2
    if not _BAHRAIN_NAME.fullmatch(t[q-1]):
        return None
    j = q-2
    if _BAHRAIN_CONT.fullmatch(t[j]):
        j -= 1
    if not _BAHRAIN_ROLE.fullmatch(t[j]):
        return None
    if j > 1 and t[j].startswith('رئيس ') and t[j-1].startswith('وزير ') and _BAHRAIN_ROLE.fullmatch(t[j-1]):
        j -= 1
    return j


def _bh_decree(lines, c, ix):
    t = [' '.join(lines[i].replace('ـ', '').split()) for i in ix]
    for q in range(3, len(t)-1):
        if not t[q].startswith(('صدر ', 'حرر في')):
            continue
        g = q + (2 if t[q+1].startswith('بتاريخ') else 1)
        if g >= len(t):
            continue
        if not ((_BAHRAIN_EQ.fullmatch(t[g]) and _BAHRAIN_DATE.fullmatch(' '.join(t[q:g]))) or
                _BAHRAIN_REVERSE.fullmatch(' '.join(t[q:g+1]))):
            continue
        j = _bh_office(t, q)
        if not j or not t[j-1] or _bh_designation(t[j-1]):
            continue
        end = ix[g+1] if g+1 < len(ix) else c['b']
        head = _bh_order(lines, c, ix[j], local=True)
        head.append(_furn('signature', ix[j], end))
        if end < c['b']:
            step = ('ann:bh' if _BAHRAIN_APPENDIX.match(t[g+1]) else
                    'note:correction' if t[g+1] == 'استدراك' else UNP + ':following_instrument')
            head.append(dict(path=[step], label_raw=None, context=[], a=end, b=c['b']))
        return head


def _bh_order(lines, c, end, local=False):
    # مادة -1- etc. in a signed order: only the complete series before the
    # first date pair; not an enumeration in the accompanying document.
    if c['path'] == ['text']:
        if local:
            seq = [(i, n) for i in range(c['a'], end) if (n := _bh_designation(lines[i].strip()))]
        else:
            seq = [(i, int(m[1])) for i in range(c['a'], end) if (m := _BH_ART.fullmatch(lines[i].strip()))]
        if len(seq) >= 2 and all(n == j + 1 for j, (_, n) in enumerate(seq)):
            head = [dict(c, path=['pre'], b=seq[0][0])] if seq[0][0] > c['a'] else []
            for (i, n), b in zip(seq, [a for a, _ in seq[1:]] + [end]):
                head.append(dict(c, path=[f'art:{n}'], label_raw=lines[i].strip(), a=i, b=b))
            return head
        c = dict(c, path=['body'])
    return [dict(c, b=end)]


_BH_ATTACHED = re.compile(r'(?:ال)?مادة\s*(?:[-–]\s*([1-9]\d{0,2})\s*[-–]|\(\s*([1-9]\d{0,2})\s*\))')
_BH_PART = re.compile(r'(?:الباب|الفصل) ال(?:[أا]ول|ثاني|ثالث|رابع|خامس|سادس|سابع|ثامن|تاسع|عاشر)')


def _bh_attachment(lines, c):
    if c['path'] != ['ann:bh']:
        return [c]
    # The signed order is complete. A separate series in the accompanying
    # statute belongs to that attachment, including printed gaps and repeats.
    t = {i: ' '.join(lines[i].replace('ـ', '').split()) for i in range(c['a'] + 1, c['b'])}
    seq = [(i, int(m[1] or m[2])) for i, s in t.items() if (m := _BH_ATTACHED.fullmatch(s))]
    if [n for i, n in seq[:3]] != [1, 2, 3]:
        return [c]
    ix = {i for i, n in seq}
    for (i, n), (j, k) in zip(seq, seq[1:]):
        if k == n + 2:
            for p in range(i + 1, j):
                if re.fullmatch(r'(?:ماد ة|مدة|ماد|مادة)\s*[-–_]\s*' + str(n + 1) + r'\s*[-–]', t[p]):
                    ix.add(p)
    for i, s in t.items():
        if (_BH_PART.fullmatch(s) or (i < seq[0][0] and len(s) < 100 and
                re.fullmatch(r'النظام (?:الداخلي|الأساسي)(?: .*)?', s))):
            ix.add(i)
    starts = {c['a']: ('ann:bh', None)}
    for j, i in enumerate(sorted(ix), 1):
        starts[i] = f'ann:bh{j}', lines[i].strip()
    return _page_series(c, starts, c['b'])


def _bh_attachments(lines, chunks):
    # A parenthesised series can be detected before the dash-numbered
    # order. Only reassign it if the signed order and the annex independently
    # exhibit their own series and no other type would be overwritten.
    if (len(chunks) >= 4 and [c['path'] for c in chunks[:4]] ==
            [['pre'], ['art:1'], ['art:2'], ['art:3']] and
            all(c['path'][0].startswith(('art:', 'heading:')) for c in chunks[1:])):
        c = dict(path=['text'], a=chunks[0]['a'], b=len(lines), context=[], label_raw=None)
        ix = [i for i in range(c['a'], c['b']) if lines[i].strip()]
        host = _bh_decree(lines, c, ix) or _bh_signed(lines, c, ix)
        if (host and len(host) >= 3 and host[-3]['path'] == ['art:2'] and host[-1]['path'] == ['ann:bh']
                and host[-1]['a'] < chunks[1]['a']):
            parts = _bh_attachment(lines, host[-1])
            if len(parts) > 1:
                return host[:-1] + parts
    return [part for c in chunks for part in _bh_attachment(lines, c)]


def _bh_signed(lines, c, ix):
    text = [lines[i].strip().replace('ـ', '') for i in ix]
    for q in range(3, len(ix) - 1):
        if not text[q].startswith('صدر '):
            continue
        g = q + (2 if text[q] == 'صدر في قصر الرفاع:' else 1)
        if (g >= len(ix) or not _BH_CIVIL.fullmatch(text[g])
                or not _BH_HIJRI.fullmatch(' '.join(text[q:g]))
                or not re.fullmatch(r'(?:وزير[ة]? [\u0621-\u0652 ]{2,66}|ملك مملكة البحرين)', text[q - 2])
                or not re.fullmatch(r'[\u0621-\u0652 ]{3,66}', text[q - 1])):
            continue
        end = ix[g + 1] if g + 1 < len(ix) else c['b']
        out = _bh_order(lines, c, ix[q - 2])
        out.append(_furn('signature', ix[q - 2], end))
        if end < c['b']:
            known = text[g + 1].startswith(('بيان بأسماء ', 'عقد تأسيس ', 'لائحة ', 'اتفاقية '))
            step = 'ann:bh' if known else UNP + ':following_instrument'
            out.append(dict(path=[step], label_raw=None, context=[], a=end, b=c['b']))
        return out


def _lv_signed(lines, c, ix):
    t = [lines[i].strip() for i in ix]
    out = []
    # The early Rīgā dateline after a numbered cabinet order is publication
    # matter, not the end of the body. Do not use a date further into the act.
    for j in (1, 2):
        if (len(ix) > j + 1 and t[0].startswith(('Ministru ', 'Latvijas Republikas Ministru '))
                and re.search(r'Nr\.\s*\d+(?:-r)?$', t[j - 1]) and _LV_WHEN.fullmatch(t[j])):
            out.append(dict(c, path=['note:publisher'], b=ix[j + 1]))
            c = dict(c, a=ix[j + 1])
            break
    for j in range(1, len(ix)):
        if ix[j] <= c['a']:
            continue
        if t[j] == 'Latvijas Republikas' or t[j].startswith('Latvijas Republikas Ministru Padomes priekšsēdētājs '):
            for e in range(j + 2, min(j + 7, len(ix))):
                if (t[e] in ('APSTIPRINĀTS', 'APSTIPRINĀTI', 'APSTIPRINĀTA')
                        and _LV_EARLY.fullmatch(' '.join(t[j:e - int(bool(_LV_WHEN.fullmatch(t[e - 1])))]))):
                    return out + [dict(c, path=['body'], b=ix[j]), _furn('signature', ix[j], ix[e]),
                                  dict(c, path=['ann:lv'], a=ix[e])]
        if len(ix) - j <= 6 and t[j].startswith('Ministru prezidents'):
            k = j + (2 if t[j] == 'Ministru prezidents' else 1)
            if (_LV_PM.fullmatch(' '.join(t[j:k]))
                    and (k == len(ix) or _LV_OTHER.fullmatch(' '.join(t[k:])))):
                return out + [dict(c, b=ix[j]), _furn('signature', ix[j], c['b'])]
    return out + [c]


_OM_DATE = r'\d{1,2}\s*(?:/\s*\d{1,2}\s*/|[\u0621-\u0652 ]{2,26})\s*\d{4}\s*'
_OM_OFFICE = re.compile(r'(?:وزيرة?|رئيسة?|المفتش|الرئيس|نائب|الأمين|الوزير|وكيل|المدير|سلطان|محافظ|أمين) ')
_OM_PUBLISHED = re.compile(r'نشر (?:هذا المرسوم )?في عدد الجريدة الرسمية رقم \(\d+\) الصادر في ')
_OM_TITLE = re.compile(r'(?:ال)?(?:لائحة|نظام|ضوابط|قواعد|شروط|أحكام|قانون|تعديلات|تعديل) ')


def _om_signed(lines, c, ix):
    # Here the dates PRECEDE the signer. A numbered gazette notice
    # separates this order from the title of the new set of articles.
    t = [' '.join(lines[i].replace('ـ', '').replace('\u200d', '').split()) for i in ix]
    for q in range(1, len(t)-4):
        if not (t[q].startswith('صدر في') and re.fullmatch('صدر في: ' + _OM_DATE + 'ه', t[q])
                and re.fullmatch('الموافق *: ' + _OM_DATE + 'م?', t[q+1]) and _OM_OFFICE.match(t[q+3])):
            continue
        j = next((k for k in range(q+4, min(len(t), q+7)) if _OM_PUBLISHED.match(t[k])), None)
        if not j or not all(re.fullmatch(r'[\u0621-\u0652 ./]{3,118}', s) for s in t[q+2:j]):
            continue
        end = c['b']
        at = ix + [end]
        out = [dict(c, b=ix[q]), _furn('signature', ix[q], ix[j]),
               dict(path=['note:publication'], a=ix[j], b=at[j+1], context=[], label_raw=None)]
        j += 1
        if j < len(t) and _OM_TITLE.match(t[j]):
            out.append(dict(path=['heading:title'], a=ix[j], b=at[j+1], context=[], label_raw=None))
            j += 1
        if j < len(t):
            if t[j] in ('الفصل الأول', 'الباب الأول') and len(t)-j <= 3:
                step, label = 'heading:division', lines[ix[j]].strip()
            else:
                step, label = 'ann:om', None
            out.append(dict(path=[step], a=ix[j], b=end, context=[], label_raw=label))
        return out


def signed_forms(lines, chunks, start, unit=None):
    out = []
    for c in chunks:
        a, b = c['a'], c['b']
        if (b > a + 2 and (c['path'] == ['text'] or _kindstep(c) == 'prov')
                and not any(k in c for k in ('join', 'col', 'end_col'))):
            ix = None
            for i in range(a, min(len(lines), b)):
                s = lines[i].strip()
                if (s.startswith('صدر ') or (unit == 'n:bh' and s.startswith('حرر في'))
                        or (c['path'] == ['text'] and s.startswith(('Ministru ', 'Latvijas Republikas')))):
                    ix = [q for q in range(a, min(len(lines), b)) if lines[q].strip()]
                    break
            if ix:
                new = ((unit == 'n:om' and _om_signed(lines, c, ix)) or
                       (unit == 'n:bh' and _bh_decree(lines, c, ix)) or _bh_signed(lines, c, ix))
                if new or c['path'] == ['text']:
                    out.extend(new or _lv_signed(lines, c, ix))
                    continue
        out.append(c)
    return out


def closing_block(lines, chunks, start):
    """Last body chunk (a provision, or the single body of a file without labels; annexes, notes and
    furniture may follow it): its closing
    matter is held as furniture (furn:signature). Uses compiler.frontends.common.furniture:
    (1) a rule line whose next text line is a place-and-date, signing or closing-formula line,
    with no marked line after it; else (2) the earliest place-and-date or signing line in the
    last 12 lines that only short unmarked lines follow; else (3) a closing-formula line
    (trailing_for: Data a, IN WITNESS WHEREOF, صدر في, ...) that only short unmarked lines
    follow. A rule line with nothing after it stays in the body (adapter rule)."""
    if not chunks:
        return chunks
    j = len(chunks) - 1                     # last body chunk; annexes, schedules, notes, furniture after it
    while j >= 0 and not (chunks[j]["path"][:1] == ["text"] or _kindstep(chunks[j]) == "prov"):
        if chunks[j]["path"][:1] == ["pre"]:
            return chunks
        j -= 1
    if j < 0:
        return chunks
    c = chunks[j]
    a, b = c["a"], min(c["b"], len(lines))
    # A new gazette section or a numbered attachment can start just
    # after the office line, inside the last unsplit body chunk.
    for i in range(a + 2, b - 1):
        if not re.fullmatch(r"miniszterelnök|.{1,85} miniszter", lines[i].strip()) or not re.fullmatch(
                r".{1,90}\s+s\.\s*k\.,", lines[i - 1].strip()):
            continue
        title = lines[i + 1].strip()
        if re.fullmatch(r"(?:[IVX]+\. rész )?HATÁROZATOK", title):
            step = UNP + ":following_gazette_section"
        elif re.match(r"(?:\d+\. melléklet|Melléklet) a[z]? \d+/\d{4}\.", title):
            step = "ann:hu"
        else:
            continue
        if c["path"] == ["text"]:
            c = dict(c, path=["body"])
        end = b
        if step == "ann:hu":
            end = next((q for q in range(i + 2, b) if re.fullmatch(
                r"[IVX]+\. rész HATÁROZATOK", lines[q].strip())), b)
        sig = i - 1
        if i - 2 > a and _furniture.place_date_line(lines[i - 2].strip(), ["hu"]):
            sig -= 1
        out = [dict(c, b=sig), _furn("signature", sig, i + 1),
               dict(c, path=[step], label_raw=None, a=i + 1, b=end)]
        if end < b:
            out.append(dict(c, path=[UNP + ":following_gazette_section"], label_raw=None, a=end))
        return chunks[:j] + out + chunks[j + 1:]
    mk = lambda t: bool(mark_key(t) or re.match(r"^#{1,6}\s", t) or _FURN_LABEL(t))
    def closer(t):
        t = t.strip()
        return bool(t) and (_furniture.place_date_line(t) or _furniture.sign_line(t) or t.startswith(_TRAIL))
    def only_short(i):
        rest = [x for x in lines[i + 1:b] if x.strip()]
        return len(rest) <= 30 and not any(mk(x) or len(x.strip()) > 110 for x in rest)
    cut = None
    for i in range(a + 1, b):
        if _furniture.rule_line(lines[i]):
            q = next((q for q in range(i + 1, b) if lines[q].strip()), None)
            if q is not None and only_short(q):
                t = lines[q].strip()
                signer = (t == "صدر عن بيروت" and q + 1 < b
                          and _furniture.place_date_line(lines[q + 1].strip(), ["ar"]))
                if closer(t) or signer or t == "مفتي الجمهورية اللبنانية":
                    cut = i
            break
    if cut is None:
        s = _furniture.signature_start(lines, a, b, marked=mk)
        if s is not None and not _furniture.rule_line(lines[s]):
            cut = s
    if cut is None:
        cut = next((i for i in range(a + 1, b) if lines[i].strip().startswith(_TRAIL) and only_short(i)), None)
    if cut is None:
        # Hungarian signing line and office without a preceding place/date.
        tail = [i for i in range(max(a + 1, b - 12), b) if lines[i].strip()]
        if (len(tail) >= 2 and lines[tail[-1]].strip() == "miniszterelnök"
                and re.fullmatch(r".{1,90}\s+s\.\s*k\.,", lines[tail[-2]].strip())):
            cut = tail[-2]
    if cut is not None and lines[cut].strip() == 'Москва, Кремль':
        i = next((i for i in range(cut - 1, a, -1) if lines[i].strip()), None)
        if i is not None and _RU_SIGN.fullmatch(lines[i].strip()):
            cut = i
    if cut is None or cut <= a or not any(lines[x].strip() for x in range(a, cut)):
        return chunks
    return chunks[:j] + [dict(c, b=cut), _furn("signature", cut, c["b"])] + chunks[j + 1:]


# Some publishers issue one rule per file. The generic splitter needs two
# marks; do not relax it for quotes or references. Check the publisher and
# title (or enactment formula), then the complete set of displayed labels.
_CT_MARK = re.compile(r'## (Sec\. (\d+[a-z]?-[0-9a-zA-Z]+-[0-9a-zA-Z]+(?:\.\d+)?)\.)(?:\s|$)')
_CT_NOTE = re.compile(r'(?:\((?:Adopted effective|Effective) (?:' + _MONTHS + r') \d{1,2}, \d{4}.*\)'
                      r'|Notes: For \d{4} repeal, see Sec\. \d+ of Public Act \d+-\d+\. \(.+ \d{4}\))')
_KS_MARK = re.compile(r'((\d+ *[-‑](\d+[a-z]?)[-‑] *\d+[a-z]?) *\.)(?=\s|“|$)')
_KS_NOTE = re.compile(r'\(Authorized by (?:and implementing )?K\.S\.A\.? .*\b\d{4}(?: to (?:K\.A\.R\. |agency )?[\d-]+ *)?\.\)')
_FI_MARK = re.compile(r'### ((\d+(?: [a-z])?) §\.?)(?:\s|$)')
_FI_PLACE = re.compile(r'(?:(?:Naantalissa ja )?Helsingissä|Naantalissa|Kultarannassa) \d{1,2}\.\d{1,2}\.\d{4}')


def _fi_display(c, ix, text):
    # A single amendment can print several suffix sections but only one
    # numeric one. Distinguish the amending act's own commencement clause.
    hs = [i for i, t in enumerate(text) if t.startswith('#')]
    if not hs or not hs[0] or not text[hs[0] - 1].endswith((' seuraavasti:', ' näin kuuluvaksi:')):
        return
    out = [dict(c, path=['pre'], b=ix[hs[0]])]
    context, marks = [], []
    chap = re.match(r'## (\d+(?: [a-z])?) luku\b', text[hs[0]])
    if chap:
        context = ['chap:' + chap[1].replace(' ', '')]
        marks = [ix[hs.pop(0)]]
    if not hs or len(text) - hs[-1] < 4:
        return
    if not (FI_SIGN.fullmatch(text[-2].removesuffix(".")) or _FI_PLACE.fullmatch(text[-2])) or len(text[-1]) > 200:
        return
    stop = len(text) - 2
    end = stop
    while end > hs[-1] + 1 and re.fullmatch(r'[A-Za-z]{2,8} \d+/\d{4}', text[end - 1]):
        end -= 1
    if not text[end].startswith('HE '):
        end = stop
    cut = next((i for i in range(hs[-1] + 2, end) if re.match(
        r'Tämä (?:laki|asetus|päätös) tulee voimaan \d', text[i])), end)
    for i, j in zip(hs, hs[1:] + [cut]):
        label = _FI_MARK.match(text[i])
        if not label or i + 1 >= j:
            return
        out.append(dict(c, path=['par:' + label[2].replace(' ', '')], label_raw=label[1],
                        context=context, division_marks=marks, a=ix[i], b=ix[j]))
        marks = []
    if cut < end:
        out.append(dict(c, path=['body'], a=ix[cut], b=ix[end]))
    if end < stop:
        out.append(dict(c, path=['note:history'], a=ix[end], b=ix[stop]))
    out.append(_furn('signature', ix[stop], c['b']))
    return out


_IN_CITE = (r'(?:P\.L\.\d+-\d{4}(?:\(ss\))?, SEC\.\d+|Acts \d{4}(?:\(ss\))?, '
            r'(?:P\.L\.\d+, SEC\.|c\.\d+, s\.)\d+)(?:\.\d+)?')
_IN_REFS = rf'{_IN_CITE}(?:(?:; | and ){_IN_CITE})*\.'
_IN_HISTORY = re.compile(rf'(?:As added by |Formerly: ){_IN_REFS}(?: (?:As a|A)mended by {_IN_REFS})?'
                         rf'(?: Expired \d+-\d+-\d{{4}} by {_IN_REFS})?(?: Repealed by {_IN_REFS})?')
_CITY_CITE = re.compile(r'\((?:Ords?\. (?:No\. )?[\w-]*\d|ORD-\d|Prior code § ?\d|Code \d{4},|'
                        r'(?:Added|Amend) Coun\. J\. \d+-\d+-\d+, p\. \d|G\.O\. \d+, \d{4}, §)')


def _code_history(lines, chunks, start, unit):
    """Separately printed source credits in single-section code records."""
    if not chunks or start < 1:
        return chunks
    c = chunks[-1]
    if (c['path'] != ['text'] and _kindstep(c) != 'prov') or c.get('join') or c.get('col'):
        return chunks
    title = lines[start-1].strip()
    ix = [i for i in range(c['a'], min(c['b'], len(lines))) if lines[i].strip()]
    if not ix or not title.startswith('# '):
        return chunks
    last = lines[ix[-1]].strip()
    j = len(ix) - 1
    if unit == 's:us-in' and re.match(r'# IC \d+(?:[.-]\d+)+\. ', title):
        omit = re.search(r'\. Not in the Indiana Code (\d{4})$', title)
        if omit and not j and last == f'This section is not printed in the Indiana Code {omit[1]}.':
            return chunks[:-1] + [dict(c, path=['note:publisher'], label_raw=None)]
        if not _IN_HISTORY.fullmatch(last):
            return chunks
        if j and re.fullmatch(r'\[(?:Pre-|\d{4} )[\w ]*(?:Recodification|Revision) Citations?: [^\]]+\]',
                              lines[ix[j-1]].strip()):
            j -= 1
        if not j:
            if ((title.endswith('. Repealed') and ' Repealed by ' in last)
                    or (title.endswith('. Expired') and ' Expired ' in last and ' Repealed by ' not in last)):
                return chunks[:-1] + [dict(c, path=['note:publisher'], label_raw=None)]
            return chunks
        if not re.match(r'Sec\. \d+(?:\.\d+)*\. ', lines[ix[0]].strip()):
            return chunks
    elif unit == 's:us-ut' and title.startswith('# Utah Code § '):
        if not j and re.fullmatch(r'Renumbered: not in the Utah Code in force on \d{4}-\d\d-\d\d\.', last):
            return chunks[:-1] + [dict(c, path=['note:publisher'], label_raw=None)]
        if not re.fullmatch(r'(?:Enacted|(?:Renumbered and )?Amended|Repealed and Re-enacted) by '
                            r'Chapter \d+, \d{4} (?:General Session|Special Session \d+)', last):
            return chunks
        while j and re.fullmatch(r'Amended by Chapter \d+, \d{4} (?:General Session|Special Session \d+)',
                                 lines[ix[j-1]].strip()):
            j -= 1
    elif unit == 's:us-mo' and re.match(r'# \d+\.\d+(?:-\d+)?\. ', title):
        rules = [j for j, i in enumerate(ix) if re.fullmatch(r'\xad*-{5,}', lines[i].strip())]
        if len(rules) != 1 or rules[0] + 1 >= len(ix):
            return chunks
        j = rules[0]
        if not re.fullmatch(r'\((?:L\.|RSMo) \d{4} .*[SH]\.B\. \d.*\)', lines[ix[j+1]].strip()):
            return chunks
        refs = False
        for i in ix[j+2:]:
            line = lines[i].strip()
            if refs:
                if not re.fullmatch(r'[A-Za-z][^#]*, \d+\.\d+(?:-\d+)?', line):
                    return chunks
            elif line in ('CROSS REFERENCE:', 'CROSS REFERENCES:'):
                refs = True
            elif not re.match(r'\(Source: RSMo \d{4} §|\*Word |\*Subsection |\(\d{4}\) ', line):
                return chunks
    elif unit.startswith('l:us-'):
        if last == '---' and j:
            j -= 1
            last = lines[ix[j]].strip()
        if not (_CITY_CITE.match(last) and last.endswith((')', ').')) and last.count('(') == last.count(')')):
            return chunks
    else:
        return chunks
    if j:
        return chunks[:-1] + [dict(c, b=ix[j]), dict(c, a=ix[j], path=['note:history'], label_raw=None)]
    return chunks


def _in_display(c, title, ix, text):
    # A catalogue entry, not the omitted section or a new edition of its chapter.
    cite = r'P\.L\.\d+-\d{4}(?:\(ss\))?, SEC\.\d+'
    status = (rf'(?:As added by {cite}\. )?(?:Expired [\d-]+|Repealed) by '
              rf'{cite}(?:(?:; | and ){cite})*\.')
    ic = re.fullmatch(r'# IC [\d.]+(?:-[\d.]+)+\. Not in the Indiana Code (\d{4})', title)
    if ic and 3 <= len(ix) <= 7:
        notice = (f'This section is not printed in the Indiana Code {ic[1]}. '
                  'Its chapter or article is printed as:')
        if (text[0] == notice
                and re.fullmatch(r'(?:Chapter|ARTICLE) \d+(?:\.\d+)*\. (?:Expired|Repealed|EXPIRED|REPEALED)', text[1])
                and (len(ix) == 3 or text[2].startswith(('Note: This repeal ', "Revisor's Note: ")))
                and not any(re.match(r'(?:#+\s*|Sec(?:tion)?\.?\s+\d|Article |Chapter )', t, re.I) for t in text[2:])
                and (re.fullmatch(r'\[(?:Pre-)?\d{4} [\w ]*(?:Recodification|Revision) Citations:', text[-1])
                     or re.fullmatch(status, text[-1]))):
            return [dict(c, path=['note:publisher'])]
    iac = re.match(r'# (\d+ IAC [\d.]+-[\d.]+-(\d+(?:\.\d+)*)) - ', title)
    if (iac and len(ix) >= 7 and text[0].startswith('Authority: ') and text[1].startswith('Affected: ')
            and text[2] == f'Sec. {iac[2]}.' and text.count('### Notes') == 1
            and not any(re.match(r'(?:#+\s*)?Sec(?:tion)?\.?\s+\d', t, re.I) for t in text[3:])):
        n = text.index('### Notes')
        if 4 <= n <= len(ix) - 3 and text[n + 1] == iac[1]:
            return [dict(c, path=['note:publisher'], b=ix[2]),
                    dict(c, path=['sec:' + iac[2]], label_raw=text[2], a=ix[2], b=ix[n]),
                    dict(c, path=['note:history'], a=ix[n])]


def single_display(lines, chunks, start):
    if len(chunks) != 1 or chunks[0]['path'] != ['text']:
        return chunks
    c = chunks[0]
    ix = [i for i in range(c['a'], c['b']) if lines[i].strip()]
    if len(ix) < 2:
        return chunks
    title = lines[start - 1 if start else 0].strip()
    text = [lines[i].strip() for i in ix]
    if title.startswith('# IC ') or re.match(r'# \d+ IAC ', title):
        return _in_display(c, title, ix, text) or chunks
    if re.match(r'\d+/\d{4} ', title):
        return _fi_display(c, ix, text) or chunks
    hs = [i for i, t in enumerate(text) if t.startswith('##')]
    if len(hs) == 1 and text[hs[0]] == '## مادة 1' and title.startswith('# '):
        i = hs[0]
        if i + 1 < len(ix) and (not i or text[i - 1].endswith('يقرر:') or text[0].startswith('المرجع:-قانون ')):
            pre = [dict(c, path=['pre'], b=ix[i])] if i else []
            return pre + [dict(c, path=['art:1'], label_raw='مادة 1', a=ix[i])]
    if (len(text) >= 9 and text[2] == 'Actual Regulation Body' and text[3] == title
            and re.match(r'# \d+ KAR \d+:\d+\.', title) and text[4] == '## RELATES TO:'
            and '## STATUTORY AUTHORITY:' in text and '## NECESSITY, FUNCTION, AND CONFORMITY:' in text
            and [text[j] for j in hs if text[j].startswith('## Section')] == ['## Section 1.']
            and text[hs[-1]] == '## Section 1.'):
        cuts = [0] + hs
        fields = [dict(c, path=['note:publisher'], a=ix[i], b=ix[j]) for i, j in zip(cuts, hs)]
        return fields + [dict(c, path=['sec:1'], a=ix[hs[-1]], label_raw='Section 1.')]
    if text[0] == 'Regulations of Connecticut State Agencies' and hs == [1] and len(text) > 2:
        label = _CT_MARK.match(text[1])
        if not label or title != '# ' + label[2]:
            return chunks
        pos, header, key, ctx, marks, note = 1, 1, 'sec:', [], [], _CT_NOTE
    elif (text[0] == 'Kansas Administrative Regulations' or
          text[:2] == ['.', 'Kansas Administrative Regulations']):
        # A split department line shifts the article; some transferred
        # titles leave a detached full stop before the series masthead.
        first = 1 if text[0] == '.' else 0
        if len(text) < first + 4:
            return chunks
        header = first + 2
        if text[header-1].endswith('—') and not text[header].startswith('Article '):
            header += 1
        if hs and hs not in ([header], [header-1, header]):
            return chunks
        pos = header + 1
        if pos >= len(text):
            return chunks
        if (not _KS_MARK.match(text[pos]) and pos + 1 < len(text)
                and re.fullmatch('[A-Z][A-Za-z ]+', text[pos])):
            pos += 1
        label = _KS_MARK.match(text[pos])
        if not label or not text[header].removeprefix('## ').startswith('Article ' + label[3] + '.—'):
            return chunks
        # Some single-rule displays repeat the number before the text or
        # transfer notice. Never combine two distinct regulation numbers.
        for j in range(pos+1, len(text)):
            m = _KS_MARK.match(text[j])
            if m and (j != pos+1 or m[2] != label[2]):
                return chunks
        key, ctx, marks, note = 'reg:', ['art:' + label[3]], [ix[header]], _KS_NOTE
    else:
        return chunks
    tail = []
    end = c['b']
    if len(text) > pos + 1 and note.fullmatch(text[-1]):
        end = ix[-1]
        tail = [dict(c, path=['note:history'], a=end)]
    address = label[2].lower()
    if key == 'reg:':
        address = address.replace(' ', '').replace('‑', '-')
    return [dict(c, path=['note:publisher'], b=ix[header]),
            dict(c, path=[key + address], label_raw=label[1], context=ctx,
                 division_marks=marks, a=ix[pos], b=end), *tail]


# Several publishers give a single instrument with a preamble and one
# unnumbered order, or with sections numbered in words only. Require the
# complete local formula; a recital quoted inside a section is not a boundary.
_ORDINARY = ('PRIMERO', 'SEGUNDO', 'TERCERO', 'CUARTO', 'QUINTO', 'SEXTO',
             'SÉPTIMO', 'OCTAVO', 'NOVENO', 'DÉCIMO')


def operative_text(lines, chunks, start):
    if not chunks or chunks[0]['path'] != ['text'] or any(
            not c['path'][0].startswith(('furn:', 'note:')) for c in chunks[1:]):
        return chunks
    c = chunks[0]
    a, b = c['a'], c['b']
    lead = [line.strip() for line in lines[a:min(a + 12, b)] if line.strip()]
    if not lead:
        return chunks
    if any(t.startswith('LEY Número ') for t in lead):
        if not any(t.rstrip(':') == 'SANCIONAN CON FUERZA DE' for t in lead):
            return chunks
        starts = [i for i in range(a, b) if lines[i].lstrip().startswith('ARTÍCULO ')]
        if not 2 <= len(starts) <= len(_ORDINARY):
            return chunks
        out = [dict(c, path=['pre'], b=starts[0])]
        for n, i in enumerate(starts):
            m = re.match(r'ARTÍCULO\s+' + _ORDINARY[n] + r'\s*\.', lines[i].lstrip())
            if not m:
                return chunks
            out.append(dict(c, path=[f'art:{n + 1}'], label_raw=m[0], a=i,
                            b=starts[n + 1] if n + 1 < len(starts) else b))
        return out + chunks[1:]
    title = lead[0] if lead[0].startswith('## ') else next(
        (lines[j] for j in range(a - 1, -1, -1) if lines[j].startswith('# ')), '')
    if not title:
        return chunks
    starts = [i for i in range(a + 1, b) if lines[i].lstrip().startswith('NOW, THEREFORE')]
    if len(starts) != 1:
        return chunks
    i, = starts
    sentence = ' '.join(' '.join(lines[i:min(i + 12, b)]).split())
    if title.startswith('# Charleston County Ordinance No.'):
        if ('AN ORDINANCE' not in lead or not any(line.lstrip().startswith('WHEREAS,') for line in lines[a:i])
                or not re.match(r'NOW, THEREFORE BE IT ORDAINED BY CHARL ?ESTON COUNTY COUNCIL THAT\b', sentence)):
            return chunks
    elif not ((title.startswith('## ') or any(t.startswith('[Federal Register Volume ') for t in lead))
              and re.match(r'NOW, THEREFORE, I, .{1,100}?, President of the United States of America, '
                           r'.{0,1900}?\bdo (?:hereby )?proclaim\b', sentence)
              and any(line.lstrip().startswith('IN WITNESS WHEREOF') for line in lines[i+1:])):
        return chunks
    return [dict(c, path=['pre'], b=i), dict(c, path=['body'], a=i), *chunks[1:]]


PASSES = (ocr_issue, es_dotword, contents_runs, cjk_articles, tr_madde, dash_marks, ocr_section, cz_midline, cz_end_number, cz_ocr_cl, cz_part_mid, cz_part_gap, cz_topics, inline_refs, gr_ordinal, gr_divisions, ko_addenda_div, ko_lists, hu_tariffs, hu_chapters,
          im_flat, numbered, amend_body, ocr_roman_sec, closing_note, annex_heads, page_lines, page_furniture, cz_ocr_gap, committee_report, signature_tail, explanatory_tail, single_display, history_tail, signed_forms, closing_block, operative_text, ocr_garble)


HU_PAR = re.compile(r"^(?:#{1,6}\s*)?\d+(?:/[A-Z])?\. §\s*$")
HU_CAPTION = re.compile(r"^[A-ZÁÉÍÓÖŐÚÜŰ][^§„”\"]{1,58}[^\s.,;:§„”\"]$")


def _quote_depth(lines, a, b):
    d = 0
    for x in lines[a:b]:
        d += x.count("„") - x.count("”")
    return d


def hu_caption_forward(lines, chunks, start):
    """Hungarian: an unnumbered caption line ('Záró rendelkezések') on the line just above 'n. §',
    after a blank line, belongs to that section, not to the end of the previous one (outside
    quoted amending text)."""
    for j in range(1, len(chunks)):
        c, prev = chunks[j], chunks[j - 1]
        a = c["a"]
        if not c["path"][0].startswith("par:") or not prev["path"][0].startswith("par:") \
                or a < prev["a"] + 3 or prev["b"] != a or a >= len(lines) or not HU_PAR.match(lines[a].strip()):
            continue
        t = lines[a - 1].strip()
        if lines[a - 2].strip() or not HU_CAPTION.match(t) or _quote_depth(lines, prev["a"], a - 1) > 0:
            continue
        chunks[j - 1] = dict(prev, b=a - 1)
        chunks[j] = dict(c, a=a - 1, head_from=a)
    return chunks


# Publisher displays left at the end of the previous chunk. Accept only a complete
# display directly before the next numbered provision, outside quotation marks.
_DISPLAY = re.compile(r"(T[IÍ]TULO|CAP[IÍ]TULO|SECCI[OÓ]N|SEÇÃO|Seção|PART) "
                      r"(PRELIMINAR|[IVXLCDM]+|\d+|" + '|'.join(_ORDINARY) + r")"
                      r"(?:(?:\. | [–—-] )(.{2,180})|\.?)")
_JO_CHAPTER = re.compile(r'### الفصل ([ء-ي]+(?: عشر)?) — [^.;،؟]{2,180}')
_DISPLAY_PARENTS = {'title': ('chap',), 'chap': ('sect',)}


def _displays(lines, prev, c):
    a, b = prev['a'], c['a']
    sec = c['path'][0].startswith('sec:')
    if (not sec and not c['path'][0].startswith('art:') or prev.get('end_col') or c.get('col')
            or b <= a + 1 or prev['b'] > b or any(s.strip() for s in lines[prev['b']:b])
            or prev['path'] != ['pre'] and _kindstep(prev) != 'prov'):
        return []
    ix = [i for i in range(max(a, b - 12), b) if lines[i].strip()]
    for j, i in enumerate(ix):
        jo = (not sec and b < len(lines) and j == len(ix) - 1 and lines[b].startswith('##### المادة ')
              and _JO_CHAPTER.fullmatch(lines[i].strip()))
        if not jo and not _DISPLAY.fullmatch(lines[i].strip()):
            continue
        prefix = '\n'.join(lines[a:i])
        if any(prefix.count(l) > prefix.count(r) for l, r in [('“', '”'), ('«', '»')]) or prefix.count('"') % 2:
            return []
        if jo:
            return [(i, 'chap', jo[1].replace(' ', '-'))]
        marks = []
        while j < len(ix):
            p = ix[j]
            m = _DISPLAY.fullmatch(lines[p].strip())
            if not m:
                return []
            unit, number, title = m.groups()
            level = {'T': 'title', 'C': 'chap', 'S': 'sect', 'P': 'part'}[unit[0]]
            if number in _ORDINARY and level not in ('title', 'chap'):
                return []
            if sec != (level == 'part') or (marks and level not in _DISPLAY_PARENTS.get(marks[-1][1], ())):
                return []
            marks.append((p, level, number.lower()))
            j += 1
            if title:
                if not title[0].isupper() or (sec and not title.isupper()):
                    return []
            else:
                if j >= len(ix):
                    return []
                title = lines[ix[j]].strip()
                mixed = unit in ('SEÇÃO', 'Seção') and re.fullmatch(r'D[oa]s? [A-ZÀ-Ü][\w ,/–-]{1,175}', title)
                if (not title.isupper() and not mixed) or not 3 <= len(title) <= 180 or _DISPLAY.fullmatch(title):
                    return []
                j += 1
                if j < len(ix) and level == 'chap' and re.fullmatch(r'D[oa]s? [a-záéíóúç ]{3,60}', lines[ix[j]].strip()):
                    j += 1
        return marks
    return []


def display_forward(lines, chunks):
    base, extra = None, []
    for j, c in enumerate(chunks):
        if not j:
            continue
        prev = chunks[j - 1]
        if c['context'] != base or _kindstep(c) != 'prov':
            extra = []
        base = c['context']
        marks = _displays(lines, prev, c)
        # Separate numeric footnote cue before a bracketed amending insertion.
        a = c['a']
        if (not marks and a >= 3 and a < len(lines) and lines[a].strip().startswith('[')
                and lines[a - 1].strip().isdigit() and c['path'][0].startswith('sec:')):
            marks = _displays(lines, dict(prev, b=min(a - 1, prev['b'])), dict(c, a=a - 1))
            if marks:
                c = dict(c, a=a - 1, head_from=a)
        if marks:
            chunks[j - 1] = dict(prev, b=marks[0][0])
            # An incoming section replaces its sibling, retaining the chapter.
            level = marks[0][1]
            parents = {'chap': ('title:',), 'sect': ('title:', 'chap:')}.get(level, ())
            extra = [step for step in extra if step.startswith(parents)]
            extra += [level + ':' + num for _, level, num in marks]
            c = dict(c, division_marks=[p for p, _, _ in marks])
        if extra:
            chunks[j] = dict(c, context=base + extra)
    return chunks


_DIV = re.compile(r'(Division|Subdivision) (\d+[A-Z]?) [A-Z][^\n]{0,98}[^,.;:!?\s]')
_PART = re.compile(r'## Part (\d+[A-Z]?)\b.*')
_DIV_HEADS = headings_for() + (r'(?:Subd|D)ivision \d+[A-Z]?\b', r'Part \d+[A-Z]\b')


def _between_sections(lines, start, end):
    """Validate a contiguous display stack, allowing one line of title wrap."""
    ix = [i for i in range(max(start, end - 12), end) if lines[i].strip()]
    for j, i in enumerate(ix):
        if not _DIV.fullmatch(lines[i]):
            continue
        marks = []
        while j < len(ix):
            at = ix[j]
            m = _DIV.fullmatch(lines[at])
            if not m:
                return []
            step = 'div' if m[1] == 'Division' else 'subdiv'
            if marks and (marks[-1][1], step) != ('div', 'subdiv'):
                return []
            marks.append((at, step, m[2].lower()))
            j += 1
            if (j < len(ix) and ix[j] == at + 1 and not _DIV.fullmatch(lines[ix[j]])
                    and re.fullmatch(r'(?:[a-z]|Local Law|19\d\d|20\d\d)[^.;:!?]{0,72}', lines[ix[j]])):
                j += 1
        # Close in a detection window. Only accept the exact heading boundary;
        # an earlier heading or unclosed quotation needs its own reading.
        before = '\n'.join(lines[start:i])
        if (before.count('“') > before.count('”') or before.count('"') % 2
                or before.rstrip().lower().endswith(('insert—', 'substitute—'))):
            return []
        sample = '\n'.join(lines[i - 1:end]).encode() if i else b''
        cut, reason = close_span(sample, 0, len(sample), headings=_DIV_HEADS, strip_md=True, trailing=())
        if i and (cut, reason) != (len(lines[i - 1].encode()) + 1, 'heading'):
            return []
        return marks
    return []


def division_displays(lines, chunks):
    """A plain Division under a marked Part before a marked Section. Distinguish
    local laws' missing section markup from the sections quoted by an insertion."""
    if not any(c['context'] and c['context'][0].startswith('part:') and c['path'][0].startswith('sec:')
               for c in chunks):
        return chunks
    out, base, levels = [], [], []
    for c in chunks:
        ctx = c['context']
        prev = out[-1] if out else None
        a = c['a']
        sec = re.fullmatch(r'sec:(\d{1,5})[a-z]?', c['path'][0])
        if (len(ctx) != 1 or not ctx[0].startswith('part:') or not sec or a >= len(lines)
                or not re.fullmatch(r'## Section \d+[A-Z]?', lines[a]) or c.get('division_marks')):
            out.append(c)
            base, levels = [], []
            continue
        start = prev['a'] + 1 if prev else 0
        if prev and (prev.get('end_col') or prev.get('col') or prev['b'] > a):
            start = a
        # An unmarked N-A between N and N+1, immediately after a division.
        # Require a heading and an operative numbered paragraph in that order.
        if (prev and prev['path'] == ['sec:' + str(int(sec[1]) - 1)]
                and base and lines[prev['a']].startswith('## Section ')):
            label = prev['path'][0][4:] + 'A'
            for i in range(start, prev['b'] - 2):
                if not lines[i].startswith('Division ') or not _sec_bare(label).fullmatch(lines[i + 1]):
                    continue
                body = [s for s in lines[i + 2:min(i + 6, prev['b'])] if s.strip()]
                if body and re.fullmatch('[a-z][^.;:]{0,50}', body[0]):
                    body.pop(0)
                if (not body or not body[0].startswith('(1) ') or any(s.startswith('## ') for s in lines[start:i])
                        or _between_sections(lines, start, i + 1) != [(i, 'div', lines[i].split()[1].lower())]):
                    continue
                out[-1] = dict(prev, b=i)
                levels = ['div:' + lines[i].split()[1].lower()]
                prev = dict(a=i + 1, b=prev['b'], path=['sec:' + label.lower()], label_raw=label,
                            context=base + levels, division_marks=[i])
                out.append(prev)
                start = i + 2
                break
        gap = prev['b'] if prev else 0
        opening = [k for k in range(max(start, a - 12), a) if (m := _PART.fullmatch(lines[k]))
                   and ctx == ['part:' + m[1].lower()]]
        if ctx != base or opening:
            levels = []
        marks = _between_sections(lines, start, a)
        if marks:
            i = marks[0][0]
            if marks[0][1] == 'div':
                # Even an unchanged printed part number can introduce a new part.
                accept = (len(opening) == 1 and opening[0] < i) if opening else ctx == base
                carry = []
            else:
                opening, accept, carry = [], bool(levels), levels[:1]
            boundaries = opening + [p for p, _, _ in marks]
            if accept and not any(v.strip() for v in lines[gap:boundaries[0]]):
                if prev and prev['b'] > boundaries[0]:
                    out[-1] = dict(prev, b=boundaries[0])
                c = dict(c, division_marks=boundaries)
                levels = carry + [step + ':' + n for _, step, n in marks]
        out.append(dict(c, context=ctx + levels) if levels else c)
        base = ctx
    return out


def single_grant(lines, chunks):
    """Chicago permission form: keep its grant and term distinct from the ward
    signature and the mixed drawings/correspondence that follow the form."""
    if len(chunks) != 1 or chunks[0]['path'] != ['text']:
        return chunks
    c = chunks[0]
    ix = range(c['a'], min(len(lines), c['b']))
    sec = [i for i in ix if re.match(r'\s*SECTION\s+\d', lines[i], re.I)]
    if len(sec) != 1:
        return chunks
    i = sec[0]
    if not re.match(r'SECTION 1[.,] (?:Permission|Pennnission) and authority are hereby given and ', lines[i]):
        return chunks
    pre = '\n'.join(lines[c['a']:i]).upper()
    if 'ORDINANCE' not in pre or 'CHICAGO' not in pre:
        return chunks
    term = [p for p in ix if p > i and re.match(
        r'Authority herein given and granted for a (?:period|penod) of five \(5\) years .{1,30}after ', lines[p])]
    if len(term) != 1:
        return chunks
    end = term[0] + 1
    for q in range(end, min(end + 4, ix.stop)):
        if len(lines[q]) > 80:
            break
        ward = re.search(r'\d.{0,6}(?: |V)Ward\s*$', lines[q])
        if not ward and not (q == end and lines[q].strip() == 'Page 1'):
            continue
        out = [dict(c, path=['pre'], b=i), dict(c, path=['sec:1'], label_raw='SECTION 1', a=i, b=end)]
        if ward:
            out.append(_furn('signature', end, q + 1))
            q += 1
        if q < ix.stop and lines[q].strip() == 'Page 1':
            out.append(_furn('page', q, q + 1))
            q += 1
        if any(s.strip() for s in lines[q:c['b']]):
            out.append(dict(c, a=q, path=[UNP + ':mixed_grant_attachments']))
        return out
    return chunks


_HU_SECTION = re.compile(r'^(\d+(?:/[A-Z])?)[.]\s*§(?=\s|$)')
_HU_REF = re.compile(r'^(?:\(\d+[a-z]?\)\s+(?:(?:és|vagy)\s+\(\d+[a-z]?\)\s+)?bekezdés'
                     r'|(?:[a-z]{1,2}\)|\d+[.])\s+(?:al)?pont|és\s+a[z]?\s+\d|szerint|alapján)')
_HU_SPEECH = re.compile(r'^(?:\(1\)\s*)?(?:[A-ZÁÉÍÓÖŐÚÜŰ„]|\d{4}[.]|$)')
_HU_OPINION = re.compile(r'^Dr\. .{2,75} alkotmánybíró (?:párhuzamos (?:indokolása|indoko-)|különvéleménye)$')
_HU_BOOK = re.compile(r'^(„?)([IVXL]+)\. (?:Fejezet|FEJEZET)$')


def _hu_gazette(lines, chunks, start):
    """Collect § independently of cikk: an incorporated treaty must not
    suppress the promulgating sections. Do not open § for a wrapped citation.
    """
    if any('Alkotmánybíróság' in t for t in lines[start:start+18]):
        opinions = [i for i in range(start, len(lines)) if _HU_OPINION.fullmatch(lines[i].strip())]
        if opinions and any(t.startswith('Alkotmánybírósági ügyszám:') for t in lines[start:opinions[0]]):
            # The embedded judicial structure is not a legislative provision.
            return [dict(a=a, b=b, context=[], label_raw=None,
                         path=[UNP + (':decision' if a == start else ':opinion')])
                    for a, b in zip([start] + opinions, opinions + [len(lines)])]
    sections, refs = {}, set()
    for i in range(start, len(lines)):
        s = lines[i].strip()
        m = _HU_SECTION.match(s)
        if m:
            tail = s[m.end():].lstrip()
            if _HU_REF.match(tail):
                refs.add(i)
            elif _HU_SPEECH.match(tail):
                sections[i] = m
    # Inline replacements with their own numbered paragraphs stay with the
    # amending provision. Require balanced line-delimited quotes and an
    # actual jump away from the outer sequence. Chapters are structured below.
    opening = outer = None
    inner = []
    for i in range(start, len(lines)):
        t = lines[i].strip()
        if t.startswith('„'):
            opening, inner = (None if '”' in t else i), []
        if _HU_BOOK.fullmatch(t):
            opening = None
        m = sections.get(i)
        if opening is not None:
            if m:
                inner.append(i)
            if t.endswith('”'):
                if outer and inner and sections[inner[0]][1] != str(outer + 1):
                    refs.update(inner)
                    for k in inner:
                        del sections[k]
                opening = None
            elif m and m[1].isdecimal() and outer and int(m[1]) == outer + 1:
                outer, opening = int(m[1]), None
        elif m and m[1].isdecimal():
            outer = int(m[1])
    marks = {m[1] for m in sections.values()}
    recover = {'1', '2'} <= marks
    if not recover and not refs:
        return chunks
    keep = {}
    for c in chunks:
        i = c['a']
        if i in refs and c['path'][0].startswith('par:'):
            continue
        if recover and c['path'][0].startswith('art:') and (
                re.match(r'Art\.\s*\d+\.\s*§', lines[i].strip()) or
                re.match(r'\d+\.\s*[Cc]ikk\s+\(\d+\)\s+bekezdés', lines[i].strip())):
            continue
        if c['path'][0] not in ('text', 'pre'):
            keep[i] = c
    for i, m in sections.items():
        if recover or i in keep:
            keep[i] = dict(a=i, path=['par:' + m[1].lower()], label_raw=m[0], context=[])
    if not keep:
        return chunks
    starts = sorted(keep)
    out = [dict(a=start, b=starts[0], path=['pre'], context=[], label_raw=None)] if start < starts[0] else []
    for i, end in zip(starts, starts[1:] + [len(lines)]):
        out.append(dict(keep[i], b=end))
    return out


def _hu_gazette_displays(lines, chunks, start):
    """Proximate chapter titles in the main text and in quoted replacements.
    Close the quoted hierarchy at the closing quotation mark."""
    outer, quoted = [], []
    for j in range(1, len(chunks)):
        prev, c = chunks[j-1:j+1]
        if not c['path'][0].startswith('par:'):
            continue
        a = c['a']
        if quoted and any(t.rstrip().endswith('”') for t in lines[prev['a']:a]):
            quoted = []
        for h in range(a-1, max(a-6, prev['a']), -1):
            m = _HU_BOOK.fullmatch(lines[h].strip())
            if not m:
                continue
            title = [t.strip() for t in lines[h+1:a] if t.strip()]
            if any(t.endswith(('.', '”', ':')) or
                   ('§' in t and not ((t.startswith('(') and t.endswith(')')) or
                                      (t.startswith('[') and t.endswith(']')))) for t in title):
                break
            step = str(_roman(m[2]))
            if m[1] or quoted:
                quoted = ['replacement_chap:' + step]
            else:
                outer = ['chap:' + step]
            chunks[j-1] = dict(prev, b=h)
            c['division_marks'] = [h]
            break
        if outer or quoted:
            c['context'] = outer + quoted
    return chunks


_US_PART = re.compile(r'^(Part\s+([0-9]+))[.:]\s+', re.I)
_US_SEC = re.compile(r'^(?:TY ERK(?=Section 1[.]))?(Sect[ilt]on\s+([0-9]+|l))[.,]\s+', re.I)
_US_ATTACHMENT = re.compile(r'^(?:ATTACHMEN\s*T|EXHIBIT|APPENDIX) (?:[A-Z]|[0-9]{1,2})\s*$')


def _series(start, stops, end, prefix):
    out = []
    i, m = stops[0]
    if start < i or m.start(1):
        out.append(dict(a=start, b=i + int(m.start(1) > 0), label_raw=None, context=[], path=['pre']))
    for (i, m), b in zip(stops, [j for j, _ in stops[1:]] + [end]):
        out.append(dict(a=i, col=m.start(1), b=b, label_raw=m[1], context=[], path=[prefix + m[2].lower()]))
    return out


def _milwaukee(lines, chunks):
    a = chunks[0]['a']
    if not any('Common Council of the City of Milwaukee do ordain' in t for t in lines[a:a+100]):
        return chunks
    parts = [(i, m) for i in range(a, len(lines)) if (m := _US_PART.match(lines[i]))]
    if not parts or any(m[2] != str(k) for k, (_, m) in enumerate(parts, 1)):
        return chunks
    for j in range(parts[-1][0]+1, len(lines)):
        t = lines[j].strip()
        if t in ('..LRB', '..Drafter', 'APPROVED AS TO FORM', 'Department of Public Works'):
            return _series(a, parts, j, 'part:') + [_furn('closing', j, len(lines))]
    return chunks


def _oklahoma(lines, chunks):
    # The packet can contain other numbered texts and bearings like S 35.
    a, end = chunks[0]['a'], len(lines)
    if not any('ORDINANCE' in t for t in lines[a:a+25]):
        return chunks
    close = next((i for i in range(a, end) if lines[i].startswith('INTRODUCED ') and
                  any(t.startswith('PASSED by ') for t in lines[i+1:i+6])), None)
    if not close:
        return chunks
    agenda = next((i for i in range(close+1, min(close+45, end))
                   if lines[i].strip().startswith(('Council Agenda', 'COUNCIL AGENDA')) or
                   (i > close+1 and lines[i-1].strip() == 'ASSISTANT MUNICIPAL COUNSELOR')), None)
    if not agenda:
        return chunks
    # A broken number is not licence to supply it. Stop at an isolated label.
    broken = next((i for i in range(a, close) if lines[i].strip() == 'Section' or
                   re.match(r'^Section *\(?EMERGENCY[.)] *WHEREAS\b', lines[i], re.I)), close)
    sections = [(i, m) for i in range(a, broken) if (m := _US_SEC.match(lines[i]))]
    if sections and all(m[2] == str(k) or (k == 1 and m[2] == 'l')
                        for k, (_, m) in enumerate(sections, 1)):
        # Recording stamps immediately before execution, sometimes with
        # a closing-easement file number. A plat reference in prose stays.
        stamp = broken
        if broken == close:
            tail = [i for i in range(sections[-1][0]+1, close) if lines[i].strip()]
            if tail and re.fullmatch(r'CE-\d+', lines[tail[-1]].strip()):
                tail.pop()
            if tail and re.fullmatch(r'BOOK *\d+ +PAGE *\d+', lines[tail[-1]].strip(), re.I):
                stamp = tail[-1]
        out = _series(a, sections, stamp, 'sec:')
        if stamp < broken:
            out.append(_furn('folio', stamp, broken))
        if broken < close:
            out.append(dict(a=broken, b=close, label_raw=None, context=[], path=[UNP + ':broken_label']))
    elif len(chunks) == 1 and chunks[0]['path'] == ['text'] and any('�' in t for t in lines[a:close]):
        out = [dict(chunks[0], path=[UNP + ':damaged_ordinance'], b=close)]
    else:
        return chunks
    out.append(_furn('closing', close, agenda))
    if any(t.strip() for t in lines[agenda:]):
        out.append(dict(a=agenda, b=end, label_raw=None, context=[], path=[UNP + ':mixed_packet']))
    return out


_IL_SEC = re.compile(r'^(secti[o0]ns?\s*(\d+))(?=\.{1,2}(?:\s|$)|[:;,](?:\s|$)|\s|$)', re.I)
_IL_ADDRESS = re.compile(r'^(?:Common Address(?:es|\(es\))?(?: of (?:the )?Property)?|(?:Property )?Address) *:', re.I)
_IL_EFFECT = re.compile(r'^(?:This|The) ordinance(?: Amendment)? (?:shall |takes? effect)', re.I)


_IL_PAGE = re.compile(r'Pa[ge]e(?:\s+[1-9I])?\s*$', re.I)
_IL_INSERT = re.compile(r'\(\s*Page\s+\d+\s+of\s+\d+\s*\)\s*$', re.I)


def _il_attachments(lines, cuts, i, end):
    # A drawing or map can have OCR text and letterheads of its own.
    # Look for both the public-way letterhead and the salutation.
    letters = set()
    for p in range(i, end):
        if re.search(r'^Dear Ald', lines[p], re.I):
            for h in range(max(i, p-23), p-1):
                if (re.search(r'^.{0,5}Small\b|Public Way Use Unit', lines[h+1], re.I)
                        and (re.search(r'^.{0,5}Depar', lines[h], re.I)
                             or (len(lines[h]) > 25 and (h == i or not lines[h-1].strip())))):
                    letters.add(h)
                    break
    mode = 'unp:grant_insert'
    pending = True
    for p in range(i, end):
        t = lines[p].strip()
        if not t:
            continue
        if p in letters:
            mode = 'note:letter'
            pending = True
        if (_IL_PAGE.fullmatch(t) or _IL_INSERT.fullmatch(t)
                or re.match(r'Page [I1] of 1 Version\b', t, re.I)):
            cuts[p] = 'furn:page', None
            pending = True
        elif pending:
            cuts[p] = mode, None
            pending = False


def _il_effect(lines, cuts, one, end, c):
    # Require the consecutive act series to close with an effect clause.
    # A later packet can restart at 1, or have EDS sections of its own.
    k = 2
    for i in range(one+1, end):
        marker = _IL_SEC.match(lines[i])
        if not marker:
            continue
        if marker[2] != str(k):
            return None
        cuts[i] = f'sec:{k}', marker[1]
        k += 1
        if not _IL_EFFECT.match(' '.join(lines[i:i+2])[marker.end():].lstrip(' .,:;')):
            continue
        stop = next((j+1 for j in range(i, min(i+5, end)) if re.search(
            r'\b(?:passage|publication|approval)[.]?\s*$', lines[j], re.I)), None)
        if not stop or any(_IL_SEC.match(lines[p]) for p in range(i+1, stop)):
            return None
        sig = next((j for j in range(stop, end) if lines[j].strip()), None)
        if sig is not None and (_IL_ADDRESS.match(lines[sig]) or
                                    lines[sig].strip() == 'PLAT OF SURVEY'):
            # Accept the zoning packet only if the form splitter can actually delimit it.
            parsed = _chicago(lines, _page_series(c, cuts, end))
            return parsed if any(x['path'][0].startswith('ann:form') for x in parsed) else None
        if sig is None:
            return _page_series(c, cuts, end)
        tail = next((j for j in range(sig, min(sig+4, end)) if re.search(
            r'\bWard(?:\s*:\s*\d+.*| Alderman)?\s*$', lines[j], re.I)), None)
        if (tail is None and lines[sig].upper().startswith('ALDERMAN') and sig+1 < end
                and 'Date:' in lines[sig+1]):
            tail = sig+1
        if tail is None or any(_IL_SEC.match(lines[j]) or len(lines[j]) > 95
                               for j in range(sig, tail+1)):
            return None
        cuts[sig] = 'furn:signature', None
        if any(t.strip() for t in lines[tail+1:end]):
            if any(_IL_SEC.match(lines[j]) for j in range(tail+1, end)):
                return None
            _il_attachments(lines, cuts, tail+1, end)
        return _page_series(c, cuts, end)
    return None


def _il_packet(lines, chunks):
    """Chicago clerk packets. Do not promote code references in the grant,
    nor treat the closing term or an attached letter as a new ordinance.
    """
    if not chunks:
        return chunks
    if len(chunks) == 1:
        if chunks[0]['path'] != ['text']:
            return chunks
    elif (chunks[0]['path'] != ['pre'] or len(chunks) < 3
          or any(c['path'] != [f'sec:{j}'] or c.get('col')
                 for j, c in enumerate(chunks[1:], 1))):
        return chunks
    c = chunks[0]
    a, end = c['a'], min(len(lines), chunks[-1]['b'])
    one = next((j for j in range(a + 1, min(a+65, end)) if _IL_SEC.match(lines[j])), None)
    if not one:
        return chunks
    first = _IL_SEC.match(lines[one])
    if first[2] != '1':
        return chunks
    formula = next((j for j in range(one-1, max(a-1, one-5), -1) if lines[j].strip()), None)
    if formula is None or not re.fullmatch(
            r'(?:[bs86]e|f[il]e)(?:[iblt]t|/[/\(])orda(?:i|ni)nedbythe(?:city)?(?:[cg]ounci[li]of(?:thecityof)?)?chicago[:;.]?',
            re.sub(r'\s+', '', lines[formula].lower())):
        return chunks
    cuts = {one: ('sec:1', first[1])}
    start = a
    if any(re.match(r'^Docu\w+ Tra', lines[i], re.I) for i in range(a, formula)):
        cuts[a] = 'note:register', None
        start = next((j for j in range(formula-1, a, -1) if re.fullmatch(
            r'ORDINANCE(?: AMENDMENT)?\s*', lines[j], re.I)), formula)
    cuts[start] = 'pre', None
    if not re.search(r'authority are|ermission|given and', lines[one], re.I):
        return _il_effect(lines, cuts, one, end, c) or chunks
    if any(_IL_SEC.match(lines[i]) for i in range(one+1, end)):
        return chunks
    terms = [i for i in range(one+1, end) if re.search(
        r'^.{0,6}A\w{6,11}[ :]herein given.{0,16}g\w{5,9} [ft]or', lines[i], re.I)]
    if len(terms) != 1:
        return chunks
    after = terms[0]+1
    sig = next((j for j in range(after, min(after+5, end)) if re.match(
        r'Alder|Pa[ge]e\b', lines[j], re.I) or re.search(r'\d.{0,7}Ward\s*$', lines[j], re.I)), None)
    if sig is None or any(len(lines[j]) > 90 for j in range(after, sig)):
        return chunks
    # The term sometimes wraps onto a second sheet.
    for p in range(one+1, after-1):
        if _IL_PAGE.fullmatch(lines[p]):
            cuts[p] = 'furn:page', None
            q = next(j for j in range(p+1, after) if lines[j].strip())
            cuts[q] = None, None
    j = sig
    if not _IL_PAGE.fullmatch(lines[j]):
        cuts[j] = 'furn:signature', None
        j += 1
        while (j < min(sig+4, end) and len(lines[j]) < 75
               and not (_IL_INSERT.fullmatch(lines[j]) or _IL_PAGE.fullmatch(lines[j]))):
            if not lines[j].strip():
                break
            j += 1
    if j < end and _IL_PAGE.fullmatch(lines[j]):
        cuts[j] = 'furn:page', None
        j += 1
        q = next((i for i in range(j, min(j+3, end)) if lines[i].strip()), None)
        if q is not None and len(lines[q]) < 75 and re.search(r'\d.{0,7}Ward\s*$', lines[q], re.I):
            cuts[q] = 'furn:signature', None
            j = q+1
    _il_attachments(lines, cuts, j, end)
    return _page_series(c, cuts, end)


def _qld_endnotes(lines, chunks):
    # Consolidations repeat the display as a plain line. The first matter
    # below it distinguishes the apparatus from a reference to endnotes.
    c = chunks[-1]
    for i in range(c['a'] + 1, c['b'] - 2):
        if lines[i] != '## Endnotes' or lines[i + 1] != 'Endnotes':
            continue
        first = next((s.strip() for s in lines[i+2:c['b']] if s.strip()), '')
        if first in ('Key', 'Key to abbreviations in list of amendments',
                     'List of amendments', '1 Index to Endnotes'):
            return chunks[:-1] + [dict(c, b=i), dict(a=i, b=c['b'], context=[],
                                  path=['note:endnotes'], label_raw=None)]
    return chunks


_EDS_HEADING = re.compile(
    r'^((?:SECTION|SECnON) (?:I{1,3}|HI|IV|VI{0,2}))[ ~–—-]+'
    r'(?:GENERAL INFORMATION|DISCLOSURE OF (?:OWNERSHIP|SUBCONTRACTORS)|'
    r'BUSINESS RELATIONSHIPS|INCOME OR COMPENSATION|CERTIFICATIONS|'
    r'(?:FURTHER )?ACKNOWLEDGMENTS)\b')


def _chicago(lines, chunks):
    if len(chunks) == 1 and chunks[0]['path'] == ['text']:
        c = chunks[0]
        a = c['a']
        one = next((i for i in range(a + 1, len(lines)) if lines[i].startswith('SECTI0N1. ')
                    and lines[i-1].endswith('CITY COUNCIL OF THE CITY OF CHICAGO:')), None)
        if one:
            for i in range(one + 1, len(lines) - 2):
                if (lines[i].startswith('Section 2. This ordinance shall take effect ')
                        and lines[i+1].strip().lower() in ('publication', 'publication.')
                        and re.search(r'Alderman \d.{0,6} Ward\s*$', lines[i+2])
                        and not any(t.strip() for t in lines[i+3:])):
                    return [dict(c, path=['pre'], b=one),
                            dict(c, path=['sec:1'], label_raw='SECTI0N1', a=one, b=i),
                            dict(c, path=['sec:2'], label_raw='Section 2', a=i, b=i+2),
                            _furn('signature', i+2, len(lines))]
    # Published zoning ordinance ends before the address and the application.
    # Printed EDS sections and appendices belong to the accompanying forms.
    if len(chunks) < 2:
        return chunks
    # Preserve the literal first label (including I); require a continuous
    # short series ending in an effective-date clause, not an EDS restart.
    first = next((j for j, c in enumerate(chunks) if c['path'] in (['sec:1'], ['sec:i'])), None)
    if first is None:
        return chunks
    start = chunks[first]['a']
    if not re.match(r'^secti[o0]ns? *[1il]\b', lines[start], re.I):
        return chunks
    end = len(lines)
    for sec in range(first+1, min(first+3, len(chunks))):
        number = str(1 + sec-first)
        a = chunks[sec]['a']
        m = _IL_SEC.match(lines[a])
        if not m or m[2] != number or chunks[sec]['path'] != ['sec:' + number]:
            return chunks
        if _IL_EFFECT.match(' '.join(lines[a:a+2])[m.end():].lstrip(' .,:;')):
            break
    else:
        return chunks
    if not re.search(r'Municipal Code of Chicago|(?:Chicago|City) Zoning Ordinance',
                     ' '.join(lines[start:a]), re.I):
        return chunks
    pub = next((j for j in range(a, min(end, a+5)) if re.search(
        r'\bpublication\.$', lines[j].rstrip(), re.I)), None)
    if pub is None or any(_IL_SEC.match(lines[j]) for j in range(a+1, pub+1)):
        return chunks
    i = next((j for j in range(pub+1, end) if lines[j].strip()), None)
    if i is None or not (_IL_ADDRESS.match(lines[i]) or lines[i].strip() == 'PLAT OF SURVEY'):
        return chunks
    cuts = {i}
    signatures = set()
    for p in range(i+1, end):
        if _US_ATTACHMENT.fullmatch(lines[p]) or lines[p].strip() == 'PLAT OF SURVEY':
            cuts.add(p)
        elif (lines[p].strip() == 'APPLICATION FOR AN AMENDMENT TO' and p+1 < end
              and lines[p+1].strip() == 'THE CHICAGO ZONING ORDINANCE'):
            cuts.add(p-1 if p-1 > i and lines[p-1].startswith('CITY OF CHICAGO') else p)
        elif lines[p].strip() == 'AUTHORIZATION':
            j = next((j for j in range(p+1, min(p+25, end)) if lines[j].startswith(
                'IN WITNESS WHEREOF, the undersigned has executed this Authorization')), None)
            if j:
                cuts.update((p, j))
                signatures.add(j)
                gap = next((h for h in range(j+1, min(j+12, end)) if not lines[h].strip()), None)
                if gap:
                    following = next((h for h in range(gap+1, end) if lines[h].strip()), None)
                    if following:
                        cuts.add(following)
        elif FORM_US.match(lines[p]) and any(t.startswith(('ECONOMIC DISCLOSURE STATEMENT',
                                                            'APPLICATION FOR AN AMENDMENT'))
                                               for t in lines[p+1:p+3]):
            cuts.add(p)
        elif lines[p].startswith(('Residential-Business Planned Development Number ',
                                  'Business Planned Development Number ')):
            cuts.add(p)
    cuts = sorted(cuts)
    if len(cuts) < 2:
        return chunks
    out = chunks[:sec] + [dict(chunks[sec], b=i)]
    for k, (p, q) in enumerate(zip(cuts, cuts[1:] + [end])):
        path = 'note:address' if k == 0 and _IL_ADDRESS.match(lines[p]) else f'ann:form{k}'
        if p in signatures and q-p <= 12:
            out.append(_furn('signature', p, q))
            continue
        form = dict(a=p, b=q, context=[], label_raw=None, path=[path])
        if FORM_US.match(lines[p]) and any(t.startswith('ECONOMIC DISCLOSURE STATEMENT')
                                           for t in lines[p+1:min(q, p+3)]):
            parts = {p: (path, None)}
            for j in range(p + 1, q):
                if (m := _EDS_HEADING.match(lines[j])):
                    parts[j] = f'ann:eds{k}_{len(parts)}', m[1]
            out.extend(_page_series(form, parts, q))
        else:
            out.append(form)
    return out


def _manx_apparatus(t, first):
    """SD page furniture is mirrored on facing pages. Require *both* marks.
    Footnotes are a separate blank-delimited block before the running head.
    """
    pages = {}
    for i in range(first + 1, len(t)):
        if re.match(r'Pr[ií]ce\s*[:£]|Price Code:', t[i], re.I):
            # Older priced printings have no running head.
            a = i
            if re.match(r"^.{0,2}(?:19\d\d|20\d\d|[t1]ggs)\s*c[.,]", t[i - 1], re.I):
                a -= 1
            pages[a] = (i + 1, 'furn:price')
            continue
        if (t[i].isdigit() and len(t[i]) <= 2 and
                ((i + 2 < len(t) and not t[i + 1] and re.fullmatch(r'\d+[.]?', t[i + 2])) or
                 re.fullmatch(r'\d+[.]', t[i - 1]))):
            # Paired isolated numbers at page breaks in priced OCR printings.
            pages[i] = (i + 1, 'furn:folio')
            continue
        if not (re.search(r'\bPage\s+\d+\b', t[i]) and re.search(r'SD\s*No\.?\s*\d', t[i])):
            continue
        # Nearest preceding nonblank run, at most four lines. Do not take
        # preceding body text if a margin was lost during extraction.
        j = i
        while j > first and not t[j - 1]:
            j -= 1
        a = j
        while a > first and j - a < 4 and t[a - 1]:
            a -= 1
        # Upper-case schedule and title/year must share a line: a real
        # schedule may also open with a year in the subtitle on a new line.
        if (a <= first or t[a - 1] or not (
                re.search(r'\b(?:(?:Article|Regulation|Rule)\s+\d+|Explanatory Note|Schedule\b)',
                          ' '.join(t[a:j])) or
                (j == a + 1 and re.fullmatch(
                    r'SCHEDULE\s+\d+\s+.+\s+\d{4}|.+\s+\d{4}\s+SCHEDULE\s+\d+', t[a])))):
            a = i
        pages[a] = (i + 1, 'furn:folio')
        j = a
        while j > first and not t[j - 1]:
            j -= 1
        b = j
        while b > first and j - b < 20 and t[b - 1]:
            b -= 1
        if (b > first and b < j and not t[b - 1] and re.match(r'\d+\s+', t[b]) and
                (re.match(r'\d+\s+(?:\d{4}|S\.?[DI]|AT |Under |Section )', t[b]) or
                 any(re.match(r'\d+\s+', s) for s in t[b + 1:j]))):
            pages[b] = (j, 'note:references')
    return pages


def _manx_attached(t, events, begin):
    """Reproduced instruments in the Annex have their own sequence. Anchor
    each to the adoption formula and an institutional execution block. Do
    not derive host sections from quotations or a schedule of amendments.
    """
    n = len(t)
    acts = [i for i in range(begin + 1, n) if re.fullmatch(
        r'HAS ADOPTED THIS (?:REGULATION|DECISION):?', t[i])]
    last = begin
    for a, b in zip(acts, acts[1:] + [n]):
        title = next((i for i in range(a-1, last, -1) if re.match(
            r'(?:COUNCIL|COMMISSION) (?:IMPLEMENTING )?(?:REGULATION|DECISION) [\d(]', t[i])), None)
        if a != acts[0] and title is None:
            continue
        end = next((i for i in range(b-1, a, -1) if re.fullmatch(
            r"Done at (?:Brussels|Luxembourg),\s*(?:at )?\d{1,2} \w+ \d{4}[.,']?", t[i])), None)
        if end is None:
            continue
        tail = [i for i in range(end+1, min(end+12, b)) if t[i]]
        if len(tail) < 3 or t[tail[0]] not in ('For the Council', 'For the Commission'):
            continue
        if not (t[tail[1]] == 'The President' or t[tail[2]].startswith('Member of the Commission')):
            continue
        if re.fullmatch(r'ANNEX\b.*|\d+', t[tail[2]]):
            continue
        labels = {}
        for i in range(a+1, end):
            m = re.fullmatch(r'Article\s+([Il]|[1-9]\d{0,2})', t[i])
            if not m:
                continue
            num = 1 if m[1] in ('I', 'l') else int(m[1])
            if num == len(labels) + 1:
                labels[i] = ('ann:article' + str(num), t[i])
        if len(labels) < 2:
            continue
        if a != acts[0]:
            events[title] = ('ann:attachment', None)
        events.update(labels)
        events[end] = ('furn:signature', None)
        last = tail[2]
        # Bound the signature even if no further annex follows it.
        if len(tail) > 3:
            i = tail[3]
            events[i] = ('furn:folio' if t[i].isdigit() else 'ann:back', None)
            if t[i].isdigit() and len(tail) > 4:
                events[tail[4]] = ('ann:back', None)
        for i in range(last+1, b):
            m = re.fullmatch(r'ANNEX(?:\s+([IVX]+|\d+))?', t[i])
            if m:
                events[i] = ('ann:list' + (m[1] or ''), t[i])


def _manx(lines, chunks, start):
    """Isle of Man subordinate instruments. A numbered Title after the actual
    document number (not its Index entry), then the printed article sequence.
    The making date may precede or follow a schedule. Neither schedules nor
    the attached text of an applied instrument restart the host's articles.
    """
    t = [s.strip() for s in lines]
    n = len(t)
    doc = next((i for i in range(start, n) if re.match(
        r'(?:#+\s*)?Statutory\s*Document\s*No[.,]?\s*\d', t[i], re.I)), None)
    if doc is None and any(re.fullmatch(r'Minister for Transpo\wt', s) for s in t):
        doc = next((i for i in range(start, min(start + 10, n)) if re.fullmatch(
            r'Statutory Document .{1,3}\. [I\d][ \d]+/\d\d', t[i])), None)
    if doc is None:
        return chunks
    first = next((i for i in range(doc + 1, min(doc + 65, n)) if re.match(
        r'1[.,]?\s+(?:Title|Citation|Short title|Name|Commencement)\b', t[i]) and '...' not in t[i]), None)
    if first is None:
        return chunks
    pages = _manx_apparatus(t, first)
    events = {start: ('pre', None)}
    if any(s == 'Index' or s.endswith(' Index') for s in t[start:doc]) and any(
            re.search(r'\.{5,}\s*\d+$', s) for s in t[start:doc]):
        events[start] = ('note:contents', None)
        events[doc] = ('pre', None)
    expected = 1
    body = True
    explained = False
    blocked = {j for i, (stop, _) in pages.items() for j in range(i, stop)}
    for i in range(first, n):
        if i in blocked:
            continue
        s = t[i]
        if explained:
            if s in ('Annex', 'ANNEX'):
                events[i] = ('ann:attachment', None)
                _manx_attached(t, events, i)
                break
            continue
        if (re.fullmatch(r'(?:.{2,5}L|EXPI\.)ANATORY NOTE[S]?', s, re.I) and
                re.search(r'\bnote\s+is\s+not\b', ' '.join(t[i + 1:i + 4]), re.I)):
            # In priced printings a damaged making date can miss the
            # MADE anchor. After schedules require MADE and an isolated
            # year fused to an OCR mark, as well as minister and note.
            rest = [h for h in range(max(first, i-10), i) if t[h] and h not in blocked]
            if len(rest) >= 3 and re.fullmatch(r'Minister for Transpo\wt', t[rest[-1]]):
                date = rest[-3]
                isolated = body and re.fullmatch(r'.{1,22}\s2[oO0]{2}\d', t[date])
                fused = re.fullmatch(r'MADE (?!.*\b(?i:under|in|on behalf|pursuant|by)\b)'
                                     r'.{1,18}\s2[oO0]{2}\d[Iil|](?:[ Iil|_]{0,6}|[a-z] [a-zA-Z]{1,3}[*,.:]{2,5})', t[date])
                if (isolated or fused) and not any(h in events for h in rest[-3:]):
                    events[date] = ('furn:signature', None)
                    body = False
            events[i] = ('note:explanation', None)
            explained = True
            continue
        if re.fullmatch(r'(?:THE )?SCHEDULE(?:\s+\d+)?', s):
            events[i] = ('sch:' + s.split()[-1].lower(), None)
            body = False
            continue
        if (re.match(r'^.{0,2}MADE[A-Z]{0,3}(?:\s|$)', s) and
                not re.search(r'\b(?:under|in|on behalf|pursuant|by)\b', s, re.I) and
                re.search(r'\b(?:19|20)\d\d\b', ' '.join(t[i:i + 4]))):
            a = i - 1 if t[i - 1].startswith('Signed by authority') else i
            events[a] = ('furn:signature', None)
            body = False
            continue
        if not body:
            continue
        match = re.match(r'^(\d{1,3})([.,]?)\s+[A-Z]', s)
        if match and expected <= int(match[1]) <= expected + 1 and '...' not in s:
            events[i] = ('sec:' + match[1], match[1] + match[2])
            expected = int(match[1]) + 1
            for j in range(i - 1, max(i - 4, doc), -1):
                if j in blocked or j in events:
                    break
                if re.match(r'PART \d+\b', t[j]):
                    events[j] = ('part:' + t[j].split()[1], None)
                    break
                if not t[j].isupper() or len(t[j]) > 100 or t[j][-1] in '.;:':
                    break
            continue
        # Some old print layers extract margin counters out of reading
        # order. Require both an isolated counter and a caption followed
        # by an opening formula. Do not synthesise a text label.
        if (i + 1 < n and expected >= 3 and
                re.fullmatch(r'[A-Z][a-z]+(?: [\w’-]+){1,12}|Duration', s) and
                re.match(r'\(1\) |(?:The|This) Order shall continue', t[i + 1]) and
                any(u in (str(expected), str(expected) + '.') for u in t[max(doc, i - 25):i + 16])):
            events[i] = ('sec:' + str(expected), None)
            expected += 1
    if expected < 3:
        return chunks
    # Split interrupted provisions as multiple segments of one provision;
    # put a Part heading in the gap opening that context, not in the host.
    ctx, out = [], []
    interrupts = sorted(pages)
    p = 0
    stops = sorted(events)
    for a, b in zip(stops, stops[1:] + [n]):
        path, label = events[a]
        if path.startswith('part:'):
            ctx = [path]
            continue
        if not path.startswith('sec:'):
            ctx = []
        host = dict(path=[path], context=ctx, label_raw=label)
        at = a
        while p < len(interrupts) and interrupts[p] < b:
            x = interrupts[p]
            p += 1
            y, kind = pages[x]
            if x < at or y > b:
                continue
            if any(t[at:x]):
                out.append(dict(host, a=at, b=x))
                if path.startswith('sec:'):
                    host['join'] = True
            out.append(dict(a=x, b=y, context=ctx, label_raw=None, path=[kind]))
            at = y
        if any(t[at:b]):
            out.append(dict(host, a=at, b=b))
    return out or chunks


# Mexican state consolidations arrive in both single-article and whole
# transitional files. An editorial publication stamp belongs to neither
# the preceding operative clause nor the following printed citation.
_MX_NUM = re.compile(
    r'(?i)(?:art[íi]culo|art\.)\s*(\d+)(?:o|º|°)?'
    r'(?:(?:\.\s*|\s+|\s*-\s*)(bis|ter|qu[áa]ter|quinquies|sexies|septies|octies|'
    r'nonies|decies|[a-z](?=\.)))?(?:\.(?:\s*[-–—])?|[-–—]|(?=$))(?=\s|$)')
_MX_SERIES = re.compile(
    r'(?i)(?:(?:art[íi]culo|art\.)\s+)?([úu]nico|(?:d[ée]cimo|vig[ée]simo|trig[ée]simo)'
    r'(?:\s*(?:primero|segundo|tercero|cuarto|quinto|sexto|s[ée]ptimo|octavo|noveno))?'
    r'|primero|segundo|tercero|cuarto|quinto|sexto|s[ée]ptimo|octavo|noveno)'
    r'(?:[.:](?:\s*[-–—])?|\s*[-–—])(?=\s|$)')
_MX_PUBLICATION = re.compile(r'(?i)(?:P\.O\.|G\.G\.|D\.O\.|G\.O\.|B\.O\.).*\b\d{4}\b')
_MX_HEAD = re.compile(r'(?i)(?:t[ií]tulo|cap[ií]tulo|secci[óo]n|libro)\s+'
                      r'(?:[IVXLCDM]+|\d+|(?:primer|segund|tercer|cuart|quint|sext|s[ée]ptim|'
                      r'octav|noven|d[ée]cim|und[ée]cim|duod[ée]cim|[úu]nic)[oa]|preliminar)'
                      r'(?:\s+(?:bis|ter|(?:primer|segund|tercer|cuart|quint|sext|s[ée]ptim|'
                      r'octav|noven)[oa]))?\.?$')


def _mx_order(s):
    s = ''.join(s.upper().split()).replace('É', 'E')
    tens = 0
    for i, stem in enumerate(('DECIMO', 'VIGESIMO', 'TRIGESIMO'), 1):
        if s.startswith(stem):
            tens = 10 * i
            s = s[len(stem):]
            break
    if not s:
        return tens
    if s in ('ÚNICO', 'UNICO'):
        return 0
    return tens + next(i for i, word in enumerate(_ORDINARY, 1) if word.replace('É', 'E') == s)


def _mx_display(lines, chunks):
    if len(chunks) != 1 or chunks[0]['path'] != ['text']:
        return chunks
    c = chunks[0]
    a, b = c['a'], c['b']
    text = {i: lines[i].strip() for i in range(a, b) if lines[i].strip()}
    if not text:
        return chunks
    first = next(iter(text.values()))
    marks = {}
    if _MX_PUBLICATION.match(first) or re.fullmatch(
            r'(?i)(?:(?:art[íi]culos|disposiciones) )?transitori[oa]s[.:]?', first):
        # Require the entire series in order. Do not jump over an
        # unrecognised ordinal or splice a quotation into the series.
        seq = [(i, m) for i, l in text.items() if (m := _MX_SERIES.match(l))]
        nums = [_mx_order(m[1]) for i, m in seq]
        if not seq or (nums != [0] and nums != list(range(1, len(seq) + 1))):
            return chunks
        if any(_MX_NUM.match(l) for l in text.values()):
            return chunks
        for (i, m), n in zip(seq, nums):
            marks[i] = ('trans:' + (str(n) if n else 'unico'), m[0])
        if seq[0][0] - a > 12:
            return chunks
        marks[a] = ('note:publication', None)
    else:
        hits = [(i, m) for i, l in text.items() if (m := _MX_NUM.match(l))]
        if len(hits) != 1:
            return chunks
        head, m = hits[0]
        if head - a > 14:
            return chunks
        suffix = '-' + m[2].casefold() if m[2] else ''
        marks[head] = ('art:' + m[1] + suffix, m[0])
        seq = list(text)
        for j, i in enumerate(seq):
            if _MX_HEAD.fullmatch(text[i]) and (i < head or len(seq) - j <= 4):
                marks[i] = ('heading:division', text[i])
                if j and seq[j - 1] > head and re.match(
                        r'(?i)\((?:reform|adicion|derog|modific|P\.O\.)', text[seq[j - 1]]):
                    marks[seq[j - 1]] = ('note:history', None)
            elif i < head and re.match(r'(?i)(?:\((?:reform|adicion|derog|modific|P\.O\.)|\[N\.)', text[i]):
                marks[i] = ('note:history', None)
        if next(iter(text)) not in marks:
            return chunks
    starts = sorted(marks)
    out = []
    for i, j in zip(starts, starts[1:] + [b]):
        path, lab = marks[i]
        out.append(dict(c, a=i, b=j, path=[path], label_raw=lab))
    return out


def _it_regional(lines, chunks):
    """One promulgated article, sometimes followed by a publication formula."""
    if (not chunks or chunks[0]['path'] != ['text'] or len(chunks) > 2
            or len(chunks) == 2 and chunks[1]['path'] != ['furn:signature']):
        return chunks
    c = chunks[0]
    ix = [j for j in range(c['a'], c['b']) if lines[j].strip()]
    text = [lines[j].strip() for j in ix]
    if not text or not re.match(r'^(?:REGIONE|PROVINCIA)\b', text[0]):
        return chunks
    marks = [i for i, s in enumerate(text) if re.match(r'(?i)^art\.?\s*\d', s)]
    if len(marks) != 1:
        return chunks
    i = marks[0]
    if (i < 2 or i + 1 == len(ix) or not re.fullmatch(r'Art\. 1\.?', text[i])
            or not re.fullmatch(r'(?i)(?:(?:la seguente legge|il seguente regolamento)(?: regionale)?'
                                r'|le seguenti norme regolamentari):', text[i-1])):
        return chunks
    end = c['b']
    for j in range(max(i+2, len(ix)-4), len(ix)):
        if re.match(r"^(?:(?:La presente legge|Il presente regolamento)(?: regionale)?,? "
                    r"(?:sara'|sarà|e'|è) pubblicat[ao]\b|(?:E'|È) fatto obbligo a chiunque spetti\b)", text[j]):
            end = ix[j]
            break
    if end == c['b'] and len(chunks) == 1 and not re.match(r'1\.\s', text[i+1]):
        return chunks  # simple cases can use the shared boundary pass
    out = [dict(c, path=['pre'], b=ix[i]),
           dict(c, path=['art:1'], label_raw=text[i], a=ix[i], b=end)]
    if end < c['b']:
        out.append(dict(c, path=['note:publication'], a=end))
    return out + chunks[1:]


def _municipal_articles(lines, chunks, unit):
    """Numbered municipal displays: restrict to the enacted series, not quotations."""
    rs = unit == 'l:rs-novi-sad'
    if not chunks or (not rs and unit != 'l:ar-moreno'):
        return chunks
    flat = len(chunks) == 1 and chunks[0]['path'] == ['text']
    # Accented headings can already have a basic parse. Only refine an identical series.
    if not flat and (rs or chunks[0]['path'] != ['pre'] or any(
            c['context'] or c.get('col') or c.get('join') for c in chunks)):
        return chunks
    start, end = chunks[0]['a'], chunks[-1]['b']
    text = {i: lines[i].strip() for i in range(start, end) if lines[i].strip()}
    formula = start - 1
    if rs:
        marker = re.compile(r'^## (Члан (\d{1,4})\.?)$')
        pages = {i for i, s in text.items() if 'SLU@BENI LIST GRADA NOVOG SADA' in s
                 and 'broj' in s.lower() and 'strana' in s.lower()}
    else:
        formulas = [i for i, s in text.items() if re.fullmatch(r'ORDENANZA(?: Nº [\d./]+)?', s)]
        if not formulas:
            return chunks
        formula = formulas[-1]
        marker = re.compile(r'(?i)^(art[ií]culo\s+(\d{1,4})(?:\s*[°º]:?|:))(?=\s|[-–]|$)')
        pages = {i for i, s in text.items() if re.fullmatch(
            r'Municipio de Moreno\s+Bolet[ií]n O(?:ﬁ|fi)cial Municipal\s+P[aá]g\.\s*\d+', s)}
    articles = [(i, m[1], int(m[2])) for i, s in text.items() if i > formula and (m := marker.match(s))]
    if not articles or any(n != j for j, (_, _, n) in enumerate(articles, 1)):
        return chunks
    if not flat and [(i, ['art:' + str(n)]) for i, _, n in articles] != [
            (c['a'], c['path']) for c in chunks[1:]]:
        return chunks
    starts = {start: ('heading:title' if rs else 'pre', None)}
    starts.update({i: ('art:' + str(n), raw) for i, raw, n in articles})
    if rs:
        # A caption can be several physical lines. Stop at the prior sentence,
        # a page boundary or the article display itself, never at an in-text Члан.
        pos = list(text)
        ranks = {i: j for j, i in enumerate(pos)}
        prev = start - 1
        for i, _, n in articles:
            j = ranks[i]
            if n == 1:
                block = [k for k in pos[:j] if re.match(r'^[IVXLCDM]+\.\s+', text[k])]
            elif j and text[pos[j-1]][-1].isalpha():
                block = []
                for k in reversed(pos[max(0, j-5):j]):
                    if k <= prev or k in pages or text[k][-1] in '.!?;:”‟»“' or text[k].startswith('##'):
                        break
                    block.append(k)
                block.reverse()
            else:
                block = []
            for k in block:
                label = re.match(r'^([IVXLCDM]+\.?|\d+\.|[а-яђљњџћ]\))\s+', text[k])
                if label or (k == block[0] and text[k][0].isupper() and len(text[k]) <= 120):
                    starts[k] = ('heading:division', label[1] if label else None)
            prev = i
    else:
        for i, s in text.items():
            if i > articles[-1][0] and s.startswith('SALA DE SESIONES'):
                starts[i] = ('furn:signature', None)
                break
    out = []
    bounds = sorted(starts) + [end]
    folios = iter(sorted(pages))
    page = next(folios, end)
    for a, b in zip(bounds, bounds[1:]):
        path, raw = starts[a]
        emitted = False
        while a < b:
            stop = min(page, b)
            if stop > a and any(k in text for k in range(a, stop)):
                piece = dict(chunks[0], a=a, b=stop, path=[path], label_raw=None if emitted else raw)
                if emitted and path.startswith('art:'):
                    piece['join'] = True
                out.append(piece)
                emitted = True
            elif stop > a and out:
                out[-1]['b'] = stop
            if page >= b:
                break
            out.append(dict(chunks[0], a=page, b=page + 1, path=['furn:page'], label_raw=None))
            a, page = page + 1, next(folios, end)
    return out


_FR_SECTION = re.compile(r'^((?:Section|Sec\.)\s+(\d{1,4})\s*\.)(?:\s+|$)')


def _hu_resolution(lines, chunks):
    """Resolution with a signed closing and attachment citing that resolution.
    Wrapped budget references resemble both clauses and annex headings.
    """
    if len(chunks) != 1 or chunks[0]['path'] != ['text']:
        return chunks
    c = chunks[0]
    a, b = c['a'], c['b']
    title = re.fullmatch(r'A Kormány (\d{3,5}/\d{4}\. \([IVX]+\. \d{1,2}\.\) Korm\. határozat)a',
                         lines[a].strip())
    if not title:
        return chunks
    sig = next((i for i in range(a+1, b-1) if re.search(r's\.\s*k\.,?$', lines[i].strip())
                and lines[i+1].strip() in ('miniszterelnök', 'miniszterelnök-helyettes')), None)
    if sig is None:
        return chunks
    annex = re.compile(r'((?:(\d{1,3})\. )?[Mm]elléklet) az? ' + re.escape(title[1]) + 'hoz')
    seq = [(i, m) for i in range(sig+2, b) if (m := annex.fullmatch(lines[i].strip()))]
    if (not seq or any(s.strip() for s in lines[sig+2:seq[0][0]]) or
            [m[2] for i, m in seq] not in ([None], [str(j+1) for j in range(len(seq))])):
        return chunks
    marks = {i: ('ann:' + (m[2] or '1'), m[1]) for i, m in seq}
    marks[sig] = ('furn:signature', None)
    marks[a] = ('heading:title', title[1] + 'a')
    body = {i: lines[i].strip() for i in range(a+1, sig) if lines[i].strip()}
    lead = next((i for i, s in body.items() if re.match(r'^A Kormány(?:\s|$)', s)), None)
    if lead is not None:
        marks[lead] = ('pre', None)
    # Without introductory 'A Kormány', sentences begin with a capital.
    num = re.compile(r'^(\d{1,3})\. (?!melléklet|pontj|prioritás|bekezdés|fejezet|alcím|jogcím|cím)'
                     + (r'(?=[a-záéíóöőúüű])' if lead is not None else r'(?=[A-ZÁÉÍÓÖŐÚÜŰ])'))
    seq = [(i, m) for i, s in body.items() if (m := num.match(s))]
    if seq and [int(m[1]) for i, m in seq] == list(range(1, len(seq)+1)):
        marks.update({i: ('point:' + m[1], m[0].strip()) for i, m in seq})
    elif not seq and lead is not None:
        seq = [(i, m) for i, s in body.items() if (m := re.match(r'^([a-z])\)(?=\s)', s))]
        if not seq or [ord(m[1])-96 for i, m in seq] != list(range(1, len(seq)+1)):
            return chunks
        marks.update({i: ('point:' + m[1], m[0]) for i, m in seq})
    else:
        return chunks
    if lead is not None and seq[0][0] < lead:
        return chunks
    starts = sorted(marks)
    return [dict(c, a=i, b=j, path=[marks[i][0]], label_raw=marks[i][1])
            for i, j in zip(starts, starts[1:] + [b])]


def _presidential_order(lines, chunks):
    """Spaced periods in register transcriptions. Require the ordering formula
    and a complete sequence; an amendment can quote another order's sections.
    """
    end = len(chunks) - int(bool(chunks) and chunks[-1]['path'] == ['note:register'])
    if not end or chunks[0]['path'] not in (['text'], ['pre']) or any(
            not v['path'][0].startswith('sec:') or v['context'] or v.get('col') for v in chunks[1:end]):
        return chunks
    c = chunks[0]
    a, b = c['a'], chunks[end-1]['b']
    text = {i: lines[i].strip() for i in range(a, b) if lines[i].strip()}
    seq = [(i, m) for i, s in text.items() if (m := _FR_SECTION.match(s))]
    if not seq or [int(m[2]) for i, m in seq] != list(range(1, len(seq)+1)):
        return chunks
    intro = ' '.join(s for i, s in text.items() if i < seq[0][0])
    if not re.search(r'\bhereby order(?:ed)?(?: as follows)?:$', intro, re.I):
        return chunks
    marks = {i: ('sec:' + m[2], m[1]) for i, m in seq}
    if end > 1 and [i for i, m in seq] != [v['a'] for v in chunks[1:end]]:
        return chunks
    if text[next(iter(text))].startswith('## '):
        marks[a] = ('heading:title', None)
        a = list(text)[1]
    if a < seq[0][0]:
        marks[a] = ('pre', None)
    for i, s in text.items():
        if i > seq[-1][0] and s.upper() == 'THE WHITE HOUSE,':
            marks[i] = ('furn:signature', None)
            break
    starts = sorted(marks)
    return [dict(c, a=i, b=j, path=[marks[i][0]], label_raw=marks[i][1])
            for i, j in zip(starts, starts[1:] + [b])] + chunks[end:]


_CZ_ART = re.compile(r'^(?:### )?((?:Článek\s+|(?:Čl|čl|či|ČI|čI|Cl|âl)\.\s*)([1-9]\d{0,2}))'
                     r'(?=\s+[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ]|$)')
_CZ_LOCAL_ATTACHMENT = re.compile(r'(Příloha č\. (\d+)) k (?:obecně závazné vyhlášce|nařízení) '
                                   r'.*č\. *\d+/\d{4}(?: .*)?')


def _cz_municipal(lines, chunks):
    """Short by-laws often have the first paragraph on the line of the
    caption. Reconcile the entire sequence, not isolated references. Require
    a closing article, preserve the printed spelling even on noisy copies.
    """
    if not chunks:
        return chunks
    stop = next((j for j, c in enumerate(chunks) if c['path'][0].startswith(('furn:', 'ann:'))), len(chunks))
    if not stop or any(c.get('context') or c.get('join') or c.get('col') or c.get('end_col')
                       or not (c['path'] in (['text'], ['pre']) or c['path'][0].startswith('art:'))
                       for c in chunks[:stop]) or any(c['path'][0].startswith('art:') for c in chunks[stop:]):
        return chunks
    a, b = chunks[0]['a'], chunks[stop-1]['b']
    seq, damaged, repeals, reserve = [], [], set(), []
    head = None
    for i in range(a, b):
        t = lines[i].strip()
        if _CZ_LOCAL_ATTACHMENT.fullmatch(t):
            break
        m = _CZ_ART.match(t)
        if m:
            if not t.startswith('### ') and t.endswith(' se zrušuje v celém znění.'):
                repeals.add(i)
            elif not re.search(r'\.{3,}\s*\d+\s*$', t):
                seq.append((i, 0, m[1], int(m[2])))
        elif (m := re.search(r'(?<=Kč )(Článek (\d+)) Osvobození\s*$', lines[i])):
            seq.append((i, m.start(), m[1], int(m[2])))
        elif re.match(r'^čl\.\s*[a-z]{1,2}(?:\s|$)', t):
            damaged.append(i)
        elif t == 'cI I':
            head = i
        elif re.match(r'^8[1-9] [A-ZÚ]', t):
            reserve.append(i)
    existing = {c['a']: c for c in chunks[:stop] if c['path'][0].startswith('art:')}
    if not seq and not existing:
        # A succession of ambiguous glyphs. Keep each printed boundary
        # without turning a transcription error into a section address.
        if (len(damaged) >= 5 and 'zrušovací ustanovení' in lines[damaged[-2]].lower()
                and 'Úěinnost' in lines[damaged[-1]]):
            seq = [(i, 0, None, None) for i in damaged]
        elif (len(reserve) >= 4 and lines[reserve[0]].startswith('81 Vymezení přírodní rezervace')
              and lines[reserve[-1]].endswith(' Účinnost')
              and all(int(lines[i][:2]) == j for j, i in enumerate(reserve, 81))):
            seq = [(i, 0, None, None) for i in reserve]
        else:
            return chunks
    else:
        if not seq or not re.search(r'(?:[ÚU]činnost|Záv(?:ěreč|ûreã)n|účinnosti)',
                                    ' '.join(lines[seq[-1][0]:min(seq[-1][0]+10, b)])):
            return chunks
        if repeals and not (all(lines[i].startswith('### ') for i, _, _, _ in seq)
                            and all(seq[0][0] < i < seq[-1][0] for i in repeals)):
            return chunks
        if head is not None and head < seq[0][0] and seq[0][3] == 2:
            seq.insert(0, (head, 0, None, 1))
        if len(seq) < 2 or seq[0][3] != 1 or existing.keys() - {i for i, _, _, _ in seq} - repeals:
            return chunks
        marks = [seq[0]]
        for i, col, label, n in seq[1:]:
            prev, _, _, last = marks[-1]
            if n == last+2 and '[nerozpoznaný text]' in lines[prev+1:i] and 'cx o' in lines[prev+1:i]:
                marks.append((lines.index('cx o', prev+1, i), 0, None, None))
            elif n != last+1:
                return chunks
            marks.append((i, col, label, n))
        seq = marks
    if seq[0][1] or seq[-1][1] or len(seq) == len(existing) and not repeals:
        return chunks
    out = []
    if seq[0][0] > a:
        out.append(dict(a=a, b=seq[0][0], path=['pre'], context=[], label_raw=None))
    for i, col, label, n in seq:
        if out:
            out[-1]['b'] = i + bool(col)
            if col:
                out[-1]['end_col'] = col
        path = 'art:' + str(n) if label else UNP + ':damaged_article_marks'
        c = dict(a=i, b=b, path=[path], context=[], label_raw=label)
        if col:
            c['col'] = col
        out.append(c)
    return out + chunks[stop:]


_CZ_ROLE = re.compile(r'\b(?:m?místo)?(?:starost(?:a|ka)|primátor(?:ka)?)\b'
                      r'|\bnám[ěû]st(?:ek|kyně) (?:primátora|hejtmana)\b|\bhejtman\b', re.I)
_CZ_POST = re.compile(r'\b(?:Vyvěšeno|Sejmuto|Sňato|Zveřejněn[ío])(?=\s*(?:na |z |:|dne|bylo ))'
                      r'|Toto Nařízení Města .{1,60} bude vyvěšeno na úřední desce')
_CZ_REF = re.compile(r'(?:<sup>\d+\)?</sup>|ODKAZY$|\d+§|(?:\d+\\?\)?|W|\\\*)\s+(?:§|[Nn]apř\.|[Zz]ákon))')
_CZ_FOLIO = re.compile(r'(?:Částka \d+/\d{4}|Strana \d+) Věstník právních předpisů .{1,60} kraje '
                       r'(?:Strana \d+|Částka \d+/\d{4})')


def _cz_offices(s):
    """Paired office titles in short signature columns, not a sentence about office holders."""
    if not 2 <= len(_CZ_ROLE.findall(s)) <= 5 or len(s) > 540:
        return False
    rest = _CZ_ROLE.sub(' ', s)
    rest = re.sub(r'1\.\s+|\bv\.\s*r\s*\.|\b(?:města|obce|městyse|kraje|první|ing|nad|pod|u|v|na)\b', ' ', rest)
    if re.search(r'[§\d()\[\];]', rest):
        return False
    words = re.findall(r'[^\W\d_]+', rest)
    return bool(words) and len(words) <= 35 and all(w[0].isupper() for w in words)


def _cz_execution(lines, chunks):
    """Municipal registers: end of force clause, paired signatures, posting and citations.

    The common closing pass can start at just the office row below both names.
    Recheck that consecutive range, stopping before any other kind of attachment.
    """
    j = next((k for k in range(len(chunks)-1, -1, -1) if chunks[k]['path'][0].startswith('art:')), None)
    if j is None:
        return chunks
    c = chunks[j]
    k = j + 1
    while k < len(chunks) and chunks[k]['path'][0] in ('furn:signature', 'furn:closing'):
        k += 1
    if any(x.get('join') or x.get('end_col') for x in chunks[j:k]) or any(x.get('col') for x in chunks[j+1:k]):
        return chunks
    b = chunks[k-1]['b']
    # A shared prefix match on a mayor's title alone can also be a sentence.
    if k == j + 2 and chunks[j+1]['path'] == ['furn:signature']:
        first = lines[chunks[j+1]['a']].strip()
        if CZ_OFFICE.match(first) and re.search(r'\b(?:vydají|jsou|může|je|zajistí|rozhodne)\b', first):
            return chunks[:j] + [dict(c, b=b)] + chunks[k:]
    ix = [i for i in range(max(c['a'], b-72), b) if lines[i].strip()]
    i = next((i for i in reversed(ix) if i < c['b'] and re.search(r'ú[čã]innosti\b', lines[i], re.I)), None)
    if i is None:
        return chunks
    after = [h for h in ix if h > i]
    if len(after) >= 2 and all(_CZ_FOLIO.fullmatch(lines[h].strip()) for h in after):
        return chunks[:j] + [dict(c, b=after[0]), _furn('page', after[0], b)] + chunks[k:]
    ref = next((h for h in after if _CZ_REF.match(lines[h].strip())), b)
    if ref < b and ref == after[0] and len(after) >= 3:
        sig = after[-2]
        tail = ' '.join(lines[h].strip() for h in after[-2:])
        if sig > ref and _cz_offices(tail) and 'hejtman' in tail:
            return chunks[:j] + [dict(c, b=ref),
                                 dict(path=['note:references'], label_raw=None, context=[], a=ref, b=sig),
                                 _furn('signature', sig, b)] + chunks[k:]
    # Some annex tables use a page number immediately before ODKAZY.
    before = [h for h in after if h < ref]
    if before and ref < b and lines[ref].strip() == 'ODKAZY' and lines[before[-1]].strip().isdigit():
        before.pop()
    rest = ' '.join(lines[h].strip() for h in before)
    if len(rest) > 1900 or len(before) > 16:
        return chunks
    posting = _CZ_POST.search(rest)
    titles = rest[:posting.start()].strip() if posting else rest
    a, col, note = None, 0, None
    if before and _cz_offices(titles):
        a = before[0]
    else:
        # In plain extraction the entire display and sometimes preceding
        # footnotes occur on the same physical line as the effective date.
        t = lines[i]
        if len(t) > 4096 or titles:
            return chunks
        if posting and 'Sejmuto' in rest:
            a = before[0]
        posting = _CZ_POST.search(t)
        stop = posting.start() if posting else len(t)
        note = re.search(r'(?<=\d{4} )1\)\s*§', t[:stop])
        for m in re.finditer(r'(?<= )(?:\.{5,}|…{3,}|(?:Ing|RNDr|Mgr|JUDr|Bc)\. )', t[:stop]):
            if m.start() <= c.get('col', 0) and i == c['a']:
                continue
            if note and m.start() <= note.start():
                continue
            if not note and not t[:m.start()].rstrip().endswith('.'):
                continue
            if _cz_offices(t[m.start():stop]):
                a, col = i, m.start()
                break
        if not col:
            note = None
    if a is None or a > c['b']:
        return chunks
    out = [dict(c, b=a)] if not col else [dict(c, b=i+1, end_col=note.start() if note else col)]
    if note:
        out.append(dict(path=['note:references'], label_raw=None, context=[], a=i, b=i+1,
                        col=note.start(), end_col=col))
    sig = _furn('signature', a, ref)
    if col:
        sig['col'] = col
    out.append(sig)
    if ref < b:
        out.append(dict(path=['note:references'], label_raw=None, context=[], a=ref, b=b))
    return chunks[:j] + out + chunks[k:]


def _cz_publication(lines, chunks, local):
    """Numbered schedules, checked execution blocks and their printed subdivisions."""
    if not chunks:
        return chunks
    starts = {}
    volume = annex = False
    for i in range(chunks[0]['a'], len(lines)):
        text = lines[i].strip()
        if not text:
            continue
        m = re.fullmatch(r'## (Příloha(?: (?:č\. )?(\d+[a-z]?))?)', text)
        if local:
            m = _CZ_LOCAL_ATTACHMENT.fullmatch(text) or re.fullmatch(r'(Příloha číslo (\d+)) nařízení .+', text)
        if m:
            starts[i] = ('ann:' + (m[2] or 'main'), m[1])
            annex = True
        elif (not local and i >= 8 and re.fullmatch(r'## Díl \d+', text)
              and lines[i-8].endswith(' STÁTNÍ HRANICE**')
              and lines[i-4] == '**HRANIČNÍ DOKUMENTY**' and lines[i-2].startswith('**Hraniční úsek ')):
            starts[i-8] = ('ann:' + lines[i-2].split()[-1].strip('*') + '-' + text.split()[-1], text[3:])
            volume = True
        elif annex and re.fullmatch(r'## Oddíl [IVXL]+', text):
            starts[i] = ('ann:oddil-' + text.split()[-1], text[3:])
        elif annex and not local and re.fullmatch(r'## Část [A-Z]', text):
            starts[i] = ('ann:cast-' + text.split()[-1], text[3:])
        elif annex and text == 'Poznámky:':
            starts[i] = ('note:annex', None)
        elif local and text == 'Příloha' and i >= 2 and 'starosta' in lines[i-2] and '|' in lines[i-2]:
            starts[i] = ('ann:main', text)
            annex = True
    if not starts:
        return chunks
    first = next((i for i, (_, label) in starts.items() if (label or '').startswith('Příloha')), len(lines))
    if local:
        for i, (_, label) in list(starts.items()):
            if not (label or '').startswith('Příloha číslo '):
                continue
            for h in range(i-1, max(i-4, chunks[0]['a']), -1):
                if lines[h].strip():
                    if re.fullmatch(r'\d{1,3}', lines[h].strip()):
                        starts[h] = ('furn:page', None)
                    break
    prev = [i for i in range(max(chunks[0]['a'], first - 32), first) if lines[i].strip()]
    for j, i in enumerate(prev):
        t = lines[i].strip()
        rest = [lines[h].strip() for h in prev[j+1:]]
        if (re.match(r'Dáno v .+ dne \d', t) and any(x.startswith('Za vládu') for x in rest)
                or volume and re.fullmatch(r'[\w -]+, \d+\. \w+ \d{4}', t) and '[obrázek]' in rest
                or local and ('|' in t and 'starosta' in t and 'místostarosta' in t
                              or 'v.r.' in t and 'hejtman' in t)):
            starts[i] = ('furn:signature', None)
            break
        if t in ('Ministr:', 'Ministr - předseda') and any(re.search(r'v\. *r\.$', x) for x in rest[:2]):
            starts[i] = ('furn:signature', None)
            if rest[-1].startswith('Opatřením'):
                starts[prev[-1]] = ('note:publication', None)
            break
    result = []
    cuts = sorted(starts)
    q = 0
    for j, c in enumerate(chunks):
        a = c['a']
        b = chunks[j+1]['a'] if j+1 < len(chunks) else len(lines)
        sub = []
        while q < len(cuts) and cuts[q] < b:
            sub.append(cuts[q])
            q += 1
        if not sub or c.get('col') or c.get('end_col'):
            result.append(c)
            continue
        if sub[0] > a:
            host = dict(c, b=min(sub[0], c['b']))
            if c['path'] == ['text'] and not volume:
                host['path'] = ['operative']
            result.append(host)
        for h, i in enumerate(sub):
            p, label = starts[i]
            stop = sub[h+1] if h+1 < len(sub) else b
            if i == a and c['path'][0].startswith('ann:') and c.get('label_raw'):
                result.append(dict(c, b=min(stop, c['b'])))
            else:
                result.append(dict(a=i, b=stop, context=[], path=[p], label_raw=label))
    return result


def _publisher_single(lines, chunks, unit):
    """A single numbered display with prefatory material. The general
    splitter normally needs two marks. Keep any already detached apparatus.
    """
    if not chunks or chunks[0]['path'] != ['text']:
        return chunks
    c = chunks[0]
    a, b = c['a'], c['b']
    ix = [i for i in range(a, b) if lines[i].strip()]
    marks = [i for i in ix if lines[i].startswith('## مادة ' if unit == 'n:lb' else '## Section ')]
    if len(marks) != 1 or marks[0] == a:
        return chunks
    i = marks[0]
    pre = dict(c, path=['pre'], b=i)
    rest = chunks[1:]
    if unit == 'n:lb':
        if lines[i].strip() != '## مادة 1':
            return chunks
        path, label = 'art:1', 'مادة 1'
        rule = next((q for q in ix if q > i and lines[q].strip() == '---'), None)
        if rule and not rest:
            tail = [lines[j].strip() for j in ix if j > rule]
            if (0 < len(tail) <= 30 and all(len(t) <= 110 and not t.startswith('#') for t in tail)
                    and any(re.fullmatch(r'(?:بيروت\s*(?:في\s*)?)?\d{1,2}/\d{1,2}/\d{4}', t)
                            for t in tail[:2])):
                b, rest = rule, [_furn('signature', rule, b)]
    else:
        if (lines[i].strip() != '## Section 1.'
                or '## NECESSITY, FUNCTION, AND CONFORMITY:' not in lines[a:i]):
            return chunks
        path, label = 'sec:1', 'Section 1.'
        # The portal can append long form fields after the Forms marker.
        # Use the complete History/Addendum frame, not a bare occurrence.
        if not rest:
            j = next((n for n, q in enumerate(ix) if q > i and lines[q].strip() == 'History'), None)
            m = next((n for n, q in enumerate(ix) if q > i and lines[q].strip() == 'Addendum'), None)
            if (j and m and j < m < len(ix) - 1 and any(lines[q].strip() == 'Forms (Trailing Info)'
                                                        for q in ix[m + 1:])
                    and (j + 1 == m or lines[ix[j + 1]].strip() == 'HISTORY:')):
                rest = [dict(c, path=['note:history'], a=ix[j], b=ix[m]),
                        dict(c, path=['note:addendum'], a=ix[m])]
                b = ix[j]
    if not any(i < q < b for q in ix):
        return chunks
    return [pre, dict(c, path=[path], label_raw=label, a=i, b=b), *rest]


def _lb_displays(lines, chunks):
    """Preserve إصدار in an issuance label. Do not interpret budget account
    lines (الباب, الفصل) or an exact conflicting repeat as new law.
    """
    last = None
    for i, c in enumerate(chunks):
        a = c['a']
        if not c['path'][0].startswith('art:') or c.get('col'):
            continue
        m = re.fullmatch(r'## (مادة (\d+)( [اإ]صدار)?)', lines[a].strip())
        if not m:
            continue
        if m[3]:
            chunks[i] = dict(c, path=['issue:' + m[2], 'art:' + m[2]], label_raw=m[1])
        body = '\n'.join(lines[a+1:c['b']]).strip()
        if last and last[0] != m[2] and last[1] and body == f'مادة {last[0]}: {last[1]}':
            chunks[i] = dict(c, path=[UNP + ':repeated_article_text'], label_raw=None)
        last = m[2], body
    return chunks


def _page_series(c, starts, end):
    # None is a continuation after a verified running head, not another
    # provision. The adapter joins only across pieces of the same parent.
    out = []
    keys = sorted(starts) + [end]
    for a, b in zip(keys, keys[1:]):
        path, label = starts[a]
        out.append(dict(c, path=[path or 'continue'], label_raw=label,
                        a=a, b=b, join=path is None))
    return out


def _mb_parallel(c, t, ix, end, lines):
    """A bilingual Manitoba pamphlet. The right-hand number repeats
    the left. An insertion in the old Act need not follow that series.
    """
    chapter = [(i, m[1]) for i in ix if (m := re.fullmatch(
        r'CHAPTER (\d+)\s+CHAPITRE \1', t[i]))]
    if len(chapter) not in (1, 2):
        return [c]
    head, number = chapter[-1]
    contents, first_number = chapter[0]
    expected = 0

    def right_only(i):
        return len(lines[i]) - len(lines[i].lstrip()) >= 40

    if contents < head:
        # Same printed chapter before the table and again at enactment.
        # A French entry may wrap onto a separate line with its own number.
        table = next((i for i in ix if contents < i < head and
                      t[i].startswith('TABLE OF CONTENTS')), head)
        for i in ix:
            if table < i < head and not right_only(i) and (m := re.match(r'^(\d+) +\S', t[i])):
                if m[1] == str(expected + 1):
                    expected += 1
                elif m[1] != str(expected):
                    return [c]
        if first_number != number or expected < 2:
            return [c]
    if not any(re.fullmatch(rf'Chapter {number}\s+Chapitre {number}', t[i]) for i in ix if i < head):
        return [c]
    note = next((i for i in ix if t[i].startswith('EXPLANATORY NOTE')), end)
    opening = next((i for i in ix if i > head and 'enacts as' in t[i]), end)
    press = next((i for i in ix if i > opening and re.match(r"The (King|Queen)['’]s Printer", t[i])), end)
    if not note < head < opening < press < end:
        return [c]
    starts = {ix[0]: ('heading:title', None), note: ('note:explanatory', None),
              head: ('pre', None), press: ('furn:printer', None)}
    if expected:
        if contents <= note:
            return [c]
        starts[contents] = ('furn:contents', None)
    # Only use subsection prefixes with an independent contents series.
    # Both columns must repeat the *full* printed number in lockstep.
    seq = sub = 0
    for k, i in enumerate(ix):
        if not opening < i < press:
            continue
        m = re.match(r'^(\d+)(?:\((\d+)\))?\s{3,}', t[i])
        if not m:
            continue
        first = i
        if expected and right_only(i):
            continue
        if m[2] and not expected:
            return [c]
        if not re.match(r'^(\d+(?:\(\d+\))?)\s{3,}.+?\s{3,}\1\s{3,}', t[i]):
            # One column can still be finishing a wrapped marginal note.
            # Require its matching number on the adjacent line, well
            # inside the right column, never just a matching number at left.
            label = re.escape(m[0].rstrip())
            other = [j for j in (i-1, i+1) if opening < j < press and
                     re.match(rf'^.{{37,}} {{3,}}{label} {{3,}}\S', lines[j])]
            if not expected or len(other) != 1:
                return [c]
            first = min(first, other[0])
        if sub and m[1] == str(seq) and m[2] == str(sub + 1):
            sub += 1
            continue
        if m[1] != str(seq + 1) or m[2] not in (None, '1'):
            return [c]
        seq += 1
        sub = int(bool(m[2]))
        if first < i:
            k -= 1
            i = first
        j = ix[k-1]
        caption = (j == i-1 and ix[k-2] < j-1 and re.search(r'\S\s{5,}\S', t[j])
                   and t[j][0].isupper() and (seq == 1 or not t[j].endswith((".", ":"))))
        starts[j if caption else i] = ('sec:' + m[1], m[1])
        if caption and expected:
            # One or more uppercase lines above the marginal caption.
            h = ix[k-2]
            if t[h].isupper() and re.search(r'\S\s{5,}\S', t[h]):
                while h > opening + 1 and t[h-1].isupper():
                    h -= 1
                if h > opening and not t[h-1]:
                    starts[h] = ('heading:group', None)
    if expected and seq != expected:
        return [c]
    pages = [i for i in ix if t[i].isdigit() and len(t[i]) <= 5]
    if (seq < 2 or len(pages) < 3 or not pages[0] < note < pages[1] < head or pages[-1] <= press
            or not all(int(t[b]) == int(t[a])+1 for a, b in zip(pages, pages[1:]))):
        return [c]
    for i in pages:
        starts[i] = ('furn:page', None)
        if not head < i < press:
            continue
        k = ix.index(i) + 1
        # Long parallel titles can push one or both chapter citations
        # onto the next line. The citations are not sections S.M. or L.M.
        if k + 2 >= len(ix):
            return [c]
        if (expected and re.match(rf'S\.M\. \d{{4}}, c\. {number}\b', t[ix[k+1]])
                and not re.search(rf'S\.M\. \d{{4}}, c\. {number}\b', t[ix[k]])):
            k += 1
        if not re.search(rf'S\.M\. \d{{4}}, c\. {number}\b', t[ix[k]]):
            return [c]
        k += 1
        if re.search(rf'L\.M\. \d{{4}}, c\. {number}\b', t[ix[k]]):
            k += 1
        if k >= len(ix) or (ix[k] not in starts and
                            not any(x < i and s and s.startswith('sec:')
                                    for x, (s, _) in starts.items())):
            return [c]
        starts.setdefault(ix[k], (None, None))
    return _page_series(c, starts, end)


def _gy_arrangement(c, t, ix, end):
    """Short acts without Parts. Require a matching arrangement before
    enactment and a short-title clause after it. A detached interpretation
    opening with its designation absent stays a documented gap.
    """
    toc = [i for i in ix if t[i].rstrip('.').casefold() == 'arrangement of sections']
    enacted = [i for i in ix if t[i].startswith('Enacted by the ')]
    signed = [i for i in ix if t[i].startswith('Passed by the ')]
    if len(toc) != 1 or len(enacted) != 1 or len(signed) != 1:
        return None
    start, en, sig = toc[0], enacted[0], signed[0]
    if not start < en < sig or any(re.match(r'^(?:PART |SCHEDULE)', t[i]) for i in ix if start < i < sig):
        return None
    pre = next((i for i in ix if start < i < en and re.match(r'An (Act|Ordinance) to ', t[i], re.I)), None)
    if pre is None:
        return None
    table = [(i, int(m[1])) for i in ix if start < i < pre and
             (m := re.match(r'(?:\. *)?(\d{1,3})\.(?:\s|$)', t[i]))]
    series = list(range(1, len(table) + 1))
    if len(series) < 2 or [n for _, n in table] != series:
        return None
    body = [(i, m[1]) for i in ix if en < i < sig and (m := re.match(r'(\d{1,3}\.)($|\s)', t[i]))]
    observed = [int(raw[:-1]) for _, raw in body]
    if observed not in (series, [1] + series[2:]):
        return None
    first = body[0][0]
    if not re.match(r'1\. This (Act|Ordinance) may be cited', ' '.join(t[i] for i in (first, ix[ix.index(first)+1]))):
        return None
    starts = {ix[0]: ('note:contents', None), pre: ('pre', None), sig: ('furn:signature', None)}
    for i, raw in body:
        starts[i] = ('sec:' + raw[:-1], raw)
    missing = None
    if observed != series:
        if len(body) < 2 or not any('Interpretation' in t[i] for i in ix if table[1][0] <= i < table[2][0]):
            return None
        gaps = [i for i in ix if first < i < body[1][0] and re.match(
            r'In this (?:Act|Ordinance), unless the context otherwise requires', t[i])]
        if len(gaps) != 1:
            return None
        missing = gaps[0]
        starts[missing] = (UNP + ':damaged_section_number', None)
    # Capture only mastheads with a date bracket or a repeated act title.
    titles = [re.sub('[^A-Z]', '', t[i].split(' ACT ')[0]) for i in ix if i < start and ' ACT ' in t[i]]
    for k, i in enumerate(ix[:-1]):
        if not first < i < sig or i in starts:
            continue
        if (t[i].startswith('THE L') and re.search('GU.{0,8}ANA$', t[i])
                and re.match(r'\[A\.?[DO]\. \d{4}', t[ix[k+1]])):
            a = i
            if t[ix[k-1]].startswith('No. ') and t[ix[k-1]].endswith(')'):
                a = ix[k-1]
                for j in range(k-2, max(k-7, 0), -1):
                    if ix[j] <= first or ix[j] in starts:
                        break
                    if re.fullmatch(r'A\.D\. \d{4}\.', t[ix[j]]):
                        a = ix[j]
                        break
            starts[a] = ('furn:page', None)
            if k+2 < len(ix) and ix[k+2] < sig:
                after = ix[k+2]
                if k+3 < len(ix) and ix[k+3] in starts and len(t[after]) < 25:
                    starts.setdefault(after, ('heading:margin', None))
                else:
                    starts.setdefault(after, (None, None))
        elif t[i].isupper():
            title = re.sub('[^A-Z]', '', t[i])
            if any(len(title) >= 10 and len(title) == len(old)
                   and sum(x != y for x, y in zip(title, old)) <= 1 for old in titles):
                starts[i] = ('furn:page', None)
                starts.setdefault(ix[k+1], (None, None))
    out = _page_series(c, starts, end)
    if missing is not None:
        gap = next(v for v in out if v['a'] == missing)
        gap['count_exception'] = dict(basis='missing_interpretation_designation',
                                      toc=len(series), observed=len(body))
    return out


def _gy_parts(c, t, ix, end):
    """British Guiana ordinance: distinguish the arrangement of sections
    from the post-enactment PART series. Never supply a damaged numeral.
    """
    enacted = [i for i in ix if t[i].startswith('Enacted by the Legislature of British Guiana')]
    if len(enacted) != 1:
        return [c]
    en = enacted[0]
    pre = next((i for i in ix if re.match(r'AN [0O]RD\w*NANC', t[i]) and i < en), None)
    signed = next((i for i in ix if i > en and t[i].startswith('Passed by ')), None)
    if not pre or not signed or not any(t[i] == 'Section' for i in ix if i < pre):
        return [c]
    parts = [i for i in ix if en < i < signed and t[i].startswith('PART ')]
    if [t[i] for i in parts] != ['PART I', 'PART II', 'PART III']:
        return [c]
    secs = [i for i in ix if parts[0] < i < signed and re.fullmatch(r'\d{1,3}\.', t[i])]
    if not secs or not all(any(a < j < b for j in secs) for a, b in zip(parts, parts[1:] + [signed])):
        return [c]
    n = int(t[secs[0]][:-1])
    if n not in (1, 2) or any(t[j] != f'{n+k}.' for k, j in enumerate(secs)):
        return [c]
    starts = {ix[0]: ('note:contents', None), pre: ('pre', None), signed: ('furn:signature', None)}
    if n == 2:
        a = ix.index(parts[0]) + 1
        if t[ix[a]] not in ('r.', 'I.', 'l.') or not t[ix[a+1]].startswith('This Ordinance may be cited'):
            return [c]
        starts[ix[a]] = (UNP + ':damaged_section_number', None)
    for i in parts:
        starts[i] = ('heading:part', t[i])
    for i in secs:
        starts[i] = ('sec:' + t[i][:-1], t[i])
    for k, i in enumerate(ix):
        if not secs[0] < i < signed or not re.fullmatch(r'A?\.D\. \d{4}\.\)', t[i]):
            continue
        for a in range(k+2, min(len(ix)-1, k+8)):
            if t[ix[a]].isupper() and t[ix[a]].endswith(').'):
                starts[i] = ('furn:page', None)
                starts.setdefault(ix[a+1], (None, None))
                break
    return _page_series(c, starts, end)


def _before_article(lines, chunks, arabic):
    """Forward titles before a marked article, not inline references."""
    t = [l.strip() for l in lines]
    out = []
    for index, c in enumerate(chunks):
        nxt = chunks[index + 1] if index + 1 < len(chunks) else None
        path = c['path'][-1]
        out.append(c)
        if c.get('col') or c.get('end_col') or c.get('join'):
            continue
        end = c['b'] if nxt else len(lines)
        ix = [i for i in range(c['a'] + 1, end) if t[i]]
        cuts = {}
        if arabic:
            for span in (2, 3):
                if (nxt and nxt['path'][-1].startswith('art:') and len(ix) >= span
                    and path.startswith(('art:', 'ann:')) and re.fullmatch(
                        r'الفصل (?:الأول|الثاني|الثالث|الرابع|الخامس|السادس|السابع|الثامن|التاسع|العاشر|'
                        r'(?:الحادي|الثاني|الثالث|الرابع|الخامس|السادس|السابع|الثامن|التاسع) عشر)', t[ix[-span]])
                    and all(re.fullmatch(r'[\u0621-\u064a][^.:؛،؟]{1,110}', t[i])
                            for i in ix[-span+1:])):
                    cuts[ix[-span]] = ('heading:title', t[ix[-span]])
        elif path == 'pre' or path.startswith('par:'):
            if nxt and nxt['path'][-1].startswith('par:'):
                for i in reversed(ix):
                    title = re.fullmatch(r'((?:Teil|Kapitel) \d+) [A-ZÄÖÜ].{0,145}(?<![.;:])', t[i])
                    if not title:
                        break
                    cuts[i] = ('heading:title', title[1])
                # Long captions exceed the line reader's usual length limit.
                # Require both neighbours and a fresh paragraph series.
                para = re.fullmatch(r'par:(\d+)', path)
                if para and nxt['path'][-1] == f'par:{int(para[1])+2}':
                    num = int(para[1]) + 1
                    gaps = [a for a, b in zip(ix, ix[1:]) if re.fullmatch(
                        rf'§ {num} [A-ZÄÖÜ].{{1,300}}(?<![.;:])', t[a]) and t[b].startswith('(1) ')]
                    if len(gaps) == 1:
                        cuts[gaps[0]] = (f'par:{num}', f'§ {num}')
            if not nxt and path.startswith('par:'):
                for i in ix[:-1]:
                    m = re.fullmatch(r'(Anlage(?: (\d+))?) (?:zur Satzung|zu § \d+) .+', t[i])
                    if m and not t[i].endswith('.'):
                        cuts[i] = ('ann:' + (m[2] or '1'), m[1])
        if cuts:
            out[-1] = dict(c, b=min(cuts))
            out.extend(_page_series(c, cuts, end))
    return out


_LV_NUMBER = re.compile(r'((\d{1,5})\. *pants)$')
_GR_SHORT = re.compile(r'(Άρθρ\. *(\d{1,5}))\.-(?=\S)')
_LV_PART = re.compile(r'([IVXLCDM]+) (DAĻA|NODAĻA)(?:\. .{2,120})?', re.I)
_LV_END = re.compile(
    r'(?:(?:To|Šo) apliecinot(?:,| zemāk parakst)|Tam par apliecinājumu,|'
    r'Apliecinot (?:iepriekš |(?:(?:visu )?augš(?:tāk)?minēto|minēto|to|šo),)|'
    r'(?:Līgums )?(?:Parakstīts|Sastādīts) (?=.{0,90}(?:(?:19|20)\d\d\. *gada|'
    r'tūkstoš deviņ|divos (?:oriģināl)?eksemplāros)))', re.I)


def _agreement(lines, c, lv):
    """A standalone Latvian series, or abbreviated Greek treaty articles.
    Keep the literal number even in a distorted increasing sequence. Require
    a full Latvian sequence and body between displays, not an index.
    """
    t = [s.strip() for s in lines]
    ix = [i for i in range(c['a'], c['b']) if t[i]]
    article = _LV_NUMBER if lv else _GR_SHORT
    starts = [(j, i, m) for j, i in enumerate(ix) if (m := article.match(t[i]))]
    if len(starts) < 2 or starts[0][2][2] != '1':
        return [c]
    context, out, last, prev = [], [], 0, -1
    for j, i, m in starts:
        n = int(m[2])
        if n <= last or (lv and n != last + 1):
            return [c]
        last = n
        if not lv and j > starts[0][0] and any(not t[ix[k]].startswith('ΚΕΦΑΛΑΙΟ ') for k in range(prev+1, j)):
            return [c]
        mark, first = None, j
        for h in range(j-1, max(prev, j-(3 if lv else 2)), -1):
            q = t[ix[h]]
            if lv and (div := _LV_PART.fullmatch(q)):
                level = 'part:' if div[2].upper() == 'DAĻA' else 'chap:'
                mark = level + div[1].lower()
            elif not lv and (div := re.fullmatch(r'ΚΕΦΑΛΑΙΟ ([Α-ΩIVX]+) .+', q)):
                mark = 'chap:' + div[1]
            if mark:
                first = h
                break
            if len(q) > 150 or q.endswith(('.', ';', ':')):
                break
        boundary = ix[first]
        if lv and ((prev >= 0 and first <= prev+1) or j+1 == len(ix)):
            return [c]
        if out:
            out[-1]['b'] = boundary
        elif boundary > c['a']:
            out.append(dict(c, path=['pre'], b=boundary))
        if mark:
            context = ([x for x in context if x.startswith('part:')] if mark.startswith('chap:') else []) + [mark]
        out.append(dict(c, path=['art:' + m[2]], label_raw=m[1], a=i, context=context,
                        division_marks=[boundary] if mark else []))
        prev = j
    if lv:
        cuts, signed, annex = {}, False, False
        for j in range(prev+2, len(ix)):
            i = ix[j]
            if not (signed or annex) and _LV_END.match(t[i]):
                cuts[i] = ('furn:signature', None)
                signed = True
            elif m := re.fullmatch(r'(?:(\d+\.|[IVX]+) *)?pielikums', t[i], re.I):
                annex = True
                cuts[i] = ('ann:' + (m[1] or 'sole').rstrip('.').lower(), t[i])
            elif (re.fullmatch('_{6,}', t[i]) and j+1 < len(ix) and
                  re.match(r'[¹²³⁰⁴-⁹]', t[ix[j+1]])):
                cuts[i] = ('note:footnotes', None)
                break
        if cuts:
            out[-1]['b'] = min(cuts)
            out.extend(_page_series(c, cuts, c['b']))
    return out


_NL_TABLE = re.compile(r'((?:Bijlage|BIJLAGE) (\d+|X{0,3}(?:IX|IV|V?I{1,3}|V)|X{1,3}))'
                       r'(?:$|(?: | *[–:-] *)[A-Z])')
_NL_COMMENT = re.compile(r'Toelichting(?: (?:bij|op|en|Op|behorende bij|Openstellingsbesluit|'
                         r'Investeringslijst) .{1,160})?')


def _provincial_exhibits(t, ix):
    """A dated decision signed by both officers, then the exhibits."""
    for j, i in enumerate(ix):
        if not (t[i].startswith('Aldus vastgesteld ') or
                re.fullmatch(r'Leeuwarden, \d{1,2} \w+ \d{4}[,.]?', t[i])):
            continue
        for k in range(j+3, min(j+8, len(ix))):
            if not _NL_TABLE.match(t[ix[k]]):
                continue
            officers = '\n'.join(t[q] for q in ix[j+1:k])
            if not re.search(r'\bvoorzitter\b[^\n]*\n[\s\S]*\bsecretaris\b', officers, re.I):
                break
            cuts = {i: ('furn:signature', None)}
            for q in ix[k:]:
                if m := _NL_TABLE.match(t[q]):
                    cuts[q] = ('ann:' + m[2].lower(), m[1])
                elif _NL_COMMENT.fullmatch(t[q]):
                    cuts[q] = ('note:commentary', None)
                    break
            return cuts
    return {}


_HU_SIGNED = re.compile(r'^[^§„”]{1,110} s\. ?k\.,?$')
_HU_OFFICE = re.compile(
    r'(?:[\w, -]{0,90}miniszter(?:e|elnök(?:-helyettes)?)?|'
    r'(?:a Köztársaság elnöke|köztársasági elnök)(?: az Országgyűlés (?:al)?elnöke)?|'
    r'az Országgyűlés (?:al)?elnöke|az Alkotmánybíróság elnöke|'
    r'(?:előadó )?alkotmánybíró(?: (?:előadó )?alkotmánybíró)?|'
    r'az Országgyűlés (?:kor)?jegyzője(?: az Országgyűlés (?:kor)?jegyzője)?|'
    r'az Országos Választási Bizottság elnöke)')
_HU_MORE = re.compile(r'(?:[IVX]+\. (?:rész|A Kúria határozatai|Határozatok Tára|A Kormány tagjainak)|'
                      r'A Kormány (?:tagjainak|rendeletei)|A Köztársasági Elnök$|Helyesbítés:|'
                      r'A munkaügyi miniszter$|Sorszám Légügyi hatósági)')
_HU_NUMBERED = re.compile(r'(\d{1,3})\. [A-ZÁÉÍÓÚŐŰÜÖ].+')


def _hu_subjects(t, chunks):
    """Numbered subtitles form their own series before § markers. Don't
    promote a lone numbered list item, a sentence or a replacement provision."""
    seq = []
    for p, c in zip(chunks, chunks[1:]):
        a = c['a']
        if ((p['b'] != a and not c.get('division_marks')) or not c['path'][0].startswith('par:') or
                not p['path'][0].startswith(('pre', 'par:')) or not _HU_SECTION.match(t[a])):
            continue
        for i in range(a - 1, max(p['a'], a - 8), -1):
            if m := _HU_NUMBERED.fullmatch(t[i]):
                title = ' '.join(t[i:a]).strip()
                if ('§' not in title and not title.endswith(('.', ':', ';', ',', '”'))
                        and title.count('„') == title.count('”') and int(m[1]) == len(seq) + 1):
                    seq.append((p['a'], i, m[1], p['b'] == a))
                break
    if len(seq) < 2:
        return chunks
    # A title already owned by a chapter anchors the sequence too.
    heads = {i: (h, label) for i, h, label, split in seq if split}
    out = []
    for c in chunks:
        if c['a'] not in heads:
            out.append(c)
            continue
        h, label = heads[c['a']]
        out.append(dict(c, b=h))
        out.append(dict(path=['heading:subject'], label_raw=label + '.',
                        a=h, b=c['b'], context=c.get('context', [])))
    return out


def _hu_signed_tail(t, ix):
    """Signed subscription followed by a matching exhibit, register entry
    or a new gazette item. Limit signer continuations to attested titles."""
    def line(k):
        return t[ix[k]] if k < len(ix) else ''

    j = 0
    while j < len(ix):
        if j > 1 and _HU_MORE.match(line(j)):
            break
        if _HU_OFFICE.fullmatch(line(j)):
            j += 1
        elif (_HU_SIGNED.fullmatch(line(j)) or
              (line(j).startswith('Dr. ') and _HU_SIGNED.fullmatch(line(j + 1)))):
            j += 1
        elif _HU_OFFICE.fullmatch(line(j) + ' ' + line(j+1)):
            j += 2
        else:
            break
    if j < 2 or not _HU_OFFICE.fullmatch(line(j-1)) and not _HU_OFFICE.fullmatch(
            line(j-2) + ' ' + line(j-1)):
        return {}
    marks = {ix[0]: ('furn:signature', None)}
    if j == len(ix):
        return marks
    if line(j).startswith('Alkotmánybírósági ügyszám:') and j == len(ix)-1:
        marks[ix[j]] = ('note:register', None)
        return marks
    if line(j).startswith('* A határozatot az Országgyűlés '):
        marks[ix[j]] = ('note:adoption', None)
        while line(j).startswith('* A határozatot az Országgyűlés '):
            if not line(j).endswith('fogadta el.'):
                j += 1
                if not line(j).endswith('fogadta el.'):
                    return {}
            j += 1
        if j == len(ix):
            return marks
    if _HU_MORE.match(line(j)):
        marks[ix[j]] = (UNP + ':following_gazette_section', None)
        return marks
    authority = re.search(r'(?<!\d)(?:\d+/\d{4}\.[^\n]{1,90} (?:rendelet|OGY határozat)|\d{4}\. évi [IVXLCMD]+\. törvény)', t[0])
    if not authority:
        return {}
    designation = authority[0] + ('hoz' if authority[0].endswith('határozat') else 'hez')
    bound = False
    for k in range(j, len(ix)):
        if _HU_MORE.match(line(k)):
            marks[ix[k]] = (UNP + ':following_gazette_section', None)
            break
        m = re.match(r'^((\d+)\. (?:számú )?melléklet|Melléklet)(?: |$)', line(k))
        if m:
            title = ' '.join(line(n) for n in range(k, k+3))
            if re.match(re.escape(m[1]) + r' az? (?:.{1,220} szóló )?' + re.escape(designation) + r'(?: |$)', title):
                bound = True
                marks[ix[k]] = ('ann:' + (m[2] or 'hu'), m[1])
        if not bound:
            return {}
    return marks if bound else {}


def _hu_edition(lines, chunks):
    t = [s.strip() for s in lines]
    chunks = _hu_subjects(t, chunks)
    for num, c in enumerate(chunks):
        if (not c['path'][0].startswith(('par:', 'text')) or c.get('col') or c.get('end_col')
                or c.get('join')):
            continue
        for a in range(c['a'] + 1, c['b']):
            if not _HU_SIGNED.fullmatch(t[a]):
                continue
            ix = [i for i in range(a, c['b']) if t[i]]
            marks = _hu_signed_tail(t, ix)
            if not marks:
                break
            end = c['b']
            if marks[max(marks)][0].startswith(UNP):
                # The following gazette item can itself have § labels.
                end = len(t)
            out = chunks[:num] + [dict(c, b=a, path=['sole'] if c['path'] == ['text'] else c['path'])]
            out += _page_series(dict(context=[]), marks, end)
            return out + (chunks[num+1:] if end == c['b'] else [])
    return chunks


_HU_ATTACHMENT = re.compile(r'((?:(\d+)\. melléklet|Melléklet)) az? (\d+/\d{4}\.).+ rendelethez')


def _hu_issued(t, ix):
    def caption(j):
        title = t[ix[j]]
        if j + 1 < len(ix) and re.fullmatch(r'(?:\d+\. melléklet|Melléklet)', title):
            title += ' ' + t[ix[j + 1]]
        return _HU_ATTACHMENT.fullmatch(title)

    for j, (a, b, d) in enumerate(zip(ix, ix[1:], ix[2:]), 2):
        if not re.search(r' s\. k\.,?$', t[a]) or not re.search(r'\bminiszter(?:e|elnök)?$', t[b]):
            continue
        m = caption(j)
        if not m or not any('rendelete' in line and re.search(r'(?<!\d)' + re.escape(m[3]), line)
                            for line in t[:20]):
            continue
        cuts = {a: ('furn:signature', None), d: ('ann:' + (m[2] or 'hu'), m[1])}
        for q in range(j + 1, len(ix)):
            i = ix[q]
            if ((re.fullmatch(r'[IVX]+\. A Kúria határozatai', t[i]) and
                 any(s.startswith('Az ügy száma:') for s in t[i+1:i+8])) or
                    t[i:i+2] == ['A Központi Kárrendezési Iroda', 'k ö z l e m é n y e'] or
                    t[i:i+2] == ['A Kormány tagjainak', 'rendeletei'] or
                    re.fullmatch(r'[IVX]+\. rész HATÁROZATOK', t[i])):
                cuts[i] = (UNP + ':following_gazette_section', None)
                break
            h = caption(q)
            if h and h[2] and h[3] == m[3]:
                cuts[i] = ('ann:' + h[2], h[1])
        return cuts
    return {}


def _printed_number(lines, chunks, unit):
    if unit == 'l:us-md-local':
        if (len(chunks) != 1 or chunks[0]['path'] != ['text'] or not lines or
                not re.match(r'^# Chapter \d+\. ', lines[0])):
            return chunks
        c = chunks[0]
        marks = {}
        last = 0
        for i in range(c['a'], c['b']):
            if not lines[i].startswith('#'):
                continue
            m = re.match(r'^## (Regulation (\.\d{2,3}))\. \S', lines[i])
            if not m or int(m[2][1:]) <= last:
                return chunks
            last = int(m[2][1:])
            marks[i] = ('reg:' + m[2], m[1])
        if len(marks) >= 2 and not any(x.strip() for x in lines[c['a']:min(marks)]):
            return _page_series(c, marks, c['b'])
        return chunks

    # A hyphen attached on both sides and echoed in the body is an
    # insertion suffix, not the separator before an article caption.
    for c in chunks:
        if not c['path'][-1].startswith('art:') or c.get('col'):
            continue
        m = re.fullmatch(r'## (Art\. (\d+-[A-Z]+))', lines[c['a']].strip())
        if not m:
            continue
        body = next((l.strip() for l in lines[c['a']+1:c['b']] if l.strip()), '')
        if body == m[1] or body.startswith(m[1] + ' '):
            c.update(label_raw=m[1], path=c['path'][:-1] + ['art:' + m[2].lower()])
    return chunks


def _issued_attachments(lines, chunks, unit):
    """Execution before exhibits; an earlier mention is not the exhibit."""
    t = [l.strip() for l in lines]
    out = []
    for num, c in enumerate(chunks):
        out.append(c)
        if (not c['path'][-1].startswith(('par:', 'art:')) or c.get('col') or
                c.get('end_col') or c.get('join')):
            continue
        end = len(t) if num + 1 == len(chunks) else c['b']
        ix = [i for i in range(c['a'] + 1, end) if t[i]]
        cuts = {}
        if unit == '2:hu-kozlony':
            cuts = _hu_issued(t, ix)
        elif unit == 's:nl-fr':
            cuts = _provincial_exhibits(t, ix)
        elif unit.startswith('l:nl-'):
            sig = next((i for i in ix if t[i].startswith('Aldus vastgesteld door het algemeen bestuur ')), None)
            if sig and 'de dijkgraaf,' in t[sig+1:sig+14]:
                cuts[sig] = ('furn:signature', None)
                for i in ix:
                    if i <= sig:
                        continue
                    if t[i] == 'Terinzagelegging en beroep':
                        cuts[i] = ('note:register', None)
                        break
                    if m := re.match(r'(Bijlage (\d+)) [A-Z]', t[i]):
                        cuts[i] = ('ann:' + m[2], m[1])
        else:
            sig = next((i for i in ix if re.match(
                r'(?:PREFEITURA D[O0] MUNICÍPIO DE SÃO PAULO, aos|Palácio Paiaguás, em Cuiabá,) '
                r'\d+º? de \w+ de \d{4}\b', t[i], re.I)), None)
            if sig:
                cuts[sig] = ('furn:signature', None)
                for i in ix:
                    if i > sig and (m := re.match(r'(ANEXO (ÚNICO|[IVXL]+|\d+))\b', t[i])):
                        cuts[i] = ('ann:' + m[2], m[1])
        if cuts:
            out[-1] = dict(c, b=min(cuts))
            out.extend(_page_series(dict(c, context=[]), cuts, end))
    return out


def _bn_regulations(lines, chunks):
    """Use a complete arrangement as a witness for caption ownership."""
    toc = 'ARRANGEMENT OF REGULATIONS'
    t = [l.strip() for l in lines]
    if not chunks or toc not in t:
        return chunks
    front = chunks[0]['a']
    if len(chunks) == 1 and chunks[0]['path'] == ['text']:
        # A short publication may have too few clauses for the generic
        # splitter. Require each number to appear exactly twice.
        nums = [i for i, s in enumerate(t) if re.fullmatch(r'\d+\.', s)]
        half = len(nums) // 2
        if (half >= 2 and [t[i] for i in nums] == [f'{j+1}.' for j in range(half)] * 2
                and t.count('SCHEDULE') == 2 and t.index('SCHEDULE') < nums[half]):
            schedule = t.index('SCHEDULE', t.index('SCHEDULE') + 1)
            if schedule > nums[-1]:
                synthetic = [dict(path=['pre'], a=front, context=[])]
                synthetic.extend(dict(path=[f'sec:{j}'], a=i) for j, i in enumerate(nums[half:], 1))
                synthetic.append(dict(path=['sch:1'], a=schedule))
                result = _bn_regulations(lines, synthetic)
                if result is not synthetic:
                    return result
        return chunks
    if (len(chunks) < 4 or chunks[0]['path'] != ['pre'] or chunks[-1]['path'] != ['sch:1']
            or any(c.get('col') or c.get('join') for c in chunks)):
        return chunks
    if t.count(toc) != 1:
        return chunks
    p = t.index(toc)
    if p < front + 3 or p >= chunks[1]['a'] - 5:
        return chunks
    heads = t[p-3:p]
    second = [i for i in range(p + 2, chunks[1]['a'] - 3)
              if t[i:i+3] == heads and t[i+3].startswith('In exercise of the power')]
    if len(second) != 1 or t[second[0]-2] != 'SCHEDULE' or t[chunks[-1]['a']] != 'SCHEDULE':
        return chunks
    q = second[0]
    starts = {front: ('pre', None), p: ('note:contents', None), q: ('pre', None)}
    pos = p + 2
    for j, c in enumerate(chunks[1:-1], 1):
        a = c['a']
        if (pos >= q - 2 or c['path'] != [f'sec:{j}'] or t[a] != f'{j}.' or
                t[pos:pos+2] != [t[a], t[a-1]] or not t[a-1]):
            return chunks
        starts[a-1] = (c['path'][0], t[a])
        pos += 2
        if t[pos] == '.':
            pos += 1
    if pos != q - 2:
        return chunks
    ann = chunks[-1]['a']
    starts[ann] = ('sch:1', t[ann])
    dates = {s for s in t[front:p] if re.fullmatch(r'\d+(?:st|nd|rd|th)\. [A-Z]+, \d{4}', s)}
    for i in range(chunks[1]['a'] + 1, len(t)):
        if i > ann and t[i].startswith('Made this '):
            starts[i] = ('furn:signature', None)
            break
        if t[i] in dates and i + 1 < len(t) and t[i+1] and i not in starts:
            starts[i] = ('furn:page', None)
            starts.setdefault(i+1, (None, None))
    pieces = _page_series(chunks[0], starts, len(t))
    for piece in pieces:
        if piece['a'] > ann and piece['join']:
            piece.update(join=False, resume_annex=True, path=['sch:1'])
    return pieces



_BY_APPROVED = re.compile(r'^(?:УТВЕРЖДЕНО|ЗАЦВЕРДЖАНА|УТВЕРЖДАЮ)\b')
_BY_CHAPTER = re.compile(r'^((?:ГЛАВА|РАЗДЕЛ) ([1-9]\d{0,2}|[IVXL]+))\.?(?:\s|$)')
_BY_POINT = re.compile(r'(?<!\S)([1-9]\d{0,2})\.\s+(?=[А-ЯЁІЎ])')
_BY_ORDER = re.compile(r'(?:ПОСТАНОВЛЯ[ЕЮ]Т|ПАСТАНАЎЛЯЕ|п о с т а н о в л я ю)\s*:$')
_BY_FORM = re.compile(r'^((?:Приложение|Дадатак)(?: [1-9]\d*)?)(?:$| (?:к|да)\b)')


def _by_quotations(lines, ix):
    # Replacements may contain their own numbered points and attachments.
    # Exclude only completed quotations; a stray glyph cannot suppress all
    # the remaining displays. Offsets are in the original (untrimmed) line.
    spans = {}
    start = None
    for k, i in enumerate(ix):
        for mark in re.finditer('[«»"]', lines[i]):
            if start is None:
                # Ordinary quoted names and OCR inch marks do not begin a
                # replacement. Require a colon introducing the quoted text.
                prefix = lines[i][:mark.start()].rstrip()
                if mark[0] != '»' and (prefix or (lines[ix[k-1]].rstrip() if k else '')).endswith(':'):
                    start = k, mark.start(), '»' if mark[0] == '«' else '"'
            elif mark[0] == start[2]:
                a, offset, _ = start
                for b in range(a, k + 1):
                    spans.setdefault(ix[b], []).append((offset if b == a else 0,
                                                       mark.end() if b == k else len(lines[ix[b]])))
                start = None
    return spans


def _by_points(lines, ix, starts, quotes, scope='', presidential=False):
    # A point can start on the same line as the enactment or after a
    # sentence. Neither a decimal subpoint nor a list of references is a
    # new provision. Numbering crosses chapters but not approvals.
    last = 0
    prev = ''
    for i in ix:
        for m in _BY_POINT.finditer(lines[i]):
            if any(a <= m.start() < b for a, b in quotes.get(i, ())):
                continue
            n = int(m[1])
            before = lines[i][:m.start()].rstrip()
            if not last:
                if n != 1 or not (scope and not before or _BY_ORDER.search(before or prev)
                                  or presidential and not before):
                    continue
            elif before:
                if n != last + 1 or not before.endswith(('.', '!', '?')):
                    continue
            elif not last < n <= last + 3:
                continue
            last = n
            path = ([scope] if scope else []) + ['pt:' + m[1]]
            starts[i, m.start() if before else 0] = path, m[1] + '.'
        prev = lines[i].strip()
    return last


def _belarus(lines, chunks):
    """Resolution followed by one or more separately approved instruments."""
    if len(chunks) != 1 or chunks[0]['path'] != ['text']:
        return chunks
    c = chunks[0]
    t = [s.strip() for s in lines]
    ix = [i for i in range(c['a'], c['b']) if t[i]]
    if not ix or not re.match(r'^(?:ПОСТАНОВЛЕНИЕ|ПАСТАНОВА|УКАЗ|ДЕКРЕТ)\b', t[ix[0]]):
        return chunks
    quotes = _by_quotations(lines, ix)
    outside = {i for i in ix if not any(a == 0 for a, _ in quotes.get(i, ()))}
    apps = [k for k, i in enumerate(ix) if i in outside and _BY_APPROVED.match(t[i])]
    if not apps or not apps[0]:
        return chunks
    starts = {(c['a'], 0): (['pre'], None)}
    end = apps[0]
    for k in range(1, end):
        if ix[k] in outside and (m := _BY_FORM.match(t[ix[k]])):
            end = min(end, k)
            starts[ix[k], 0] = ['ann:form'], m[1]
    if not _by_points(lines, ix[:end], starts, quotes, presidential=t[ix[0]].startswith('УКАЗ ')):
        return chunks
    structured = False
    for j, (a, b) in enumerate(zip(apps, apps[1:] + [len(ix)]), 1):
        scope = 'approved:' + str(j)
        starts[ix[a], 0] = ['ann:' + str(j)], None
        stop = b
        for k in range(a + 1, b):
            m = _BY_FORM.match(t[ix[k]])
            if m and ix[k] in outside:
                stop = min(stop, k)
                starts[ix[k], 0] = ['ann:form', scope], m[1]
        chapters = [(k, m) for k in range(a + 1, stop)
                    if ix[k] in outside and (m := _BY_CHAPTER.match(t[ix[k]]))]
        if not chapters or chapters[0][0] > a + 6 or chapters[0][1][2] not in ('1', 'I'):
            continue
        structured = True
        _by_points(lines, ix[chapters[0][0]:stop], starts, quotes, scope)
        for h, (k, m) in enumerate(chapters):
            starts[ix[k], 0] = ['heading:chapter', scope], m[1]
            end = chapters[h + 1][0] if h + 1 < len(chapters) else stop
            k += 1
            while k < end and t[ix[k]].isupper() and (ix[k], 0) not in starts:
                k += 1
            if k < end and (ix[k], 0) not in starts:
                starts[ix[k], 0] = [scope, 'intro:' + str(h + 1)], None
    if not structured:
        return chunks
    out = []
    marks = sorted(starts) + [(c['b'], 0)]
    for pos, (b, col) in zip(marks, marks[1:]):
        path, label = starts[pos]
        out.append(dict(c, a=pos[0], col=pos[1], b=b + bool(col), path=path, label_raw=label))
    return out


def _session_act(lines, chunks):
    """Statutes at Large: displays and further enactments without section
    numbers. Require the printed title/date and matching dated approval.
    Earlier volumes sometimes print a marginal note twice (also embedded
    in the line it describes). Neither occurrence may be stripped.
    """
    if len(chunks) != 1 or chunks[0]['path'] != ['text']:
        return chunks
    c = chunks[0]
    t = [s.strip() for s in lines]
    ix = [i for i in range(c['a'], c['b']) if t[i]]
    if len(ix) < 5 or t[ix[0]].lower() not in ('## an act', '## joint resolution'):
        return chunks
    date = re.fullmatch(r'[A-Z][a-z]{2,9}\.? \d{1,2}, (\d{4})\.?', t[ix[2]])
    # Some editions append legislative history to the approved act.
    # A two-chamber override instead records passage after the text.
    history = next((i for i in ix[4:] if t[i].startswith('## LEGISLATIVE HISTORY')), None)
    if (t[ix[-1]].startswith('[Note by the Department of State')
            and t[ix[-1]].endswith('without his approval.]')):
        history = ix[-1]
    if history:
        ix = [i for i in ix if i < history]
    override = next((i for i in ix[-16:] if t[i].startswith('## IN THE HOUSE OF REPRESENTATIVES,')), None)
    if override and any(t[i].startswith('## IN THE SENATE OF THE UNITED STATES') for i in ix if i > override) and (
            sum(t[i].startswith('That the said bill pass, two-thirds') for i in ix if i > override) == 2):
        ix = [i for i in ix if i <= override]
    else:
        override = None
    end = re.fullmatch(r'Approved,? [A-Z][a-z]+ \d{1,2}, (\d{4})\.', t[ix[-1]])
    if history and t[history].startswith('[Note by'):
        end = re.fullmatch(r'Received by the President, [A-Z][a-z]+ \d+, (\d{4})\.', t[ix[-1]])
    if not date or (not override and (not end or date[1] != end[1])):
        return chunks
    starts = {ix[0]: ('heading:title', None), ix[2]: ('note:register', None),
              ix[-1]: ('furn:signature', None)}
    if history:
        starts[history] = ('note:history', None)
    if override:
        starts[override] = ('note:passage', None)
    active = note = annex = False
    body = pre = col = None
    for k, i in enumerate(ix[3:-1], 3):
        s = t[i]
        if s.startswith('## '):
            annex = bool(re.fullmatch(r'## SCHEDULE(?: [IVXLCDM0-9]+)?\.?', s))
            starts[i] = (('ann:' if annex else 'heading:') + str(i), None)
            active = note = False
            continue
        if re.match(r'(?:Be it (?:enacted|resolved)|Resolved,?) by the Senate and House of Representatives', s):
            if pre is not None or body is not None:
                return chunks
            pre = i
            m = re.search(r'assembled,?\s+(That\b)', lines[i])
            if not m:
                starts[i] = ('pre', None)
                note = False
                continue
            col = m.start(1)
        enact = i == pre or re.match(r'(?:That\b|(?:And be|Be) it further enacted\b)', s)
        if not enact:
            if annex:
                continue
            if k <= 4 and not body and not pre and s.startswith('[') and s.endswith(']'):
                continue
            # Where labels survive, leave the printed series to the
            # numbered reader. Section n *of* another Act is not a label.
            if re.match(r'(?i)(?:sec\.|section)\s*\d+\.', s):
                return chunks
            marginal = len(s) <= 130 and (
                re.fullmatch(r'(?:\d+[A-Z]? (?:U\.? ?S\.? ?C\.?|Stat\.)|Vol\. [IVX\d]+,|'
                             r'Act of [A-Z][a-z]+ \d+,|Section \d+ Act of ).+\.', s)
                or (body is not None and len(s) > 6 and s in t[body])
                or (len(s) < 100 and s.endswith('.')
                    and (body is None or re.match(r'District of ', s))
                    and not re.search(r'(?i)\b(?:shall|may|must|is|are|has|have|was|were)\b', s)
                    and any(re.match(r'(?:Be it enacted|That\b|And be it further enacted|'
                                     r'by (?:striking|adding|inserting)\b)', t[j])
                            for j in ix[k + 1:k + 5])))
            if marginal:
                if not note:
                    starts[i] = ('note:' + str(i), None)
                note = True
                continue
            # Parallel amendments without a display each begin their own
            # direction, not a continuation after a marginal citation.
            if re.match(r'Section \d', s) and re.search(
                    r'\b(?:is|are) (?:further )?(?:amended|repealed|redesignated)\b', s):
                enact = True
        if active and not enact:
            if note:
                starts[i] = (None, None)
        else:
            starts[i] = ('enact:' + str(i), None)
        active, note, annex = True, False, False
        body = i
    if body is None:
        return chunks
    out = []
    for part in _page_series(c, starts, c['b']):
        if col and part['a'] == pre:
            out.append(dict(part, path=['pre'], b=pre + 1))
            part = dict(part, col=col)
        out.append(part)
    return out


def _seberang_perai(lines, chunks):
    """By-laws with repeated rule numbers. Older marginalia follow the
    number, newer titles (sometimes preceded by a Part) precede the mark.
    """
    if not chunks or any(len(c['path']) != 1 or c.get('context') or c.get('col') or
                         c.get('end_col') or not re.fullmatch(r'pre|rule:\d+', c['path'][0])
                         for c in chunks):
        return chunks
    t = [s.strip() for s in lines]
    starts = {c['a']: (c['path'][0], c.get('label_raw')) for c in chunks}
    marks = [i for i, (p, _) in starts.items() if p.startswith('rule:')]
    if not marks or any(i+3 >= len(t) or t[i] != '## Rule ' + t[i+2] or
                        not re.fullmatch(r'\d+\.', t[i+2]) for i in marks):
        return chunks
    marginal = re.match(r'Nama(?:,|$)', t[marks[0]+3])
    for i, end in zip(marks, marks[1:] + [len(t)]):
        if marginal:
            j = i+3
            k = next((n for n in range(j, end) if not t[n]), end)
            if (1 <= k-j <= 7 and t[j][0].isupper() and
                    all(len(line) <= 20 and len(line.split()) <= 3 for line in t[j:k])):
                body = next((n for n in range(k, end) if t[n]), None)
                if body is not None:
                    starts[j] = ('heading:title', None)
                    starts[body] = (None, None)
            continue
        k = i
        while k and not t[k-1]:
            k -= 1
        j = k
        while j and t[j-1]:
            j -= 1
        title = ' '.join(t[j:k])
        if (j > min(starts) and 1 <= k-j <= 2 and title[0].isupper() and
                len(title) <= 130 and not re.search(r'[:;\d“”]|\b(?:ini|adalah|(?<!yang )boleh)\b', title)):
            starts[j] = ('heading:title', None)
            part = next((n for n in range(j-1, max(j-9, -1), -1)
                         if re.fullmatch(r'Bahagian [IVX]+', t[n])), None)
            if part is not None and all(not v or v.isupper() for v in t[part+1:j]):
                starts[part] = ('heading:part', t[part])

    for i in range(marks[-1]+4, len(t)):
        if re.match(r'(?:Bertarikh|Diperbuat|Dibuat|Disahkan) pada \d{1,2}(?:hb)? [A-Za-z]+', t[i]):
            starts[i] = ('furn:signature', None)
            break
        for number, word in enumerate(('Pertama', 'Kedua', 'Ketiga'), 1):
            if t[i] == 'Jadual ' + word:
                starts[i] = (f'ann:{number}', t[i])
    return _page_series(chunks[0], starts, len(lines))


def _radom(lines, chunks):
    """Council signature followed by annexes, including inserted 1a, 1b..."""
    if not chunks or not chunks[-1]['path'][-1].startswith('par:'):
        return chunks
    c = chunks[-1]
    t = [s.strip() for s in lines]
    ix = [i for i in range(c['a'], len(t)) if t[i]]
    chair = next((i for i, j in zip(ix, ix[1:]) if re.fullmatch(
        r'(?:Wicep|P)rzewodnicząc[ay] Rady', t[i]) and t[j] == 'Miejskiej w Radomiu'), None)
    if chair is None:
        return chunks
    cuts = {c['a']: (c['path'][-1], c.get('label_raw')), chair: ('furn:signature', None)}
    for i, j in zip(ix, ix[1:]):
        if i <= chair or t[j] != 'Rady Miejskiej w Radomiu':
            continue
        annex = re.fullmatch(r'(Załącznik(?: nr (\d+[a-z]?))?) do uchwały nr \S+', t[i])
        if annex:
            cuts[i] = ('ann:' + (annex[2] or 'sole'), annex[1])
    return chunks[:-1] + _page_series(c, cuts, len(lines))


_HR_UNITS = ('s:hr-istria', 's:hr-osijek-baranja')
_HR_MARK = re.compile(r'## Članak\.?\s*\d+\.?\s*(?:[a-z]\.?)?')
_HR_INSERTED = re.compile(r'## Članak\.?\s*(\d+)\.?\s*([a-z])\.?')
_HR_ROMAN = re.compile(r'[IVXLC]+\.\s*(?:[-–]\s*)?[A-ZČĆŽŠĐ]|[IVXLC]+\s+[A-ZČĆŽŠĐ]{2,}(?=[ A-ZČĆŽŠĐ,-]*$)')
_HR_NUMCAP = re.compile(r'\d{1,2}\.\s+[A-ZČĆŽŠĐ][a-zčćžšđ]')
_HR_DIV = re.compile(r'(?:POGLAVLJE|GLAVA|DIO|ODJELJAK|ODSJEK)(?:\s|$)')
_HR_PAGE = re.compile(r'Broj \d+/\d+\.?\s+SLU[ŽŢ]BENE NOVINE ISTARSKE [ŽŢ]UPANIJE\s+Stranica \d+'
                      r'|Stranica \d+\s+SLU[ŽŢ]BENE NOVINE ISTARSKE [ŽŢ]UPANIJE\s+Broj \d+/\d+\.?')
_HR_REGISTRY = re.compile(r'(?:KLASA|Klasa|URBROJ|Urbroj|UR\.? ?BROJ|PROT|Broj|BROJ)(?:\s*/\s*[A-Z][A-Za-z.]*)?'
                          r'\s*:\s*[0-9][0-9A-Z./\-– ]*')
_HR_NOTE = re.compile(r'(?:Obrazloženje|OBRAZLOŽENJE|O b r a z l o ž e n j e)\s*:?'
                      r'|(?:UPUTA O PRAVNOM LIJEKU|Uputa o pravnom lijeku)\b.*')
_HR_DATED = re.compile(r'[A-ZČĆŽŠĐ][a-zčćžšđ]+(?: [A-ZČĆŽŠĐa-zčćžšđ]+)?,\s*(?:dana\s+)?\d{1,2}\.\s*'
                       r'(?:[a-zčćžšđ]+|\d{1,2}\.)\s*\d{4}\.?(?:\s*godine\.?)?')
_HR_SEAT = re.compile(r'REPUBLIKA HRVATSKA|[A-ZČĆŽŠĐ -]*ŽUPANIJ[AEI](?: [A-ZČĆŽŠĐ -]+)?'
                      r'|ŽUPANIJSKA SKUPŠTINA.*|SKUPŠTINA [A-ZČĆŽŠĐ -]+')


def _hr_upper(s):
    letters = [ch for ch in s if ch.isalpha()]
    return len(letters) >= 4 and sum(ch.isupper() for ch in letters) >= 0.8 * len(letters)


def _hr_heading(block, first):
    """A division heading set on its own lines before an article mark (a Roman heading may run
    over up to five upper-case lines and carry a one-line caption beneath it)."""
    if len(block) > 5 or any(len(s.split()) > 15 for s in block) or block[-1][-1] in ',;:':
        return False
    if _HR_DIV.match(block[0]):
        return len(block) <= 3
    if _HR_ROMAN.match(block[0]):
        if block[-1][-1] == '.':
            return False
        if _hr_upper(block[0]) and all(_hr_upper(s) or (k == len(block) - 1 and _hr_caption(s))
                                       for k, s in enumerate(block)):
            return True
        return len(block) <= 3 and len(' '.join(block).split()) <= 8
    if len(block) > 3:
        return False
    return not first and block[-1][-1] != '.' and all(_hr_upper(s) for s in block)


def _hr_caption(s):
    """A one-line caption: '1. Općenito', 'Pravila planiranja nabave'."""
    words = s.split()
    return (1 <= len(words) <= 16 and (s[-1].isalpha() or s[-1] == ')')
            and re.match(r'(?:\d{1,2}\.\s+)?[A-ZČĆŽŠĐ]', s) is not None and not s.startswith(('-', '–', '•')))


def _hr_above(t, s, top):
    """The line above a caption closes a sentence or is a division heading."""
    p = s - 1
    while p > top and not t[p]:
        p -= 1
    if p <= top:
        return False
    x = t[p]
    return x.endswith('.') or bool((_HR_ROMAN.match(x) or _HR_DIV.match(x) or _hr_upper(x)) and x[-1] not in ',;:')


def _croatia(lines, chunks):
    """Croatian county gazettes (Istria, Osijek-Baranja): the '## Članak N.' series.
    Division headings set between articles (I. OPĆE ODREDBE, POGLAVLJE II., GLAVA 1. - ...,
    upper-case captions) are headings, not the tail of the article before; an inserted article
    of a consolidated text (## Članak 70.a) follows its base article; the gazette's running page
    head is page furniture; the registry, place-and-date and signature block after the last
    article is the closing. A Roman or upper-case line is not a heading when the article above it
    already holds lines of the same shape (an enumeration inside the article).
    """
    if not chunks or any(len(c['path']) != 1 or c.get('context') or c.get('col') or c.get('end_col')
                         or c.get('join') or not re.fullmatch(r'pre|art:\d+[a-z]?|furn:[a-z]+', c['path'][0])
                         for c in chunks):
        return chunks
    t = [s.strip() for s in lines]
    # A reference such as 'članak 1. mijenja se i glasi' broken onto a heading line by the
    # conversion is the running text of the article above, not another article.
    # So is a '## Članak N.' line continued in lower case whose number repeats an article already
    # printed or still to come ('Članak 1. kojim se određuje ...' inside an amending article).
    def number(c):
        m = re.match(r'## [Čč]lanak\.?\s*(\d+)', t[c['a']])
        return int(m[1]) if m else None
    nums = [number(c) for c in chunks if c['path'][0].startswith('art:')]
    merged, seen = [], []
    for c in chunks:
        nxt = next((t[i] for i in range(c['a'] + 1, c['b']) if t[i]), '')
        n = number(c) if c['path'][0].startswith('art:') else None
        if merged and n is not None and nxt[:1].islower() and (
                t[c['a']].startswith('## članak') or (seen and n <= max(seen)) or nums.count(n) > 1):
            merged[-1] = dict(merged[-1], b=c['b'])
            nums.remove(n)
            continue
        if n is not None:
            seen.append(n)
        merged.append(c)
    chunks = merged
    arts = [c for c in chunks if c['path'][0].startswith('art:')]
    if not arts or not all(_HR_MARK.fullmatch(t[c['a']]) for c in arts):
        return chunks
    end = max(c['b'] for c in chunks)
    starts = {c['a']: (c['path'][0], c.get('label_raw')) for c in chunks}
    owner = {}
    for c in chunks:
        for i in range(c['a'], c['b']):
            owner[i] = c
    # Inserted articles directly under their base article.
    for c in arts:
        m = _HR_INSERTED.fullmatch(t[c['a']])
        if m and m[2] and c['path'][0] == 'art:' + m[1]:
            starts[c['a']] = ('art:' + m[1] + m[2], t[c['a']][3:].strip())
    for c in arts:
        n = c['path'][0][4:]
        if not n.isdecimal():
            continue
        for i in range(c['a'] + 1, c['b']):
            m = _HR_INSERTED.fullmatch(t[i])
            if m and m[1] == n:
                starts[i] = ('art:' + n + m[2], t[i][3:].strip())
    marks = sorted(i for i, (p, _) in starts.items() if p.startswith('art:'))
    # Headings above each mark, walking up: division headings, then captions under them.
    for k, mark in enumerate(marks):
        j = mark - 1
        while True:
            while j >= 0 and not t[j]:
                j -= 1
            if j < 0 or j in starts or j not in owner:
                break
            c = owner[j]
            s = j
            while s - 1 > c['a'] and t[s - 1] and s - 1 not in starts:
                s -= 1
            sep = s - 1 > c['a'] and not t[s - 1]
            block = t[s:j + 1]
            if sep and _hr_heading(block, k == 0):
                kind = 'div'
            elif (j - 1 > c['a'] and (_HR_ROMAN.match(t[j]) or _HR_DIV.match(t[j])) and _hr_upper(t[j])
                  and _hr_heading([t[j]], k == 0)):
                s, block, kind = j, [t[j]], 'div'
            elif sep and s == j and _hr_caption(t[j]) and _hr_above(t, s, c['a']):
                kind = 'caption'
            elif (s < j and t[j - 1].endswith('.') and _hr_caption(t[j]) and ',' not in t[j]
                  and len(t[j].split()) <= 10 and ' se ' not in f' {t[j]} ' and not _HR_NUMCAP.match(t[j])):
                s, block, kind = j, [t[j]], 'caption'
            elif (s < j and _HR_NUMCAP.match(t[j]) and len(t[j].split()) <= 8 and t[j][-1].isalpha()
                  and ',' not in t[j] and not _HR_NUMCAP.match(t[j - 1]) and not any(
                      _HR_NUMCAP.match(x) and x[-1] not in '.;:,' for x in t[c['a'] + 1:j])):
                s, block, kind = j, [t[j]], 'caption'
            elif (sep and j - s == 1 and re.match(r'[A-ZČĆŽŠĐ]', block[0]) and not _HR_NUMCAP.match(block[0])
                  and len(' '.join(block).split()) <= 24 and block[-1][-1].isalpha()
                  and not any(x[-1] in '.;:' for x in block) and ' se ' not in f' {block[0]} '
                  and _hr_above(t, s, c['a'])):
                kind = 'caption'
            elif (sep and j - s <= 1 and _HR_NUMCAP.match(t[s]) and len(' '.join(block).split()) <= 16
                  and block[-1][-1].isalpha() and not any(
                      _HR_NUMCAP.match(x) and x[-1] not in '.;:,' for x in t[c['a'] + 1:s])):
                kind = 'caption'
            else:
                break
            body = [x for x in t[c['a'] + 1:s] if x]
            if kind == 'div' and _HR_ROMAN.match(block[0]) and any(
                    _HR_ROMAN.match(x) and (_hr_upper(x) or not _hr_upper(block[0])) for x in body):
                break
            if (kind == 'div' and not _HR_ROMAN.match(block[0]) and not _HR_DIV.match(block[0])
                    and any(_hr_upper(x) and len(x.split()) <= 15 for x in body)):
                break
            starts[s] = ('heading:title', None)
            j = s - 1
    # Running page heads inside the text.
    resumes = []
    for i in range(min(starts), end):
        if _HR_PAGE.fullmatch(t[i]) and i not in starts:
            starts[i] = ('furn:page', None)
            nxt = next((x for x in range(i + 1, end) if t[x]), None)
            if nxt is not None:
                resumes.append(nxt)
    # The closing after the last article; a statement of reasons or a remedy instruction set
    # after it is a note, and the closing is looked for outside them.
    last = marks[-1]
    notes = [i for i in range(last + 1, end) if i not in starts and _HR_NOTE.fullmatch(t[i])]
    for i in notes:
        starts[i] = ('note:explanation' if t[i][0] in 'OoO' else 'note:remedy', None)
    zones = [(last + 1, notes[0])] if notes else []
    zones.append((notes[-1] + 1 if notes else last + 1, end))
    close = next((i for a, b in zones for i in range(a, b) if i not in starts and (
        _HR_REGISTRY.fullmatch(t[i]) or _HR_DATED.fullmatch(t[i]))), None)
    if close is not None:
        s = close
        while True:
            p = s - 1
            while p > last and not t[p]:
                p -= 1
            if p <= last or p in starts or not _HR_SEAT.fullmatch(t[p]):
                break
            s = p
        starts[s] = ('furn:signature', None)
    for i in resumes:
        starts.setdefault(i, (None, None))
    return _page_series(chunks[0], starts, end)


def _montenegro(lines, chunks):
    """Municipal decisions. Keep the explicit article series; work backwards
    from each mark for its captions, skipping paired page breaks.
    """
    if not chunks or any(len(c['path']) != 1 or c.get('context') or c.get('col') or
                         c.get('end_col') or not re.fullmatch(r'pre|art:\d+|furn:closing', c['path'][0])
                         for c in chunks):
        return chunks
    t = [s.strip() for s in lines]
    starts = {c['a']: (c['path'][0], c.get('label_raw')) for c in chunks}
    arts = [a for a, (p, _) in starts.items() if p.startswith('art:')]
    if not arts or not all(re.fullmatch(r'## Član\s*\d+\.?', t[i]) for i in arts):
        return chunks
    ix = [i for i in range(min(starts), len(t)) if t[i]]
    for k, i in enumerate(ix[:-2]):
        if (i > arts[-1] and re.match(r'Broj:\s*\d+-\d+', t[i]) and
                re.match(r'(Podgorica|Bijelo Polje|Herceg Novi),\s*\d+\.', t[ix[k+1]]) and
                t[ix[k+2]].upper().startswith('SKUPŠTINA ')):
            starts[i] = ('furn:signature', None)
            for j in ix[k+3:]:
                if t[j] == 'NAPOMENA IZDAVAČA:':
                    starts[j] = ('note:publication', None)
                if j == ix[-1] and t[j].isdecimal():
                    starts[j] = ('furn:page', None)
            break

    pages, resumes = set(), []
    for k, i in enumerate(ix):
        if i > arts[0] and re.fullmatch(r'Pravni ekspert doo, Podgorica\s+\d+', t[i]):
            if k+1 < len(ix):
                if not re.fullmatch(r'Katalog propisa 20\d\d', t[ix[k+1]]):
                    continue
                pages.add(ix[k+1])
                if k+2 < len(ix):
                    resumes.append(ix[k+2])
            starts[i] = ('furn:page', None)
            pages.add(i)
    body = [i for i in ix if i not in pages]
    art_set = set(arts)
    roman = re.compile(r'[IVX]+(?:\.| -)? +[A-ZČĆŽŠĐ]')
    numbered = re.compile(r'(?:\d+\.(?:\d+\.)?|[a-zčćžšđ]\)) +[A-ZČĆŽŠĐ]')
    for k, mark in enumerate(body):
        if mark not in art_set:
            continue
        j = k - 1
        while j >= 0 and body[j] not in starts:
            s = t[body[j]]
            if not s[-1].isalpha() and not s.endswith(')'):
                break
            if s.isupper() and j and roman.match(t[body[j-1]]) and not roman.match(s):
                j -= 1
            elif s[0].islower() and not numbered.match(s):
                # Long fee captions wrap across adjacent lines.
                begin = next((x for x in range(j-1, max(j-3, -1), -1)
                              if body[j]-body[x] == j-x and t[body[x]].startswith(
                                  ('Naknada za ', 'Godišnja naknada ')) and not t[body[x]-1]), None)
                if begin is None:
                    break
                j = begin
            elif not (roman.match(s) or numbered.match(s) or s in ('Predmet', 'Opšte odredbe') or
                      (mark != arts[0] and j == k-1 and s[0].isupper() and len(s.split()) <= 20
                       and not s.startswith('Katalog propisa '))):
                break
            starts[body[j]] = ('heading:title', None)
            j -= 1
    # Numbered zone captions within an article do not renumber the act.
    for k, i in enumerate(body[:-1]):
        if arts[0] < i and re.fullmatch(r'(?:PRVA|DRUGA|TREĆA|ČETVRTA|PETA|ŠESTA) ZONA', t[i]):
            starts[i] = ('heading:title', None)
            resumes.append(body[k+1])
    for i in resumes:
        starts.setdefault(i, (None, None))
    return _page_series(chunks[0], starts, len(lines))


def _approved_changes(c, t, ix, end):
    """Only an exact second imprint corroborates this approval. Keep quoted
    replacement schedules in the changes, not siblings of the order.
    """
    s = [t[i] for i in ix]
    if (len(s) < 16 or s[:2] != ['ПРАВИТЕЛЬСТВО РОССИЙСКОЙ ФЕДЕРАЦИИ', 'ПОСТАНОВЛЕНИЕ']
            or not re.fullmatch(r'от \d+ [а-я]+ \d{4} г\. № \d+', s[2]) or s[3] != 'МОСКВА'
            or not s[4].startswith('О внесении изменений ')
            or s[5] != 'Правительство Российской Федерации постановляет:'
            or not s[6].startswith('1. Утвердить прилагаемые изменения')):
        return [c]
    events = {c['a']: ('pre', None)}
    j = 6
    while j < len(s) and s[j].startswith(f'{j-5}. '):
        events[ix[j]] = ('pt:' + str(j-5), f'{j-5}.')
        j += 1
    if (j+7 >= len(s) or s[j] != 'Председатель Правительства'
            or not s[j+1].startswith('Российской Федерации ')
            or s[j+2:j+6] != ['УТВЕРЖДЕНЫ', 'постановлением Правительства', 'Российской Федерации', s[2]]
            or s[j+6].rstrip(',') != 'ИЗМЕНЕНИЯ' or not s[j+7].startswith('которые вносятся ')):
        return [c]
    events[ix[j]] = ('furn:signature', None)
    events[ix[j+2]] = ('ann:changes', None)
    return _page_series(c, events, end)


def _nds_notice(c, title, t, ix, end):
    """Repeated notice title before a dated byline; rejoin continuations
    across the same issue's consecutive folios, including in an attachment.
    """
    s = [t[i] for i in ix]
    m = re.fullmatch(r'- Fundstelle: (Nds\. MBl\. (\d{4}) Nr\. (\d+)) \(Niedersächsisches Ministerialblatt\)', s[0])
    if not m or title[:2] != '# ' or '- Art: Bekanntmachung' not in s[1:10] or '---' not in s:
        return
    number = 'Nummer ' + m[3]
    printer = 'Herausgeber: Niedersächsische Staatskanzlei'
    if s.count(number) != 1 or s.count(printer) != 1:
        return
    front, j, last = s.index('---')+1, s.index(number), s.index(printer)
    if 'Ministerialblatt' not in s[front:j]:
        return
    for body in (j+3, j+4, j+5):
        if body >= last:
            return
        printed, _, by = ' '.join(s[j+2:body]).partition(' Bek. d. ')
        if title == '# ' + printed and re.search(r' v\. \d\d?\.\d\d?\.' + m[2] + r'\b', by):
            break
    else:
        return
    events = {c['a']: ('note:publication', None), ix[front]: ('furn:page', None),
              ix[j+1]: ('heading:title', None), ix[body]: ('sole', None), ix[last]: ('furn:printer', None)}
    if last+1 < len(s) and not s[last+1].startswith(m[1] + ' vom '):
        return
    page = 1
    annex = False
    resume = set()
    for p in range(body, len(s)):
        line = s[p]
        if re.fullmatch(r'Anlage(?: \d+)?(?: I\. .+)?', line):
            events[ix[p]] = ('ann:' + (line.split()[1] if line[6:].strip().isdigit() else 'main'), line)
            annex = True
        elif line.startswith('Nds. MBl.'):
            page += 1
            if (p <= last or p+2 >= len(s) or not line.startswith(m[1] + ' vom ')
                    or s[p+1] != f'Seite {page}' or s[p+2].startswith('Nds. MBl.')):
                return
            if p > last+1:
                events[ix[p]] = ('furn:page', None)
            events[ix[p+2]] = (None, None)
            if annex:
                resume.add(ix[p+2])
        elif re.fullmatch(r'Seite \d+', line) and not s[p-1].startswith(m[1] + ' vom '):
            return
    pieces = _page_series(c, events, end)
    for x in pieces:
        if x['a'] in resume and x['join']:
            x.update(resume_annex=True, join=False)
    return pieces


def _bulletin_single(lines, chunks, unit):
    """Small forms with their own title and closing formula, not the
    numbered acts elsewhere in the same gazette. Require both anchors.
    """
    if not chunks or chunks[0]['path'] != ['text']:
        return chunks
    if len(chunks) != 1 and not (
            unit == '2:hu-kozlony' and len(chunks) == 2
            and chunks[1]['path'] == [FURN + ':signature']):
        return chunks
    c = chunks[0]
    a, end = c['a'], min(chunks[-1]['b'], len(lines))
    t = [line.strip() for line in lines]
    ix = [i for i in range(a, end) if t[i]]
    if len(ix) < 6:
        return chunks
    last = ix[-1]
    if unit == 'n:ru':
        return _approved_changes(c, t, ix, end)
    if unit == 's:de-laender':
        notice = _nds_notice(c, lines[0].strip(), t, ix, end)
        if notice:
            return notice
    if unit == 'n:iq' and 'رئاسة الجمهورية' in t[a:a+4]:
        tails = [i for i in ix if t[i].startswith('كتب في بغداد')]
        if len(tails) != 1:
            return chunks
        date = tails[0]
        if date <= a+1 or 'رئيس الجمهورية' not in t[date:date+6]:
            return chunks
        first = date - int('وقعنا على هذه الوثيقة' in t[date-1])
        starts = {a: ('sole', None), first: (FURN + ':signature', None)}
        for i in ix:
            if i > date and t[i].startswith('*نشر القانون'):
                starts[i] = ('note:publication', None)
        return _page_series(c, starts, end)
    if (unit == '2:hu-kozlony' and t[a].startswith('Az Alkotmánybíróság ')
            and t[last].startswith('Alkotmánybírósági ügyszám:')):
        dec = [j for j, i in enumerate(ix) if t[i] == 'határozatot:']
        reasons = [j for j, i in enumerate(ix) if t[i] == 'Indokolás']
        dates = [i for i in ix if re.fullmatch(r'Budapest, \d{4}\. (?:'
                 + _furniture._MONTHS['hu'] + r') \d{1,2}\.', t[i])]
        if len(dec) == len(reasons) == len(dates) == 1:
            d, r, date = dec[0], reasons[0], dates[0]
            if (d+1 < r < len(ix)-1 and ix[r+1] < date < last
                    and any('s. k.' in t[i] for i in ix if date < i < last)):
                return _page_series(c, {a: ('pre', None), ix[d+1]: ('decision', None),
                                    ix[r]: ('heading:reasons', None), ix[r+1]: ('reasons', None),
                                    date: (FURN + ':signature', None), last: ('note:register', None)}, end)
    if (unit == 's:de-laender' and t[a].startswith('- Fundstelle: Nds. MBl.')
            and '- Art: Bekanntmachung' in t[a:a+12] and t[last].startswith('Herausgeber:')):
        anchor = [j for j, i in enumerate(ix) if re.fullmatch(r'Nummer \d+', t[i])]
        if len(anchor) != 1:
            return chunks
        j = anchor[0]
        if not (j+3 < len(ix)-1 <= j+6 and '---' in t[a:ix[j]]):
            return chunks
        front = t.index('---', a, ix[j])+1
        if 'Ministerialblatt' not in t[front:ix[j]]:
            return chunks
        for body in (j+3, j+4):
            if body >= len(ix)-1 or not t[ix[body]].startswith(('Gemäß ', 'Mit Schreiben vom ')):
                continue
            title = ' '.join(t[i] for i in ix[j+2:body]).partition(' Bek. d. ')[0]
            if lines[0].strip() == '# ' + title:
                return _page_series(c, {a: ('note:publication', None), front: (FURN + ':page', None),
                                    ix[j+1]: ('heading:title', None), ix[body]: ('sole', None),
                                    last: (FURN + ':printer', None)}, end)
    return chunks


_GR_OLD = re.compile(r'ΕΦΗΜΕΡΙ(?:Σ|[∆Δ]Α) [ΤT]ΗΣ ΚΥΒΕΡΝΗΣΕΩΣ \(ΤΕΥΧΟΣ ΠΡΩΤΟΝ?\)')
_GR_NEW = re.compile(r'ΕΦΗΜΕΡΙ[∆Δ]Α [ΤT]ΗΣ ΚΥΒΕΡΝΗΣΕΩΣ')
_GR_ISSUE = re.compile(r'Τεύχος [AΑ]’ \d+/\d{2}\.\d{2}\.\d{4}')
_GR_FOLIO = re.compile('[0-9]{1,6}')


def _gr_headers(t, a, b):
    # Both the masthead and the folio are required. On recto and verso
    # the folio can be on opposite sides of the same running text.
    for i in range(a, b):
        s = t[i]
        # A final page carries a price list or directory of sales offices.
        # The printer alone can also be mentioned in the body of an act.
        if (b == len(t) and b-240 <= i < b-2 and s.startswith('ΕΘ') and
                s.replace(' ', '') == 'ΕΘΝΙΚΟΤΥΠΟΓΡΑΦΕΙΟ' and t[i+1] == 'ΕΦΗΜΕΡΙΣ ΤΗΣ ΚΥΒΕΡΝΗΣΕΩΣ' and
                (t[i+2] in ('ΤΙΜΗ ΠΩΛΗΣΗΣ ΦΥΛΛΩΝ ΕΦΗΜΕΡΙΔΟΣ ΤΗΣ ΚΥΒΕΡΝΗΣΕΩΣ',
                            'ΠΕΡΙΦΕΡΕΙΑΚΑ ΓΡΑΦΕΙΑ ΠΩΛΗΣΗΣ Φ.Ε.Κ.') or
                 (i+3 < b and t[i+3] == 'Σε έντυπη μορφή:'))):
            yield i, b
            return
        if s.startswith('ΕΦΗΜΕΡΙ'):
            if _GR_OLD.fullmatch(s):
                if a < i and _GR_FOLIO.fullmatch(t[i-1]):
                    yield i-1, i+1
                elif i+1 < b and _GR_FOLIO.fullmatch(t[i+1]):
                    yield i, i+2
            elif _GR_NEW.fullmatch(s):
                j = i + 1
                if j < b and t[j] in ('E', 'Ε'):
                    j += 1
                if j+1 < b:
                    x, y = t[j:j+2]
                    if ((_GR_FOLIO.fullmatch(x) and _GR_ISSUE.fullmatch(y)) or
                            (_GR_ISSUE.fullmatch(x) and _GR_FOLIO.fullmatch(y))):
                        yield i, j+2
        elif s == 'Digitally signed by' and i > a and _GR_FOLIO.fullmatch(t[i-1]):
            # An overlay may sit mid-article, including the whole front-page imprint.
            end = next((j for j in range(i+1, min(b, i+13)) if t[j] == 'Verified'), None)
            if (not end or t[end-1] != 'Signature Not' or 'Reason: Signed PDF' not in t[i:end]
                    or not any(v.startswith('Date: ') for v in t[i:end])):
                continue
            x = i-1
            if (i-8 >= a and re.fullmatch('ΕΦΗΜΕΡΙ[∆Δ]Α', t[i-8])
                    and t[i-7] == 'ΤΗΣ ΚΥΒΕΡΝΗΣΕΩΣ' and re.fullmatch('ΤΗΣ ΕΛΛΗΝΙΚΗΣ [∆Δ]ΗΜΟΚΡΑΤΙΑΣ', t[i-6])
                    and re.fullmatch('ΤΕΥΧΟΣ +ΠΡΩΤΟ', t[i-3]) and re.fullmatch(r'Αρ\. Φύλλου \d+', t[i-2])):
                x = i-8
            yield x, end+1


def _gr_pages(lines, chunks):
    t = [s.strip() for s in lines]
    out = []
    for c in chunks:
        path = c['path'][0]
        if not (path in ('pre', 'text') or path.startswith(('art:', 'sec:'))) or c.get('end_col') is not None:
            out.append(c)
            continue
        a, b = c['a'], c['b']
        pages = []
        for i, j in _gr_headers(t, a, min(b, len(t))):
            if pages and not any(t[pages[-1][1]:i]):
                pages[-1] = (pages[-1][0], max(pages[-1][1], j))
            else:
                pages.append((i, j))
        part = c
        for i, j in pages:
            if not any(t[part['a']:i]):
                continue
            out.append(dict(part, b=i))
            out.append(dict(_furn('page', i, j), context=c['context']))
            if path == 'pre':
                part = dict(c, a=j, col=0)
            else:
                part = dict(c, path=['continue'], label_raw=None, a=j, col=0, join=True)
            # The first segment already opened the marked part and chapter.
            # Repeating those marks changes parent and prevents a page join.
            part.pop('division_marks', None)
        if part is c or any(t[part['a']:b]):
            out.append(part)
    return out


def mb_versos(lines, seps, chunks):
    """A numbered empty page at EOF or before a bilingual chapter title."""
    out = []
    for c in chunks:
        path = c['path'][0]
        if ((path not in ('pre', 'text') and not path.startswith('sec:')) or
                c.get('end_col') is not None or c.get('join')):
            out.append(c)
            continue
        for i in range(c['a']+1, min(c['b']-2, len(lines)-4)):
            if (not lines[i].startswith(' ' * 20) or
                    not re.fullmatch(r' +[0-9]{1,4} *', lines[i]) or
                    seps[i:i+4] != ['\n', '\f', '\n', '\f'] or lines[i+1] or lines[i+3] or
                    lines[i+2] != str(int(lines[i])+1)):
                continue
            j = i+4
            if any(s.strip() for s in lines[j:]):
                if not re.fullmatch(r'CHAPTER +([0-9]+) +CHAPITRE +\1', lines[j].strip()):
                    continue
                # Before a new title there should not be a section to resume.
                if path.startswith('sec:'):
                    continue
            out.append(dict(c, b=i))
            out.append(dict(_furn('page', i, min(j, c['b'])), context=c['context']))
            if any(s.strip() for s in lines[j:c['b']]):
                out.append(dict(c, a=j, col=0))
            break
        else:
            out.append(c)
    return out


# Some print runs have no article label at all. Read complete mastheads,
# decisions and closing matter only at physical line boundaries, before keys.
_TR_ISSUE = re.compile(r'\d{1,2} \w+ \d{4} [A-ZÇĞİÖŞÜ]+ Resm[iî] Gazete Sayı *: *\d{4,6}(?: \(\d*\.? ?Mükerrer\))?')
_TR_CABINET = re.compile(r'(?:BAKANLAR KURULU KARARI|MİLLETLERARASI ANDLAŞMA) Karar Sayısı *: *\d{4}/\d+')
_TR_TITLE = re.compile(
    r'(?:(?:TEBLİĞ|KURUL KARARI) )?[^:]{2,126}(?:lığından|liğinden|lığı’ndan|liği’nden) *: '
    r'(?:[^:]{1,150} (?:KARARI|Kararı|Karar)|KARAR|[^:]{1,150} \(SIRA *NO *: *\d+\))'
    r'|Türkiye Büyük Millet Meclisi [^:]{1,126} Dair Karar', re.I)
_TR_METADATA = re.compile(r'(?:(?:Karar |Kurul Toplantı )?Tarih[iİ]?|(?:Karar |Kurul Toplantı )(?:Sayısı|No|Numarası))'
                          r' *[.:] *[0-9][\w/.-]*', re.I)
_TR_LINK = re.compile(r'(?:(?:Ek(?:i|ler|leri)?|Harita|Kroki ve Koordinat listesi|Liste|Devamı) için tıklayın(?:ız)?\.?|Kararın eki liste)', re.I)
_TR_EXHIBIT = re.compile(r'\d{1,2}/\d{1,2}/\d{4} TARİHLİ VE \d{4}/\d+ SAYILI KARARNAMENİN EKİ(?: LİSTE)?')
_TR_HISTORY = re.compile(
    r'(?:Yönetmeliğin|Tebliğin) Yayımlandığı Resm[iî] Gazete[’\']nin Tarihi Sayısı \d{1,2}/\d{1,2}/\d{4} \d{4,6}'
    r'(?: (?:Yönetmelikte|Tebliğde) Değişiklik Yapan (?:Yönetmeliğin|Tebliğin|Yönetmeliklerin|Tebliğlerin) '
    r'Yayımlandığı Resm[iî] Gazete[’\']nin Tarihi Sayısı(?: (?:\d+ *- *)?\d{1,2}/\d{1,2}/\d{4} \d{4,6})+)?')


def _tr_print(t, ix, single):
    def after(i, width, pattern):
        return next((j for j in range(i + 1, min(i + width, len(t) - 1) + 1)
                     if pattern.fullmatch(' '.join(t[i:j]))), i)

    if len(t) < 2:
        return {}
    end = len(t)
    starts = {}
    if _TR_LINK.fullmatch(t[-1]):
        end -= 1
        starts[ix[end]] = ('note:link', None)
    for i in range(end - 1, max(end - 480, 0), -1):
        if t[i - 1].endswith('yürütür.') and _TR_HISTORY.fullmatch(' '.join(t[i:end])):
            starts[ix[i]] = ('note:publication', None)
            end = i
            break
    if not single:
        return starts
    a = after(0, 6, _TR_ISSUE)
    if a:
        starts[ix[0]] = ('furn:masthead', None)
    b = after(a, 7, _TR_CABINET)
    if b > a:
        for i in range(b + 1, min(end - 2, b + 160)):
            if not t[i - 1].endswith('kararlaştırılmıştır.') or 'CUMHURBAŞKANI' not in t[i+1:i+5]:
                continue
            # The first signed date/number may introduce a printed schedule
            # rather than an external link. Never assign its text to a signer.
            j = next((j for j in range(i + 2, min(i + 175, end)) if after(j, 6, _TR_EXHIBIT) > j), end)
            if j - i > 175 or not re.search(r'Bakanı(?: V\.?)?$', t[j - 1]) or re.search(
                    r'(?i)^(?:Karar Sayısı|Bakanlar Kurulu Kararı|Resm[iî] Gazete|MADDE |EK[- ]?\d|'
                    r'\d+/\d+/\d{4}|[A-ZÇĞİÖŞÜ ]{5,} EKİ)', '\n'.join(t[i:j]), re.M):
                break
            starts[ix[i]] = ('furn:signature', None)
            if j < end:
                starts[ix[j]] = ('ann:1', None)
            break
    else:
        b = a + 1 if t[a] == 'DÜZELTME' else after(a, 14, _TR_TITLE)
        if b > a:
            for _ in range(4):
                j = after(b, 5, _TR_METADATA)
                if j == b:
                    break
                b = j
    if b > a and b < end:
        starts[ix[a]] = ('heading:decision', None)
    else:
        b = a
    if b < end and starts:
        starts[ix[b]] = ('sole', None)
    return starts


_FI_REPORT = re.compile(r'(?:[A-Za-zÅÄÖåäö]{1,6}VM|EV) \d+/\d{2,4}')
_FI_CITE = re.compile(r'(?:Euroopan|Neuvoston|Komission) .{3,260}\b(?:EYVL|EUVL) .{3,90}')


def _fi_print(t, ix, signed):
    end = len(t)
    starts = {}
    if not signed:
        # Print signatures normally occupy one physical line. An attached
        # file caption can survive as a final line after the subscription.
        if end >= 4 and t[-1].startswith(('Liite:', 'Laskuperustemuutokset ')):
            end -= 1
            starts[ix[end]] = ('ann:1', None)
        if end < 3 or len(t[end - 1]) > 240 or not re.search(
                r'(?i)presidentti\b|ministeri\b|ministerin\b', t[end - 1]):
            return {}
        date = t[end - 2].removesuffix('.').replace('. päivänä', ' päivänä')
        if not (FI_SIGN.fullmatch(date) or _FI_PLACE.fullmatch(date)):
            return {}
        end -= 2
        starts[ix[end]] = ('furn:signature', None)
    j = end
    while j > 1 and _FI_CITE.fullmatch(t[j - 1]):
        j -= 1
    k = j
    while k > 1 and _FI_REPORT.fullmatch(t[k - 1]):
        k -= 1
    if k < j and k > 1 and re.fullmatch(r'HE \d+/\d{2,4}', t[k - 1]):
        j = k - 1
    if j < end:
        starts[ix[j]] = ('note:history', None)
    return starts


def _edition_edges(lines, chunks, fi):
    signed = fi and chunks[-1]['path'][0] in ('furn:closing', 'furn:signature')
    pos = len(chunks) - 1 - int(signed)
    if pos < 0:
        return chunks
    c = chunks[pos]
    path = c['path'][0]
    if (path.split(':')[0] not in ('text', 'sole', 'par', 'art', 'body') or
            any(c.get(key) for key in ('col', 'end_col', 'join'))):
        return chunks
    single = path == 'text' and not pos
    lo = c['a'] if single and not fi else max(c['a'], c['b'] - (80 if fi else 640))
    # A terminal chunk can end at the EOF sentinel. Scan physical lines
    # only, keeping the original exclusive bound for the range builder.
    ix = [i for i in range(lo, min(c['b'], len(lines))) if lines[i].strip()]
    t = [' '.join(lines[i].split()) for i in ix]
    starts = _fi_print(t, ix, signed) if fi else _tr_print(t, ix, single)
    if not starts:
        return chunks
    out = chunks[:pos]
    first = min(starts)
    if first > c['a'] and (first > ix[0] or lo > c['a']):
        out.append(dict(c, b=first, path=['sole'] if single else c['path']))
    out.extend(_page_series(dict(context=[]), starts, c['b']))
    return out + chunks[pos + 1:]


def run(lines, chunks, start, unit=None, path=None):
    chunks = [dict(c) for c in chunks]
    gazette = unit == "2:hu-kozlony"
    if gazette:
        chunks = _hu_gazette(lines, chunks, start)
    for f in PASSES:
        if f is signed_forms:
            chunks = signed_forms(lines, chunks, start, unit)
            continue
        if f is cjk_articles and unit == 'n:cn':
            chunks = _treaty_displays(lines, chunks)
        if gazette and f is hu_chapters:
            chunks = _hu_gazette_displays(lines, chunks, start)
            continue
        chunks = f(lines, chunks, start)
        if f is numbered and unit in ("s:pk-kp", "s:pk-ba", "s:pk-sd"):
            chunks = pk_sections(lines, chunks, start)
    # Finnish section captions set as separate paragraphs before the numbered display.
    if any("säädetään:" in line for line in lines[start:start + 20]):
        for j in range(1, len(chunks)):
            c, prev = chunks[j], chunks[j - 1]
            a = c["a"]
            if (a < prev["a"] + 4 or not c["path"][0].startswith("par:")
                    or not re.fullmatch(r"### \d+ §", lines[a].strip())):
                continue
            title = lines[a - 2].strip()
            if (not lines[a - 1].strip() and not lines[a - 3].strip()
                    and 2 <= len(title) <= 100 and title[0].isupper() and title[-1].isalpha()
                    and not title.lower().endswith(" luku") and prev["b"] >= a - 2):
                chunks[j - 1] = dict(prev, b=a - 2)
                chunks[j] = dict(c, a=a - 2, head_from=a)
    chunks = display_forward(lines, hu_caption_forward(lines, chunks, start))
    if unit == 'l:us-il-local':
        chunks = _il_packet(lines, chunks)
    chunks = single_grant(lines, chunks)
    if gazette:
        chunks = _hu_resolution(lines, chunks)
    if unit == '2:us-fr':
        chunks = _presidential_order(lines, chunks)
    if chunks and unit == 'l:us-wi-local':
        chunks = _milwaukee(lines, chunks)
    if chunks and unit == 'l:us-ok-local':
        chunks = _oklahoma(lines, chunks)
    if chunks and unit in ('l:au-brisbane', 'l:au-moreton-bay'):
        chunks = _qld_endnotes(lines, chunks)
    if chunks and unit == 'l:us-il-local':
        chunks = _chicago(lines, chunks)
    if unit in ('s:us-in', 's:us-ut', 's:us-mo') or (unit or '').startswith('l:us-'):
        chunks = _code_history(lines, chunks, start, unit)
    chunks = division_displays(lines, chunks)
    if (unit or '').startswith('s:mx-'):
        chunks = _mx_display(lines, chunks)
    if (unit or '').startswith('s:it-'):
        chunks = _it_regional(lines, chunks)
    if unit == 's:pk-kp':
        chunks = _kp_pages(lines, chunks)
    if unit == 's:pk-ba':
        chunks = _ba_amending(lines, chunks, start)
    if unit == 's:in-mh':
        chunks = _mh_pages(lines, _mh_sections(lines, chunks))
    if unit == 'n:bn':
        chunks = _bn_regulations(lines, chunks)
    if unit == 'l:us-md-local' or (unit or '').startswith(('s:br-', 'l:br-')):
        chunks = _printed_number(lines, chunks, unit)
    if unit in ('s:nl-fr', 'l:nl-waterschap-rivierenland', 's:br-mt', 'l:br-sao-paulo', '2:hu-kozlony'):
        chunks = _issued_attachments(lines, chunks, unit)
    if unit in ('n:bh', 'l:de', 'l:de-muenchen'):
        chunks = _before_article(lines, chunks, unit == 'n:bh')
    if unit == 'n:bh':
        chunks = _bh_attachments(lines, chunks)
    if unit in ('n:lv', 'n:gr') and len(chunks) == 1 and chunks[0]['path'] == ['text']:
        chunks = _agreement(lines, chunks[0], unit == 'n:lv')
    if unit in ('n:lb', 's:us-ky'):
        chunks = _publisher_single(lines, chunks, unit)
    if unit == 'n:lb':
        chunks = _lb_displays(lines, chunks)
    if unit == 's:ca-mb' and any(z.get('label_raw') == 'S.M.' for z in chunks):
        t = [line.strip() for line in lines]
        c = dict(path=['text'], label_raw=None, context=[], a=start, b=len(lines))
        ix = [i for i in range(start, len(lines)) if t[i]]
        if any(t[i].startswith('TABLE OF CONTENTS') for i in ix):
            table = _mb_parallel(c, t, ix, len(lines), lines)
            if len(table) > 1:
                chunks = table
    if unit in ('s:ca-mb', 'n:gy') and len(chunks) == 1 and chunks[0]['path'] == ['text']:
        c = chunks[0]
        t = [line.strip() for line in lines]
        ix = [i for i in range(c['a'], len(lines)) if t[i]]
        if ix:
            if unit == 's:ca-mb':
                chunks = _mb_parallel(c, t, ix, len(lines), lines)
            else:
                chunks = _gy_arrangement(c, t, ix, len(lines)) or _gy_parts(c, t, ix, len(lines))
    if unit == 'l:cz':
        chunks = _cz_municipal(lines, chunks)
    if unit in ('l:cz', 'n:cz'):
        chunks = _cz_publication(lines, chunks, unit == 'l:cz')
        if unit == 'l:cz':
            chunks = _cz_execution(lines, chunks)
    if unit in ('l:rs-novi-sad', 'l:ar-moreno'):
        chunks = _municipal_articles(lines, chunks, unit)
    if unit in ('n:iq', '2:hu-kozlony', 's:de-laender', 'n:ru'):
        chunks = _bulletin_single(lines, chunks, unit)
    if unit in ('l:me-bijelo-polje', 'l:me-podgorica', 'l:me-herceg-novi'):
        chunks = _montenegro(lines, chunks)
    if unit in _HR_UNITS:
        chunks = _croatia(lines, chunks)
    if unit == 'l:pl-radom':
        chunks = _radom(lines, chunks)
    if unit == 'l:my-seberang-perai':
        chunks = _seberang_perai(lines, chunks)
    if unit == '2:us-sal':
        chunks = _session_act(lines, chunks)
    if unit == 'n:by':
        chunks = _belarus(lines, chunks)
    if unit == 'n:gr':
        chunks = _gr_insertion(lines, _gr_pages(lines, chunks))
    if unit == 'n:cn':
        chunks = _paired_columns(lines, chunks)
    if gazette and chunks:
        chunks = _hu_edition(lines, chunks)
    if chunks and unit in ('2:tr-gazette', 'n:fi'):
        chunks = _edition_edges(lines, chunks, unit == 'n:fi')
    if chunks and unit == "n:im":
        chunks = _manx(lines, chunks, start)
    chunks = [c for c in chunks if c["b"] > c["a"] or c.get("col")]
    if len(chunks) >= 2 and chunks[0]["path"] == ["text"] and \
            not (unit == 'n:gr' and all(c['path'] == ['furn:page'] or c.get('join') for c in chunks[1:])) and \
            not all(c["path"][0].startswith(("note:", "ann:ko")) or c["path"] == [FURN + ":signature"] for c in chunks[1:]):   # a whole text split by a pass: its head is the preamble
        chunks[0] = dict(chunks[0], path=["pre"], label_raw=None)
    return editions.refine(lines, chunks, unit, path)
