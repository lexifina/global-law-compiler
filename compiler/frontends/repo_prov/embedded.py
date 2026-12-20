"""Material held inside one file's extent that is not the file's own provision.

Some source files carry, inside the extent of one chunk, matter the splitter never saw:
  * a ratified treaty printed after the closing formula of the approving act (AR "cierre"),
    or after an article that ends "... гласи:" (RS), or after the signature of a
    single-article approving decree (EG, PT);
  * the single operative article of an approving act stored in its preamble file
    (EG "مادة وحيدة", IR "ماده واحده", PT "Artigo único");
  * numbered regulations printed in a front file after the enacting formula (GI);
  * the following sections of the same act printed inside one section file, with their
    captions and part headings (KY, ZA), or the next structural heading (MZ);
  * a schedule after the last of them.
split(A, s, e, kind, c) returns None (nothing found: the caller keeps one node) or a list of
pieces that cover [s, e) in order, each a dict(kind, s, e, ...). Pieces are siblings of the
chunk's node; a quoted instrument is one "quote" container whose children (note, heading,
provision, annex, signature) own all its words. The chunk's own piece carries orig=True and
keeps the chunk's address; a new provision carries path and label (the line as printed).
Quoted provisions get a path below the chunk's ("q<k>", "art:<n>"), so the two language
versions of one treaty never share an address. Rules are on lines; byte offsets are exact.
"""
from __future__ import annotations

import re

from ..common import boundaries, execution_formula, label_numbers, span_close
from ..common.heading_sets import headings_for
from ..common.printed_label import printed_label
from ..common.furniture import trailing_for
from .adapter import trim
from .heading import MADDE

SINGLE = re.compile(r"^\(?\s*(?:Articolo [Uu]nico|ARTICOLO UNICO|Artigo único|Artigo unico|Artículo único|Artículo Único|ARTÍCULO ÚNICO|Article unique|"
                    r"مادة وحيدة|ماده واحده)(?=[\s.)\-ـ:]|$)")
SIGN = re.compile(r"^(?:صدر\s|Dato (?:dalla|dal|a|in)\s|Data (?:dalla|a)\s|Visto e aprovado|Dado en|Dada en|DADO EN|DADA EN|Fait à|Fait a |Done at)")
CLOSE_AR = re.compile(r"^(?:DADA EN|DADO EN|Dada en|Dado en)\b")
REGISTERED = re.compile(r"^—?\s*REGISTRAD[OA] BAJO\b")
ART_LINE = re.compile(r"^(?:Artículo|ARTÍCULO|Articulo|ARTICULO|Article|ARTICLE)\s+(\d{1,3})\s*$")
CLAUSE = re.compile(r"^(\d{1,3})\.\s+(\S.{0,99})$")
CHAPTER = re.compile(r"^(?:Capítulo|CAPÍTULO|Capitulo|CAPITULO|Chapter|CHAPTER|Parte|PARTE|Part|PART|Título|TÍTULO)\s+"
                     r"(?:[IVXLCDM]+|\d{1,3})\b")
CLOSING = re.compile(r"^(?:EN FE DE LO CUAL|En fe de lo cual|EN TESTIMONIO DE LO CUAL|Hecho en|HECHO EN|Firmado en|"
                     r"I hereby certify|Je certifie|Firmas|IN WITNESS WHEREOF|Done at)\b")
INTRO = re.compile(r"(?:гласи|glasi|reads as follows|is as follows|lautet|est ainsi rédigé|se lee así)\s*:\s*$")
SCHEDULE = re.compile(r"^(?:Schedule|SCHEDULE|Annex|ANNEX|Прилог|ПРИЛОГ)(?:\s+(?:\d{1,3}|[IVX]+|Regulation|Section|Rule|Article)\b|\s*$)")
ENACT = re.compile(r"^(?:In exercise of the powers|IN EXERCISE of the powers)\b")
NUM_LINE = re.compile(r"^(\d{1,4})[A-Z]?\.?(?:\s+(\S.*))?$")
PART_HEAD = re.compile(r"^(?:PART|Part|CHAPTER|Chapter|DIVISION|Division)\s+(?:\d{1,3}|[IVXLC]+)\b.{0,100}$")
PATTERNS = [MADDE, SINGLE, SIGN, CLOSE_AR, REGISTERED, ART_LINE, CLAUSE, CHAPTER, CLOSING, INTRO, SCHEDULE, ENACT,
            NUM_LINE, PART_HEAD]


def _lines(A, s, e):
    """[(start, end, text)] of the non-blank lines of A[s:e]; end excludes the newline."""
    out, p = [], s
    while p < e:
        q = A.find(b"\n", p, e)
        q = e if q < 0 else q
        t = A[p:q].decode("utf-8", "replace").strip()
        if t:
            out.append((p, q, t))
        p = q + 1
    return out


def _caption(t):
    return len(t) <= 80 and not t.endswith((",", ";", ":", ".")) and t[:1].isupper() and not NUM_LINE.match(t)


def _piece(kind, s, e, A, **kw):
    r = trim(A, s, e) if s < e else None
    return dict(kind=kind, s=r[0], e=r[1], **kw) if r else None


def _seq(pieces):
    return [p for p in pieces if p]


def _quote(children):
    ch = _seq(children)
    if not ch:
        return None
    return dict(kind="quote", s=ch[0]["s"], e=ch[-1]["e"], children=ch)


def _annex(A, L, e):
    """An annex from line L[0] (its heading) to e: heading child, rest a note."""
    h = _piece("heading", L[0][0], L[0][1], A)
    rest = _piece("note", L[0][1], e, A)
    return dict(kind="annex", s=h["s"], e=(rest or h)["e"], children=_seq([h, rest]))


def _script(t):
    cy = sum("\u0400" <= ch <= "\u04ff" for ch in t)
    la = sum(ch.isascii() and ch.isalpha() for ch in t)
    return "cy" if cy > la else ("la" if la else None)


def _chains(L, match, minlen):
    """Runs of numbered lines 1, 2, 3, ... (one number may be missing); a new 1 starts a new run."""
    runs, cur = [], []
    for i, (a, b, t) in enumerate(L):
        n = match(t)
        if n is None:
            continue
        if n == 1:
            if len(cur) >= minlen:
                runs.append(cur)
            cur = [(i, n)]
        elif cur and cur[-1][1] < n <= cur[-1][1] + 2:
            cur.append((i, n))
    if len(cur) >= minlen:
        runs.append(cur)
    return runs


def _art(t):
    m = ART_LINE.match(t)
    return int(m.group(1)) if m else None


def _clause(t):
    m = CLAUSE.match(t)
    if not m:
        return None
    x = m.group(2)
    return int(m.group(1)) if x == x.upper() and any(ch.isalpha() for ch in x) else None


def _body(A, L, i0, i1, e, run, path, q):
    """Pieces for lines L[i0:i1] (ending at byte e) holding one numbered run: a note before the
    first unit, a heading per chapter line (with its caption), a provision per unit, then the
    closing words (signature) or a schedule (annex) after the last unit."""
    out, tag = [], dict(quote=q)
    first = run[0][0]
    starts = [i for i, _ in run]
    nums = dict(run)
    out.append(_piece("note", L[i0][0], L[first][0], A, **tag) if first > i0 else None)
    k = 0
    while k < len(starts):
        i = starts[k]
        nxt = starts[k + 1] if k + 1 < len(starts) else i1
        j = i + 1
        stop, stop_kind = nxt, None
        while j < nxt:
            t = L[j][2]
            if CHAPTER.match(t) and len(t) <= 120:
                stop, stop_kind = j, "heading"
                break
            if k + 1 == len(starts) and (CLOSING.match(t) or (SCHEDULE.match(t) and len(t) <= 120)):
                stop, stop_kind = j, "signature" if CLOSING.match(t) else "annex"
                break
            j += 1
        end = L[stop][0] if stop < i1 else e
        out.append(_piece("provision", L[i][0], end, A, label=L[i][2].split()[0] if ART_LINE.match(L[i][2]) is None
                          else L[i][2], path=path + [q, "art:%d" % nums[i]], **tag))
        if stop_kind == "heading":
            hb = stop + 1 if stop + 1 < nxt and _caption(L[stop + 1][2]) else stop
            out.append(_piece("heading", L[stop][0], L[hb][1], A, **tag))
            if hb + 1 < nxt:                                   # words between a heading and the next unit
                out.append(_piece("note", L[hb + 1][0], L[nxt][0] if nxt < i1 else e, A, **tag))
        elif stop_kind == "annex":
            out.append(_annex(A, L[stop:nxt], e))
        elif stop_kind:
            out.append(_piece(stop_kind, L[stop][0], e, A, **tag))
        k += 1
    return _seq(out)


def _ar_closing(A, s, e, c):
    L = _lines(A, s, e)
    if not L or not CLOSE_AR.match(L[0][2]):
        return None
    runs = _chains(L, _art, 2)
    if not runs:
        return None
    j = next((i for i, x in enumerate(L[:4]) if REGISTERED.match(x[2])), 0)
    if j + 1 < len(L) and "—" in L[j + 1][2] and j + 1 < runs[0][0][0]:
        j += 1
    out = [dict(_piece("signature", s, L[j][1], A), orig=True)]
    q0 = j + 1
    for k, run in enumerate(runs):
        q1 = runs[k + 1][0][0] if k + 1 < len(runs) else len(L)
        end = L[q1][0] if q1 < len(L) else e
        out.append(_quote(_body(A, L, q0, q1, end, run, c["path"], "q%d" % (k + 1))))
        q0 = q1
    return _seq(out)


def _quoted_after_intro(A, s, e, c):
    """An article whose words end "... reads as follows:" and is followed by the quoted text,
    one block per language: each block a quote holding its numbered clauses."""
    L = _lines(A, s, e)
    j = next((i for i, x in enumerate(L[:6]) if INTRO.search(x[2])), None)
    if j is None:
        return None
    runs = [r for r in _chains(L[j + 1:], _clause, 8)]
    if not runs:
        return None
    runs = [[(i + j + 1, n) for i, n in r] for r in runs]
    out = [dict(_piece("provision", s, L[j][1], A), orig=True)]
    q0 = j + 1
    for k, run in enumerate(runs):
        q1 = len(L)
        if k + 1 < len(runs):                       # the next block starts at its first line in the next script
            sc = _script(L[runs[k + 1][0][0]][2])
            last = run[-1][0]
            q1 = next((i for i in range(last + 1, runs[k + 1][0][0]) if _script(L[i][2]) == sc
                       and _script(L[i - 1][2]) != sc), runs[k + 1][0][0])
        end = L[q1][0] if q1 < len(L) else e
        out.append(_quote(_body(A, L, q0, q1, end, run, c["path"], "q%d" % (k + 1))))
        q0 = q1
    return _seq(out)


# A signer formula after an article unique. The spaced annex marker in the
# French list is not a signer, and a prefix inside a word is not a formula.
_SIGN_PREFIX = re.compile(r"^(?:" + "|".join(
    re.escape(x.rstrip()) for x in trailing_for("fr", "en", "es", "pt", "it", "nl")
    if x != "A N N E X E") + r")(?=\s|[.,:]|$)")


def _single(A, s, e, c):
    """A preamble file holding the act's single article, its signature, and quoted matter."""
    L = _lines(A, s, e)
    m = next((i for i, x in enumerate(L) if SINGLE.match(x[2])), None)
    if m is None:
        return None
    g = next((i for i in range(m + 1, len(L)) if SIGN.match(L[i][2]) or _SIGN_PREFIX.match(L[i][2])), None)
    out = [dict(_piece("preamble", s, L[m][0], A), orig=True) if m else None]
    pe = L[g][0] if g is not None else e
    out.append(_piece("provision", L[m][0], pe, A, label=L[m][2][:40].split("ـ")[0].split(".")[0].strip(" ()"),
                      path=c["path"][:-1] + ["art:1"] if c["path"] else ["art:1"]))
    if g is not None:
        h = g
        while h + 1 < len(L) and b"\n\n" not in A[L[h][1]:L[h + 1][0]].replace(b"\r", b""):
            h += 1
        out.append(_piece("signature", L[g][0], L[h][1], A))
        if h + 1 < len(L):
            out.append(_quote([_piece("note", L[h + 1][0], e, A)]))
    if out[0] is None and len(_seq(out)) == 1:
        return None
    return _seq(out)


def _cur(c):
    p = c.get("path") or []
    m = re.search(r"(\d+)(?!.*\d)", p[-1]) if p else None
    return (int(m.group(1)), p[-1][:m.start()]) if m else (None, None)


def _cap(t, dot=False):
    return (len(t) <= 80 and not t.endswith((",", ";", ":") + (() if dot else (".",))) and t[:1].isupper()
            and not NUM_LINE.match(t) and not t.startswith("("))


def _table_row(L, i):
    """A bare number line that opens a table row, not a section: up to the next bare number line
    (at most 8 lines) no line reads as a sentence, and the line after the caption is no repeated
    "N. " section line. Rows of a table of names, lots or figures ("3", "Samba Coulibaly", "3",
    "A. A le 14 juin 2004") are cells; a section has a sentence under its caption."""
    n = L[i][2].rstrip(".")
    if i + 2 < len(L) and re.match(r"^%s\.?\s" % re.escape(n), L[i + 2][2]):
        return False
    for j in range(i + 2, min(len(L), i + 10)):
        t = L[j][2].strip()
        if re.match(r"^\d{1,4}\.?$", t):
            break
        if len(t) >= 60 or (t.endswith((".", ";", ":")) and len(t.split()) >= 3):
            return False
    else:
        if i + 2 >= len(L):
            return False
    return True


def _starts(L, i0, cur, dot=False):
    """Lines that start the next sections cur+1, cur+2, ...: "N." alone, or "N text" / "N. text"
    after a caption line. Returns [(line, number,
    first_line_of_its_heading, first_line_of_the_provision)]: a part heading before a section
    is a heading; the section's caption and number line belong to the section, as in the files."""
    out, n = [], cur + 1
    i = i0
    while i < len(L):
        t = L[i][2]
        # "4.(1)  text": a commonwealth regulation number with its first sub-regulation attached
        m = re.match(r"^(\d{1,4})(?:\.?\s+([A-Z(].*)|\.(\(\d{1,3}[a-z]?\)\s.*)|\.?)$", t)
        if m and int(m.group(1)) == n:
            prev = L[i - 1][2] if i > i0 else ""
            txt = m.group(2) or m.group(3)
            # "10." then its caption; a caption ending "etc." counts when the number is printed
            # again on the line after it ("12." / "Arrest ..., etc." / "12. (1) A court ...")
            again = i + 2 < len(L) and re.match(r"^%d\.?\s" % n, L[i + 2][2]) is not None
            if (txt is None and i + 1 < len(L) and _cap(L[i + 1][2], dot or again)
                    and not _table_row(L, i)):
                k = i + 2 if i + 2 < len(L) and re.match(r"^%d\.?\s" % n, L[i + 2][2]) else i + 1
                if k == i + 1:
                    k = i
                h = i - 1 if i - 1 >= i0 and PART_HEAD.match(L[i - 1][2]) else i
                out.append((k, n, h, i))
                n += 1
                i = k + 1
                continue
            if txt is not None and i > i0 and _cap(prev, dot):
                h = i - 1
                if h - 1 >= i0 and PART_HEAD.match(L[h - 1][2]):
                    h -= 1
                out.append((i, n, h, i - 1))
                n += 1
        i += 1
    return out


def _sections(A, s, e, c, i0=0, dot=False, L=None, orig_kind=None):
    L = L if L is not None else _lines(A, s, e)
    cur, pre = _cur(c)
    if cur is None:
        return None
    st = _starts(L, max(i0, 1), cur, dot)
    if not st:
        return None
    out = [dict(_piece(orig_kind or "provision", s, L[st[0][2]][0], A), orig=True)]
    for k, (i, n, h, f) in enumerate(st):
        nxt = st[k + 1][2] if k + 1 < len(st) else len(L)
        sch = next((j for j in range(i + 1, nxt) if SCHEDULE.match(L[j][2]) and len(L[j][2]) <= 120), None)
        stop = sch if sch is not None and k + 1 == len(st) else nxt
        if h < f:
            out.append(_piece("heading", L[h][0], L[f - 1][1], A))
        end = L[stop][0] if stop < len(L) else e
        lab = re.match(r"^(\d{1,4}\.?)", L[i][2]).group(1)
        out.append(_piece("provision", L[f][0], end, A, label=lab, path=c["path"][:-1] + [pre + str(n)]))
        if stop == sch:
            out.append(_annex(A, L[sch:], e))
    return _seq(out)


def _enacted_front(A, s, e, c):
    """A front file whose enacting words are followed by numbered regulations with captions."""
    L = _lines(A, s, e)
    g = next((i for i, x in enumerate(L) if ENACT.match(x[2])), None)
    if g is None:
        return None
    st = _starts(L, g + 1, 0, dot=True)
    if not st or st[0][2] != g + 1:
        return None
    out = [dict(_piece("preamble", s, L[g][0], A), orig=True) if g else None,
           _piece("enacting_words", L[g][0], L[g][1], A)]
    if g == 0:
        out[1]["orig"] = True
    path = list(c.get("path") or [])[:-1]
    for k, (i, n, h, f) in enumerate(st):
        nxt = st[k + 1][2] if k + 1 < len(st) else len(L)
        sch = next((j for j in range(i + 1, nxt) if SCHEDULE.match(L[j][2]) and len(L[j][2]) <= 120), None)
        stop = sch if sch is not None and k + 1 == len(st) else nxt
        if h < f:
            out.append(_piece("heading", L[h][0], L[f - 1][1], A))
        end = L[stop][0] if stop < len(L) else e
        lab = re.match(r"^(\d{1,4}\.?)", L[i][2]).group(1)
        out.append(_piece("provision", L[f][0], end, A, label=lab, path=path + ["reg:%d" % n]))
        if stop == sch:
            out.append(_annex(A, L[sch:], e))
    return _seq(out)


IE_ENACT = re.compile(r"^I, [A-Z][^,]{2,80}, .{0,200}?\bin exercise of the powers\b")
IE_CAP = re.compile(r"^(\d{1,3}) ([A-Z].{0,80})$")
IE_GIVEN = re.compile(r"^GIVEN under\b")
IE_NOTE = re.compile(r"^EXPLANATORY NOTE\.?$")


def regulation_prefix(files, by_file):
    """Contents captured as regulation files, with 1..N reprinted after the SI title in file N.

    Require an uninterrupted series of caption files AND a complete, ordered run of
    enacted numbers. Commit the change of ownership for all affected files or none.
    """
    candidates = []
    seen = set()
    for f, _, _, _, A, th in files:
        cs = by_file.get(f, [])
        if not any(c.get("path", [""])[0].startswith("reg:") for c in cs if c.get("path")):
            if candidates:
                return {}
            continue
        n = len(candidates) + 1
        if (len(cs) != 1 or cs[0]["path"] != [f"reg:{n}"] or "context" in cs[0] or th in seen
                or not A.startswith(f"Regulation {n}".encode())):
            return {}
        seen.add(th)
        L = _lines(A, 0, len(A))
        if (len(L) < 2 or L[0][2] != f"Regulation {n}" or not re.match(rf"^{n}\.\s+[A-Z]", L[1][2])
                or len(L[1][2]) > 160 or re.search(r"\b(?:shall|may|must)\b", L[1][2])):
            return {}
        title = next((i for i, x in enumerate(L) if re.match(r"^S\.I\. No\. \d+ of \d{4}\.", x[2])), None)
        if not title:
            if len(L) > 5 or (len(L) > 2 and not PART_HEAD.match(L[2][2])):
                return {}
            candidates.append((f, A))
            continue
        enact = next((i for i, x in enumerate(L) if IE_ENACT.match(x[2])), None)
        if not (candidates and enact and title + 1 < enact < len(L)-1
                and re.search(r"following regulations:\s*$", L[enact][2], re.I)
                and PART_HEAD.match(L[enact+1][2])):
            return {}
        out = [_piece("note", 0, L[title][0], A, role="arrangement"),
               _piece("heading", L[title][0], L[enact][0], A),
               _piece("preamble", L[enact][0], L[enact+1][0], A, role="enacting_words")]
        starts = []
        nums = []
        for a, _, t in L[enact+1:]:
            if PART_HEAD.match(t):
                starts.append((a, None))
            elif m := re.match(r"^(\d+)\.\s", t):
                nums.append(int(m[1]))
                starts.append((a, m[1]))
        if nums != list(range(1, n+1)):
            return {}
        for j, (a, num) in enumerate(starts):
            b = starts[j+1][0] if j+1 < len(starts) else len(A)
            out.append(_piece("provision", a, b, A, path=["reg:" + num], label=num + ".") if num else
                       _piece("heading", a, b, A))
        if _covers(A, 0, len(A), out):
            result = {name: [_piece("note", 0, len(buf), buf, role="arrangement")] for name, buf in candidates}
            result[f] = out
            return result
        return {}
    return {}


_IE_MEMBER = re.compile(r'(statutory-instruments/((?:19|20)\d{2})/[^/]+/)(article|regulation)-([1-9]\d{0,3})\.md')
_IE_OFFICE = r'Minister for (?:the )?[A-Z][A-Za-z ,\-]{2,70}[a-z]'
_IE_MONTHS = 'January February March April May June July August September October November December'.split()


def _ie_last_member(files, by_file):
    """One continuous series, unambiguous last member and no separate schedule."""
    series = set()
    root = law = None
    for name, *_ in files:
        if name.endswith('/preamble.md'):
            continue
        m = _IE_MEMBER.fullmatch(name)
        if not m or (root and (root, law) != (m[1], m[3])):
            return
        root, law, number = m[1], m[3], int(m[4])
        chunks = by_file.get(name, [])
        if (len(chunks) != 1 or chunks[0].get('path') != [law[:3] + ':' + m[4]]
                or 'context' in chunks[0] or number in series):
            return
        series.add(number)
    if series and len(series) == max(series) and all(f[0].startswith(root) for f in files):
        return root + law + '-' + str(len(series)) + '.md'


def _ie_seal(lines, year, *, finance=False):
    """Full dated seal or countersignature, subscription and office on separate lines."""
    from datetime import date

    stamp, subscriber, office = (r.raw for r in lines)
    if (execution_formula.execution_line(stamp, langs=('en',)) != 'en'
            or not re.fullmatch(_IE_OFFICE + r'\.', office)
            or not (4 <= len(subscriber) <= 85 and subscriber.isupper()
                    and re.fullmatch(r"[^\W\d_][^\W\d_]*(?:[ .’'\-]+[^\W\d_]+)+,", subscriber))):
        return False
    if finance:
        if office != 'Minister for Finance.':
            return False
        prefix = 'Dated'
    else:
        prefix = (r'(?:GIVEN|Given) under (?:my (?:Official Seal|Seal of Office)|the Official Seal of the '
                  + re.escape(office[:-1]) + '),?')
    m = re.fullmatch(prefix + r' this ([1-9]\d?)(st|nd|rd|th) day of ([A-Z][a-z]+),? ' + year + r'\.', stamp)
    if not m:
        return False
    day = int(m[1])
    try:
        date(int(year), _IE_MONTHS.index(m[3])+1, day)
    except ValueError:
        return False
    return m[2] == ('st' if day in (1, 21, 31) else 'nd' if day in (2, 22) else 'rd' if day in (3, 23) else 'th')


def _ie_subscription(A, s, e, c):
    """A sealed regulation or order followed by a discrete explanatory note.

    Require a closed original member. An amendment's quoted list stays within it;
    no certificate template, separate schedule or later provision before the seal.
    """
    file = c.get('file') or ''
    if file != c['_members'].get('ie:last') or A[:s].strip() or A[e:].strip():
        return
    m = _IE_MEMBER.fullmatch(file)
    if not m or c.get('path') != [m[3][:3] + ':' + m[4]] or b'EXPLANATORY NOTE' not in A:
        return
    text = A[s:e].decode()
    rows = list(boundaries._rows(text, 'IE'))
    if (len(rows) < 7 or rows[0].raw != m[3].title() + ' ' + m[4]
            or not re.match(m[4] + r'\.\s*\S', rows[1].raw)
            or rows[-2].raw not in ('EXPLANATORY NOTE.', 'EXPLANATORY NOTE')
            or not re.fullmatch(r'[A-Z][^_<>|]{24,2400}\.', rows[-1].raw) or rows[-1].hit):
        return
    first = next((i for i, r in enumerate(rows) if re.match(r'(?:GIVEN|Given) under ', r.raw)), None)
    if not first or first < 2 or len(rows)-first not in (5, 9) or any(r.quoted for r in rows[first:]):
        return
    body = A[s:s + rows[first].start].decode().rstrip()
    if (len(body) < 35 or not body.endswith(('.', '."', '.”')) or body.count('"') % 2
            or body.count('“') != body.count('”') or re.search(r'\b(?:form|specimen|template)\b|\.{3}|___', body, re.I)
            or any(not r.quoted and (r.hit or re.match(r'(?:\d+[A-Za-z]?\.|#|>|SCHEDULE\b|PART\b)', r.raw))
                   for r in rows[2:first]) or not _ie_seal(rows[first:first+3], m[2])):
        return
    seals = [first]
    if len(rows)-first == 9:
        if (m[3] != 'regulation' or rows[first+3].raw != 'The Minister for Finance consents to these Regulations.'
                or not _ie_seal(rows[first+4:first+7], m[2], finance=True)):
            return
        seals.append(first+3)
    allowed = {rows[first].start}
    if len(seals) == 2:
        allowed.add(rows[first+4].start)
    if any(p.kind != 'signature' or p.offset not in allowed
           for p in boundaries.split_points(text, country='IE', last=True)):
        return
    cuts = [s + rows[i].start for i in seals + [-2]]
    return ([_piece('provision', s, cuts[0], A, orig=True)]
            + [_piece('signature', a, b, A) for a, b in zip(cuts, cuts[1:])]
            + [_piece('note', cuts[-1], e, A, role='explanatory_note')])


def _ie_whole_act(A, s, e, c):
    """A bye-law file that holds the whole instrument (the other bye-law files hold their titles):
    title lines, "I, NAME, ... in exercise of the powers ...", then each bye-law as a caption line
    "N Caption." and its text "N. ...", then "GIVEN under my hand ..." and the signatures, then an
    "EXPLANATORY NOTE.". The title lines stay the file's own provision; the bye-laws in the text
    are provisions with their own path; they repeat the bye-law files, so they are not counted again."""
    L = _lines(A, s, e)
    g = next((i for i, x in enumerate(L[:4]) if IE_ENACT.match(x[2])), None)
    if not g:
        return None
    st, n, i = [], 1, g + 1
    while i + 1 < len(L):
        m = IE_CAP.match(L[i][2])
        if m and int(m.group(1)) == n and re.match(r"^%d\.\s" % n, L[i + 1][2]):
            st.append((i, n))
            n += 1
            i += 2
            continue
        i += 1
    if len(st) < 3 or st[0][0] != g + 1:
        return None
    sg = next((j for j in range(st[-1][0] + 2, len(L)) if IE_GIVEN.match(L[j][2])), None)
    if sg is None:
        return None
    nt = next((j for j in range(sg, len(L)) if IE_NOTE.match(L[j][2])), None)
    path = list(c.get("path") or [])[:-1]
    out = [dict(_piece("provision", s, L[g][0], A), orig=True), _piece("enacting_words", L[g][0], L[g][1], A)]
    for k, (i, n) in enumerate(st):
        end = L[st[k + 1][0]][0] if k + 1 < len(st) else L[sg][0]
        out.append(_piece("provision", L[i][0], end, A, label="%d." % n, path=path + ["text:bye-law-%d" % n],
                          count=False))
    out.append(_piece("signature", L[sg][0], L[nt][0] if nt is not None else e, A, count=False))
    if nt is not None:
        out.append(_piece("note", L[nt][0], e, A, role="explanatory_note"))
    return _seq(out)


AR_ART = re.compile(r"^Art\.\s*\d{1,4}\s*[\u00ba\u00b0]?\s*:")
NO_CAPTION = re.compile(r"\d|[.;:,!?\u00bb\u201d\"')\-]$|\b(?:Firma|Ordonne|Omissis|Intendente|Secretari[oa]|Presidente)\b")


def _next_caption(A, s, e, c):
    """An article file "Art. 184\u00ba: ... ." whose last line is a short caption without end
    punctuation: the caption of the next article (municipal ordinances print the caption above
    "Art. 185\u00ba:"), so it is a heading, not text of this article."""
    L = _lines(A, s, e)
    if len(L) < 2 or not AR_ART.match(L[0][2]):
        return None
    t, prev = L[-1][2].strip(), L[-2][2].strip()
    if (len(t) > 60 or not t[:1].isupper() or NO_CAPTION.search(t) or not prev.endswith(".")
            or AR_ART.match(t) or t.isupper()):
        return None
    return _seq([dict(_piece("provision", s, L[-2][1], A), orig=True),
                 _piece("heading", L[-1][0], e, A, role="next_caption")])


_MD = re.compile(r'^#{1,6}[ \t]+')
_OPEN_ART = re.compile(r'^(?:Art\.|Articolo|Art[ií]culo|Article|Artigo|Artikel|MADDE)\s*'
                       r'(\d+(?:-\d+)*)(?:[.][º°]|[º°o])?(?![\w]|[.\-]\d)', re.I)
_OPEN_HU = re.compile(r'^(\d+)\.\s*§')
_OPEN_SEC = re.compile(r'^(\d+)\.(?:\s+|$)')
_SECTION_PROSE = re.compile(r'^Section\s+\d+(?:\.\s+Section\b|\s+(?:of|applies|is|shall|does|has|provides|was)\b)')
PATTERNS.extend([_MD, _OPEN_ART, _OPEN_HU, _OPEN_SEC, _SECTION_PROSE])


def division_marker(t):
    hit = boundaries.absorb.match_line(t.lstrip('# '))
    return hit[2] if hit and hit[0] == 'division' else ''


def _part_with_title(c, lab, raw, title):
    if not (raw.startswith('## ') and (c.get('file') or '').endswith('/section-' + lab + '.md')):
        return False
    label = division_marker(raw)
    return label.startswith('PART ') and title.startswith(label + ' ') and bool(title[len(label):].strip())


# A dated editorial parenthesis or first enumeration may come before the
# operative text. Only resolve it after matching both the shared line marker
# and this member's canonical, unsuffixed file number.
_MEMBER_PRINT = re.compile(r'^((?:Madde|MADDE)\s+([1-9]\d{0,3}))(?:'
                           r'\s*[–—-]\s*(?=\(l\)\s|a\)|'
                           r'\((?:(?:Değişik|Başlığı(?:yla)?|Ek|Mülga)\b[^():]{0,65}:\s*'
                           r'(?:R\.?G\.?[ –—-]*)?)?\d{1,2}[./]\d{1,2}[./]\d{4}[^()]{0,80}\)|'
                           r'\d{1,2}([./])\d{1,2}\3\d{4}\s)|'
                           r'\s*[–—-]\s+(?=\d{1,6}\s+(?:[sS]ayılı|[ıiuü]?nc[ıiuü])\b)|'
                           r'\s*[.–—-]\s*[–—-]\s+(?=\(1\))|'
                           r'[.:]\s+(?=[A-ZÇĞİÖŞÜ]))')
PATTERNS.append(_MEMBER_PRINT)


def _member_print(c, t):
    printed = _MEMBER_PRINT.match(t)
    if (not printed or c.get('path') != ['art:' + printed[2]] or 'context' in c
            or c.get('_members') is None or any(c.get(k) for k in ('contents', 'form', 'reserved', 'join'))
            or not (c.get('file') or '').endswith('/madde-' + printed[2] + '.md')):
        return
    hit = boundaries.absorb.match_line(t)
    if hit and hit[:2] == ('provision', 'tr') and hit[2].rstrip('.: –—-') == printed[1]:
        return printed


def _member_title(c, lab, t, text, last, j):
    """Recognize a wrapped division title only between two confirmed labels.

    A final, separate caption must remain for the matching article file.
    """
    printed = MADDE.match(t) or _member_print(c, t)
    if not (printed and printed[2] == lab and (c.get('file') or '').endswith('/madde-' + lab + '.md')
            and j - last in (3, 4) and division_marker(text[last])
            and _heading_caption(text[j-1].removesuffix(':').rstrip())):
        return False
    first = text[last+1]
    if j == last + 3:
        return _heading_caption(re.sub(r'^[1-9]\d{0,4} Sayılı ', '', first))
    second = text[last+2]
    return ((first.endswith(',') or second.startswith('ve '))
            and _heading_caption(first.removesuffix(',')) and _heading_caption(second.removeprefix('ve ')))


def _label_below(A, s, e, c):
    """Bind opening divisions before closing the span on a *following* heading.

    Look for the first printed label, not a number anywhere in an article line.
    An enactment may have a long preamble but only a short stack of divisions
    next to its first provision. All offsets refer to the marked-up input.
    """
    addr = str((c.get('path') or [''])[-1])
    if not re.fullmatch(r'(?:sec|art):\d+(?:-\d+)*', addr):
        return
    lab = addr.split(':')[1].lstrip('0') or '0'
    sec = addr.startswith('sec:')
    L = _lines(A, s, e)
    for j, (_, _, raw) in enumerate(L):
        t = _MD.sub('', raw)
        m = _OPEN_SEC.match(t) if sec else _OPEN_ART.match(t) or _OPEN_HU.match(t)
        if not m:
            continue
        if (m[1].lstrip('0') or '0') != lab:
            # A previous Hungarian paragraph sometimes shares the member.
            if j == 0 and _OPEN_HU.match(t) and raw.startswith('## '):
                continue
            return
        break
    else:
        return
    if not j:
        return
    text = {i: _MD.sub('', L[i][2]) for i in range(max(0, j - 9), j)}
    heads = [i for i, v in text.items() if len(v) <= 200 and not _SECTION_PROSE.match(v)
             and any(p.match(v) for p in _HEAD_PATS)]
    if not heads:
        return
    h = heads[0]
    if h and (sec or h > 3 and lab != '1' or L[h-1][2].endswith('cuprins:')):
        return
    if _OPEN_HU.match(t) and j - 1 > heads[-1] and re.match(r'^## \d+\. \D', L[j-1][2]):
        heads.append(j - 1)
    # A standalone article caption after the division's own title (TR),
    # or after an inline chapter title (IE), belongs with the article.
    last = heads[-1]
    start = j
    wrapped = not sec and _member_title(c, lab, t, text, last, j)
    if wrapped or (t.startswith(('MADDE ', 'Madde ')) and j >= last + 3 or sec and j > last + 1
            and (re.match(r'^(?:CHAPTER|Chapter) \d+ \S', text[last])
                 or _part_with_title(c, lab, L[last][2], text[last]))) and _heading_caption(text[j-1]):
        start -= 1
    for i in range(h, last + 1 if wrapped else start):
        if i not in heads and not (_heading_caption(text[i]) or _caps(text[i]) and len(text[i]) <= 200):
            return
    out = []
    if h:
        if L[0][2].startswith(('(', '## ')) or (lab != '1' and not _caps(L[0][2])):
            out.append(_piece('note', s, L[h][0], A, role='carried_to_previous'))
        elif h <= 5 and all(_caps(x[2]) for x in L[:h]):
            out.append(_piece('heading', s, L[h][0], A))
        else:
            out.append(_piece('preamble', s, L[h][0], A))
    for a, b in zip(heads, heads[1:] + [start]):
        out.append(_piece('heading', L[a][0], L[b][0], A, role='division_heading'))
    out.append(_piece('provision', L[start][0], e, A, orig=True))
    return _seq(out)


DIV_LINE = re.compile(r"^(?:CAP[IÍ]TULO|T[IÍ]TULO|SECCI[OÓ]N|LIBRO|CHAPITRE|TITRE|CAPITOLO|TITOLO|CAP[IÍ]TULO)\b")


def _next_heading(A, s, e, c):
    """A provision whose last lines are the next structural heading (the span_close list)."""
    keep, rest, reason = span_close.split_extent(A, s, e, headings=_HEAD_PATS, strip_md=True)
    if reason != "heading":
        return None
    # Ignore markup only in tests on line text; cuts use the original bytes.
    L = [(a, b, re.sub(r"^#{1,6}[ \t]+", "", t)) for a, b, t in _lines(A, rest[0], rest[1])]
    if not L or _SECTION_PROSE.match(L[0][2]):
        return None
    if A[max(s, keep[1] - 32):rest[0]].rstrip().endswith(b'cuprins:'):
        return None
    # A whole instrument is not an article followed by one trailing heading.
    addr = (c.get('path') or [''])[-1]
    if addr in ('text', 'text-text', 'inhaltsuebersicht') and len(L) > 4:
        return None
    h = 2 if len(L) > 1 and _heading_caption(L[1][2]) else 1
    # a capital title wrapped over further lines ("... DE LAS" / "NAVES"): up to two more
    while 1 < h < 4 and len(L) > h and _caps(L[h - 1][2]) and _caps(L[h][2]) and _heading_caption(L[h][2]):
        h += 1
    out = [dict(_piece("provision", keep[0], keep[1], A), orig=True), _piece("heading", L[0][0], L[h - 1][1], A)]
    # further division headings stacked under it ("SECCIÓN IV" / title / "CAPÍTULO I" / title):
    # each is its own heading with its caption line
    while len(L) > h and any(p.match(L[h][2]) for p in _HEAD_PATS) and len(L[h][2]) <= 120:
        g = h + 1 if len(L) > h + 1 and _heading_caption(L[h + 1][2]) else h
        out.append(_piece("heading", L[h][0], L[g][1], A))
        h = g + 1
    if len(L) > h:
        out.append(_piece("note", L[h][0], rest[1], A))
    return _seq(out)


_HEAD_PATS = [re.compile(x) for x in headings_for(
    "hu", "pl", "cs", "it", "ro", "de", "nl", "fr", "es_ord", "gr", "vi", "ko", "id")]
_HEAD_PATS.append(re.compile(r'^(?:Seção|SEÇÃO)\s+(?:[IVXLC]+|\d+)\b'))
PATTERNS.extend(_HEAD_PATS + [_SIGN_PREFIX])


def _caps(t):
    return any(ch.isalpha() for ch in t) and not any(ch.islower() for ch in t)


def _heading_caption(t):
    """The title line printed under a division heading ("PART IX" / "BUSINESS RECORDS",
    "Capítulo VII" / "DE LAS RADIOCOMUNICACIONES"): short, no end punctuation, capital
    first, not a number line and not itself a heading."""
    return ((len(t) <= 120 or (len(t) <= 200 and _caps(t))) and not t.endswith((",", ";", ":", ".", "。", "；", "：", "，"))
            and t[:1].isupper() and not NUM_LINE.match(t) and not any(p.match(t) for p in _HEAD_PATS))


DECIDE = re.compile(r"(?:[қк]арор мекунад|қарор қабул мекунад|фармон медиҳам|постановляет|ПОСТАНОВЛЯЕТ|постановляю|ПОСТАНОВЛЯЮ)\s*:\s*$")
SIGNER = re.compile(r"^(?:Раиси|Президенти|Президени|Президент|Председатель|Сарвазир\w*|Премьер-министр)\b")
LEAD_ART = re.compile(r"^(?:Art\.|Articolo|Artículo|ARTÍCULO|ARTICULO|Article|Artigo|Artikel)\s*\d{1,4}")


DEC_POINT = re.compile(r"^(\d{1,3})\.\s")


def _decided_points(L, g, k):
    """The numbered points of a decision: lines between the deciding words L[g] and the signer
    L[k] that start "1. ", "2. ", ... in order, the first one right after the deciding words.
    Returns [(line, number)] when there are at least two, else []."""
    pts, n = [], 1
    for i in range(g + 1, k):
        m = DEC_POINT.match(L[i][2])
        if m and int(m.group(1)) == n:
            pts.append((i, n))
            n += 1
    return pts if len(pts) >= 2 and pts[0][0] == g + 1 else []


def _decided_frame(A, s, e, c):
    """A whole decision in one file: title lines, the deciding words ("... қарор мекунад:"), the
    numbered points, then the signer's title, name, place, date and number, and a repeated title.
    The decision proper (deciding words and points) stays the chunk's provision; the title lines
    before it are a heading, the signature block a signature, what follows it a note."""
    L = _lines(A, s, e)
    g = next((i for i, x in enumerate(L[:6]) if DECIDE.search(x[2])), None)
    if g is None:
        return None
    k = next((i for i in range(len(L) - 1, g, -1) if SIGNER.match(L[i][2])), None)
    m = next((i for i in range(k, len(L)) if "№" in L[i][2]), None) if k is not None else None
    if k is None or len(L) - k > 8 or m is None:
        # an annex printed after the signature: the first short signer line after the points
        # with the number line within the next five lines
        k = next((i for i in range(g + 1, len(L)) if SIGNER.match(L[i][2]) and len(L[i][2]) <= 40
                  and any("№" in x[2] for x in L[i:i + 6])), None)
        if k is None:
            return None
        m = next(i for i in range(k, len(L)) if "№" in L[i][2])
    pts = _decided_points(L, g, k)
    out = [_piece("heading", s, L[g][0], A) if g else None]
    if pts:
        # the deciding words stay the chunk's provision; each numbered point is a provision
        out.append(dict(_piece("provision", L[g][0], L[pts[0][0]][0], A), orig=True))
        base = list(c.get("path") or [])[:-1]
        for j, (i, n) in enumerate(pts):
            end = L[pts[j + 1][0]][0] if j + 1 < len(pts) else L[k][0]
            # the index states the decision as one provision: the points are not counted again
            out.append(_piece("provision", L[i][0], end, A, label="%d." % n, path=base + ["art:%d" % n],
                              count=False, point=True))
    else:
        out.append(dict(_piece("provision", L[g][0], L[k][0], A), orig=True))
    out.append(_piece("signature", L[k][0], L[m][1], A))
    if m + 1 < len(L):
        out.append(_piece("note", L[m + 1][0], e, A))
    return _seq(out)


def _lead_heading(A, s, e, c):
    """An article file whose first lines, before "Art. N.", are capital headings (an annex's
    "ALLEGATO" and its title): those lines are a heading, the article starts at its label."""
    L = _lines(A, s, e)
    j = next((i for i, x in enumerate(L[:4]) if LEAD_ART.match(x[2])), None)
    if not j:
        return None
    if ((c.get('file') or '').endswith('/articulo-1.md') and c.get('path') == ['art:1']
            and any(r.quoted for r in boundaries._rows(A[s:L[j][1]].decode('utf-8'), 'CR'))):
        return
    # capital heading lines, or division lines with their title ("CAPÍTULO II. De la cobertura")
    if not all(DIV_LINE.match(x[2]) and len(x[2]) <= 200 for x in L[:j]) and \
            any(re.search(r"[a-zà-ÿ]", x[2]) for x in L[:j]):
        return None
    return _seq([_piece("heading", s, L[j][0], A), dict(_piece("provision", L[j][0], e, A), orig=True)])


def _covers(A, s, e, pieces):
    """Pieces in order, not overlapping, and every non-blank byte of [s, e) owned."""
    pos = s
    for p in pieces:
        if p["s"] < pos or p["e"] <= p["s"] or p["e"] > e:
            return False
        if "children" in p and not _covers(A, p["s"], p["e"], p["children"]):
            return False
        pos = p["e"]
    owned = [(p["s"], p["e"]) for p in pieces]
    return all(trim(A, a, b) is None for a, b in span_close.unowned(s, e, owned))


# Narrow closing formulae in final article files, including multi-article sources.
# A subsequent enactment is not part of the signatures.
EXECUTION = re.compile(r"^(?:Dat[oa] dalla Nostra Residenza\b|Publique-se e cumpra-se\b|"
                       r"Dad[oa] en (?:la ciudad de Santo Domingo|Santo Domingo|la Sala de Sesi\w+\b))", re.I)
AFTER_EXEC = re.compile(r"^#*\s*(?:art(?:[íi]culo|icolo|igo|\.)\s*\d|cap[íi]tulo\s+[IVX\d]|"
                        r"(?:anex[oa]|allegato|reglamento|regulamento|accordo|convenzione)\b)", re.I)


def execution(A, s, e, c):
    if not any(b in A[s:e] for b in (b"Nostra Residenza", b"Santo Domingo", b"Sala de Sesi",
                                      b"SALA DE SESI", b"SANTO DOMINGO", b"Publique-se", b"Poder Ejecutivo")):
        return None
    L = _lines(A, s, e)
    for j in range(1, len(L)):
        t = L[j][2]
        if not EXECUTION.match(t):
            if not (j == len(L) - 1 and re.search(r"Comun[ií]quese al Poder Ejecutivo\.?$", L[j-1][2], re.I)
                    and len(t) <= 200 and t.isupper() and re.fullmatch(r"[^\d]+ [—–-] [^\d]+", t)):
                continue
        if e - L[j][0] > 6000 or any(AFTER_EXEC.match(x[2]) for x in L[j+1:]):
            return None
        p = j - int(j > 1 and bool(re.fullmatch(r"[—–-]\s*\d+\s*[—–-]", L[j-1][2])))
        parts = _seq([_piece("provision", s, L[p][0], A, orig=True),
                      _piece("furniture", L[p][0], L[j][0], A), _piece("signature", L[j][0], e, A)])
        return parts if _covers(A, s, e, parts) else None


def _chapter_section(A, s, e, c):
    if not A.startswith(b"## ", s):
        return None
    L = _lines(A, s, e)
    if not re.match(r"^## (?:Kapittul|Kapittel|Kapitel)\s+[\dIVX]+\b", L[0][2]):
        return None
    j = 1
    while j < len(L) and j <= 3 and re.fullmatch(r"## .{1,180}", L[j][2]):
        j += 1
    m = j < len(L) and re.match(r"^§\s*\d+[a-z]?\b", L[j][2])
    if m:
        return [_piece("heading", s, L[j][0], A), _piece("provision", L[j][0], e, A, orig=True, label=m[0])]


# A bare article number in the main series can be the entire line. In
# supplements require a caption or a printed omission/deletion. In particular
# 제7조제1항 and 제7조를 ... are operands, not the opening of article 7.
_K_LABEL = r"(제\s*([1-9]\d{0,3})\s*조(?:의([1-9]\d{0,3}))?)"
K_ART = re.compile(_K_LABEL + r"\s*(?:\([^()]{1,100}\)|"
                   r"(?:(?:부터|내지|및|~)\s*제\s*(\d{1,4})\s*조(?:\s*까지)?\s*)?"
                   r"(?:생략|삭제)(?:\s*<[^<>]{1,80}>)?$)")
_K_EMPTY = re.compile(_K_LABEL + r"$")
_K_HEAD = re.compile(r"부\s*칙\s*(?:\([^()]{1,160}\)\s*)?<[^<>]+>(?:\s*\(.+\))?$")
_K_DATE = re.compile(r"부\s*칙\s*<법률 제([1-9]\d{0,6})호, (\d{4})\. (\d\d?)\. (\d\d?)\.>(?:\s*\(.+\))?$")
_K_DIV = re.compile(r"(제\d{1,3}[편장절관](?:의\d{1,3})?)\s+[^.]{1,80}$")
_K_INSERT = re.compile(r"다음과\s*같이\s*(?:한다|신설한다|개정한다|변경한다)[.:。]?$")


def _kr_run(A, L, e, scope):
    """One monotone sequence. An omission range owns one extent, not N."""
    start = int(bool(scope))
    last = (0, 0)
    anchors = []
    inserted = set()
    for i in range(start, len(L)):
        a, _, t = L[i]
        if scope and _K_INSERT.search(t) and not K_ART.match(t):
            # The instruction may introduce several numbered clauses, with
            # intervening prose or even a new chapter heading.
            inserted = {(int(n), int(sub or 0)) for _, n, sub in re.findall(_K_LABEL, t)}
            span = re.search(r"제(\d{1,4})조의(\d{1,4})\s*내지\s*제\1조의(\d{1,4})", t)
            if span and 0 < int(span[3]) - int(span[2]) < 100:
                inserted.update((int(span[1]), k) for k in range(int(span[2]), int(span[3])+1))
            continue
        if not t.startswith("제"):
            continue
        if not scope and (d := _K_DIV.fullmatch(t)):
            anchors.append((a, "heading", dict(printed_division=d[1], role="division_heading")))
            continue
        m = K_ART.match(t) or (not scope and _K_EMPTY.fullmatch(t))
        if not m:
            continue
        if i and _K_INSERT.search(L[i-1][2]):
            # Text inserted by an amendment belongs to the amending article,
            # even if the proposed number is the next in the outer series.
            continue
        n, sub = int(m[2]), int(m[3] or 0)
        if (n, sub) in inserted and m[3]:
            continue
        inserted.clear()
        if (n, sub) <= last or (not last[0] and ((scope and i != start) or (n, sub) != (1, 0))):
            return
        end = int(m[4]) if m.re is K_ART and m[4] else n
        # Gaps occur in abridged supplements. Do not take a jumping
        # replacement subarticle as the continuation of that supplement.
        if end < n or (scope and sub and n > last[0] + 1):
            return
        last = (end, sub)
        key = f"art:{n}" + (f"-{sub}" if sub else "")
        anchors.append((a, "provision", dict(path=scope + [key], label=m[1])))
    if not last[0] or (not scope and (anchors[0][0] != L[0][0] or anchors[-1][1] != "provision")):
        return
    if scope:
        anchors.insert(0, (L[0][0], "heading", {}))
    return [_piece(kind, a, anchors[i+1][0] if i+1 < len(anchors) else e, A, **kw)
            for i, (a, kind, kw) in enumerate(anchors)]


def _supplement(A, s, e, c):
    if not (c.get("path") and c["path"][-1].startswith("buchik:")):
        return None
    L = _lines(A, s, e)
    if L and _K_HEAD.fullmatch(L[0][2]) and not any(_K_HEAD.fullmatch(t) for _, _, t in L[1:]):
        return _kr_run(A, L, e, c["path"])


def _kr_edition(A, s, e):
    """Single-member law. Match the sibling-file date/number convention."""
    L = _lines(A, s, e)
    blocks, seen = [], set()
    for i, (_, _, t) in enumerate(L):
        if not re.match(r"부\s*칙\s*(?:<|\()", t):
            continue
        h = _K_DATE.fullmatch(t)
        if not h or not 1 <= int(h[3]) <= 12 or not 1 <= int(h[4]) <= 31:
            return
        key = f"buchik:{h[2]}{int(h[3]):02}{int(h[4]):02}-{h[1]}"
        if key in seen:
            return
        seen.add(key)
        blocks.append((i, key))
    if not blocks or not blocks[0][0]:
        return
    i = blocks[0][0]
    out = _kr_run(A, L[:i], L[i][0], [])
    if not out:
        return
    for j, (lo, key) in enumerate(blocks):
        hi = blocks[j+1][0] if j+1 < len(blocks) else len(L)
        stop = L[hi][0] if hi < len(L) else e
        # Unnumbered commencement remains operative, as in a buchik member.
        out.extend(_kr_run(A, L[lo:hi], stop, [key]) or
                   [_piece("provision", L[lo][0], stop, A, path=[key])])
    if _covers(A, s, e, out):
        return out


def _following_regulation(A, s, e, c):
    """An approving decree, sole additional provision, execution, then regulation articles."""
    if b"REGLAMENTO DE" not in A[s:e]:
        return None
    L = _lines(A, s, e)
    h = next((i for i, x in enumerate(L) if re.fullmatch(r"DISPOSICI[ÓO]N COMPLEMENTARIA [A-ZÁÉÍÓÚ ]+", x[2])), None)
    if not h or h+2 >= len(L) or not re.match(r"^[ÚU]nica\.-", L[h+1][2]):
        return None
    z = next((i for i, x in enumerate(L) if x[2].startswith("Dado en la Casa de Gobierno")), None)
    r = next((i for i, x in enumerate(L) if x[2].startswith("REGLAMENTO DE")), None)
    if not (z and r and h+1 < z < r < len(L)-2 and CHAPTER.match(L[r+1][2])):
        return None
    arts = [(i, m) for i, x in enumerate(L) if i > r and (m := re.match(r"^(Art[íi]culo (\d+))\.-", x[2]))]
    if not arts or [int(m[2]) for _, m in arts] != list(range(1, len(arts)+1)):
        return None
    if any(CHAPTER.match(x[2]) for x in L[r+2:]) or arts[0][0] > r+4:
        return None
    out = [_piece("provision", s, L[h][0], A, orig=True), _piece("heading", L[h][0], L[h+1][0], A),
           _piece("provision", L[h+1][0], L[z][0], A, path=c["path"] + ["disp:unica"], label=L[h+1][2][:5]),
           _piece("signature", L[z][0], L[r][0], A), _piece("heading", L[r][0], L[r+1][0], A),
           _piece("heading", L[r+1][0], L[arts[0][0]][0], A)]
    for k, (i, m) in enumerate(arts):
        end = L[arts[k+1][0]][0] if k+1 < len(arts) else e
        out.append(_piece("provision", L[i][0], end, A, label=m[1], path=["reglamento", f"art:{m[2]}"]))
    return out


# Do not infer runs from numbered references alone. Require a publisher frame,
# a single line grammar and one ordered series in the entire file (or attachment).
RUN_DIV = re.compile(r"^(?:CHAPTER|CHAPITRE|PART|SEÇÃO|SECTION|CAPÍTULO|TÍTULO)\s+"
                     r"(?:[IVXLC]+|\d+)\b[.:]?", re.I)
RUN_SIGN = re.compile(r"^(?:Fait à Kinshasa|IN WITNESS WHEREOF|Done (?:in duplicate|at\b)|Palácio\b)", re.I)
RUN_APPEND = re.compile(r"^ANNEX\s+\d+\.?$")
BR_RUN = re.compile(r"^(Art\.\s+(\d{1,4})(?:º|°|\.))(?=\s|$)")
RS_RUN = re.compile(r"^(Члан\s+(\d{1,4})\.)(?=\s|$)")
CR_RUN = re.compile(r"^(Artículo\s+(\d{1,4})(?:º|°|\.|:))(?=[.\s—–-]|$)")
DJ_RUN = re.compile(r"^(?:#\s+)?(Art\.?\s+(\d{1,4})\.?)(?:\s+[—–-]|$)")
CD_RUN = re.compile(r"^(Article\s+(\d{1,4})(?:\s+er)?)(?:\s*:)?$")
EN_RUN = re.compile(r"^((?:Article|ARTICLE)\s+(\d{1,4}))$")
PATTERNS.extend([RUN_DIV, RUN_SIGN, RUN_APPEND, BR_RUN, RS_RUN, CR_RUN, DJ_RUN, CD_RUN, EN_RUN])


TR_RUN = re.compile(r'^(MADDE\s+(\d{1,4}))\s+[–—-]\s*\(')
TR_CHAPTER = re.compile(r'^\S+ BÖLÜM$')
BR_ATTACHED = re.compile(r'^.{1,170}, ANEXA À RESOLUÇÃO (?:BCB )?N[º°]')
PATTERNS.extend([TR_RUN, TR_CHAPTER, BR_ATTACHED])


def _attached_section(A, children):
    """The nested article may itself be followed by a division before EOF.
    Require the entire remainder to be exactly a section and its caption,
    with a closed article and earlier printed divisions inside the annex.
    """
    article = children[-1]
    if not any(p.get('role') == 'division_heading' for p in children[:-1]):
        return
    lines = _lines(A, article['s'], article['e'])
    if (len(lines) < 3 or not BR_RUN.match(lines[0][2])
            or not lines[-3][2].endswith('.') or lines[-3][2].endswith('..')
            or not re.fullmatch(r'(?:Seção|SEÇÃO) [IVX]+', lines[-2][2])
            or not _heading_caption(lines[-1][2])
            or not re.fullmatch(r'(?:D[ao]s?|D[AO]S?) [^\W\d_]+(?: [^\W\d_]+)*', lines[-1][2])
            or any(re.search('[«»“”„"]', text) or boundaries._FLAT_EDIT.search(text)
                   for _, _, text in lines)):
        return
    parts = _next_heading(A, article['s'], article['e'], article)
    if (parts and len(parts) == 2 and parts[1]['kind'] == 'heading'
            and parts[1]['s'] == lines[-2][0] and parts[1]['e'] == article['e']):
        article['e'] = parts[0]['e']
        children.append(dict(parts[1], role='division_heading'))


def _attached(A, s, e, L, path):
    """A closing article, signature and separately numbered attachment.
    Preserve both labels even when the attachment restarts at the same number."""
    title = next((i for i in range(2, min(len(L), 8)) if BR_ATTACHED.match(L[i][2])), None)
    if title is None:
        return
    a = L[title + 1][0] if title + 1 < len(L) else e
    first = next((m for x in L[title+1:title+9] if (m := BR_RUN.match(x[2]))), None)
    if not first:
        return
    addr = 'art:' + first[2]
    ch = _label_below(A, a, e, {'path': [addr]})
    if not ch:
        return
    ch[-1].pop('orig')
    ch[-1].update(path=path + ['ann:1', addr], label=first[1])
    _attached_section(A, ch)
    start = L[title][0]
    ch.insert(0, _piece('heading', start, a, A))
    return [_piece('provision', s, L[1][0], A, orig=True),
            _piece('signature', L[1][0], start, A),
            _piece('annex', start, e, A, children=ch)]


# The key for a first-article member does not always mean the text starts
# with its label. Retain OCR-era label spellings exactly, including § for °.
_CR_FIRST = re.compile(r'^(ART[ÍÖI]CULO\s+(?:[Ú£U]nico|1(?:\s*[º°§o])?))(?=[.\s—–-]|$)', re.I)
_CR_TREATY = re.compile(r'^(Art[í¡i]culo (\d{1,3})[º°§])(?=[.\s—–-]|$)')
_CI_NEXT = re.compile(r'ACTE[§S] DES INSTITUTIONS\b.*\bDECRET\b')
_NYC_SEC = re.compile(r'^((?:Section|§) (\d{1,3})\.)(?=\s)')
_DE_RUN = re.compile(r'^(Artikel (\d{1,4}))$')
PATTERNS.extend([_CR_FIRST, _CR_TREATY, _CI_NEXT, _NYC_SEC, _DE_RUN])


def _ordered(A, L, e, start, pat, path, key):
    hits = [(i, m[1], int(m[2])) for i in range(start, len(L)) if (m := pat.match(L[i][2]))]
    if len(hits) < 2 or any(k != num for k, (_, _, num) in enumerate(hits, 1)):
        return None
    return [_piece('provision', L[i][0], L[hits[num][0]][0] if num < len(hits) else e, A,
                   label=label, path=path + [key + str(num)]) for i, label, num in hits]


_BG_PAR = re.compile(r'^(§\s*(\d{1,4})\.)(?=\s|$)')
_TR_ACT = re.compile(r'^((?:Madde|MADDE)\s+(\d{1,4}))\s*[–—-](?=\s|$)')
_TR_NO = re.compile(r'^Kanun (?:M|No)\s*[:.]\s*\d+\b')
_MD_ACT = re.compile(r'^(Articolul (\d{1,4})\.)(?=\s|$)')
_RS_ACT = re.compile(r'^(Члан (\d{1,4})\.)$')
_CR_FORM = re.compile(r'(?:^(?:DECRETAN?|ACUERDAN):?|(?:^|, )RESUELVE:)$', re.I)
PATTERNS.extend([_BG_PAR, _TR_ACT, _TR_NO, _MD_ACT, _RS_ACT, _CR_FORM])


def _ratification(A, s, e, L, labels):
    """A ratification with its own third article *after* the treaty.

    Require both introductions, a named separate text and a return to the
    outer enactment. The repeated numerals are not repeated addresses.
    """
    if len(labels) < 6 or [m[2] for _, m in labels[:3]] != ['1', '2', '1']:
        return
    a, b, inner = (i for i, _ in labels[:3])
    z, last = labels[-1]
    if not (a+1 < b and b+2 < inner and z+1 < len(L) and last[2] == '3'
            and L[a+1][2].startswith('Потврђује се ') and L[b+1][2].startswith('Текст ')
            and L[z+1][2].startswith('Овај закон ступа на снагу')):
        return
    title = next((i for i in range(b+2, inner) if L[i][2] in ('УГОВОР', 'СПОРАЗУМ')), None)
    if title is None:
        return
    end = L[z][0]
    arts = _ordered(A, L[:z], end, title, _RS_ACT, ['art:2', 'q1'], 'art:')
    if not arts:
        return
    return _seq([_piece('preamble', s, L[a][0], A),
                 _piece('provision', L[a][0], L[b][0], A, label=labels[0][1][1], path=['art:1']),
                 _piece('provision', L[b][0], L[title][0], A, label=labels[1][1][1], path=['art:2']),
                 _quote([_piece('preamble', L[title][0], arts[0]['s'], A)] + arts),
                 _piece('provision', end, e, A, label=last[1], path=['art:3'])])


def _act_file(A, s, e, addr):
    """One enactment stored as a member instead of a folder of articles."""
    L = _lines(A, s, e)
    if len(L) < 3:
        return
    top = L[0][2]
    key = 'art:'
    if (addr == 'text-text' and top.startswith(('ПОСТАНОВЛЕНИЕ №', 'УКАЗ №'))
            and any(t in ('ПОСТАНОВИ:', 'ПОСТАНОВЯВАМ:') for _, _, t in L[:12])):
        pat, key = _BG_PAR, 'par:'
    elif addr == 'as-enacted' and any(_TR_NO.match(t) for _, _, t in L[:30]):
        # Do not commit a strict prefix if there is a further printed
        # number touching its body. The edition binder checks the whole run.
        if any(_TR_JOIN.match(t) for _, _, t in L):
            return
        pat = _TR_ACT
    elif (addr == 'text' and top.startswith('# Legea nr.')
          and any(t.startswith('Parlamentul adoptă prezenta lege') for _, _, t in L[:20])):
        pat = _MD_ACT
        rat = [i for i, (_, _, t) in enumerate(L) if t.startswith('Art. 1. – Se ratifică ')]
        if len(rat) == 1 and sum(t.startswith(('Art. ', 'Articolul ')) for _, _, t in L) == 1:
            at = L[rat[0]][0]
            return [_piece('preamble', s, at, A), _piece('provision', at, e, A, label='Art. 1.', path=['art:1'])]
    elif addr == 'text' and (top == 'Члан 1.' or top.replace(' ', '').startswith('ПРЕДЛОГ')):
        labels = [(i, m) for i, (_, _, t) in enumerate(L) if (m := _RS_ACT.match(t))]
        if sum(m[2] == '1' for _, m in labels) > 1:
            return _ratification(A, s, e, L, labels)
        # In amending bills an inline Члан reference is not an outer label.
        if top == 'Члан 1.' or len(labels) < 3:
            return
        pat = _RS_ACT
    else:
        return
    arts = _ordered(A, L, e, 0, pat, [], key)
    if arts and s < arts[0]['s']:
        return _seq([_piece('preamble', s, arts[0]['s'], A)] + arts)


def _first_member(A, s, e, c):
    if c.get('path') != ['art:1']:
        return
    L = _lines(A, s, e)
    if not L or _CR_FIRST.match(L[0][2].lstrip('# ')):
        return
    for i in range(1, min(len(L) - 1, 90)):
        t = L[i][2]
        if not _CR_FORM.search(t):
            continue
        # A short title of the enactment may intervene. Never cross an
        # earlier numbered label or bind a cross-reference in the title.
        at = next((j for j in range(i+1, min(len(L), i+10))
                   if L[j][2].upper().startswith(('ARTÍCULO ', 'ARTICULO ', 'ARTÖCULO '))), None)
        if at is None or any(len(x[2]) > 180 for x in L[i+1:at]):
            continue
        m = _CR_FIRST.match(L[at][2])
        if not m:
            return
        # A ratification may include the entire agreement with its own
        # numbering beginning at 1. Scope those addresses under the act.
        rest, end = [], e
        q = next((j+1 for j in range(at, min(len(L)-1, at+24))
                  if L[j][2].endswith('es como sigue:') and L[j+1][2].startswith(('"', '«'))), None)
        if q:
            arts = _ordered(A, L, e, q, _CR_TREATY, c['path'] + ['q1'], 'art:')
            if arts:
                end = L[q][0]
                rest.append(_quote([_piece('preamble', end, arts[0]['s'], A)] + arts))
        return _seq([_piece('preamble', s, L[i][0], A),
                     _piece('enacting_words', L[i][0], L[i][1], A),
                     _piece('preamble', L[i][1], L[at][0], A),
                     _piece('provision', L[at][0], end, A, orig=True, label=m[1])]) + rest


def _front_article(A, s, e, c):
    L = _lines(A, s, e)
    if len(L) >= 2 and L[0][2] == '# Préambule' and L[1][2].startswith('Art, 1er, '):
        return [_piece('preamble', s, L[1][0], A, orig=True),
                _piece('provision', L[1][0], e, A, label='Art, 1er', path=['art:1'])]


def _second_act(A, s, e, c):
    if c.get('path') != ['sig'] or A.find(b'Article premier.', s, e) < 0:
        return
    L = _lines(A, s, e)
    if L[0][2] != '# Signatures':
        return
    for i in range(2, min(20, len(L) - 1)):
        if not (L[i][2].endswith('DECRETE:') and L[i+1][2].startswith('Article premier. - ')):
            continue
        for u, v, _ in L[1:i]:
            m = _CI_NEXT.search(A[u:v].decode())
            if m:
                a = u + A[u:v].index(m[0].encode())
                b = A.rindex(b'DECRETE:', L[i][0], L[i][1])
                return [_piece('signature', s, a, A, orig=True),
                        _quote([_piece('preamble', a, b, A), _piece('enacting_words', b, L[i][1], A),
                                _piece('provision', L[i+1][0], e, A, label='Article premier',
                                       path=c['path'] + ['q1', 'art:1'])])]


def _local_law(A, s, e, c):
    if c.get('path') not in (['text-text'], ['text']) or A.find(b'LOCAL LAWS', s, e) < 0:
        return
    L = _lines(A, s, e)
    if L[0][2] != 'LOCAL LAWS' or not any('THE CITY OF NEW YORK' in t for _, _, t in L[:4]):
        return
    for i in range(1, min(70, len(L)-1)):
        if L[i][2] == 'Be it enacted by the Council as follows:' and L[i+1][2].startswith('Section 1. '):
            arts = _ordered(A, L, e, i+1, _NYC_SEC, [], 'sec:')
            if arts:
                return [_piece('preamble', s, L[i][0], A), _piece('enacting_words', L[i][0], L[i][1], A)] + arts


def _framed_run(A, s, e, kind, path):
    if not path or len(path) != 1 or kind not in ('provision', 'annex', 'signature'):
        return
    if kind == 'provision' and path[0] in ('text-text', 'text', 'as-enacted'):
        run = _act_file(A, s, e, path[0])
        if run:
            return run
    if kind == 'provision' and path[0] in ('text-text', 'text'):
        law = _local_law(A, s, e, {'path': path})
        if law:
            return law
    if not any(A.find(b, s, e) >= 0 for b in (b'Art', b'ARTICLE ', b'MADDE ', 'Члан '.encode())):
        return
    L = _lines(A, s, e)
    if len(L) < 3:
        return
    first = L[0][2]
    top = path[0]
    start, signed, prefix, base = 0, None, [], 1
    if kind == 'annex' and first.startswith('REGULAMENTO D'):
        pat, prefix = BR_RUN, path
    elif kind == 'annex' and re.match(r'^\d+\. melléklet\b', first):
        pat, prefix = EN_RUN, path
    elif top == 'text' and first.startswith(('LEI Nº', 'Ato Declaratório')):
        pat = BR_RUN
    elif top == 'text' and first.replace(' ', '').startswith('ПРЕДЛОГ'):
        pat = RS_RUN
    elif top == 'art:1' and any(x[2].startswith(('REGLAMENTO D', 'Título I', 'Capítulo I')) for x in L[:60]):
        pat = CR_RUN
    elif top.startswith('art:') and TR_CHAPTER.fullmatch(first) and top[4:].isdigit():
        base, pat = int(top[4:]), TR_RUN
    elif top.startswith('art:') and BR_RUN.match(first) and 'entra em vigor' in first:
        return _attached(A, s, e, L, path)
    elif top.startswith('art:') and first.startswith('# Art. ') and top[4:].isdigit():
        base, pat = int(top[4:]), DJ_RUN
    elif top.startswith('art:') and first.startswith('# Article '):
        signed = next((i for i, x in enumerate(L[:30]) if x[2].startswith('Fait à Kinshasa')), None)
        if signed is None:
            return
        start = next((i for i, x in enumerate(L[:50]) if i > signed and
                      x[2].startswith(('Décret n°', 'REPUBLIQUE DEMOCRATIQUE DU CONGO'))), None)
        pat = CD_RUN
    elif top.startswith('art:') and re.match(r'^Art\. \d+[°º] - Comuníquese', first):
        signed, pat = 1, BR_RUN
        start = next((i for i, x in enumerate(L[:12]) if x[2].startswith('CONVENCION SOBRE ')), None)
    elif kind == 'signature' and first.startswith('Razglašam '):
        german = any(x[2].startswith('Die Regierung der Republik Slowenien') for x in L[:50])
        if not german and not any(x[2].startswith('HAVE AGREED AS FOLLOWS') for x in L[:50]):
            return
        start = next((i for i, x in enumerate(L[:25]) if x[2].startswith('Vlada Republike Slovenije ')), None)
        pat = _DE_RUN if german else EN_RUN
    else:
        return
    if start is None:
        return
    if start:
        prefix = path + ['q1']
    arts = [(i, int(m[2]), m[1]) for i in range(start, len(L)) if (m := pat.match(L[i][2]))]
    if len(arts) < (2 if pat is BR_RUN else 3) or arts[0][1] != base:
        return
    for (_, a, _), (_, b, _) in zip(arts, arts[1:]):
        if b != a + 1 and not (pat is DJ_RUN and len(arts) >= 20 and b == a + 2):
            return
    if pat is DJ_RUN and arts[0][0] != 0:
        return
    divs, end = [], len(L)
    for i in range(start, len(L)):
        text = L[i][2]
        if RUN_SIGN.match(text) or RUN_APPEND.match(text):
            end = i
            break
        if len(text) <= 200 and (TR_CHAPTER.fullmatch(text) if pat is TR_RUN else RUN_DIV.match(text)):
            divs.append(i)
    if end <= arts[-1][0]:
        return
    # Each division precedes an article or another division. Include a
    # following caption, not intervening legislative prose, in the heading.
    if pat is TR_RUN:
        # A MADDE caption is the short line immediately above the label,
        # distinct from the chapter and its caption. No caption is required.
        fixed = set(divs) | {i + 1 for i in divs} | {i for i, _, _ in arts}
        arts = [(i - 1 if i and i - 1 not in fixed and _heading_caption(L[i-1][2]) else i, n, label)
                for i, n, label in arts]
    stops = {i: (n, label) for i, n, label in arts}
    stops.update({i: None for i in divs})
    order = sorted(stops) + [end]
    body = []
    if start < order[0]:
        if kind == 'annex':
            body.append(_piece('heading', L[start][0], L[start][1], A))
            body.append(_piece('preamble', L[start][1], L[order[0]][0], A))
        else:
            body.append(_piece('preamble', L[start][0], L[order[0]][0], A))
    for i, j in zip(order, order[1:]):
        stop = L[j][0] if j < len(L) else e
        if stops[i]:
            n, label = stops[i]
            piece = _piece('provision', L[i][0], stop, A, path=prefix + ['art:' + str(n)], label=label)
            if piece['path'] == path:
                piece['orig'] = True
            body.append(piece)
        else:
            k = i + 1
            if (pat is TR_RUN or RUN_DIV.fullmatch(L[i][2])) and k < j and _heading_caption(L[k][2]):
                k += 1
            body.append(_piece('heading', L[i][0], L[k - 1][1], A))
            if k < j:
                body.append(_piece('note', L[k][0], stop, A))
    if end < len(L):
        annexes = [i for i in range(end, len(L)) if RUN_APPEND.match(L[i][2])] + [len(L)]
        body.append(_piece('signature', L[end][0], L[annexes[0]][0] if annexes[0] < len(L) else e, A))
        for i, j in zip(annexes, annexes[1:]):
            body.append(_annex(A, L[i:j], L[j][0] if j < len(L) else e))
    if start:
        return _seq([_piece(kind, s, L[signed or start][0], A, orig=True),
                     _piece('signature', L[signed][0], L[start][0], A) if signed else None, _quote(body)])
    if kind == 'annex':
        return [_piece('annex', s, e, A, children=_seq(body))]
    return _seq(body)


_AD_ART = re.compile(r'^(Article (\d{1,4}))(?:$|\.\s+[A-ZÀ-ÖØ-Þ])')
_HU_PAR = re.compile(r'^((\d{1,4})\.\s*§)(?=\s|$)')
_PT_ACT = re.compile(r'^(?:Decreto Regulamentar|Portaria) n\.º \d+/\d+\b')
_PT_ART = re.compile(r'^(Artigo (\d{1,4})\.º)$')
PATTERNS.extend([_AD_ART, _HU_PAR, _PT_ACT, _PT_ART])


def _single_bill_chunk(c, f, key):
    return (c.get('file') == f and c.get('path') == [key] and 'context' not in c
            and not any(c.get(k) for k in ('contents', 'form', 'reserved', 'join', 'label_raw')))


def _bill_companion(files, by_file):
    """Only the separate reasons member of a two-file, numbered draft."""
    if len(files) != 2 or len(by_file) != 2:
        return
    pair = {f: A for f, _, _, _, A, _ in files}
    for f, A in pair.items():
        if not re.fullmatch(r'predlog/\d{1,2}/\d+-\d{2}/tekst\.md', f):
            continue
        g = f.removesuffix('tekst.md') + 'obrazlozenje.md'
        if (g not in pair or len(by_file.get(g, [])) != 1 or len(by_file.get(f, [])) != 1
                or not _single_bill_chunk(by_file[f][0], f, 'text')
                or not _single_bill_chunk(by_file[g][0], g, 'obrazlozenje')):
            return
        rows = [t for _, _, t in _lines(A, 0, len(A))]
        if ('Члан 1.' not in rows[1:20] or not rows[-1].startswith('Овај закон ступа на снагу ')
                or not rows[-1].endswith('.')):
            return
        first = rows.index('Члан 1.')
        title = ''.join(rows[:first]).replace(' ', '')
        if not title.startswith('ПРЕДЛОГЗАКОНО') or not title.isupper():
            return
        for i in range(first+1, len(rows)-1):
            if re.fullmatch(r'Члан \d+\.', rows[i]):
                if i > first+1 and rows[i] == 'Члан 2.':
                    return g
                return


def _short_amendment(A, s, e):
    """Two-article draft: an express amendment and the law's own commencement."""
    if A[:s].strip() or A[e:].strip():
        return
    L = _lines(A, s, e)
    rows = [t for _, _, t in L]
    if (len(L) < 6 or rows[-2] != 'Члан 2.' or 'Члан 1.' not in rows[1:-3]
            or not re.fullmatch(r'Овај закон ступа на снагу (?:(?:осмог|наредног) дана од дана|даном) '
                                r'објављивања у „Службеном гласнику Републике Србије[”ˮ]\.', rows[-1])):
        return
    first = rows.index('Члан 1.')
    if not re.match(r'ПРЕДЛОГЗАКОНО(?:ИЗМЕНИ|ДОПУНИ|ИЗМЕНАМА)ЗАКОНАО[А-ЯЂЈЉЊЋЏ]',
                    ''.join(rows[:first]).replace(' ', '')):
        return
    instruction = rows[first+1]
    if (not re.match(r'У Закону [оo] .+ \(„Службени гласник РС[”ˮ], бр(?:\.|ој) \d+/\d+', instruction)
            or not re.search(r'\)\s*,? (?:у )?члану? \d+', instruction)):
        return
    # No open quotation can straddle the two labels. A separately
    # printed replacement remains a quote, never another outer article.
    plain, pairs = re.subn(r'„[^„”ˮ“«»"]+[”ˮ]', '„', instruction)
    if re.search(r'[”ˮ“«»"]', plain) or pairs != plain.count('„'):
        return
    out = [_piece('preamble', s, L[first][0], A),
           _piece('provision', L[first][0], L[first+1][1], A, label=rows[first], path=['art:1'])]
    if first+4 == len(L):
        if not re.search(r' (?:речи?: „,? замењуј[еу] се реч(?:ју|има): ?„|'
                         r'(?:речи?: „|(?:члан|став) \d+\.) брише се)\.$', plain):
            return
    elif first+5 == len(L):
        if not (re.search(r'(?:став \d+\. мењ[аa] се и гласи|додаје се став \d+[.,]? који гласи):$', instruction)
                and re.fullmatch(r'„[А-ЯЂЈЉЊЋЏ][^„”ˮ“«»"]+\.[”ˮ]\.?', rows[first+2])
                and not rows[first+2].startswith(('„Члан ', '„ПРИЛОГ', '„ОБРАЗАЦ'))):
            return
        out.append(_quote([_piece('note', L[first+2][0], L[first+2][1], A)]))
    else:
        return
    return out + [_piece('provision', L[-2][0], e, A, label=rows[-2], path=['art:2'])]


def _bill_reasons(A, s, e):
    """Explanatory chapters, comparative extract and compliance forms, not a second bill."""
    L = _lines(A, s, e)
    if len(L) < 9 or L[0][2].replace(' ', '') != 'ОБРАЗЛОЖЕЊЕ':
        return
    ranks = ('I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII')
    required = (r'УСТАВНИ ОСНОВ', r'РАЗЛОЗИ ЗА ДОНОШЕЊЕ ЗАКОНА', r'ОБЈАШЊЕЊ[ЕА]',
                r'(?:ПРОЦЕНА (?:ФИНАНСИЈСКИХ|ИЗНОСА ФИНАНСИЈСКИХ)|ФИНАНСИЈСКА СРЕДСТВА)')
    n, cuts, tail = 0, [(0, 'title')], set()
    for i, (_, _, text) in enumerate(L[1:], 1):
        t = ' '.join(text.split())
        number = re.match(r'^([IVXL]+)\.(?: |$)', t)
        if number:
            if (n == len(ranks) or number[1] != ranks[n] or tail & {'survey', 'form', 'table'}
                    or (not n and i != 1)):
                return
            t = t[number.end():]
            n += 1
            if n <= 4:
                if not re.match(required[n-1] + r'\b', t):
                    return
                cuts.append((i, 'section'))
                continue
        if re.match(r'^ПРЕГЛЕД ОДРЕДАБА\b', t):
            tag = 'survey'
        elif re.match(r'^АНАЛИЗА ЕФЕКАТА\b', t):
            tag = 'analysis'
        elif re.match(r'^(?:ОБРАЗАЦ ИЗЈАВЕ|ИЗЈАВ[АA]) О УСКЛАЂЕНОСТИ ПРОПИСА\b', t):
            tag = 'form'
        elif re.match(r'^ТАБЕЛА УСКЛАЂЕНОСТИ\b', t.upper()):
            tag = 'table'
        elif number and re.match(r'^РАЗЛОЗИ (ЗА|ЗБОГ)\b', t):
            cuts.append((i, 'section'))
            continue
        elif (number or t.upper().startswith(('#', 'ПРИЛОГ', 'ОБРАЗАЦ', 'ИЗЈАВА О ', 'ИЗЈАВA О ', 'ТАБЕЛА ',
                                             'ТАБЕЛЕ УСКЛАЂЕНОСТИ', 'ПРЕГЛЕД ОДРЕДБ'))
              or ('survey' not in tail and re.fullmatch(r'Члан \d+\.', t))
              or t.replace(' ', '') == 'ЗАКОН'
              or t.replace(' ', '').startswith(('ПРЕДЛОГ', 'ОБРАЗЛОЖЕЊЕ'))):
            return
        else:
            continue
        if n < 4 or tag in tail or 'table' in tail or ('form' in tail and tag != 'table'):
            return
        cuts.append((i, tag))
        tail.add(tag)
    if n < 4:
        return
    pieces = []
    for (a, tag), (b, _) in zip(cuts, cuts[1:] + [(len(L), '')]):
        if tag != 'title' and b <= a+1:
            return
        stop = L[b-1][1]
        if tag == 'survey':
            # The heading often wraps; uppercase chapter titles *after* its
            # concluding verb belong to the extract, not to the heading.
            for j in range(a, min(b, a+4)):
                if not L[j][2].isupper():
                    return
                if re.search(r'\b(?:МЕЊАЈУ|ДОПУЊУЈУ|ВРШЕ|ВРШИ)\.?$', L[j][2]):
                    break
            else:
                return
            if not any(re.match(r'^Члан \d+\.', t) for _, _, t in L[j+1:b]):
                return
            pieces.append(_piece('note', L[a][0], L[j][1], A, role='explanatory_note'))
            pieces.append(_quote([_piece('note', L[j+1][0], stop, A, role='explanatory_note')]))
        else:
            pieces.append(_piece('note', L[a][0], stop, A, role='explanatory_note'))
    return pieces


def _member_index(files, by_file, unit=""):
    """Preserve ambiguous addresses as occupied, never borrow a chunk from them."""
    members = {}
    if unit == 'n:rs' and (memo := _bill_companion(files, by_file)):
        members['rs:reasons'] = memo
        if any(f == memo and A.lstrip().split(b'\n', 1)[0].strip().replace(b' ', b'') == 'ОБРАЗЛОЖЕЊЕ'.encode()
               for f, _, _, _, A, _ in files):
            members['rs:draft'] = memo.removesuffix('obrazlozenje.md') + 'tekst.md'
    if unit == 'n:ie' and (last := _ie_last_member(files, by_file)):
        members['ie:last'] = last
    if unit in ("n:kr", "n:bg") and len(files) > 1:
        members["parallel"] = None
    for f, _, _, _, A, _ in files:
        chunks = by_file.get(f, [])
        for c in chunks:
            path = c.get('path') or []
            if len(path) == 1 and re.fullmatch(r'(?:art|par|sec):[1-9]\d*', path[0]):
                single = len(chunks) == 1 and 'context' not in c and path[0] not in members
                if unit == 'n:tr':
                    single = (single and path[0].startswith('art:')
                              and f.endswith('/madde-' + path[0][4:] + '.md')
                              and not any(c.get(k) for k in ('contents', 'form', 'reserved', 'join')))
                members[path[0]] = A if single else None
                if unit in ('n:dz', 'n:tn') and path == ['art:1'] and f.endswith('/art-001.md'):
                    local = single and not any(c.get(k) for k in ('contents', 'form', 'reserved', 'join'))
                    members[f] = A if local else None
                if unit == "n:it" and (m := _IT_TREATY.fullmatch(f)):
                    local = (len(chunks) == 1 and "context" not in c and path == ["art:" + m[2]]
                             and not any(c.get(k) for k in ("contents", "form", "reserved", "join", "label_raw")))
                    members[f] = A if local and f not in members else None
            elif path and path[0].startswith('ann:'):
                members[path[0]] = None
    return members


def _parallel_pt(A, L, e, members):
    """A whole instrument alongside individual files. They may be different versions."""
    if not L or not _PT_ACT.match(L[0][2]):
        return
    if any(re.match(r'^Artigo \d', t) and not _PT_ART.match(t) for _, _, t in L):
        return
    pieces = _ordered(A, L, e, 1, _PT_ART, [], 'art:')
    if not pieces:
        return

    def words(b):
        return ' '.join(_MD.sub('', t.strip()) for t in b.decode().splitlines()).split()

    for p in pieces:
        sib = members.get(p['path'][0])
        if sib and words(sib) == words(A[p['s']:p['e']]):
            p['count'] = False
    return [_piece('preamble', L[0][0], pieces[0]['s'], A)] + pieces


def _member_run(A, s, e, c):
    """Adjacent printed labels straddling the repository's file boundary."""
    path, members = c.get('path') or [], c.get('_members')
    if len(path) != 1 or members is None or c.get('reserved') or c.get('form') or c.get('contents'):
        return
    addr = path[0]
    if addr == 'text' and A.startswith((b'Decreto Regulamentar ', b'Portaria '), s):
        return _parallel_pt(A, _lines(A, s, e), e, members)
    if addr.startswith('par:') and A.startswith('# §'.encode(), s):
        pat, prefix = _BG_PAR, 'par:'
    elif addr.startswith('art:') and A.startswith(b'# Article ', s):
        pat, prefix = _AD_ART, 'art:'
    elif addr.startswith('art:') and A.startswith(b'## ', s) and A.find('§'.encode(), s, e) != -1:
        pat, prefix = _HU_PAR, 'art:'
    else:
        return
    L = _lines(A, s, e)
    hits = [(i, m[1], int(m[2])) for i, (_, _, t) in enumerate(L) if (m := pat.match(_MD.sub('', t)))]
    if len(hits) < 2 or hits[0][0] != 0:
        return
    hu = pat is _HU_PAR
    if hu and len(hits) != 2:
        return
    anchor = 1 if hu else 0
    if prefix + str(hits[anchor][2]) != addr:
        return
    pieces = []
    for k, (i, label, num) in enumerate(hits):
        key = prefix + str(num)
        if num != hits[0][2] + k or (k and L[i-1][2].endswith((':', '«', '“', '„'))):
            return
        if k != anchor and key in members:
            # A preceding Hungarian file can contain only a title or an earlier paragraph.
            sib = members[key]
            if not hu or not sib or any((m := pat.match(_MD.sub('', v.strip()))) and int(m[2]) == num
                                        for v in sib.decode().splitlines()):
                return
        end = hits[k+1][0] if k + 1 < len(hits) else len(L)
        if pat is _AD_ART and end <= i + 1:
            return
        pieces.append(_piece('provision', L[i][0], L[end][0] if end < len(L) else e, A,
                             label=label, **({'orig': True} if k == anchor else {'path': [key]})))
    return pieces


def _structural(A, s, e, kind, c, *, regional=False):
    """Pieces for one single-chunk file extent [s, e), or None. kind is the chunk's own kind."""
    c = c or {}
    if kind == 'provision':
        pieces = _member_run(A, s, e, c)
        if pieces and _covers(A, s, e, pieces):
            return pieces
    run = _framed_run(A, s, e, kind, c.get('path'))
    if run and _covers(A, s, e, run):
        return run
    rules = {"signature": [_second_act, _ar_closing],
             "preamble": [_front_article, _single, _enacted_front],
             "provision": [_first_member, _chapter_section, _supplement, _following_regulation, execution,
                           _ie_whole_act, _quoted_after_intro, _sections, _label_below, _next_heading, _decided_frame,
                           _lead_heading, _next_caption]}.get(kind, [])
    for rule in rules:
        # For East Asian titles the common regional classifier handles both
        # positive cuts and vetoes (quoted edits, line-initial references).
        if regional and rule is _next_heading:
            continue
        try:
            pieces = rule(A, s, e, c)
        except (IndexError, KeyError, AttributeError, TypeError):
            pieces = None
        if not pieces or len(pieces) < 2:
            continue
        o = [p for p in pieces if p.get("orig")]
        if rule is _supplement and not o and _covers(A, s, e, pieces):
            return pieces
        if len(o) != 1 or not _covers(A, s, e, pieces):
            continue
        o[0]["kind"] = kind
        return pieces
    return None


def _region(unit):
    cc = unit.split(":")[-1].split("-")[0].upper()
    return cc if cc in {"KR", "TW", "JP", "CN"} else ""


def _approval(row):
    return (row.hit and row.hit[:2] == ('signature', 'pt') and row.hit[2].startswith('Visto e')
            and execution_formula.execution_line(row.raw, langs=('pt',)) == 'pt')


def _closing_at(text, country, at):
    points = boundaries.split_points(text, country=country, last=True)
    return len(points) == 1 and points[0].kind == 'signature' and points[0].offset == at


def _pt_quoted(A, start):
    # The engine can start a new article inside a long quotation. A fresh
    # line scan of just the article cannot see the opening delimiter.
    stack = []
    for line in A[:start].decode().splitlines():
        boundaries._quotes(stack, line)
    return bool(stack)


def _single_approval(text, rows, i):
    """A dated council subscription with just one name before promulgation.

    Require independent confirmation of the *later* seam and its entire
    publication block. An undated formula plus a short title is ambiguous.
    """
    if (i+3 != len(rows) or not rows[i+2].raw.startswith('O Presidente da República, ')
            or not _office(rows[i+2].raw) or not rows[i-2].text.endswith('.')
            or len(rows[i-2].text.split()) < 4 or rows[i-2].text.endswith('..')
            or any(r.quoted or boundaries._FLAT_EDIT.search(r.text)
                   or boundaries.absorb._INSERT.search(r.text) for r in rows)):
        return False
    approval = rows[i-1]
    head, _, tail = approval.raw.partition(' - ')
    words = tail[:-1].split()
    return (head.endswith('.') and tail.endswith('.') and 3 <= len(words) <= 8
            and words[0].istitle() and words[-1].istitle()
            and sum(w.istitle() for w in words) >= 3
            and all(w.isalpha() and (w.istitle() or w in ('de', 'da', 'do', 'dos', 'das', 'e'))
                    for w in words)
            and boundaries._signature(head, approval.hit[2], '')
            and _closing_at(text, 'PT', rows[i].start))


def approval_start(A, start, seam):
    """One approval line immediately before an independently indexed signature.

    The common PT recognizer validates the preceding sentence, approval block,
    signatories and dated promulgation together. Do not move a bare formula.
    """
    text = A[start:].decode()
    rows = list(boundaries._rows(text, 'PT'))
    i = next((j for j, r in enumerate(rows) if start + r.start >= seam), len(rows))
    if i < 2 or i+1 >= len(rows) or any(r.quoted for r in rows[i-2:i+2]):
        return
    if (_approval(rows[i-1]) and rows[i].raw.startswith('Promulgad')
            and rows[i+1].raw == 'Publique-se.'
            and (_closing_at(text, 'PT', rows[i-1].start) or _single_approval(text, rows, i))
            and not _pt_quoted(A, start)):
        return start + rows[i-1].start


def _office(line):
    parts = line.rstrip('.').split(', ')
    return (len(parts) in (2, 3) and len(line) <= 250 and line.endswith('.')
            and parts[0].startswith(('O ', 'A ', 'Pelo ', 'Pela '))
            and all(part[:1].isupper() and re.fullmatch(r"[^\W\d_]+(?:[ ’'-][^\W\d_]+)+", part)
                    for part in parts)
            and parts[0].split()[1][0].isupper()
            and all(sum(w[0].isupper() for w in part.split()) >= 2 for part in parts[1:]))


def _portfolio(label, office):
    """Verify a repeated portfolio, including a comma internal to its title."""
    org = re.fullmatch(r'Ministério (d[aeo]s? [^.,]{3,64}(?:, [^.,]{3,64})?)\.', label)
    if not org or len(office) > 250:
        return False
    for title in ('O Ministro ', 'A Ministra ', 'Pelo Ministro ', 'Pela Ministra '):
        position = title + org[1]
        if office.startswith(position + ', '):
            # Protect only the delimiter proved internal by exact repetition.
            tail = office[len(position):]
            if (',' in org[1] and title.startswith('Pel') and
                    tail.endswith(' de Estado Adjunto do Ministro ' + org[1] + '.')):
                tail = tail[:-len(org[1])-1] + org[1].replace(',', '') + '.'
            return _office(position.replace(',', '') + tail)
    return False


def _collective(label, line):
    """Two or three offices repeating a coordinated issuer, in print order."""
    if label.startswith('Ministério '):
        return _portfolio(label, line)
    offices = line.split(' - ')
    if not label.endswith('.') or len(label) > 200 or len(offices) not in (2, 3):
        return False
    if label.startswith('Secretarias de Estado '):
        portfolios = label[len('Secretarias de Estado '):-1]
        if len(offices) == 2 and all(_office(o) for o in offices):
            titles = [re.fullmatch(r'[OA] Secretári[oa] de Estado (d[ao]s? .+)',
                                   o.split(', ')[0]) for o in offices]
            return all(titles) and ' e '.join(m[1] for m in titles) == portfolios
        return False
    rest = label[len('Ministérios '):-1]
    if not label.startswith('Ministérios '):
        return False
    # Split only on a conjunction confirmed by *both* corresponding titles;
    # neither commas nor conjunctions alone delimit a portfolio.
    for match in re.finditer(' e ', rest):
        head, last = rest[:match.start()], rest[match.end():]
        if not _portfolio('Ministério ' + last + '.', offices[-1]):
            continue
        if len(offices) == 2:
            if _portfolio('Ministério ' + head + '.', offices[0]):
                return True
        elif any(_portfolio('Ministério ' + head[:m.start()] + '.', offices[0]) and
                 _portfolio('Ministério ' + head[m.end():] + '.', offices[1])
                 for m in re.finditer(', ', head)):
            return True
    return False


def _countersigned(line):
    if _office(line):
        return True
    pair = line.split(' - ')
    return (len(pair) == 2 and pair[0].startswith('O Primeiro-Ministro, ')
            and pair[1].startswith(('O Ministro ', 'A Ministra ')) and all(_office(o) for o in pair))


def _countersign_date(line):
    return re.fullmatch(r'Referendado em (?:0?[1-9]|[12]\d|3[01]) de (?:' +
                        boundaries.furniture._MONTHS['pt'] + r') de \d{4}\.', line, re.I)


_PT_LIST = re.compile(r'\bseguintes(?: elementos(?: informativos)?| documentos| condições| critérios|'
                      r' requisitos| contingentes| direitos| declarações)?[:]\Z|\bseguinte metodologia:\Z')
_PT_CHANGE = re.compile(r'\b(?:alter\w*|adit\w*|substitu\w*|introduz\w*|redac\w*|redaç\w*|'
                        r'anex\w*|revog\w*|passa\w* a|transcri\w*)\b', re.I)
_PT_LIST_SUBJECT = re.compile(
    r'\b(?:(?:no|do|em) anexo (?:à presente|a esta) portaria|'
    r'requerimento poderá ser substituído por impresso de modelo|'
    r'representante e respectivo substituto ao procurador da República|'
    r'pretendam alterar a candidatura que já hajam realizado|'
    r'suspensão ou revogação de subsídios|em alternativa no plano de estudos)\b', re.I)
PATTERNS.extend([_PT_LIST, _PT_CHANGE, _PT_LIST_SUBJECT])


def _order_lists(rows, intro, i):
    """Disambiguate other colons inside an already framed instrument.

    Require a closed list, not just a phrase resembling an introduction.
    Nothing inside the operative text is cut at these colons. The ministry
    must still match its signatures, or the decree be countersigned.
    """
    ministry = rows[0].text.startswith('Portaria n.º ')
    if ministry:
        if not (rows[i].raw.startswith('Assinada em ') and i >= intro[0]+5
                and rows[i-1].raw.startswith(('Ministério ', 'Ministérios ', 'Secretarias de Estado '))
                and rows[intro[0]+1].raw.startswith('1.º')):
            return
        stop = i-1
    elif (rows[0].text.startswith('Decreto do Presidente da República n.º ') and len(intro) == 2
          and rows[i].raw.startswith('Assinado em ') and len(rows) == i+5
          and rows[i+1].raw == 'Publique-se.' and rows[i+2].raw.startswith('O Presidente da República, ')
          and _countersign_date(rows[i+3].raw) and _countersigned(rows[i+4].raw)):
        stop = i
    else:
        return
    # A reference to the current order's attachment is not an instruction
    # to insert it. Check the rest of the same line for independent edits.
    if any(r.hit or re.search('[«»“”„"]', r.raw)
           or _PT_CHANGE.search(_PT_LIST_SUBJECT.sub(' ', r.text) if ministry else r.text)
           for r in rows[intro[0]+1:stop]):
        return
    for j in intro[1:]:
        prompt = rows[j].raw
        if not (ministry and _PT_LIST.search(prompt) or not ministry and prompt ==
                'O presente indulto é concedido sob as seguintes condições resolutivas:'):
            return
        k = j + 1
        if ministry and k < stop and rows[k].raw == '(ver documento original)':
            k += 1
        else:
            while k < stop and re.match(r'[a-z]\) \S', rows[k].raw):
                if ord(rows[k].raw[0])-ord('a') != k-j-1:
                    return
                k += 1
            if k < j+3 or not rows[k-1].raw.endswith('.'):
                return
        if k != stop and not (ministry and k < stop and re.match(r'[1-9]\d{0,2}(?:\.[º]| -)(?: |$)', rows[k].raw)):
            return
    return True


def _order_end(A, start, end, country):
    """An enacting colon can introduce a list rather than an inserted text.

    Establish the instrument frame and bound the entire terminal block before
    asking the ordinary shared recognizer to split *after* that list. No cut
    through quoted, amending or continuing matter.
    """
    rows = list(boundaries._rows(A[start:end].decode(), country))
    if len(rows) < 4 or any(r.quoted or boundaries._FLAT_EDIT.search(r.text) for r in rows):
        return
    intro = [j for j, r in enumerate(rows) if boundaries.absorb._INSERT.search(r.text)]
    if not intro or not intro[0]:
        return
    tail = [j for j, r in enumerate(rows) if r.hit and r.hit[0] == 'signature']
    if not tail or tail[0] <= intro[-1] + 1:
        return
    i = tail[0]
    prev = rows[i-1]
    if len(prev.text) < 20 or not prev.text.endswith('.') or boundaries.absorb._WRAP_END.search(prev.text):
        return
    if country == 'CR':
        if not (re.fullmatch(r'CIRCULAR N[°º] ?\d+-\d{4}', rows[0].text)
                and rows[intro[0]].text.lower().endswith('se emiten los siguientes lineamientos:')
                and all(rows[j].text.endswith('las siguientes formalidades:') for j in intro[1:])
                and i == len(rows)-1 and rows[i].hit[1:] == ('es', 'San José,')):
            return
    else:
        if not ((len(intro) == 1 or _order_lists(rows, intro, i)) and re.match(
                r'(?:Portaria|Decreto(?:-Lei| do Presidente da República)?|Resolução da Assembleia da República) n\.º \d+',
                rows[0].text) and rows[intro[0]].text.startswith((
                    'Manda o Governo ', 'Manda o Governo, ', 'O Presidente da República decreta',
                    'O Presidente da República, ouvido o Governo, decreta,', 'O Governo decreta',
                    'A Assembleia da República resolve')) and rows[intro[0]].text.endswith(':')):
            return
        j = i + int(bool(_approval(rows[i])))
        if j >= len(rows) or not rows[j].hit or rows[j].hit[:2] != ('signature', 'pt'):
            return
        if not rows[j].hit[2].startswith(('Assinad', 'Promulgad', 'Aprovad')):
            return
        after = [r.raw for r in rows[j+1:]]
        # Modern presidential decrees print a publication reference just
        # below the office or countersignature. Retain it in that same
        # closing block, never as a free-standing numbered provision.
        if after and re.fullmatch(r'[1-9][0-9]{8}', after[-1]):
            if not (rows[0].text.startswith('Decreto do Presidente da República n.º ')
                    and rows[intro[0]].text.startswith('O Presidente da República')
                    and j == i and rows[j].raw.startswith('Assinado em ')
                    and len(after) in (3, 5) and after[0] == 'Publique-se.'
                    and after[1].startswith('O Presidente da República, ')
                    and (len(after) == 3 or after[3].startswith(('O Primeiro-Ministro, ',
                                                                'Pelo Primeiro-Ministro, ')))):
                return
            after.pop()
        if after[-1:] == ['(ver documento original)']:
            after.pop()
        if after[:1] == ['Publique-se.']:
            after.pop(0)
        if len(after) == 3 and _countersigned(after[2]) and after[1].startswith('Referendado em '):
            if not _countersign_date(after[1]):
                return
            after = after[:1]
        if prev.raw.startswith(('Ministério ', 'Ministérios ', 'Secretarias de Estado ')):
            if not (i > intro[0]+2 and j == i and rows[i].hit[2].startswith('Assinad')
                    and len(after) == 1 and _collective(prev.raw, after[0])
                    and rows[i-2].raw.endswith('.') and len(rows[i-2].raw) >= 20):
                return
            if _closing_at(A[start+prev.start:end].decode(), country, rows[i].start-prev.start):
                return start + prev.start
            return
        if len(after) != 1 or not _office(after[0]):
            return
    if _closing_at(A[start+prev.start:end].decode(), country, rows[i].start-prev.start):
        return start + rows[i].start


def _dated_ministers(line, order, issued):
    """A complete date and the same portfolios, in the same order, twice."""
    from datetime import date

    months = boundaries.furniture._MONTHS['pt']
    stamp = re.fullmatch(r'Em (\d{1,2}) de (' + months + r') de (\d{4})\.', issued, re.I)
    if not stamp:
        return False
    try:
        date(int(stamp[3]), months.split('|').index(stamp[2].lower()) + 1, int(stamp[1]))
    except ValueError:
        return False
    offices = line.split(' - ')
    if not 2 <= len(offices) <= 6 or not all(_office(o) and o.startswith(('O Ministro ', 'A Ministra '))
                                                for o in offices):
        return False
    titles = [o.split(', ')[0].split(' ', 2)[2] for o in offices]
    return order.startswith('Manda o Governo, pelos Ministros ' + ', '.join(titles[:-1]) + ' e ' + titles[-1]
                            + ', que seja criado ')


def _pt_instrument(A, end):
    """Where the article run belongs to the published regulation rather than
    to the issuing order, the apparent preamble also contains the order.
    Require positive enactment, subscription and incorporation, not just ANEXO.
    """
    rows = list(boundaries._rows(A[:end].decode(), 'PT'))
    if (len(rows) < 8 or not re.fullmatch(r'Portaria n\.º [1-9]\d*(?:-[A-Z]\d*)?/(?:\d\d|\d{4})', rows[0].raw)
            or rows[-2].raw != 'ANEXO' or not rows[-1].raw.startswith(('Regulamento de ', 'Regulamento do '))
            or rows[-1].raw.endswith(('.', ':', ';')) or any(r.quoted or re.search('[«»“”„"]', r.raw)
            or boundaries._FLAT_EDIT.search(r.text) or boundaries._TEMPLATE.search(r.text) for r in rows)):
        return
    mandate = [i for i, r in enumerate(rows) if r.raw.startswith('Manda o Governo')]
    if len(mandate) != 1 or mandate[0] < 2 or any(r.hit for r in rows[:-4]):
        return
    i = mandate[0]
    order = rows[i].raw
    ann = rows[-2].start
    out = [_piece('preamble', 0, rows[i].start, A, orig=True)]
    if (i == len(rows)-8 and order.endswith('o seguinte:')
            and rows[i+1].raw == '1.º É aprovado o ' + rows[-1].raw + '.'
            and rows[i+2].raw == '2.º O Regulamento é publicado em anexo à presente portaria e desta faz parte integrante.'
            and _order_end(A, 0, ann, 'PT') == rows[i+3].start):
        cut = rows[i+3].start
        out.append(_piece('enacting_words', rows[i].start, rows[i+1].start, A))
        for j in (1, 2):
            out.append(_piece('provision', rows[i+j].start, rows[i+j+1].start, A,
                              label=f'{j}.º', path=[f'point:{j}']))
    elif (i == len(rows)-5 and rows[i-1].raw.startswith('Assim') and rows[i-1].raw.endswith(':')
          and order.endswith('regulamentado nos termos do anexo à presente portaria e da qual faz parte integrante.')
          and not _PT_CHANGE.search(_PT_LIST_SUBJECT.sub(' ', order))
          and _dated_ministers(rows[-3].raw, order, rows[-4].raw)):
        cut = rows[-4].start
        out.append(_piece('provision', rows[i].start, cut, A, path=['text']))
    else:
        return
    out.append(_piece('signature', cut, ann, A))
    if _covers(A, 0, ann, out):
        return out, ann


def indexed_regulation(A, chunks, lines, bpos):
    """Recognise the entire attachment before moving any indexed article.

    The chapter-only index sometimes includes the first section in the chapter
    gap and later sections in the preceding article. Recover a complete Roman
    sequence within each printed chapter; numbering starts over in the next.
    """
    if len(chunks) < 3:
        return
    pre = chunks[0]
    if (pre['path'] != ['pre'] or pre.get('context') or pre['line_start'] != 1
            or not A.startswith(b'Portaria n.') or pre['file'].rsplit('/', 1)[-1] != 'texto.md'
            or any(c['file'] != pre['file'] or any(c.get(k) for k in (
                'form', 'join', 'contents', 'reserved', 'children', 'role')) for c in chunks)):
        return
    end = bpos(pre['line_end'])
    result = _pt_instrument(A, end)
    if not result:
        return
    if any(r.quoted or boundaries._FLAT_EDIT.search(r.text) or boundaries._TEMPLATE.search(r.text)
           for r in boundaries._rows(A[end:].decode(), 'PT')):
        return
    parts = []
    chap = sec = annex = 0
    ctx = []
    old = pre['line_end']
    consumed = set()
    marks = ('SECÇÃO ', 'CAPÍTULO ', 'ANEXO', 'Artigo ')
    for i, c in enumerate(chunks[1:], 1):
        lo, hi = c['line_start']-1, c['line_end']
        if not old <= lo < hi <= len(lines):
            return
        step = list(c.get('context') or [])
        gap = old
        old = hi
        consumed.add(lo)
        if c['path'] != [f'art:{i}']:
            annex += 1
            rom = label_numbers.to_roman(annex)
            if (i < 3 or gap != lo or c['path'] != ['ann:' + rom.lower()] or lines[lo] != 'ANEXO ' + rom
                    or step not in ([], ctx)):
                return
            parts.append(dict(c, context=[]))  # not a continuation of the last chapter
            continue
        if annex or lines[lo] != f'Artigo {i}.º' or hi <= lo+1:
            return
        titles = {}
        if step != ctx:
            chap += 1
            sec = 0
            rom = label_numbers.to_roman(chap)
            if ((chap == 1 and i != 1) or step != ['chap:' + rom.lower()] or lo-gap not in (2, 4)
                    or lines[gap] != 'CAPÍTULO ' + rom or not _caption(lines[gap+1])):
                return
            titles[step[0]] = (bpos(gap), bpos(gap+2))
            consumed.add(gap)
            gap += 2
            ctx = list(step)
        elif gap != lo:
            return
        elif chap and lo > 1 and lines[lo-2].startswith('SECÇÃO '):
            if not sec or parts[-1]['line_start'] >= lo-2 or not lines[lo-3].endswith('.'):
                return
            gap = lo-2
            parts[-1]['line_end'] = gap
        if gap != lo:
            sec += 1
            rom = label_numbers.to_roman(sec)
            if lines[gap] != 'SECÇÃO ' + rom or not _caption(lines[gap+1]):
                return
            consumed.add(gap)
            titles['sec:' + rom.lower()] = (bpos(gap), bpos(lo))
        if sec:
            step.append('sec:' + label_numbers.to_roman(sec).lower())
        parts.append(dict(c, context=step, _titles=titles))
    if (any(s.strip().startswith(marks) and j not in consumed
            for j, s in enumerate(lines) if j >= pre['line_end']) or A[bpos(old):].strip()):
        return
    return *result, end, parts


def _dated_attachment(A, start, end, rows):
    """One signed order followed by a graphic or series of study tables."""
    from datetime import date

    heads = [j for j, r in enumerate(rows) if r.hit]
    if len(heads) != 1 or any(r.quoted or re.search('[«»“”„"]', r.raw) or boundaries._FLAT_EDIT.search(r.text)
                              for r in rows):
        return
    j = heads[0]
    if rows[j].hit != ('annex', 'es/pt', 'ANEXO') or rows[j].raw != 'ANEXO' or j+2 >= len(rows):
        return
    intro = [i for i, r in enumerate(rows) if boundaries.absorb._INSERT.search(r.text)]
    if len(intro) != 1 or not 0 < intro[0] < j-2:
        return
    m = re.fullmatch(r'Manda o Governo, (pela Ministra|pelo Ministro) (d[aeo]s? [^.,]{3,64}(?:, [^.,]{3,64})?), '
                     r'o seguinte:', rows[intro[0]].raw)
    prev = rows[j-2].text
    if not m or len(prev) < 20 or not prev.endswith('.') or boundaries.absorb._WRAP_END.search(prev):
        return
    title = ('A Ministra ' if m[1] == 'pela Ministra' else 'O Ministro ') + m[2]
    signer, _, issued = rows[j-1].raw.rpartition(', em ')
    if not signer.startswith(title + ', ') or signer.count(',') != title.count(',') + 1:
        return
    if not _office(signer.replace(',', '', title.count(',')) + '.'):
        return
    months = boundaries.furniture._MONTHS['pt']
    stamp = re.fullmatch(r'(\d{1,2}) de (' + months + r') de (\d{4})\.', issued, re.I)
    if not stamp:
        return
    try:
        date(int(stamp[3]), months.split('|').index(stamp[2].lower()) + 1, int(stamp[1]))
    except ValueError:
        return

    # Keep captions and graphic references together in the sole printed annex.
    graph = '(ver quadro no documento original)'
    if rows[-1].raw != graph:
        return
    number = None
    for i in range(j+1, len(rows)):
        line = rows[i].raw
        if re.match(r'(?i)(?:anexo|mapa|apêndice)\b', line):
            return
        if re.match(r'(?i)quadro\b', line):
            seq = re.fullmatch(r'QUADRO N\.º ([1-9]\d?)', line)
            if (not seq or (number is not None and int(seq[1]) != number+1) or i+2 >= len(rows)
                    or not re.fullmatch(r'[1-9]\d?\.º (?:ano|semestre)', rows[i+1].raw) or rows[i+2].raw != graph):
                return
            number = int(seq[1])
    cut, annex = start + rows[j-1].start, start + rows[j].start
    return [_piece('provision', start, cut, A, orig=True), _piece('signature', cut, annex, A),
            _piece('annex', annex, end, A, label=rows[j].raw)]


def _order_attachment(A, start, end):
    """One unnumbered printed attachment after a complete ministerial order.

    The publication can end with only a reference to a separately held
    graphic. Retain the entire printed attachment including that reference.
    """
    if A[:start].strip() or A[end:].strip() or not A.startswith(b'Portaria n.', start):
        return
    rows = list(boundaries._rows(A[start:end].decode(), 'PT'))
    label = rows[0].raw
    if not re.fullmatch(r'Portaria n\.º [1-9]\d*(?:-[A-Z]\d*)?/(?:\d\d|\d{4})', label):
        return
    i = next((j for j, r in enumerate(rows) if r.hit and r.hit[0] == 'signature'), None)
    if i is None:
        return _dated_attachment(A, start, end, rows)
    if not i or i+3 >= len(rows) or not rows[i].raw.startswith('Assinada em '):
        return
    title = rows[i+2].raw
    caption = 'Anexo à ' + label
    if not (title in ('ANEXO', 'MAPA ANEXO', caption, 'Mapa anexo à ' + label)
            or (title == caption + ', ' + rows[1].raw
                and re.fullmatch(r'de [1-9]\d? de [A-Za-zçÇ]+', rows[1].raw))
            or re.fullmatch(r'(Anexo|Mapa) a que se refere o n\.º [1-9]\d*\.º da ' + re.escape(label), title)):
        return
    if any(r.hit or r.quoted or re.search('[«»“”„"]', r.raw) or boundaries._FLAT_EDIT.search(r.text)
           or re.match(r'(?i)(?:anexo|mapa|apêndice|quadro)\b', r.text) for r in rows[i+3:]):
        return
    annex = start + rows[i+2].start
    cut = _order_end(A, start, annex, 'PT')
    if cut != start + rows[i-1].start:
        return
    return [_piece('provision', start, cut, A, orig=True), _piece('signature', cut, annex, A),
            _piece('annex', annex, end, A, label=title)]


def _decree_article(A, start, end, c):
    """Printed single article after the constitutional enacting clause.

    The enacting colon looks like an insertion. Require the complete
    countersigned act, and independently check the suffix without the
    recital. Use the same sole-article address as _single.
    """
    if (c.get('_members') != {} or A[:start].strip() or A[end:].strip()
            or not A[start:end].startswith((b'Decreto-Lei ', b'Decreto '))):
        return
    rows = list(boundaries._rows(A[start:end].decode(), 'PT'))
    if (len(rows) < 10 or not re.fullmatch(r'Decreto(?:-Lei)? n\.º [1-9]\d*/(?:\d\d|\d{4})', rows[0].raw)
            or any(r.quoted or re.search('[«»“”„"]', r.raw) or boundaries._FLAT_EDIT.search(r.text)
                   for r in rows)):
        return
    intro = [i for i, r in enumerate(rows) if boundaries.absorb._INSERT.search(r.text)]
    if len(intro) != 1 or not rows[intro[0]].raw.endswith(' da Constituição, o Governo decreta o seguinte:'):
        return
    j = intro[0] + 1
    law = rows[0].raw.startswith('Decreto-Lei ')
    ref = bool(re.fullmatch(r'[1-9][0-9]{8}', rows[-1].raw))
    i = len(rows) - 6 - ref
    if (j < 2 or i <= j+1 or rows[j].raw != 'Artigo único' or (ref and law)
            or any(r.hit or re.match(r'(?i)^(?:artigo|art\.|anexo|mapa)\s', r.text)
                   for n, r in enumerate(rows[:i]) if n != j)
            or not rows[i-1].raw.endswith('.') or len(rows[i-1].raw) < 20
            or boundaries.absorb._WRAP_END.search(rows[i-1].text) or not _approval(rows[i])):
        return
    minutes, issue, publish, president, date, minister = rows[i:i+6]
    if (not issue.hit or issue.hit[:2] != ('signature', 'pt')
            or not issue.raw.startswith('Promulgado em ' if law else 'Assinado em ')
            or not boundaries._signature(issue.raw, issue.hit[2], '') or publish.raw != 'Publique-se.'
            or not president.raw.startswith('O Presidente da República, ') or not _office(president.raw)
            or not _countersign_date(date.raw) or not minister.raw.startswith('O Primeiro-Ministro, ')
            or not _countersigned(minister.raw)):
        return
    at = start + rows[j].start
    tail = A[at:end].decode()
    if not _closing_at(tail, 'PT', minutes.start-rows[j].start):
        # A dated, independently confirmed issue can also follow a row
        # with apostrophized surnames, or a signing rather than promulgation.
        head, *names = minutes.raw[:-1].split(' - ')
        if (not minutes.raw.endswith('.') or not 2 <= len(names) <= 6
                or not boundaries._signature(head, minutes.hit[2], '')
                or not _closing_at(tail, 'PT', issue.start-rows[j].start)):
            return
        for name in names:
            words = name.split()
            if (not 2 <= len(words) <= 8 or not words[0].istitle() or not words[-1].istitle()
                    or not all((w.isalpha() and w.istitle()) or w in ('de', 'da', 'do', 'dos', 'das', 'e')
                               or (w.startswith(("d'", 'd’')) and w[2:].isalpha() and w[2:].istitle())
                               for w in words)):
                return
    cut = start + minutes.start
    return [_piece('preamble', start, at, A),
            _piece('provision', at, cut, A, label=rows[j].raw, path=['art:1']),
            _piece('signature', cut, end, A)]


def _registered_decree(A, start, end, c, points):
    """Realign the shared IT signature to the seal preceding date and countersignature.

    In these article files the older 'inserto' spelling leaves the shared
    seam at Dato or Visto. Require a matching, complete terminal subscription;
    the optional two-line court entry is publisher matter, not a signer.
    """
    path = c.get('path') or []
    if (len(path) != 1 or not re.fullmatch(r'art:[1-9]\d{0,4}', path[0])
            or (c.get('_members') or {}).get(path[0]) is not A or c.get('join') or c.get('context')
            or A[:start].strip() or A[end:].strip() or len(points) > 1):
        return
    number = path[0][4:]
    if not re.fullmatch(r'normativa/regio-decreto/\d{4}/\d+/art-' + number.zfill(3) + r'\.md', c.get('file') or ''):
        return
    rows = list(boundaries._rows(A[start:end].decode(), 'IT'))
    if len(rows) < 7 or any(r.quoted or r.raw != r.text for r in rows):
        return
    if rows[0].text != 'Art. ' + number + '.' and not (number == '1' and rows[0].text == 'Articolo unico.'):
        return
    i = len(rows) - (7 if rows[-1].text.startswith('Atti del Governo,') else 5)
    if (i < 2 or any(r.hit for r in rows[1:i]) or not rows[i-1].text.endswith('.')
            or not rows[i].hit or rows[i].hit[:2] != ('signature', 'it')
            or (points and (points[0].kind != 'signature' or points[0].offset not in
                            (rows[i+1].start, rows[i+4].start)))):
        return
    seal, date, issuer, ministers, counter, *record = [r.text for r in rows[i:]]
    if not re.fullmatch(r'Ordiniamo che il presente decreto, munito del sigillo dello Stato, sia inserto nella '
                        r"[rR]accolta ufficiale delle leggi e dei decreti del Regno d'Italia, mandando a chiunque "
                        r'spetti di osservarlo e di farlo osservare\.', seal):
        return
    day = (r"addi' (?:1°?|[2-9]|[12][0-9]|3[01]) (?:" + boundaries.furniture._MONTHS['it'] +
           r') \d{4}(?: - Anno [IVXL]+)?\.?')
    name = r"[A-ZÀ-Þ][A-Za-zÀ-ÿ'.]*(?: (?:di |de |[Dd]'|[Dd]e )?[A-ZÀ-Þ][A-Za-zÀ-ÿ'.]*){0,4}"
    if not (re.fullmatch(r"Dato a [A-Z][A-Za-z .']{1,48}, " + day, date)
            and issuer.isupper() and re.fullmatch(name, issuer)
            and len(ministers) <= 160 and all(re.fullmatch(name, x) for x in ministers.split(' - '))
            and re.fullmatch(r'Visto, [Ii]l [Gg]uardasigilli: ' + name, counter)):
        return
    cut = end
    if record:
        if not (re.fullmatch(r'Registrato alla Corte dei conti, ' + day, record[0])
                and re.fullmatch(r'Atti del Governo, registro \d+, foglio \d+\. - ' + name, record[1])):
            return
        cut = start + rows[i+5].start
    seam = start + rows[i].start
    return _seq([_piece('provision', start, seam, A, orig=True), _piece('signature', seam, cut, A),
                 _piece('note', cut, end, A)])


_CR_MONTHS = 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
_CR_DATELINE = re.compile(r'San José, ([0-9]{1,2}) de ([a-z]+) del ([12][0-9]{3})(?:\.—?)?')
PATTERNS.append(_CR_DATELINE)


def _regulation_end(A, start, end, c):
    """The CR regulation series also prints 'del 2005' instead of 'de 2005'.

    Restrict that variant to a dated second line in an independently
    numbered final article. The shared recognizer supplies both markers.
    """
    from datetime import date

    key = c['path'][0]
    members = c.get('_members') or {}
    if (members.get(key) != A or 'context' in c or A[:start].strip() or A[end:].strip()
            or any(c.get(k) for k in ('join', 'form', 'contents', 'reserved', 'label_raw'))
            or not re.fullmatch(r'reglamentos/[^/]+/[12]\d{3}/[^/]+/articulo-\d+\.md', c['file'])
            or any(int(k[4:]) > int(key[4:]) for k in members if re.fullmatch(r'art:\d+', k))):
        return
    rows = list(boundaries._rows(A[start:end].decode(), 'CR'))
    if (len(rows) != 2 or any(r.quoted or r.raw != r.text or re.search('[«»“”„"]', r.raw)
                              or boundaries._FLAT_EDIT.search(r.text) or boundaries.absorb._INSERT.search(r.text)
                              for r in rows)):
        return
    article, place = rows
    if (not article.hit or article.hit[:2] != ('provision', 'es/pt')
            or place.hit != ('signature', 'es', 'San José,')
            or boundaries.absorb._WRAP_END.search(article.text)):
        return
    label = _OPEN_ART.match(article.text)
    if (not label or label[1] != key[4:] or not re.match(r'\.?[—–-] ?[A-ZÁÉÍÓÚÑ]', article.text[label.end():])
            or re.search(r'(?i)\bart[ií]culo\s+\d+', article.text[label.end():])):
        return
    stamp = _CR_DATELINE.fullmatch(place.text)
    if not stamp:
        return
    try:
        month = _CR_MONTHS.index(stamp[2].replace('setiembre', 'septiembre')) + 1
        date(int(stamp[3]), month, int(stamp[1]))
    except ValueError:
        return
    return start + place.start


_CR_GIVEN = re.compile(r'Dado en la Presidencia de la República, San José,? a los [a-záéíóú]+(?: y [a-záéíóú]+)? '
                       r'días del mes de ([a-z]+) del año dos mil [a-záéíóú]+(?: y [a-záéíóú]+)?\.')
_CR_REFORM = re.compile(r'Se reforma el artículo ([1-9][0-9]*) de .+\. El texto es el siguiente:')
PATTERNS.extend([_CR_GIVEN, _CR_REFORM])


def _presidency_end(A, start, end, c):
    """A list or a substitution leaves a shared insertion guard active.

    Leave its entire text under the original provision. Require a separate
    commencement, a dated presidency line and a publication order together.
    """
    key = c['path'][0]
    members = c.get('_members') or {}
    if (members.get(key) != A or 'context' in c or A[:start].strip() or A[end:].strip()
            or any(c.get(k) for k in ('join', 'form', 'contents', 'reserved', 'label_raw'))
            or not re.fullmatch(r'leyes/[12]\d{3}/\d+/articulo-\d+\.md', c['file'])
            or any(int(k[4:]) > int(key[4:]) for k in members if re.fullmatch(r'art:\d+', k))):
        return
    rows = list(boundaries._rows(A[start:end].decode(), 'CR'))
    if (len(rows) < 5 or any(r.quoted or r.text != r.raw or re.search('[«»“”„"<>]', r.raw) for r in rows)):
        return
    commencement, given, order = rows[-3:]
    if (given.hit != ('signature', 'es', 'Dado en') or order.text.upper() not in
            ('EJECÚTESE Y PUBLÍQUESE.', 'EJECÚTESE Y PUBLÍQUESE') or not rows[-4].text.endswith('.')
            or not re.fullmatch(r'Rige a partir de su publicación(?: en (?:el Diario Oficial )?La Gaceta)?\.',
                                commencement.text)):
        return
    date = _CR_GIVEN.fullmatch(given.text)
    first = rows[0]
    if (not date or date[1].replace('setiembre', 'septiembre') not in _CR_MONTHS
            or not first.hit or first.hit[:2] != ('provision', 'es/pt')):
        return
    head = re.fullmatch(r'ART[ÍI]CULO ([1-9][0-9]*)- ?([A-ZÁÉÍÓÚÑ].*)', first.text)
    if not head or head[1] != key[4:]:
        return
    reform = _CR_REFORM.fullmatch(head[2])
    if reform:
        # One replacement with matching article number. No second insertion.
        label = _OPEN_ART.match(rows[1].text)
        if (not label or label[1] != reform[1] or not rows[1].hit or rows[1].hit[:2] != ('provision', 'es/pt')
                or not re.match(r'- ?[A-ZÁÉÍÓÚÑ]', rows[1].text[label.end():]) or any(r.hit for r in rows[2:-3])
                or any(boundaries.absorb._INSERT.search(r.text) or boundaries._FLAT_EDIT.search(r.text)
                       for r in rows[1:-3])):
            return
    else:
        # An actual ordered list, not an arbitrary colon or an amendment.
        intro = [i for i, r in enumerate(rows[:-3]) if boundaries.absorb._INSERT.search(r.text)]
        if (intro not in ([0], [1]) or not rows[intro[0]].text.endswith(' lo siguiente:')
                or any(r.hit for r in rows[1:-3]) or any(boundaries._FLAT_EDIT.search(r.text) for r in rows[:-3])):
            return
        items = rows[intro[0]+1:-3]
        if not 2 <= len(items) <= 26 or any(not r.text.startswith(chr(97+i) + ') ') for i, r in enumerate(items)):
            return
    return start + given.start


def _joint_subscription(A, start, end, c):
    """Two printed ministerial subscriptions after a complete commencement.

    The export can interleave the offices from parallel columns. Keep the
    entire block in the order supplied, not two inferred signature strings.
    """
    path = c.get('path') or []
    if (len(path) != 1 or not re.fullmatch(r'art:[1-9]\d*', path[0]) or c.get('join')
            or A[:start].strip() or A[end:].strip() or end-start > 1500):
        return
    num = path[0][4:]
    file = c.get('file') or ''
    if not file.startswith('pravilnik/') or not file.endswith('/art-' + num.zfill(3) + '.md'):
        return
    lines = _lines(A, start, end)
    if (len(lines) not in (3, 4) or lines[0][2] != '# Член ' + num
            or not re.fullmatch(r'Овој правилник влегува во сила (?:наредниот|осмиот) ден од денот на '
                                r'објавувањето во (?:„|,,|“)Службен весник на Република (?:Северна )?Македонија“\.',
                                lines[1][2])):
        return
    tail = ' '.join(t for _, _, t in lines[2:])
    if (tail.count('Министер ') == 2 and tail.count('с.р.') == 2
            and all(t.startswith('Министер ') for _, _, t in lines[2:])
            and re.fullmatch(r'Министер [\u0400-\u04ffA-Za-z ,.\-]{15,200}, с\.р\. '
                             r'[\u0400-\u04ffA-Za-z .\-]{1,80}, с\.р\.', tail)):
        return lines[2][0]


def _subscriber(name):
    words = name.split(' ')
    return (2 <= len(words) <= 12 and words[0].istitle() and words[-1].istitle()
            and all(w.isalpha() and (w.istitle() or w in ('de', 'da', 'do', 'dos', 'das', 'e')) for w in words))


def _publication(block, year, feminine):
    """Ministerial subscription through publication; the second date belongs
    to the Presidency and must not precede promulgation.
    """
    from datetime import date

    def stamp(text):
        months = boundaries.furniture._MONTHS['pt'].split('|')
        match = re.fullmatch(r'(\d{1,2}) de (\w+) de ' + year + r'\.', text)
        if match:
            try:
                return date(int(year), months.index(match[2].lower()) + 1, int(match[1]))
            except ValueError:
                return None

    if (not re.fullmatch(r'19\d\d', year) or not 4 <= len(block) <= 5
            or not block[0].endswith('.') or block[2] != 'Publique-se.'):
        return False
    names = block[0][:-1].split(' - ')
    marker = 'Promulgada em' if feminine else 'Promulgado em'
    issued = stamp(block[1].removeprefix(marker + ' '))
    if (len(names) not in ((1,) if feminine else (3, 4)) or not all(map(_subscriber, names))
            or not issued or not block[1].startswith(marker + ' ')
            or not boundaries._signature(block[1], marker, block[2])):
        return False
    if block[3].startswith('Presidência da República, '):
        text, _, title = block[3].split(', ', 1)[1].partition(' - ')
        publication = stamp(text)
        return (len(block) == 4 and publication and publication >= issued and title.isupper()
                and _office('O Presidente da República, ' + title))
    if (not block[3].startswith('O Presidente da República, ') or not _office(block[3])
            or not block[3].split(', ', 1)[1].isupper()):
        return False
    return len(block) == 4 or (feminine and block[4].endswith('.') and _subscriber(block[4][:-1]))


def _annual_ceilings(lines):
    """A complete closed list, not the start of an inserted text. The dots
    are column leaders only between an annual label and a currency amount.
    """
    if not 4 <= len(lines) <= 12:
        return False
    intro = re.fullmatch(r'Art\. 2\.º (- 1\. )?O encargo resultante da execução do contrato(,?) '
                         r'referido no artigo anterior\2 não poderá(,?) em cada ano\3 '
                         r'exceder as seguintes quantias:', lines[0])
    if not intro:
        return False
    numbered = lines[1].startswith('1. ')
    letters = lines[1].startswith('a) ')
    if (numbered and intro[1]) or (letters and not intro[1]):
        return False
    column = 'Ano de ' if lines[1].startswith('Ano de ') else 'Em '
    previous = None
    for i, line in enumerate(lines[1:-1], 1):
        label = f'{i}. ' if numbered else (chr(96+i) + ') ' if letters else '')
        cell = re.fullmatch(re.escape(label + column) + r'(19\d\d) (?:\.\.\.|-) \d+\$\d\d[;.]?', line)
        if not cell or (previous and int(cell[1]) != previous + 1):
            return False
        previous = int(cell[1])
    prefix = '2. ' if intro[1] else (f'{len(lines)-1}. ' if numbered else '§ único. ')
    return bool(re.fullmatch('(?:' + re.escape(prefix) + r')' + ('' if intro[1] else '?') +
                             r'(?:A importância fixada para o (?:último ano|ano seguinte) será acrescida '
                             r'do saldo apurado (?:no ano que lhe anteceder?|nos anos que lhe antecedem)'
                             r'|O saldo apurado em cada ano será '
                             r'adicionado à importância fixada para o ano seguinte)\.', lines[-1]))


def _assembly_resolution(t):
    if (len(t) != 4 or t[2] != 'Em nome da Nação, a Assembleia Nacional decreta e eu promulgo a resolução seguinte:'):
        return False
    if t[:2] == ['Resolução da Assembleia Nacional', 'Resolução']:
        return bool(re.fullmatch(r'É concedida ratificação, pura e simples, aos Decretos-Leis n\.os '
                                 r'\d+(?: e |, )\d+[^:;]{0,600}\.', t[3]))
    account = re.fullmatch(r'Resolução aprovando as contas da Junta do Crédito Público referentes a (19\d\d)', t[1])
    return (t[0] == 'Resolução' and account and t[3] ==
            'A Assembleia Nacional, depois de tomar conhecimento das contas da Junta do Crédito Público '
            f'referentes ao ano de {account[1]} e do parecer da Comissão de Contas Públicas que sobre elas '
            'incidiu, resolve dar a essas contas a sua aprovação.')


def _presidential_end(A, start, end, c):
    file = c.get('file') or ''
    path = c.get('path')
    if c.get('join') or end - start > 5000 or A[end:].strip():
        return
    if path == ['art:2']:
        m = re.fullmatch(r'legislacao/decreto/(19\d\d)/(?:(\d\d)xxx/)?(\d+)/texto\.md', file)
        if not m or not A.startswith(b'Art. 2.', start) or start > 16000:
            return
        prefix = [t for _, _, t in _lines(A, 0, start)]
        title = 'Decreto n.º ' + m[3] + ('' if m[2] else '/' + m[1][-2:])
        if (len(prefix) < 3 or prefix[0] != title or (m[2] and not re.fullmatch(m[2] + r'\d{3}', m[3]))
                or not re.search(r', o Governo(?: Provisório)? decreta e eu promulgo o seguinte:$', prefix[-2])
                or not re.fullmatch(r'Artigo 1\.º É autorizad[ao] .+ contrato .+\.', prefix[-1])
                or any(r.hit or boundaries._TEMPLATE.search(r.text)
                       for r in list(boundaries._rows(A[:start].decode(), 'PT'))[:-1])):
            return
        lines = _lines(A, start, end)
        t = [v for _, _, v in lines]
        if not _annual_ceilings(t[:-4]) or not _publication(t[-4:], m[1], False):
            return
        cut = lines[-4][0]
    elif path == ['text'] and not start:
        m = re.fullmatch(r'legislacao/resolucao(?:-assembleia-nacional)?/(19\d\d)/\d+/texto\.md', file)
        if not m:
            return
        lines = _lines(A, start, end)
        t = [v for _, _, v in lines]
        if not _assembly_resolution(t[:4]) or not _publication(t[4:], m[1], True):
            return
        cut = lines[4][0]
    else:
        return
    if not any(r.quoted or re.search('[«»“”„"]', r.raw) or boundaries._FLAT_EDIT.search(r.text)
               for r in boundaries._rows(A[:end].decode(), 'PT')):
        return cut


def _terminal_formula(A, start, end, c, unit):
    """One printed closing line after a complete article in a known file layout."""
    if unit == 'n:mk' and c and not c.get('context'):
        return _joint_subscription(A, start, end, c)
    if unit not in ('n:cr', 'n:pt') or not c or c.get('context'):
        return
    path = c.get('path') or []
    if unit == 'n:pt' and A.find(b'Publique-se.', start, end) >= 0:
        cut = _presidential_end(A, start, end, c)
        if cut is not None:
            return cut
    if unit == 'n:pt' and path == ['text'] and (c.get('file') or '').rsplit('/', 1)[-1] == 'texto.md':
        return _order_end(A, start, end, 'PT')
    if len(path) != 1 or not re.fullmatch(r'art:[1-9]\d*', path[0]):
        return
    file = (c.get('file') or '').rsplit('/', 1)[-1]
    expected = 'articulo-' + path[0][4:] + '.md' if unit == 'n:cr' else 'texto.md'
    if file != expected:
        return
    lines = _lines(A, start, end)
    if len(lines) < 2 or len(lines[-2][2]) < 25 or not lines[-2][2].endswith('.'):
        return
    if unit == 'n:cr' and lines[-1][2].upper().startswith('EJECÚTESE Y PUBLÍQUESE'):
        return _presidency_end(A, start, end, c)
    if unit == 'n:cr' and lines[-1][2].startswith('San José,'):
        return _order_end(A, start, end, 'CR') or _regulation_end(A, start, end, c)
    offset, _, text = lines[-1]
    if not (50 <= len(text) <= 250 and text.endswith('.') and not text.startswith(('#', '>', '*'))):
        return
    lang = 'es' if unit == 'n:cr' else 'pt'
    if (execution_formula.execution_line(text, langs=(lang,)) == lang
            and not any(r.quoted for r in list(boundaries._rows(A[start:end].decode(), unit[-2:].upper()))[-2:])):
        return offset



_PT_MONTH = r'(?i:janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro)'
_PT_DATE = r'(?:em\s+)?(?:[1-9]|[12]\d|3[01])(?:\.º|º)?\s+de\s+' + _PT_MONTH + r'\s+de\s+(?:1[89]|20)\d\d'
_PT_SIGNER = (r'(?:O|A|Os|As|Pel[oa]s?)\s+[A-ZÀ-Ú][^,;:«»"“”]{2,160},\s+[A-ZÀ-Ú][^,;:«»"“”()]{2,90}'
              r'(?:,\s+[^,;:«»"“”()]{2,160}?)?(?:,\s+' + _PT_DATE + r')?\.?')
_PT_PLACE = r'(?:[1-9]\d?\.ª\s+)?[A-ZÀ-Ú][^.;:«»"“”()]{1,160}?'
_PT_NAME = r'[A-ZÀ-Ú][^,;:«»"“”()]{1,90}\.'
_PT_CLOSE_ROWS = (
    # place (office, palace, city), a full date, optionally " - " and one or more subscribers
    ('dated', re.compile(_PT_PLACE + r',\s+' + _PT_DATE + r'\s*[.;]?(?:\s*[-—–]\s+' + _PT_SIGNER
                         + r'(?:\s*[-—–]\s+' + _PT_SIGNER + r')*)?')),
    ('formula', re.compile(r'(?:(?:Assinad|Promulgad|Referendad|Aprovad|Visto e aprovad)[oa]s?\s+em\s+(?:Conselho de '
                           r'Ministros (?:de|em)\s+)?' + _PT_DATE + r'\s*\.?(?:\s*[-—–]\s+' + _PT_SIGNER + r')?'
                           r'|(?:Publique-se|Registe-se|Cumpra-se)(?:\s+e\s+(?:cumpra-se|publique-se))?\s*[.,]?'
                           r'(?:\s*[-—–]?\s*(?:Publique-se|Registe-se|Cumpra-se)\.?)*)')),
    # the approval in council and the list of subscribing ministers of a decree-law
    ('formula', re.compile(r'Visto e aprovad[oa]s? em Conselho (?:de Ministros?|da Revolução)(?:\s+(?:de|em)\s+'
                           + _PT_DATE + r')?\s*\.?(?:\s*[-—–]\s+[A-ZÀ-Ú][^«»"“”:;()]{1,2000})?')),
    # the colonial publication order under the subscription: "Para ser publicada no Boletim Oficial de Angola. - A. Moreira."
    ('order', re.compile(r'(?:Para (?:ser(?:em)? publicad[oa]s?|publicação) n[oa]s? (?:Boletim Oficial|Boletins Oficiais)'
                         r'\b[^.;:«»"“”()]{0,160}\.)(?:\s*[-—–]\s+' + _PT_NAME + r')?')),
    # the issuing office alone above the date of signature: "Secretaria de Estado da Agricultura."
    ('office', re.compile(r'(?:Ministérios?|Secretarias? de Estado|Presidência do Conselho(?: de Ministros)?|Gabinete)'
                          r'\b[^.;:«»"“”()]{0,160}\.')),
    ('signer', re.compile(_PT_SIGNER + r'(?:\s*[-—–]\s+' + _PT_SIGNER + r')*')),
    ('id', re.compile(r'[1-9]\d{8}')),         # the publisher's nine-digit document number
    ('original', re.compile(r'\(ver documento original\)')),
)


def _pt_close_kind(raw):
    for k, rx in _PT_CLOSE_ROWS:
        if rx.fullmatch(raw):
            if k == 'signer' and re.search(_PT_DATE, raw):
                return 'signed'          # a subscriber with the date of signature
            return k
    return None


def pt_closing_block(A, start, end):
    """Portugal (FX7, census class closing): the printed closing block that ends a published text, e.g.
    "Ministério da Justiça, 18 de Janeiro de 1960. - O Ministro da Justiça, João de Matos Antunes Varela.",
    "Presidência do Conselho de Ministros, 17 de Dezembro de 1990." + "O Primeiro-Ministro, Name.",
    a dated subscriber, a colonial publication order and "(ver documento original)". The block is the longest
    run of such rows that ends the text; it must hold a full date, follow body text that does not introduce a
    list, and hold no quotation. A block holding an execution formula ("Assinado em", "Promulgado em",
    "Publique-se.", "Visto e aprovado") or an issuing office alone is left to the
    presidential and order rules (_order_end, _presidential_end), which require complete evidence.
    Returns the block's byte offset, or None."""
    rows = list(boundaries._rows(A[start:end].decode('utf-8'), 'PT'))
    if len(rows) < 2 or any(r.quoted for r in rows[-8:]):
        return None
    i, kinds = len(rows), []
    while i > 1:
        k = _pt_close_kind(rows[i-1].raw)
        if k is None or (k in ('id', 'original') and any(x not in ('id', 'original') for x in kinds)):
            break
        kinds.append(k)
        i -= 1
    while i < len(rows) and kinds and kinds[-1] in ('id', 'original', 'order'):
        kinds.pop()                      # the block opens with the office, date or subscription, never below it
        i += 1
    if not any(k in ('dated', 'signed') for k in kinds) or i < 1 or i == len(rows):
        return None
    if any(k in ('formula', 'office') for k in kinds):
        return None                      # execution formulas and issuing offices: the presidential/order rules decide
    body = rows[i-1].raw
    if body.endswith((':', ',', ';', '-', '—')) or any(q in r.raw for r in rows[i:] for q in '«»“”"'):
        return None
    return start + rows[i].start


_PT_AMEND_FORMULA = re.compile(r'(?i)(?:seguinte\s+(?:nova\s+)?reda[cç]?[çc]ão|passa\w*\s+a\s+ter|'
                               r'(?:é|são)\s+(?:aditad|substituíd|alterad|revogad|introduzid)\w*|seguintes\s+alterações|'
                               r'(?:aditamento|alteração|alterações)\s+(?:ao|à|aos|às|do|da)\s)')
_PT_RECITAL = re.compile(r'(?:Considerando|CONSIDERANDO)\b')
_PT_ENACTS = re.compile(r'(?i)\b(?:mand[ao]m?|determin\w*|decret\w*|resolv\w*|delibera\w*|ordena\w*|seguinte|assim|'
                        r'nestes termos|aprova\w*)\b')


_PT_POINT = re.compile(r'([1-9]\d{0,2})\.º(?=\s|$)')
_PT_STRUCTURE = re.compile(r'(?:#+\s*)?(?:Art(?:igo|\.)|ARTIGO|Cap[íi]tulo|CAP[ÍI]TULO|SEC[ÇC][ÃA]O|T[ÍI]TULO|ANEXO|Anexo)\b')


def _pt_point_caption(t):
    """A point's printed caption: short, capitalised, no end punctuation, no number or reference in it."""
    return (len(t) <= 80 and t[:1].isupper() and not t.endswith(('.', ';', ':', ',')) and not re.search(r'\d', t)
            and len(t.split()) <= 8)


def pt_points(A, start, end):
    """Portugal (FX7, TRIAGE2 b74413bd granularity class): a published order held as one provision whose
    operative part is a series of numbered points ("Manda o Governo ..., o seguinte:" then "1.º ...",
    "2.º ...", ...). The title, recitals and formula are the preamble (the chunk's own piece); each point is
    a provision labelled "N.º" (path point:N), as _pt_instrument does for the approved-regulation layout.
    The formula is the row right above point 1: it ends in a colon and holds an enacting word and no amending
    instruction; points run 1, 2, 3 ... without a gap or repeat (at least
    two); no row after the formula is quoted, holds guillemets, or opens an article, chapter, section, title
    or annex. Returns the pieces, or None."""
    rows = list(boundaries._rows(A[start:end].decode('utf-8'), 'PT'))
    p1 = next((j for j in range(2, len(rows)) if re.match(r'1\.º(?=\s|$)', rows[j].raw)), None)
    f = p1 - 1 if p1 is not None and rows[p1 - 1].raw.endswith(':') else None
    if (f is None or f + 2 >= len(rows) or not _PT_ENACTS.search(rows[f].raw)
            or _PT_AMEND_FORMULA.search(rows[f].raw) or boundaries._FLAT_EDIT.search(rows[f].text)
            or any(r.quoted for r in rows[:f + 1])):
        return None
    pts, want = [], 1
    for j in range(f + 1, len(rows)):
        r = rows[j]
        if (r.quoted or re.search('[«»“”"]', r.raw) or _PT_STRUCTURE.match(r.raw) or _PT_AMEND_FORMULA.search(r.raw)
                or (r.hit and r.hit[0] in ('provision', 'division', 'annex'))):
            return None
        m = _PT_POINT.match(r.raw)
        if m and int(m[1]) == want:
            pts.append((j, want))
            want += 1
        elif m or (j == f + 1):
            return None                      # a repeated or skipped number, or text before point 1
    if len(pts) < 2:
        return None
    # a caption printed above a point ("Disposições finais" then "9.º ...") is that point's heading
    cap = {j for k, (j, _) in enumerate(pts) if k and j - 1 > pts[k - 1][0] and _pt_point_caption(rows[j - 1].raw)}
    out = [_piece('preamble', start, start + rows[f + 1].start, A, orig=True)]
    for k, (j, n) in enumerate(pts):
        nxt = pts[k + 1][0] if k + 1 < len(pts) else None
        e = end if nxt is None else start + rows[nxt - 1 if nxt in cap else nxt].start
        if j in cap:
            out.append(_piece('heading', start + rows[j - 1].start, start + rows[j].start, A, role='provision_heading'))
        out.append(_piece('provision', start + rows[j].start, e, A, label='%d.º' % n, path=['point:%d' % n]))
    out = _seq(out)
    return out if len(out) == len(pts) + len(cap) + 1 and _covers(A, start, end, out) else None


def pt_recitals(A, start, end):
    """Portugal (FX7, census class merged): a published text held as one provision that opens with recitals
    ("Considerando ...") closed by an enacting formula ending in a colon ("Manda o Governo ..., o seguinte:",
    "Assim:", "Determina-se o seguinte:"). The title, the recitals and the formula are the preamble; the
    operative text after the formula stays the provision. The formula is the first row after the last
    recital that ends in a colon, at most three rows below it, holding an enacting word; it must be followed
    by operative text, and no row up to it may be quoted. Returns (the operative text's byte offset, its printed
    label when it is the "Artigo único"), or None."""
    rows = list(boundaries._rows(A[start:end].decode('utf-8'), 'PT'))
    rec = [j for j, r in enumerate(rows) if _PT_RECITAL.match(r.raw)]
    if not rec or rec[0] == 0:
        return None
    last = rec[-1]
    form = next((j for j in range(last + 1, min(last + 4, len(rows))) if rows[j].raw.endswith(':')), None)
    if form is None or not _PT_ENACTS.search(rows[form].raw):
        # no formula of its own: the operative sentence follows the recitals ("Determino que ...")
        if (rec[0] > 3 or last + 1 >= len(rows) or not rows[last].raw.endswith(('.', ';'))
                or not _PT_ENACTS.search(rows[last + 1].raw[:160])
                or re.match(r'(?:[a-z]\)|\d+[.)]|[-—–•])', rows[last + 1].raw)):
            return None
        form = last
    while (form + 2 < len(rows) and rows[form + 1].raw.endswith(':') and _PT_ENACTS.search(rows[form + 1].raw)
           and not re.match(r'(?:Art(?:igo|\.)|\d)', rows[form + 1].raw)):
        form += 1                        # "Nestes termos:" then "O Governo decreta ..., o seguinte:"
    if (form + 1 >= len(rows) or any(r.quoted or re.search('[«»“”]', r.raw) for r in rows[:form + 1])
            or any(_PT_RECITAL.match(r.raw) for r in rows[form + 1:])):
        return None
    single = re.match(r'(?:[-—–]\s*)?(Artigo único)(?=[ .\-—–]|$)', rows[form + 1].raw)
    if any(boundaries._FLAT_EDIT.search(r.text) or _PT_AMEND_FORMULA.search(r.text) for r in rows[last + 1:form + 1]):
        return None                      # an amending instruction is operative text, never preamble
    if any((r.hit and r.hit[0] in ('provision', 'division', 'annex')) or re.match(r'(?:#+\s*)?(?:Art(?:igo|\.)|ARTIGO|Cap[íi]tulo|CAP[ÍI]TULO|SEC[ÇC][ÃA]O|ANEXO|Anexo)\b', r.raw)
           for r in rows[form + 1 + bool(single):]):
        return None                      # designations below the formula: the act's own structure decides
    return start + rows[form + 1].start, single[1] if single else None



_PT_DIV_ROW = re.compile(r'(?:T[ÍI]TULO|T[íi]tulo|CAP[ÍI]TULO|Cap[íi]tulo|SUBSEC[ÇC][ÃA]O|Subsec[çc][ãa]o|SEC[ÇC][ÃA]O|'
                         r'Sec[çc][ãa]o|SUBDIVIS[ÃA]O|Subdivis[ãa]o|DIVIS[ÃA]O|Divis[ãa]o|PARTE|Parte|LIVRO|Livro)\s+'
                         r'(?:[IVXLC]{1,7}|[1-9]\d{0,2}(?:\.?º)?|[ÚU]NIC[OA]|[ÚU]nic[oa]|PRELIMINAR|Preliminar)(?:-[A-Z])?\.?')


def _pt_next_article(c, following):
    """The next indexed article of the same file follows this one in number order, with no special role."""
    path, nxt = (c or {}).get('path') or [], (following or {}).get('path') or []
    m = re.fullmatch(r'art:([1-9]\d*)', path[-1]) if path else None
    return bool(m and nxt and nxt[-1] == 'art:%d' % (int(m[1]) + 1) and following.get('file') == c.get('file')
                and not any(following.get(k) or c.get(k) for k in ('form', 'contents', 'reserved', 'join')))


def pt_trailing_divisions(A, start, end):
    """Portugal (FX7, census class designation): the next division's printed heading left at the end of an
    article that is followed by another article ("SECÇÃO II" + caption, often stacked: "SECÇÃO II" + caption +
    "SUBSECÇÃO I" + caption; the shared splitter takes only a single heading). The block is the longest run of
    division lines, each under at most two caption lines (short, no end punctuation, not a designation or a
    list item), that ends the article and opens on a division line below body text. Returns one heading
    piece per division line (role division_heading, its printed designation), or None."""
    rows = list(boundaries._rows(A[start:end].decode('utf-8'), 'PT'))
    if len(rows) < 3 or any(r.quoted or re.search('[«»“”"]', r.raw) or boundaries._FLAT_EDIT.search(r.text) for r in rows):
        return None
    i, captions, top = len(rows), 0, None
    while i > 1:
        raw = rows[i-1].raw.lstrip('#').strip()
        if _PT_DIV_ROW.fullmatch(raw):
            top, captions = i - 1, 0
        elif (captions < 2 and len(raw) <= 200 and not raw.endswith(('.', ';', ':', ',')) and raw[:1].isupper()
              and not re.match(r'(?:Art(?:igo|\.)|ANEXO|Anexo|[a-z]\)|\d)', raw)):
            captions += 1
        else:
            break
        i -= 1
    if (top is None or top != i or top < 1 or not rows[top-1].raw.endswith('.') or len(rows) - top < 2
            or re.match(r'(?:[a-z]|[ivxlc]+|\d+)\)', rows[top-1].raw) or any(r.raw.endswith(':') for r in rows[:top])):
        return None                      # lists and their items stay with the list rules (_list_division)
    starts = [j for j in range(top, len(rows)) if _PT_DIV_ROW.fullmatch(rows[j].raw.lstrip('#').strip())]
    out = []
    for k, j in enumerate(starts):
        e = start + rows[starts[k+1]].start if k + 1 < len(starts) else end
        piece = _piece('heading', start + rows[j].start, e, A, role='division_heading',
                       printed_division=rows[j].raw.lstrip('#').strip().rstrip('.'))
        if piece is None:
            return None
        out.append(piece)
    return out



def _inline_council(A, start, end, c, point):
    """Undated minutes with a single or long list of subscribers. Move
    only the independently recognised promulgation of this same decree.
    The caller excludes open cross-article quotes and joined members.
    """
    path = re.fullmatch(r'legislacao/decreto-lei/(19\d\d)/(\d+)/texto\.md', c['file'])
    if (not path or not A.startswith(f'Decreto-Lei n.º {path[2]}/{path[1][-2:]}\n'.encode())
            or not A.startswith(('Art. ' + c['path'][0][4:] + '.º ').encode(), start)):
        return
    rows = list(boundaries._rows(A[start:end].decode(), 'PT'))
    if (len(rows) < 5 or rows[-3].start != point.offset or any(r.hit for r in rows[1:-4])
            or not rows[-5].raw.endswith('.') or rows[-5].raw.endswith('..')
            or len(rows[-5].raw.split()) < (6 if len(rows) == 5 else 4)
            or any(r.quoted or boundaries._FLAT_EDIT.search(r.text) or boundaries.absorb._INSERT.search(r.text)
                   or re.search('[«»“”„"]', r.raw) for r in rows)):
        return
    minutes, issue, publish, office = [r.raw for r in rows[-4:]]
    head, *names = minutes[:-1].split(' - ')
    stamp = re.fullmatch(r'Promulgado em (\d{1,2}) de (\w+) de ' + path[1] + r'\.', issue)
    if (not stamp or head != 'Visto e aprovado em Conselho de Ministros.' or not minutes.endswith('.')
            or not 1 <= len(names) <= 16 or not all(map(_subscriber, names))
            or publish != 'Publique-se.' or not office.startswith('O Presidente da República, ')
            or not office.split(', ', 1)[1].isupper() or not _office(office)):
        return
    from datetime import date
    try:
        months = boundaries.furniture._MONTHS['pt'].split('|')
        date(int(path[1]), months.index(stamp[2].lower()) + 1, int(stamp[1]))
    except ValueError:
        return
    return start + rows[-4].start


def _council_block(A, start, end, c, points):
    """Promulgation already proved by the common recognizer. Check whether a
    long or plural council subscription directly precedes that seam. Require
    the full six-line block with both offices and chronological dates.
    """
    if (not points or points[0].kind != 'signature' or len(points) > 2
            or len(points) == 2 and points[1].kind != 'annex'
            or not re.fullmatch(r'legislacao/decreto-(?:lei|regulamentar)/(?:19|20)\d{2}/[^/]+/texto\.md',
                                c['file']) or not A.startswith(('Artigo ' + c['path'][0][4:] + '.º\n').encode(), start)):
        return
    stop = start + points[1].offset if len(points) == 2 else end
    rows = list(boundaries._rows(A[start:stop].decode(), 'PT'))
    if (len(rows) < 8 or rows[-5].start != points[0].offset
            or any(r.quoted or boundaries._FLAT_EDIT.search(r.text) or boundaries.absorb._INSERT.search(r.text)
                   or re.search('[«»“”„"]', r.raw) for r in rows)
            or any(r.hit for r in rows[1:-6]) or not rows[-7].raw.endswith('.')
            or rows[-7].raw.endswith('..') or len(rows[-7].raw.split()) < 4):
        return
    minutes, issue, publish, president, counter, minister = [r.raw for r in rows[-6:]]
    head, *names = minutes[:-1].split(' - ')
    if (not minutes.endswith('.') or not 2 <= len(names) <= 16 or not all(map(_subscriber, names))
            or publish != 'Publique-se.' or not president.startswith('O Presidente da República, ')
            or not _office(president) or not minister.startswith('O Primeiro-Ministro, ') or not _office(minister)
            or not _countersign_date(counter) or _pt_quoted(A, start)):
        return
    from datetime import date
    months = boundaries.furniture._MONTHS['pt'].split('|')
    stamps = []
    for prefix, line in [(r'Visto e aprovado em Conselhos? de Ministros de ', head),
                         ('Promulgado em ', issue), ('Referendado em ', counter)]:
        match = re.fullmatch(prefix + r'(\d{1,2}) de (\w+) de (\d{4})\.', line)
        if not match:
            return
        try:
            stamps.append(date(int(match[3]), months.index(match[2].lower()) + 1, int(match[1])))
        except ValueError:
            return
    if stamps[0] <= stamps[1] <= stamps[2] and (stamps[2] - stamps[0]).days <= 366:
        return (boundaries.Point(rows[-6].start, 'signature'), *points[1:])


def _before_attachment(A, start, end, c, next_annex):
    """Confirmed Portuguese subscription with an immediately following annex.

    The first annex may begin the next indexed member or be part of this
    terminal chunk. In the former case inspect only its printed opening,
    leaving the attachment extent and address entirely with that member.
    """
    if not A.startswith(b'Artigo ', start) or A.find(b'Publique-se.', start, end) < 0:
        return
    if next_annex is not None:
        if (not end <= next_annex < len(A) or A[end:next_annex].strip()
                or not A.startswith(b'ANEXO', next_annex)):
            return
        limit = min(len(A), next_annex + 700)
        nl = A.rfind(b'\n', next_annex, limit)
        if limit < len(A) and nl < 0:
            return
        text = A[start:nl if limit < len(A) else limit].decode()
    else:
        text = A[start:end].decode()
    if not text.startswith('Artigo ' + c['path'][0][4:] + '.º\n'):
        return
    pair = boundaries.split_points(text, country='PT', last=True)
    if [p.kind for p in pair] != ['signature', 'annex']:
        return
    sig, ann = pair
    if next_annex is not None and start + ann.offset != next_annex:
        return
    annex = A[start+ann.offset:start+ann.offset+20].split(b'\n')[0]
    if annex not in (b'ANEXO', b'ANEXO I'):
        return
    moved = _council_block(A, start, end, c, pair)
    if moved:
        return moved[:1] if next_annex is not None else moved
    rows = list(boundaries._rows(A[start:start+ann.offset].decode(), 'PT'))
    block = [r for r in rows if r.start >= sig.offset]
    if (len(block) != 6 or not _approval(block[0]) or not block[1].raw.startswith('Promulgado em ')
            or block[2].raw != 'Publique-se.' or not block[3].raw.startswith('O Presidente da República, ')
            or not _office(block[3].raw) or not block[5].raw.startswith('O Primeiro-Ministro, ')
            or not _office(block[5].raw) or not _countersign_date(block[4].raw)
            or any(r.quoted or boundaries._FLAT_EDIT.search(r.text) for r in rows)
            or _pt_quoted(A, start)):
        return
    return pair[:1] if next_annex is not None else pair


def _approved_treaty(A, p, c, following, text):
    """Between an approval decree and article one of the approved instrument.

    The closing is terminal only for the decree. Keep the treaty recitals
    separate from both the approval provision and its subscription.
    """
    if (not p.get('orig') or c.get('path') != ['art:único'] or c.get('context') or c.get('join')
            or (c.get('file') or '').rsplit('/', 1)[-1] != 'texto.md'
            or not following or following.get('path') != ['art:1'] or following.get('file') != c['file']
            or any(following.get(k) for k in ('children', 'form', 'contents', 'reserved', 'join', 'role'))
            or following.get('count') is False or following.get('kind', 'provision') != 'provision'
            or not re.match(rb'\s*\n[ \t]*(?:Artigo 1(?:\.\xc2\xba)?|Article 1)[ \t]*\r?\n',
                            A[p['e']:p['e']+64])):
        return
    rows = list(boundaries._rows(text, 'PT'))
    i = 2 if rows and rows[0].raw == 'Artigo único' else 1
    if (len(rows) < i+8 or not rows[i-1].raw.endswith('.') or not _approval(rows[i])
            or not rows[-1].raw.endswith(':') or any(r.quoted or boundaries._FLAT_EDIT.search(r.text)
                or boundaries._TEMPLATE.search(r.text) for r in rows)
            or any(r.hit or re.match(r'(?i)^(?:artigo|article|art\.|anexo|mapa)\s', r.text)
                   for r in rows[i+6:]) or _pt_quoted(A, p['s'])):
        return
    approval = ' '.join(r.raw for r in rows[:i])
    title = rows[i+6].raw
    if not title.isupper() or not approval.startswith('Artigo único'):
        return
    approved = re.match(r'Artigo único\.? É aprovad[oa](?:, para ratificação,)? [oa] '
                        r'(Acordo|Protocolo|Convenção) (.+)', approval)
    if not approved:
        return
    subject = ' '.join((approved[1] + ' ' + approved[2]).upper().split()[:3]).rstrip('.,')
    if (not title.startswith(subject) and not (subject.startswith('CONVENÇÃO CONTRA ')
            and title.startswith('CONVENTION CONTRE ') and A[p['e']:].lstrip().startswith(b'Article 1'))):
        return
    issue, publish, president, date, minister = rows[i+1:i+6]
    if (not re.fullmatch(r'(?:Assinado|Ratificado|Promulgado) em (?:0?[1-9]|[12]\d|3[01]) de (?:'
                         + boundaries.furniture._MONTHS['pt'] + r') de \d{4}\.', issue.raw, re.I)
            or publish.raw != 'Publique-se.' or not president.raw.startswith('O Presidente da República, ')
            or not _office(president.raw) or not _countersign_date(date.raw)
            or not minister.raw.startswith('O Primeiro-Ministro, ') or not _countersigned(minister.raw)):
        return
    sign, treaty = p['s'] + rows[i].start, p['s'] + rows[i+6].start
    return [dict(p, e=sign), dict(kind='signature', s=sign, e=treaty),
            dict(kind='preamble', s=treaty, e=p['e'])]


def _list_division(A, p, c, following, text):
    """An enumeration, not inserted text, before a new Portuguese division.

    The shared insertion guard stops the scan at 'seguintes ...:'. Require
    the list, the resumed paragraph and *both* independent article numbers.
    """
    if (not following or c.get('join') or c['file'].rsplit('/', 1)[-1] != 'texto.md'
            or any(following.get(k) for k in ('children', 'form', 'contents', 'reserved', 'join', 'role'))
            or following.get('count') is False or following.get('kind', 'provision') != 'provision'):
        return
    path = (c if p.get('orig') else p).get('path') or []
    if len(path) != 1 or not re.fullmatch(r'art:[1-9]\d{0,4}', path[0]):
        return
    idx = int(path[0][4:])
    if (following.get('path') != [f'art:{idx+1}'] or not text.startswith(f'Artigo {idx}.º\n')
            or not re.match(rb'\s*\n\s*' + re.escape(f'Artigo {idx+1}.º'.encode()) + rb'\s*\n',
                            A[p['s']+len(text.rstrip().encode()):p['e']+72]) or 'seguinte' not in text):
        return
    rows = list(boundaries._rows(text, 'PT'))
    if len(rows) < 7:
        return
    marker, title = rows[-2:]
    if (not re.fullmatch(r'(?:SECÇÃO|CAPÍTULO) [IVXLCDM]+', marker.text) or not _caption(title.text)
            or not rows[-3].text.endswith('.') or any(r.quoted or boundaries._FLAT_EDIT.search(r.text)
                or boundaries._TEMPLATE.search(r.text) for r in rows)
            or [r.hit for r in rows if r.hit] != [('provision', 'es/pt', f'Artigo {idx}.'),
                                                 ('division', 'es/pt', marker.text)]):
        return
    intro = [i for i, r in enumerate(rows) if boundaries.absorb._INSERT.search(r.text)]
    if len(intro) != 1 or not re.fullmatch(r'1 [-–] .+seguintes? [^:]+:', rows[intro[0]].text):
        return
    tail = rows[intro[0]+1:-2]
    if len(tail) < 3 or not tail[0].text.startswith('a) ') or not tail[1].text.startswith('b) '):
        return
    resumed = next((j for j, r in enumerate(tail) if re.match(r'2 [-–] ', r.text)), None)
    if (not resumed or not tail[resumed-1].text.endswith('.') or _pt_quoted(A, p['s'])):
        return
    cut = p['s'] + marker.start
    return [dict(p, e=cut), dict(kind='heading', s=cut, e=p['e'], role='division_heading',
                                 printed_division=marker.text)]


_PT_OPERAND = re.compile(r'«?\s*Artigo ([1-9]\d{0,3})\.º(?:-[A-Z]{1,2})?')
_PT_REDACTION = re.compile(r'(?:passa(?:m)? a ter a seguinte|com a seguinte|a seguinte nova) reda[cç]?[çc]ão\s*:$')
_PT_AMENDS = re.compile(r'(?:reda[cç]?[çc]ão|aditad[oa]s?|seguinte[s]?(?: artigos?)?|seguinte teor)\s*:$')


def _pt_chunk_lines(c, lines):
    return [t.strip() for t in lines[c['line_start'] - 1:c['line_end']] if t.strip()]


def pt_merge_operands(chunks, lines):
    """Portugal (FX7, census classes seq_back / seq_gap / designation): an amending article whose words end
    "... passam a ter a seguinte redação:" quotes the amended articles («Artigo 4.º ... »); the splitter starts
    a new top-level article at every quoted "Artigo N.º" line. The quoted articles go back into their amending
    article when: the amending article (path art:N, top level) ends in such an intro and the next line opens
    the quotation with «Artigo; every following chunk of the same file and context opens with an article line,
    follows without a gap, and the guillemets balance exactly at the end of the last one (its last line ends
    with »); and the next chunk after it resumes the act's own numbering (art:N+1). Returns the chunks, the
    amending article marked _operands and extended over the quotation."""
    out, k = [], 0
    while k < len(chunks):
        m = _pt_operand_end(chunks, k, lines)
        if m is None:
            out.append(chunks[k])
            k += 1
            continue
        quoted = any(t.startswith('«') and _PT_OPERAND.fullmatch(t) for t in _pt_chunk_lines(chunks[k], lines)[1:])
        out.append(dict(chunks[k], line_end=chunks[m]['line_end'],
                        _operands=True if quoted else _pt_chunk_lines(chunks[k + 1], lines)[0]))
        k = m + 1
    return out


def _pt_operand_end(chunks, k, lines):
    c = chunks[k]
    path = c.get('path') or []
    m0 = re.fullmatch(r'art:([1-9]\d*)', path[0]) if len(path) == 1 else None
    if (not m0 or not (c.get('file') or '').endswith('/texto.md')
            or any(c.get(x) for x in ('join', 'form', 'contents', 'reserved'))):
        return None
    L = _pt_chunk_lines(c, lines)
    i = next((j for j in range(1, len(L)) if L[j].startswith('«') and _PT_OPERAND.fullmatch(L[j])), None)
    if i is None and L and _PT_REDACTION.search(L[-1]):
        return _pt_unquoted_end(chunks, k, lines, int(m0[1]))
    if i is None or not _PT_AMENDS.search(L[i - 1]):
        return None
    bal = sum(t.count('«') - t.count('»') for t in L[i:])
    if bal <= 0:
        return None
    n = int(m0[1])
    for j in range(k + 1, min(len(chunks), k + 80)):
        d, prev = chunks[j], chunks[j - 1]
        p = d.get('path') or []
        if (len(p) != 1 or not re.fullmatch(r'art:[1-9]\d*', p[0]) or d.get('file') != c.get('file')
                or (d.get('context') or []) != (c.get('context') or []) or d['line_start'] != prev['line_end'] + 1
                or any(d.get(x) for x in ('join', 'form', 'contents', 'reserved'))):
            return None
        Ld = _pt_chunk_lines(d, lines)
        if not Ld or not _PT_OPERAND.fullmatch(Ld[0]):
            return None
        bal += sum(t.count('«') - t.count('»') for t in Ld)
        if bal < 0:
            return None
        if bal == 0:
            nxt = chunks[j + 1] if j + 1 < len(chunks) else None
            if (not re.search(r'»[.;,]?$', Ld[-1]) or nxt is None
                    or (nxt.get('path') or [None])[-1] != 'art:%d' % (n + 1)):
                return None
            return j
    return None


def _pt_listed_articles(intro):
    """The article numbers an amending intro names ("Os artigos 2.º, 5.º, 6.º e 30.º do Decreto-Lei n.º ...
    passam a ter a seguinte redacção:"), in order; [] unless the list is complete and strictly increasing."""
    m = re.match(r'(?:Artigo\s+[1-9]\d*\.\s*º\s+)?(?:Os|O)\s+artigos?\s+((?:[1-9]\d{0,3}\.\s*º(?:,\s+|\s+e\s+))*'
                 r'[1-9]\d{0,3}\.\s*º)\s', intro)
    if not m:
        return []
    nums = [int(x) for x in re.findall(r'([1-9]\d{0,3})\.\s*º', m[1])]
    return nums if all(a < b for a, b in zip(nums, nums[1:])) else []


def _pt_listed_run(chunks, k, lines, n, listed):
    c, m = chunks[k], k + len(listed)
    if m + 1 >= len(chunks) or (chunks[m + 1].get('path') or [None])[-1] != 'art:%d' % (n + 1):
        return False
    for j, want in zip(range(k + 1, m + 1), listed):
        d, prev = chunks[j], chunks[j - 1]
        Ld = _pt_chunk_lines(d, lines)
        if ((d.get('path') or []) != ['art:%d' % want] or d.get('file') != c.get('file')
                or d['line_start'] != prev['line_end'] + 1 or (d.get('context') or []) != (c.get('context') or [])
                or any(d.get(x) for x in ('join', 'form', 'contents', 'reserved')) or not Ld
                or not re.match(r'(?:Art(?:igo|\.)|ARTIGO)\s*[1-9]\d{0,3}\.?\s*º', Ld[0]) or re.search('[«»]', ' '.join(Ld))):
            return False
    return True


def _pt_unquoted_end(chunks, k, lines, n):
    """Older amendments print the new wording of the amended articles without guillemets ("... passam a ter a
    seguinte redacção:" then "Art. 3.º - 1 - ...", "Art. 4.º ..."), and the act's own next article follows them
    ("Art. 2.º Este diploma entra em vigor ..."): the amended articles run from the next chunk to the last chunk
    before the act's article N+1, each opening on an article line, contiguous, same file and context."""
    c = chunks[k]
    listed = _pt_listed_articles(_pt_chunk_lines(c, lines)[-1])
    if listed and _pt_listed_run(chunks, k, lines, n, listed):
        # the intro names the amended articles ("Os artigos 2.º, 5.º e 6.º ... passam a ter a seguinte redacção:"):
        # exactly those chunks, in that order, then the act's own article N+1 (an amended article may be N+1)
        return k + len(listed)
    for j in range(k + 1, min(len(chunks), k + 41)):
        d, prev = chunks[j], chunks[j - 1]
        p = d.get('path') or []
        if (len(p) != 1 or not re.fullmatch(r'art:[1-9]\d*', p[0]) or d.get('file') != c.get('file')
                or (d.get('context') or []) != (c.get('context') or []) or d['line_start'] != prev['line_end'] + 1
                or any(d.get(x) for x in ('join', 'form', 'contents', 'reserved'))):
            return None
        if p[0] == 'art:%d' % (n + 1):
            return j - 1 if j > k + 1 else None
        Ld = _pt_chunk_lines(d, lines)
        if not Ld or not re.match(r'(?:Art(?:igo|\.)|ARTIGO)\s*[1-9]\d{0,3}\.?\s*º', Ld[0]) or re.search('[«»]', ' '.join(Ld)):
            return None
    return None


def pt_operand_pieces(A, s, e, first=None):
    """The amending article's own words (label, caption, intro) and the quotation of the amended articles,
    held as quoted text (a quote holding one note): quoted articles are not provisions of this act.
    first: the opening line of the unquoted amended articles (None: the quotation opens with «Artigo)."""
    L = _lines(A, s, e)
    i = next((j for j in range(1, len(L)) if (L[j][2] == first if first else
                                              L[j][2].startswith('«') and _PT_OPERAND.fullmatch(L[j][2]))), None)
    if i is None:
        return None
    note = _piece('note', L[i][0], e, A, role='quoted')
    return _seq([dict(_piece('provision', s, L[i][0], A), orig=True), _quote([note])])


def partition_members(A, s, e, kind, c, pieces=None, *, last=True, unit="", next_annex=None, next_article=None):
    """Apply shared byte cuts to individual leaves, before minting addresses.

    A serial file closes on its last chunk or just before an indexed annex. Quoted acts, arrangements,
    structured annexes and embedded repeats are not independent hosts. Keep
    the entire first piece descriptor (path, count and printed label included).
    """
    if c and (c.get("reserved") or c.get("form") or c.get("contents")):
        return pieces
    if unit == 'n:pt' and c and c.get('_operands') and not pieces and kind == 'provision':
        quoted = pt_operand_pieces(A, s, e, c['_operands'] if isinstance(c['_operands'], str) else None)
        if quoted and _covers(A, s, e, quoted):
            return quoted
    initial = pieces or [dict(s=s, e=e, kind=kind, orig=True)]
    out = []
    for i, p in enumerate(initial):
        host = p["kind"]
        if (host not in ("provision", "signature", "annex", "heading") or "children" in p
                or p.get("count") is False or p.get("role") in ("arrangement", "form", "contents")):
            out.append(p)
            continue
        start = p["s"]
        text = A[start:p["e"]].decode("utf-8")
        terminal = last and i == len(initial) - 1 and host == "provision"
        points = boundaries.split_points(text, country=_region(unit), last=terminal, host=host)
        if (terminal and unit == 'n:it' and not pieces and c and 'Ordiniamo' in text):
            decree = _registered_decree(A, start, p['e'], c, points)
            if decree and _covers(A, start, p['e'], decree):
                out.extend(decree)
                continue
        if (unit == 'n:pt' and host == 'provision' and not pieces and c and not c.get('join')
                and (terminal or next_annex is not None)
                and (c.get('file') or '').rsplit('/', 1)[-1] == 'texto.md'
                and len(c.get('path') or []) == 1 and re.fullmatch(r'art:[1-9]\d*', c['path'][0])
                and (next_annex is not None or any(pt.kind == 'annex' for pt in points))):
            points = _before_attachment(A, start, p['e'], c, next_annex) or points
        if (unit == 'n:pt' and not pieces and host == 'provision' and c and not c.get('join')
                and len(c.get('path') or []) == 1 and re.fullmatch(r'art:[1-9]\d*', c['path'][0])
                and (c.get('file') or '').endswith('/texto.md') and len(points) == 1):
            if terminal and points[0].kind == 'signature' and not A[p['e']:].strip():
                points = _council_block(A, start, p['e'], c, points) or points
            elif (not terminal and points[0].kind == 'annex' and not next_annex
                  and A.startswith(b'ANEXO\n', start + points[0].offset)):
                # Opening of a code before the next indexed division. Preserve
                # the existing annex cut and the entire subsequent hierarchy.
                pair = boundaries.split_points(text, country='PT', last=True)
                if len(pair) == 2 and pair[1] == points[0]:
                    points = _council_block(A, start, p['e'], c, pair) or points
        if (terminal and unit == 'n:pt' and p.get('orig') and c and not c.get('context')
                and not c.get('join') and (c.get('file') or '').rsplit('/', 1)[-1] == 'texto.md'
                and len(c.get('path') or []) == 1 and re.fullmatch(r'art:[1-9]\d*', c['path'][0])):
            if (not points or any(pt.kind == 'signature' for pt in points)) and _pt_quoted(A, start):
                out.append(p)
                continue
            # No operative body before the subscribers: a publication block
            # on its own cannot justify splitting this indexed member.
            if (len(points) == 1 and points[0].kind == 'signature' and c['path'] == ['art:2']
                    and (c.get('file') or '').startswith('legislacao/decreto/')
                    and _publication([v for _, _, v in _lines(A, start, p['e'])],
                                     c['file'].split('/')[2], False)):
                out.append(p)
                continue
            # Same closing as a separately indexed subscription, but within
            # one final article. Only move an already proven signature seam.
            if len(points) == 1 and points[0].kind == 'signature' and not A[p['e']:].strip():
                cut = (_inline_council(A, start, p['e'], c, points[0])
                       or approval_start(A, start, start + points[0].offset))
                if cut is not None:
                    points = (boundaries.Point(cut-start, 'signature'),)

        if unit == 'n:pt' and c and host == 'provision' and not points and not terminal:
            following = initial[i+1] if i+1 < len(initial) else next_article
            refined = (_approved_treaty(A, p, c, following, text)
                       or _list_division(A, p, c, following, text))
            if refined:
                out.extend(refined)
                continue
            heads = (pt_trailing_divisions(A, start, p['e'])
                     if i + 1 == len(initial) and _pt_next_article(c, next_article) and not _pt_quoted(A, start)
                     else None)
            if heads:
                out.append(dict(p, e=heads[0]['s']))
                out.extend(heads)
                continue
        if terminal and not points and p.get('orig'):
            if (unit == 'n:pt' and not pieces and c and c.get('path') == ['text']
                    and not c.get('join') and not c.get('context')
                    and (c.get('file') or '').rsplit('/', 1)[-1] == 'texto.md'):
                attachment = (_decree_article(A, start, p['e'], c)
                              or _order_attachment(A, start, p['e']))
                if attachment:
                    out.extend(attachment)
                    continue
            cut = _terminal_formula(A, start, p['e'], c, unit)
            if (cut is None and unit == 'n:pt' and c and not c.get('join') and _pt_whole_or_article(c)
                    and (c.get('file') or '').rsplit('/', 1)[-1] == 'texto.md'):
                cut = pt_closing_block(A, start, p['e'])
                attached = None if cut is not None else pt_closing_annex(A, start, p['e'])
                if attached:
                    out.extend([dict(p, e=attached[0]), dict(kind='signature', s=attached[0], e=attached[1]),
                                attached[2]])
                    continue
            op = None
            if (unit == 'n:pt' and not pieces and c and c.get('path') == ['text'] and not c.get('join')
                    and not c.get('context') and (c.get('file') or '').rsplit('/', 1)[-1] == 'texto.md'):
                stop = p['e'] if cut is None else cut
                points = pt_points(A, start, stop)
                if points:
                    out.extend(points)
                    if cut is not None:
                        out.append(dict(kind='signature', s=cut, e=p['e']))
                    continue
                op = pt_recitals(A, start, stop)
            if op is not None:
                op, single = op
                out.extend([dict(kind='preamble', s=start, e=op),
                            dict(p, s=op, e=p['e'] if cut is None else cut, **({'label': single} if single else {}))])
                if cut is not None:
                    out.append(dict(kind='signature', s=cut, e=p['e']))
                continue
            if cut is not None:
                out.extend([dict(p, e=cut), dict(kind='signature', s=cut, e=p['e'])])
                continue
        if not points or any(pt.kind not in ("signature", "annex", "heading") for pt in points):
            out.append(p)
            continue
        for u, v, k in boundaries.partition(text, points, host):
            a, b = start + u, start + v
            if not u:
                out.append(dict(p, e=b))
            elif k == "annex":
                # Keep the shared envelope, even for an indented heading.
                annex = _annex(A, _lines(A, a, b), b)
                out.append(dict(annex, s=a, e=b))
            else:
                out.append(dict(s=a, e=b, kind=k))
    res = out if len(out) > len(initial) and _covers(A, s, e, out) else pieces
    if (unit == 'n:pt' and c and not c.get('join') and _pt_whole_or_article(c)
            and (c.get('file') or '').endswith('/texto.md') and (res or (last and next_annex is not None))):
        base = res or [dict(s=s, e=e, kind=kind, orig=True)]
        moved = _pt_raise_signature(A, base, before_annex=not res)
        if moved != base and _covers(A, s, e, moved):
            res = moved
    return res


_PT_ANNEX_HEAD = re.compile(r'(?:ANEXO|Anexo)(?:\s+(?:[IVXL]{1,6}|[1-9]\d{0,2}|[A-Z]|ÚNICO|[ÚU]nico))?\.?')


def pt_closing_annex(A, start, end):
    """Portugal (FX7, census class annex_in_body): a text printed as dated closing block, then its annex
    ("... em 7 de Janeiro de 2005." then "ANEXO" and the annexed list or table) where the shared splitter
    makes no cut. The annex opens on the first bare annex heading line below body text; the closing block
    right above it must be recognised (pt_closing_block) and open on the place or office and date (a dated
    subscriber alone stays with _dated_attachment, which matches it to the order), and nothing above it may
    be quoted. Returns
    (closing offset, annex offset, annex piece: the heading and the rest as its note), or None."""
    rows = list(boundaries._rows(A[start:end].decode('utf-8'), 'PT'))
    j = next((k for k, r in enumerate(rows) if k >= 2 and r.hit and r.hit[0] == 'annex'
              and _PT_ANNEX_HEAD.fullmatch(r.raw)), None)
    if j is None or any(r.quoted or re.search('[«»“”]', r.raw) for r in rows[:j]):
        return None
    ann = start + rows[j].start
    cut = pt_closing_block(A, start, ann)
    top = next((r for r in rows if start + r.start == cut), None) if cut is not None else None
    if top is None or re.match(r'(?:O|A|Os|As|Pel[oa]s?)\s', top.raw):
        return None                      # a dated subscriber above an annex: the order rules check its office
    annex = _annex(A, _lines(A, ann, end), end)
    return (cut, ann, annex) if annex and annex.get('children') else None


def _pt_whole_or_article(c):
    """A whole published text (path text) or one top-level article of it (path art:N, any context)."""
    path = c.get('path') or []
    return path == ['text'] or (len(path) == 1 and re.fullmatch(r'art:[1-9]\d*', path[0]) is not None)


def _pt_raise_signature(A, pieces, before_annex=False):
    """Portugal (FX7): a signature cut below the issuing office and date, or an annex cut below them, leaves the
    dated closing block at the end of the provision above; that block becomes (or joins) the signature.
    before_annex: the provision is the last piece before an indexed annex of the same file."""
    out, k = list(pieces), 0
    while k < len(out):
        a, b = out[k], (out[k + 1] if k + 1 < len(out) else None)
        if a and a.get('kind') == 'provision' and not a.get('children'):
            if (b and b.get('kind') == 'signature' and a['e'] <= b['s'] and not A[a['e']:b['s']].strip()):
                cut = pt_closing_block(A, a['s'], a['e'])
                if cut is not None and a['s'] < cut < a['e']:
                    out[k], out[k + 1] = dict(a, e=cut), dict(b, s=cut)
            elif (b and b.get('kind') == 'annex') or (b is None and before_annex):
                cut = pt_closing_block(A, a['s'], a['e'])
                if cut is not None and a['s'] < cut < a['e']:
                    out[k:k + 1] = [dict(a, e=cut), dict(kind='signature', s=cut, e=a['e'])]
                    k += 1
        k += 1
    return out


# A catalogue member supplies independent evidence of the article below
# these unpunctuated identifiers. Do not extend the generic body scanner.
_CATALOGUE_ID = re.compile(
    r'CAP[IÍ]TULO (?:SÉTIMO|DECIMO(?:PRIMER|SEGUND|TERCER|CUART|QUINT|SEXT|SÉTIM|SÉPTIM|OCTAV|NOVEN)O)'
    r'|SECCI[OÓ]N (?:[A-Z]|SÉTIMA|UNDÉCIMA|DUODÉCIMA)')


def _catalogue_wrap(caption):
    """Single-line nominal rubric, or a comma-separated list broken at commas."""
    lines = [r.text for r in caption]
    if len(lines) == 1:
        return re.fullmatch(r'(?:Principios y deberes|Obligaciones y responsabilidades) de [\w ,]{85,170}\.?',
                            lines[0])
    return (lines[0].startswith(('Del ', 'De la ', 'De los ', 'De las '))
            and all(_heading_caption(v.rstrip(',')) and v.endswith(',') for v in lines[:-1])
            and ' y ' in lines[-1] and _heading_caption(lines[-1]))


def _catalogue_division(A, s, cut, prefix):
    """Keep a printed rubric with its wraps, but not a publisher's parenthesis."""
    first = prefix[0]
    if len(prefix) > 5 or any(v.hit for v in prefix[1:]):
        return
    if first.hit and first.hit[:2] == ('division', 'es/pt'):
        marker = first.hit[2]
    elif not first.hit and _CATALOGUE_ID.fullmatch(first.text.upper()):
        marker = first.text
    else:
        return
    if not first.text.startswith(marker):
        return
    tail = first.text[len(marker):]
    inline = re.fullmatch(r'[.:] +(.{3,120})', tail)
    if inline:
        if not _caps(inline[1]) or not _heading_caption(inline[1]):
            return
    elif tail not in ('', '.', ' -'):
        return
    caption = prefix[1:]
    label = first.text if tail in ('', '.') else marker
    head = dict(role='division_heading', printed_division=label)
    start, end = s, cut
    parts = []

    def editorial(row):
        return row.text.startswith(('(Así ', '(Corrida la numeración ')) and row.text.endswith(')')

    if caption and editorial(caption[-1]):
        end = s + caption.pop().start
    elif len(caption) >= 2 and editorial(caption[0]) and not inline:
        note = s + caption.pop(0).start
        start = s + caption[0].start
        parts.extend([_piece('heading', s, note, A, **head),
                      _piece('note', note, start, A, role='editorial')])
        head = dict(role='division_heading')
    if inline:
        if caption:
            return
    elif not caption:
        return
    elif not (_catalogue_wrap(caption) or boundaries._flat_title([(v.start, v.text) for v in caption])):
        if not _heading_caption(caption[0].text.removesuffix('.').removesuffix(',')):
            return
        for above, v in zip(caption, caption[1:]):
            join = r'(?:y|o|de|del|para|en|a|la|los|las|el|durante)'
            if (v is caption[-1] and len(above.text) >= 24 and above.text[-1].isalpha()
                    and re.fullmatch(r'[a-záéíóúñ]{4,30}(?:ales|ados|adas|iva|ivas|ivo|ivos)\.?', v.text)):
                continue
            if (not re.fullmatch(r'[a-záéíóúñ][\w ,()/\-]{2,110}\.?', v.text)
                    or not (re.match(join + ' ', v.text) or re.search(' ' + join + '$', above.text)
                            or len(above.text) >= 24 and not above.text.endswith('.')
                            and not v.text.endswith('.') and ' ' in v.text)):
                return
    if caption and caption[-1].text.endswith((',', ':', ';')):
        return
    parts.extend([_piece('heading', start, end, A, **head),
                  _piece('note', end, cut, A, role='editorial')])
    return _seq(parts)


def _catalogue_article(A, s, e, c):
    """A single CR member witnesses its own number after a caption.

    Reject cross-references, quoted insertions, sibling numbers and runs.
    Reuse common line, quotation and division analysis and preserve the
    publisher's actual label. Never move an existing article cut.
    """
    path = c.get('path') or []
    if ('context' in c or c.get('_members') is None or len(path) != 1
            or not re.fullmatch(r'art:[1-9]\d*', path[0])
            or not (c.get('file') or '').endswith('/articulo-' + path[0][4:] + '.md')
            or any(c.get(k) for k in ('label_raw', 'contents', 'form', 'reserved', 'join'))):
        return
    rows = list(boundaries._rows(A[s:e].decode('utf-8'), 'CR'))
    starts = [i for i, r in enumerate(rows) if _OPEN_ART.match(r.text)
              or r.hit and r.hit[0] == 'provision']
    if len(starts) != 1 or not starts[0]:
        return
    j = starts[0]
    r = rows[j]
    if r.quoted or not r.hit or r.hit[:2] != ('provision', 'es/pt') or r.raw != r.text:
        return
    label = printed_label(r.text)
    if not label and r.text.startswith(r.hit[2]):
        # A tight hyphen before a word can look like an address suffix.
        # Confirm the standalone marker too, and never truncate a suffix.
        tail = r.text[len(r.hit[2]):]
        if (re.match(r'^-[A-ZÁÉÍÓÚÑ][a-záéíóúñ]{2,}\b', tail)
                and not re.match(r'^-(?:Bis|Ter|Quáter)\b', tail)):
            label = printed_label(r.hit[2])
        # The reference guard in printed_label also vetoes a caption
        # beginning with Del. Require a corroborating division, a colon,
        # a title terminating here and no external citation.
        elif (rows[0].hit and rows[0].hit[:2] == ('division', 'es/pt')
              and r.hit[2].endswith(':') and re.fullmatch(r' Del [a-záéíóúñ ]{6,80}\.', tail)
              and not re.search(r'\b(?:ley|decreto|reglamento|presente|anterior|código|artículo)\b', tail)):
            label = printed_label(r.hit[2])
    if (not label or not r.text.startswith(label)
            or label.rstrip('.-') != r.hit[2].rstrip('.-')):
        return
    key = _OPEN_ART.fullmatch(label.rstrip(' :–—─-').removesuffix('.'))
    if not key or path[0] != 'art:' + key[1]:
        return
    rest = r.text[key.end():].lstrip()
    body = rest.lstrip(' .:–—─-') or (rows[j+1].text if j+1 < len(rows) else '')
    if not rest.startswith(('.', ':', '–', '—', '─', '-')) or not body[:1].isupper():
        return
    prefix = rows[:j]
    first = prefix[0]
    if any(v.quoted or v.raw != v.text for v in prefix):
        return
    if j == 1 and not first.hit and _heading_caption(first.text) and len(first.text) <= 120:
        return [_piece('provision', s, e, A, orig=True, label=label, caption=True)]
    cut = s + r.start
    parts = []
    if (path == ['art:1'] and prefix[-1].hit == ('enacting', 'es', prefix[-1].text)
            and not any(v.hit for v in prefix[:-1])):
        border = s + prefix[-1].start
        parts.extend([_piece('preamble', s, border, A), _piece('enacting_words', border, cut, A)])
    elif first.hit or _CATALOGUE_ID.fullmatch(first.text.upper()):
        parts = _catalogue_division(A, s, cut, prefix)
        if not parts:
            return
    elif path == ['art:1'] and not any(v.hit for v in prefix) and j <= 60:
        # A publisher's adoption notice and a separate block title are
        # not part of the article. Do not infer a front from case alone.
        k = j
        while k and _caps(prefix[k-1].text):
            k -= 1
        if (0 < k <= j-2 and prefix[k-1].text.endswith((':', ';', '.'))
                and boundaries._flat_title([(v.start, v.text) for v in prefix[k:]])
                and prefix[k].text[:1].isupper() and len(prefix[k].text) >= 16):
            border = s + prefix[k].start
            parts.extend([_piece('preamble', s, border, A), _piece('heading', border, cut, A)])
        elif (any(v.text.casefold() == 'considerando:' for v in prefix[:-2])
              and all(re.match(r'^(?:[IVX]+|[A-Z]\w+|[1-9]\d*)[.º°]—Que ', v.text)
                      for v in prefix[-2:]) and prefix[-1].text.endswith(('.', ';'))):
            parts.append(_piece('preamble', s, cut, A))
        else:
            return
    else:
        return
    parts.append(_piece('provision', cut, e, A, orig=True, label=label))
    return _seq(parts)


def _bare_section(t):
    """Publisher sometimes omits a space, or spaces a compound ordinal."""
    compact = ''.join(t.split())
    match = span_close._TR_BARE.search(compact)
    if not match or len(compact) > 36:
        return False
    ordinal = compact[:match.start()]
    return span_close._TR_ORD.fullmatch(ordinal) and re.search('[nN][cC][İIÜUiıüu]$', ordinal)


def _next_serial_title(A, right, after, lines, bpos, number):
    """An adjacent pair of seams can attest the same wrapped typography
    when the first sentence does not repeat the heading literally."""
    end = right['line_end']
    label = f'MADDE {number}'
    if (after['file'] != right['file'] or end+1 != after['line_start'] or end > len(lines)
            or after['path'] != [f'art:{number}'] or after.get('label_raw') != label
            or any(after.get(k) for k in ('context', 'contents', 'form', 'reserved', 'join'))):
        return
    intro = ' '.join(t.strip() for t in lines[end:min(after['line_end'], end+4)])
    printed = MADDE.match(intro)
    if (not printed or printed[1] != label or not intro[printed.end():].startswith('(1) ')
            or boundaries._FLAT_EDIT.search(intro) or re.search(r'[“”«»„"]', intro)):
        return
    start = bpos(right['line_start']-1)
    text = A[start:bpos(end)].decode()
    rows = list(boundaries._rows(text, 'TR'))
    if (len(rows) < 3 or len(rows) != end - right['line_start'] + 1
            or any(r.hit for r in rows[1:]) or not rows[-3].text.endswith('.')
            or re.search(r'[“”«»„"]', text)
            or any(r.quoted or r.raw != r.text or boundaries._FLAT_EDIT.search(r.text)
                   or boundaries.absorb._INSERT.search(r.text) for r in rows)):
        return
    hit = rows[0].hit
    if not hit and rows[0].text == right['label_raw']:
        hit = next(boundaries._rows(' '.join(text.splitlines()[:3]), 'TR')).hit
    a, b = rows[-2].text, rows[-1].text
    title = a + ' ' + b
    if (hit and hit[:2] == ('provision', 'tr') and a.isalpha() and b[:1].islower()
            and _heading_caption(title) and all(c.isalpha() or c in ' -,' for c in title)):
        return trim(A, start+rows[-2].start, bpos(end))


def serial_titles(A, chunks, lines, bpos):
    """In the serial text export the next two captions can precede the
    indexed article seam. Require consecutive printed and indexed numbers,
    a complete division, and a local caption confirmed by the next article
    or by matching typography across two consecutive seams.
    Return byte ranges, without changing the acquisition index.
    """
    if 'BÖLÜM'.encode() not in A:
        return chunks
    out = list(chunks)
    for i, (left, right) in enumerate(zip(chunks, chunks[1:])):
        end = left['line_end']
        if (left['file'] != right['file'] or left['file'].rsplit('/', 1)[-1] != 'text.md'
                or end + 1 != right['line_start'] or end > len(lines)
                or not any('BÖLÜM' in t for t in lines[max(0, end-5):end])
                or any(item.get(k) for item in (left, right)
                       for k in ('context', 'contents', 'form', 'reserved', 'join'))):
            continue
        label = re.fullmatch(r'MADDE ([1-9]\d{0,3})', left.get('label_raw') or '')
        if not label:
            continue
        number = int(label[1])
        if not all(c['path'] == [f'art:{n}'] and c.get('label_raw') == f'MADDE {n}'
                   for c, n in ((left, number), (right, number+1))):
            continue
        start, seam = bpos(left['line_start']-1), bpos(end)
        prev = A[start:seam].decode()
        opening = ' '.join(prev.splitlines()[:3])
        initial = MADDE.match(opening)
        if not initial or initial[1] != label[0] or not opening[initial.end():].startswith('(1) '):
            continue
        rows = list(boundaries._rows(prev, 'TR'))
        intro_hit = rows[0].hit if rows else None
        if not intro_hit and rows and rows[0].text == label[0]:
            intro_hit = next(boundaries._rows(opening, 'TR')).hit
        markers = [r for r in rows[1:] if r.hit]
        if (not intro_hit or intro_hit[:2] != ('provision', 'tr') or len(markers) != 1
                or markers[0].hit != ('division', 'tr', markers[0].raw) or not _bare_section(markers[0].raw)
                or len(rows) != end - left['line_start'] + 1
                or any(r.quoted or r.raw != r.text or boundaries._FLAT_EDIT.search(r.text) for r in rows)):
            continue
        k = rows.index(markers[0])
        if not (k > 0 and len(rows)-k in (4, 5) and rows[k-1].text.endswith('.')):
            continue
        division = ' '.join(r.text for r in rows[k+1:-2])
        first, second = (r.text for r in rows[-2:])
        title = first + ' ' + second
        if (not first.isalpha() or not second[0].islower() or not _heading_caption(title)
                or not _heading_caption(division) or not division[-1].isalpha()
                or not all(c.isalpha() or c in ' -,' for c in division+title)):
            continue
        intro = ' '.join(t.strip() for t in lines[end:min(right['line_end'], end+4)])
        printed = MADDE.match(intro)
        sentence = intro[:220].split('.', 1)[0]
        if (not printed or printed[1] != right['label_raw'] or not intro[printed.end():].startswith('(1) ')
                or boundaries._FLAT_EDIT.search(intro) or re.search(r'[“”«»„"]', intro)
                or _pt_quoted(A, start)):
            continue
        if not re.search(r'(?<!\w)' + re.escape(title) + r'(?!\w)', sentence, re.I):
            if (i+2 >= len(chunks) or re.search(r'[“”«»„"]', prev)
                    or any(boundaries.absorb._INSERT.search(r.text) for r in rows)):
                continue
            lead = _next_serial_title(A, right, chunks[i+2], lines, bpos, number+2)
            if not lead:
                continue
            out[i+1] = dict(out[i+1], line_end=right['line_end']-2)
            out[i+2] = dict(out[i+2], line_start=right['line_end']-1, _lead=lead)
        a, b = start + rows[-2].start, seam
        out[i] = dict(out[i], line_end=end-2, _division=(start+rows[k].start, rows[k].text))
        out[i+1] = dict(out[i+1], line_start=end-1, _lead=trim(A, a, b))
    return out


def _section_above(A, number):
    if not A:
        return False
    L = _lines(A, 0, len(A))
    if L and re.fullmatch(r'\(Değişik bölüm başlığı:RG-\d{1,2}/\d{1,2}/\d{4}-\d+\)', L[-1][2]):
        L.pop()
    if len(L) < 2 or not _bare_section(L[-1][2]):
        return False
    rows = list(boundaries._rows(A.decode('utf-8'), 'TR'))
    printed = [v for v in rows if v.hit and v.hit[0] == 'provision']
    return (len(printed) == 1 and not any(v.quoted for v in rows[-2:])
            and (m := MADDE.match(printed[0].text)) and m[2] == str(number))


def _carried_heading(left, right, n):
    """A division caption wrapped at a comma over adjacent article files.

    Require both unique addresses and printed numbers, and a separate local
    caption in the second file. Never join segments across the two blobs.
    """
    if not left or not right or not left.rstrip().endswith(b','):
        return
    pair = []
    for blob, number in ((left, n), (right, n+1)):
        rows = list(boundaries._rows(blob.decode('utf-8'), 'TR'))
        starts = [i for i, v in enumerate(rows) if v.hit and v.hit[0] == 'provision']
        if len(starts) != 1 or len(rows) != len(_lines(blob, 0, len(blob))):
            return
        row = rows[starts[0]]
        printed = MADDE.match(row.text) or _MEMBER_PRINT.match(row.text)
        if (not printed or printed[2] != str(number) or row.quoted or row.raw != row.text
                or row.hit[1] != 'tr' or row.hit[2].rstrip('.: –—-') != printed[1]):
            return
        pair.append((rows, starts[0]))
    (a, i), (b, j) = pair
    if j != 2 or not all(not v.hit and not v.quoted and v.text == v.raw
                         and _heading_caption(v.text) for v in b[:j]):
        return
    for k in (len(a)-2, len(a)-3):
        if (i < k and _bare_section(a[k].text) and not a[k].quoted and a[k].text == a[k].raw
                and all(not v.hit and not v.quoted and v.text == v.raw and v.text.endswith(',')
                        and _heading_caption(v.text[:-1]) for v in a[k+1:])):
            return a[k]


def _division_tail(A, c, pieces):
    if not pieces or [v['kind'] for v in pieces[-2:]] != ['heading', 'note']:
        return pieces
    path = c.get('path') or []
    members = c.get('_members') or {}
    if (len(path) == 1 and re.fullmatch(r'art:[1-9]\d{0,3}', path[0])
            and members.get(path[0]) == A and 'context' not in c):
        n = int(path[0][4:])
        marker = _carried_heading(A, members.get(f'art:{n+1}'), n)
        if marker and marker.start == pieces[-2]['s']:
            return pieces[:-2] + [_piece('heading', marker.start, pieces[-1]['e'], A,
                                         role='division_heading', printed_division=marker.text)]
    return pieces


_LAW_RANK = re.compile(r'(?:(?:ON|YİRMİ|OTUZ|KIRK) )?'
                       r'(?:BİRİNCİ|İKİNCİ|ÜÇÜNCÜ|DÖRDÜNCÜ|BEŞİNCİ|ALTINCI|YEDİNCİ|SEKİZİNCİ|DOKUZUNCU)'
                       r'|ONUNCU|YİRMİNCİ|OTUZUNCU|KIRKINCI')
PATTERNS.append(_LAW_RANK)


def _law_divisions(A, s, e, c, rows, j):
    """A book or chapter and its title, without a separate local caption."""
    if j not in (2, 4) or c['_members'].get(c['path'][0]) != A:
        return
    labels = []
    for i in range(0, j, 2):
        ordinal, _, rank = rows[i].raw.rpartition(' ')
        title = rows[i+1].raw
        if (rank not in ('FASIL', 'KISIM', 'KİTAP', 'BAP', 'AYIRIM', 'KESİM')
                or not _LAW_RANK.fullmatch(ordinal) or rows[i+1].hit
                or not _heading_caption(title) or not title[-1].isalnum()
                or title.startswith(('Madde ', 'MADDE ')) or re.search(r'["“”«»|]', title)
                or boundaries._TEMPLATE.search(title) or boundaries._FLAT_EDIT.search(title)):
            return
        labels.append(rank)
    if len(labels) == 2 and not (labels[0] in ('BAP', 'KİTAP') and labels[1] == 'FASIL'):
        return
    body = rows[j].raw
    printed = MADDE.match(body) or _member_print(c, body)
    if (not printed or 'art:' + printed[2] != c['path'][0] or boundaries._TEMPLATE.search(body)
            or any(row.raw.startswith(('Madde ', 'MADDE ')) for row in rows[j+1:])):
        return
    out = [_piece('heading', s+rows[i].start, s+rows[i+2].start, A, role='division_heading',
                  printed_division=rows[i].raw) for i in range(0, j, 2)]
    out.append(_piece('provision', s+rows[j].start, e, A, orig=True, label=printed[1]))
    if _covers(A, s, e, out):
        return out


def _member_front(A, s, e, c):
    """Separate a front title or a division's caption from the local caption.

    The previous article may end immediately after the division label; use it
    only as evidence of context. Keep offsets in each article's own source.
    """
    path = c.get('path') or []
    if (len(path) != 1 or not re.fullmatch(r'art:[1-9]\d{0,3}', path[0]) or c.get('label_raw')
            or 'context' in c or c.get('_members') is None
            or any(c.get(k) for k in ('contents', 'form', 'reserved', 'join'))
            or not (c.get('file') or '').endswith('/madde-' + path[0][4:] + '.md')):
        return
    rows = list(boundaries._rows(A[s:e].decode('utf-8'), 'TR'))
    starts = [i for i, v in enumerate(rows) if v.hit and v.hit[0] == 'provision']
    if len(starts) != 1 or not 2 <= starts[0] <= 9:
        return
    j = starts[0]
    if (any(v.quoted or v.text != v.raw for v in rows[:j+1]) or rows[j-1].hit
            or rows[j].hit[1] != 'tr' or len(rows) != len(_lines(A, s, e))):
        return
    divisions = _law_divisions(A, s, e, c, rows, j)
    if divisions:
        return divisions
    before = rows[:j-1]
    first = before[0].text
    n = int(path[0][4:])
    if len(before) == 2 and _bare_section(first) and _heading_caption(before[1].text):
        meta = dict(role='division_heading', printed_division=first)
    elif (len(before) == 1 and n > 1 and not before[0].hit and _heading_caption(first)
          and (_section_above(c['_members'].get(f'art:{n-1}'), n-1)
               or (c['_members'].get(path[0]) == A
                   and _carried_heading(c['_members'].get(f'art:{n-1}'), A, n-1)))):
        meta = dict(role='division_heading')
    elif (n == 1 and first[:1].isupper() and len(first) >= 12 and not _caps(rows[j-1].text)
          and all(not v.hit and _heading_caption(v.text) for v in before)
          and boundaries._flat_title([(v.start, v.text) for v in before])):
        meta = {}
    else:
        return
    cut = s + rows[j-1].start
    article = _printed_member(A, cut, e, c, None)
    if article and article[0].get('label'):
        return [_piece('heading', s, cut, A, **meta)] + article


def _printed_member(A, s, e, c, pieces):
    """Bind a caption-first article to its matching single-member address.

    Preserve the existing division cuts. Never promote a reference somewhere
    in prose, another article number, or one of several printed starts.
    """
    path = c.get('path') or []
    if len(path) != 1 or not path[0].startswith('art:') or c.get('label_raw'):
        return pieces
    original = [p for p in pieces or [] if p.get('orig') and p['kind'] == 'provision']
    if pieces and len(original) != 1:
        return pieces
    article = original[0] if pieces else _piece('provision', s, e, A, orig=True)
    if not article or article.get('label'):
        return pieces
    lines = _lines(A, article['s'], article['e'])
    if len(lines) < 2:
        return pieces
    caption = lines[0][2]
    if (c.get('file') or '').endswith('/madde-' + path[0][4:] + '.md'):
        caption = caption.removesuffix(':').rstrip()
    if not _heading_caption(caption):
        return pieces
    printed = MADDE.match(lines[1][2])
    if not printed:
        printed = _member_print(c, lines[1][2])
        if printed:
            rows = list(boundaries._rows(A[article['s']:article['e']].decode('utf-8'), 'TR'))
            if (len(rows) != len(lines) or rows[0].hit or rows[1].quoted
                    or rows[1].raw != rows[1].text
                    or any(v.hit and v.hit[0] == 'provision' for v in rows[2:])):
                return pieces
    if not printed or path[0] != 'art:' + printed[2]:
        return pieces
    if any(_OPEN_ART.match(_MD.sub('', t)) for _, _, t in lines[:1] + lines[2:]):
        return pieces
    if printed.re is _MEMBER_PRINT:
        article['caption'] = True
    article['label'] = printed[1]
    return pieces or [article]


_TR_EDITION = re.compile(r'(?:.*/)?law/\d{4}/(\d+)/as-enacted\.txt')
_TR_CATALOGUE = re.compile(r'(?m)^Kanun[ \t]+[NMX][^\d\n]{0,8}\s*(\d+)\b')
_TR_JOIN = re.compile(r'^(?:Madde|MADDE)\s+\d{1,4}\s*[–—-][A-ZÇĞİÖŞÜ]')
_TR_PRINT = re.compile(r'^((?:Madde|MADDE)\s+([1-9]\d{0,3}))\s*[–—-](?=\s|$|[A-ZÇĞİÖŞÜ])')
_TR_WRAPPED = re.compile(r'(?m)^Kanun\n(?:N\s*o|M)\s*[:.]\s*(\d+)\b')
PATTERNS.extend([_TR_JOIN, _TR_PRINT, _TR_WRAPPED])
_RO_PRINT = re.compile(r'^(Articolul ([1-9]\d{0,3}))$')
PATTERNS.extend([_TR_EDITION, _TR_CATALOGUE, _RO_PRINT])


def _edition_divisions(A, s, e, edition):
    """Recover long captions only between two verified consecutive articles.

    A printed chapter can introduce a section directly. In this edition
    both numbers have their own display lines. The next article bounds
    the caption even where a legal citation defeats a short-title cut.
    """
    text = A[s:e].decode()
    if 'Capitolul ' not in text and 'Secțiunea ' not in text:
        return edition
    rows = list(boundaries._rows(text, 'RO'))
    if any(boundaries._FLAT_EDIT.search(r.text) or boundaries.absorb._INSERT.search(r.text)
           or re.search(r'(?i)\bse (?:modifică|introduc|înlocuiește)\b.*[:;]$', r.text) for r in rows):
        return edition
    index = {r.start+s: i for i, r in enumerate(rows)}
    out = [edition[0]]
    for p, following in zip(edition[1:], edition[2:]):
        out.append(p)
        i, j = index.get(p['s']), index.get(following['s'])
        if (i is None or j is None or j+1 >= len(rows) or rows[j+1].hit
                or rows[i].raw != p['label'] or rows[j].raw != following['label']
                or any(r.quoted for r in rows[i:j+2])):
            continue
        hits = [k for k in range(i+1, j) if rows[k].hit]
        if hits not in ([j-2], [j-4, j-2]):
            continue
        k = hits[0]
        if (k < i+2 or not rows[k-1].text.endswith('.') or boundaries.absorb._WRAP_END.search(rows[k-1].text)
                or any(r.raw != r.text or boundaries._QUOTES.search(r.raw) or boundaries._TEMPLATE.search(r.raw)
                       for r in rows[k-1:j])):
            continue
        labels = [rows[m].raw for m in hits]
        if any(rows[m].hit != ('division', 'ro', rows[m].raw) for m in hits):
            continue
        levels = ['title' if re.fullmatch(r'Titlul [IVXL]+', label) else
                  'chapter' if re.fullmatch(r'Capitolul (?:[IVXL]+|[1-9][0-9]?)', label) else
                  'section' if re.fullmatch(r'Secțiunea (?:1|a [1-9]\d?-a)', label) else None
                  for label in labels]
        if levels not in (['title'], ['chapter'], ['section'], ['chapter', 'section']):
            continue
        if not all(_edition_nominal(rows[m+1].raw) for m in hits):
            continue
        out[-1] = dict(p, e=s+rows[k].start)
        for m in hits:
            out.append(dict(kind='heading', role='division_heading', printed_division=rows[m].raw,
                            s=s+rows[m].start, e=min(s+rows[m+2].start, p['e'])))
    out.append(edition[-1])
    return out if _covers(A, s, e, out) else edition


def _edition_nominal(t):
    # Also allow a single definite plural noun. Do not use general
    # capitalisation as evidence: that would take in adverbs and verbs.
    if re.fullmatch(r'[A-ZȘȚĂÂÎ][a-zșțâîă]{3,32}(?:ele|ile)', t):
        return True
    if not (t[0].isupper() and 4 <= len(t) <= 280 and t[-1].isalnum() and ' ' in t):
        return False
    clean = re.sub(r'\b(?:art|alin|lit|nr)\.(?= (?:\d|\(|[a-z]\)))', '', t)
    return not re.search(r'[.:;?!|]|^(?:Se |Începând |În cazul )|\b(?:este|sunt|trebuie|se)\b', clean)


def _printed_series(A, s, e, L, number):
    """Require the title number and the full series, including any compact last article."""
    first = next((i for i, (_, _, v) in enumerate(L[:30]) if _TR_PRINT.match(v)), None)
    if not first:
        return
    header = '\n'.join(v for _, _, v in L[:first])
    if _TR_CATALOGUE.findall(header) + _TR_WRAPPED.findall(header) != [number]:
        return
    rows = list(boundaries._rows(A[s:e].decode('utf-8'), 'TR'))
    if len(rows) != len(L):
        return
    for i, row in enumerate(rows):
        if (s + row.start != L[i][0] or row.quoted or row.raw != row.text or row.raw.startswith('>')
                or boundaries._TEMPLATE.search(row.raw) or boundaries._FLAT_EDIT.search(row.raw)):
            return
        if re.match(r'^(?:Madde|MADDE)\s*\d', row.raw):
            m = _TR_PRINT.match(row.raw)
            if not m or not row.raw[m.end():].strip() and (i+1 == len(L) or _TR_PRINT.match(L[i+1][2])):
                return
    return _ordered(A, L, e, 0, _TR_PRINT, [], 'art:')


def _edition_run(A, s, e, c, unit):
    """Flat editions with a source-specific frame and an uninterrupted run.

    Title OCR can obscure the number introducer, not the number itself:
    require agreement with the catalogue. In text exports an isolated
    printed number occupies a full line before its body.
    """
    path, file = c['path'], c.get('file') or ''
    if unit == 'n:tr' and path == ['as-enacted']:
        doc = _TR_EDITION.fullmatch(file)
        if not doc:
            return
        L = _lines(A, s, e)
        lead = [t for _, _, t in L[:30]]
        if any(_TR_JOIN.match(v) for _, _, v in L) or _TR_WRAPPED.search('\n'.join(lead)):
            arts = _printed_series(A, s, e, L, doc[1])
            if arts and not any(p['path'][0] in c['_members'] for p in arts):
                return [_piece('preamble', s, arts[0]['s'], A)] + arts
            return
        first = next((i for i, t in enumerate(lead) if _TR_ACT.match(t)), None)
        m = _TR_CATALOGUE.search('\n'.join(lead[:first])) if first else None
        if not m or m[1] != doc[1]:
            return
        pat = _TR_ACT
    elif unit == 'n:ro' and path == ['text'] and file.endswith('/text.md'):
        L = _lines(A, s, e)
        if len(L) < 5 or L[0][2] != '# Text' or L[1][2] != 'Articolul 1':
            return
        for i, (_, _, t) in enumerate(L):
            if 'următorul cuprins:' in t:
                return
            if t.startswith('Articolul ') and (not _RO_PRINT.fullmatch(t) or i+1 == len(L)
                                              or L[i+1][2].startswith('Articolul ')):
                return
        pat = _RO_PRINT
    else:
        return
    arts = _ordered(A, L, e, 0, pat, [], 'art:')
    if arts and not any(p['path'][0] in c['_members'] for p in arts):
        return [_piece('preamble', s, arts[0]['s'], A)] + arts


_LOCAL_MARK = {
    'RS': re.compile(r'Члан (\d+)'), 'KG': re.compile(r'Статья (\d+)'),
    'RO': re.compile(r'Articolul (\d+)'), 'TH': re.compile(r'มาตรา (\d+)'), 'HU': _OPEN_HU,
}
PATTERNS.extend(_LOCAL_MARK.values())


_IL_REFERENCE = re.compile(r'\((\d+) ILCS (\d+)/(\d+)\)(?: \(from Ch\. [^()]+\))?')
_RO_TREATY = re.compile(r'^Articolul (\d+) {2,}\S')
PATTERNS.extend([_IL_REFERENCE, _RO_TREATY])


def _code_member(A, s, e, path, file):
    """The printed citation and section number must agree with the code file."""
    if len(path) != 1 or not file.startswith('code/ilcs-'):
        return
    text = A[s:e].decode('utf-8')
    citation = _IL_REFERENCE.fullmatch(text.partition('\n')[0].rstrip())
    if not citation:
        return
    title, act, section = citation.groups()
    if (not file.startswith(f'code/ilcs-{title}-{act}/')
            or not re.fullmatch(r'doc:\d+-\d+k-' + section, path[0])):
        return
    cuts = boundaries.resplit_unlabelled(text, country='US')
    if [k for _, _, k in cuts] != ['heading', 'provision']:
        return
    start = s + cuts[1][0]
    label = boundaries.unlabelled_marker(A[start:e].decode('utf-8'))
    if label == 'Sec. ' + section + '.':
        return [dict(kind='heading', s=s, e=start),
                dict(kind='provision', s=start, e=e, label=label, orig=True)]


_BG_EDITION = re.compile(r'pravilnik/\d{4}/dv\d+-\d+/full-text\.md')
_BG_ART = re.compile(r'^(Чл\. ([1-9]\d{0,3})\.)(?=\s|$)')
_BG_DIV = re.compile(r'Глава [а-я]+|Раздел [IVXІ]+')
_BG_END = re.compile(r'(?:ДОПЪЛНИТЕЛНИ|(?:ПРЕХОДНИ И )?ЗАКЛЮЧИТЕЛНИ) РАЗПОРЕДБИ')
PATTERNS.extend([_BG_EDITION, _BG_ART, _BG_DIV, _BG_END])


_BG_FULL = re.compile(r'(?:zakon|pravilnik)/\d{4}/dv\d+-[\da-z-]+/full-text\.md')
_BG_LAW = re.compile(r'^(?:ЗАКОН|ПРАВИЛНИК|ТЪРГОВСКИ ЗАКОН)\b', re.I)
_BG_NUMBER = re.compile(r'^((Чл\.|§)\s*([1-9]\d{0,3})([а-я]+\d*)?\.)(?=\s|$)')
_BG_ONLY = re.compile(r'^(Параграф единствен\.)(?=\s|$)', re.I)
_BG_CHAPTER = re.compile(r'(?:(?:Глава|Част|Дял)(?:\s+[а-яIVXІ]+(?: [а-я]+){0,2}\.?)?|Раздел(?: [IVXІХ]+\.?)?)', re.I)
_BG_HISTORY = re.compile(r' \((?:Нов[аи]?|Отм\.|Изм\. и доп\.|Загл\. (?:изм\.|ново)|Предишна глава [а-я ]+)'
                         r' [-–] ДВ, бр\. \d+ от \d{4} г\.(?:, [а-я\d .,()\-–*]+)?\)$')
_BG_SECTION = re.compile(r'Раздел [IVXІХ]+[aа-я]?(?: [А-Я][а-яА-Я ,"\-]*(?:\.[ ]?[А-Я][а-яА-Я ,\-]*)?'
                         r'(?: \([а-я ]+\))?)?')
_BG_PART = re.compile(r'(?:Глава [а-я]+(?: и [а-я]+)?(?: "[а-я]")?|ЧАСТ [А-Я]+)(?: [А-Я]{2,})?')
_BG_FINAL = re.compile(r'(?:ДОПЪЛНИТЕЛН|(?:(?:ПРЕХОДНИ|ДОПЪЛНИТЕЛНИ) И )?ЗАКЛЮЧИТЕЛН|ПРЕХОДН)[ИА] РАЗПОРЕДБ[ИА]'
                       r'(?: \((?:Загл\. (?:изм\.|ново)|Нов[аи]) [-–] ДВ, бр\. [^()]+\))?'
                       r'(?:\s+КЪМ\s+.+)?', re.I)
_BG_ISSUE = re.compile(r'\(ДВ, бр\. \d+ от \d{4} г\.[^()]*\)')
_BG_ATTACHMENT = re.compile(r'Приложение(?: № ([1-9]\d?))? към чл\. \d+[а-я]?(?: и \d+[а-я]?)?'
                            r'(?:, (?:ал\.|т\.) \d+)*(?: \([^()]*ДВ, бр\. [^()]+\))?')
_BG_ACT_EXTRACT = re.compile(r'(?:\(\*\))?ЗАКОН за (?:изменение(?: и допълнение)?|допълнение) на .+ '
                             r'\(ДВ, бр\. \d+ от \d{4} г\.[^()]*\)(?: \.{3,})?')
PATTERNS.extend([_BG_ACT_EXTRACT, _BG_ATTACHMENT, _BG_FULL, _BG_LAW, _BG_NUMBER, _BG_ONLY, _BG_CHAPTER, _BG_FINAL, _BG_ISSUE,
                 _BG_HISTORY, _BG_SECTION, _BG_PART])


def _bg_rows(text):
    """Keep the shared multiline fence, accounting for local name quotes.

    Inline low quotes sometimes close with ASCII. In name replacements
    a single final quote can close both the office name and its containing
    phrase. Neither convention should open a quote through the rest of
    the book. Mask in the scanner only; never change the printed line.
    """
    stack = []
    for r in boundaries._rows(text, 'BG'):
        yield r._replace(quoted=bool(stack))
        raw = re.sub(r'„[^„“”«»"\n]+[”"](?=[;.,)]|$)', '', r.raw)
        # A quotation of a paragraph can itself contain a replacement.
        # Keep its leading quote; only the inner names close locally.
        outer = raw[:1] if raw.startswith(('„', '"')) else ''
        phrase = raw[len(outer):]
        if (not stack and phrase.count('"') % 2 and ':' not in phrase
                and re.match(r'(?:§ |\d+\. )', phrase)
                and re.search(r' се (?:заменят (?:съответно )?с|добавя) "', phrase)
                and re.search(r'\b(?:дирекция|агенция) "[А-Я]', phrase, re.I)
                and re.search(r'"\.(?: \.)*$', phrase)):
            raw = outer + phrase.replace('"', '')
        # Shared closing mark in a defined term or a deleted phrase.
        # Match a complete sentence, not an instruction introducing text.
        if (not stack and not outer and ':' not in raw and raw.endswith('.')
                and (re.fullmatch(r'\d+\. "[^"\n]+ "[^"\n]+" (?:е|са) [^"\n]+', raw)
                     or re.fullmatch(r'§ \d+\. Законът влиза в сила [^"\n]*"Държавен вестник"'
                                     r'[^"\n]*заличаването на думите "[^"\n]+ "[^"\n]+", '
                                     r'които влизат в сила [^"\n]+', raw))):
            raw = raw.replace('"', '')
        boundaries._quotes(stack, raw)


def _bg_division(rows, i):
    """A printed title and subject can share a single line. Keep it intact."""
    if not i or rows[i-1].text.endswith(':'):
        return False
    t = rows[i].text
    if _BG_CHAPTER.fullmatch(t):
        return True
    if not t.startswith(('Раздел ', 'Глава ', 'ЧАСТ ')) or len(t) > 240:
        return False
    title = _BG_HISTORY.sub('', t)
    if _BG_PART.fullmatch(title) and (title != t or title.rsplit(' ', 1)[-1].isupper()):
        if i+1 >= len(rows) or rows[i+1].quoted:
            return False
        after = _BG_HISTORY.sub('', rows[i+1].text)
        return after.isupper() or after.startswith(('Раздел ', 'Глава ', 'Чл. '))
    if not _BG_SECTION.fullmatch(title) or title.count('"') % 2:
        return False
    for r in rows[i+1:i+4]:
        if r.quoted:
            return False
        if r.text.startswith('Чл.') and _BG_NUMBER.match(r.text):
            return True
        if (not r.text[:1].isupper() or len(r.text) > 160 or r.text.endswith(('.', ':', ';', ','))
                or r.text.startswith(('Глава ', 'Раздел ', 'Чл.'))):
            return False
    return False


def _bg_book(A, s, e):
    """Consolidations: chapters and articles, then final paragraphs.

    The appended extracts headed КЪМ <other act> are not continuations of
    the act's paragraphs. They can skip numbers and restart. Article lines
    in amendment paragraphs are *not* a continuation of the main series.
    """
    rows = list(_bg_rows(A[s:e].decode()))
    L = [r.text for r in rows]
    title = next((i for i, t in enumerate(L[:5]) if _BG_LAW.match(t)), None)
    if (title is None or L[0].startswith('УКАЗ') or
            re.match(r'(?:ЗАКОН|ПРАВИЛНИК) за (?:изменение|допълнение|отмяна|'
                     r'организацията и дейността на Народното събрание)', ' '.join(L[title:title+3]), re.I)):
        return
    marks, paths = [], set()
    tail, excerpt, base = False, 0, 0
    attachments = []
    application_titles = set()
    for i, (r, t) in enumerate(zip(rows, L)):
        if r.quoted:
            continue
        if tail and _BG_ACT_EXTRACT.fullmatch(t):
            if not base or attachments or L[i-1].endswith(':'):
                return
            excerpt += 1
            base = 0
            marks.append((i, 'heading', dict(role='division_heading', printed_division=r.raw)))
            continue
        attachment = _BG_ATTACHMENT.fullmatch(t)
        if attachment:
            number = attachment[1]
            if (not tail or not base or L[i-1].endswith(':') or
                    number and int(number) != len(attachments)+1 or
                    attachments and (not number or not attachments[-1])):
                return
            attachments.append(number)
            marks.append((i, 'annex', {}))
            continue
        if attachments and (_BG_NUMBER.match(t) or _BG_CHAPTER.fullmatch(t)
                            or _BG_ONLY.match(t) or _BG_FINAL.fullmatch(t)):
            return
        # Приложение can denote application of law. Require the complete
        # subject and confirmation by the book's recurring article captions.
        if not tail and t == 'Приложение на гражданското законодателство':
            application_titles.add(i)
            continue
        if re.match(r'^приложение(?! [IVX]+ (?:от|на) Регламент)', t, re.I):
            return
        if (_BG_FINAL.fullmatch(t) or
                i+1 < len(L) and not rows[i+1].quoted and L[i+1] == 'РАЗПОРЕДБИ'
                and _BG_FINAL.fullmatch(t + ' ' + L[i+1])):
            if not tail:
                if base < 2:
                    return
                tail, base = True, 0
            if ' към ' in t.lower() or (i+1 < len(L) and L[i+1].lower().startswith('към ')):
                excerpt += 1
                base = 0
        elif not tail and _bg_division(rows, i):
            pass
        else:
            m = _BG_NUMBER.match(t)
            sole = _BG_ONLY.match(t)
            if sole and tail:
                label, n, suffix = sole[1], 1, ''
            elif m and (m[2] == '§' or not tail):
                if (m[2] == '§') != tail:
                    return
                label, n, suffix = m[1], int(m[3]), m[4] or ''
            else:
                continue
            if (not i or L[i-1].endswith(':') or n < base or
                    not excerpt and n != base + (not suffix) or n == base and not suffix):
                return
            base = n
            path = (['q%d' % excerpt] if excerpt else []) + [('par:' if tail else 'art:') + str(n) + suffix]
            if tuple(path) in paths:
                return
            paths.add(tuple(path))
            marks.append((i, 'provision', dict(label=label, path=path)))
            continue
        marks.append((i, 'heading', dict(role='division_heading', printed_division=r.raw)))
    if not marks or marks[0][0] <= title or not tail and base < 2:
        return
    if marks[-1][1] == 'heading':
        # Some editions end with a cross-act title and issue citation,
        # without printing any paragraph of the cited extract.
        i = marks[-1][0]
        if (not excerpt or not _BG_FINAL.fullmatch(L[i]) or not _BG_ISSUE.fullmatch(L[-1])
                or not re.fullmatch(r'.+ към закон[а]? .+', ' '.join(L[i:-1]), re.I)
                or any(not t.startswith(('към Закона ', 'на Закона ')) for t in L[i+1:-1])):
            return
    # In captioned books, the mixed-case line between the chapter's
    # capitalised title and Чл. belongs to the article. Require repetition
    # *between* articles, not merely a division caption in sentence case.
    captions = []
    for j, (i, kind, kw) in enumerate(marks):
        if kind != 'provision' or not kw['path'][0].startswith('art:'):
            continue
        prev = marks[j-1] if j else None
        line = L[i-1]
        if (len(line) <= 160 and line[:1].isupper() and not line.isupper()
                and not line.endswith(('.', ':', ',', ';', ')')) and not line.startswith('Чл.')
                and prev and i > prev[0]+1 and not rows[i-1].quoted
                and (prev[1] == 'provision' or i > prev[0]+2 and L[i-2].isupper())):
            captions.append(j)
    if sum(marks[j-1][1] == 'provision' for j in captions) >= 2:
        for j in captions:
            i, kind, kw = marks[j]
            marks[j] = (i-1, kind, kw)
    if application_titles.difference(marks[j][0] for j in captions):
        return
    out = [_piece('preamble', s, s+rows[marks[0][0]].start, A)]
    for j, (i, kind, kw) in enumerate(marks):
        stop = marks[j+1][0] if j+1 < len(marks) else len(rows)
        if kind == 'heading' and (stop-i > 9 or any(
                row.quoted or re.match(r'^(?:Чл\.|§|\(\d+\)|\d+\.\s)', row.text) for row in rows[i+1:stop])):
            return
        b = s+rows[stop].start if stop < len(rows) else e
        if kind == 'annex':
            if stop <= i+1:
                return
            out.append(_annex(A, _lines(A, s+rows[i].start, b), b))
            continue
        out.append(_piece(kind, s+rows[i].start, b, A, **kw))
    return out


def _assembly_rules(A, s, e, members):
    """Separate numbering scopes only within a confirmed attachment frame.

    The main rules contain chapters, sections, articles, then supplementary
    paragraphs. Financial rules restart at article 1 in the second annex.
    Require complete runs in all three scopes, never promote an insert from
    an amending paragraph or share a path with a separate member.
    """
    cuts = boundaries.resplit_unlabelled(A[s:e].decode(), country='BG')
    if [k for _, _, k in cuts] != ['provision', 'signature', 'annex', 'annex']:
        return
    blocks = [(_lines(A, s+x, s+y), s+y) for x, y, _ in cuts]
    (L, end), (sign, stop), (method, tail), (fin, last) = blocks
    if (len(L) < 5 or not sign or not method or not fin or L[2][2] != 'Глава първа'
            or L[1][2] != 'за организацията и дейността на Народното събрание'):
        return
    first = next((i for i, (_, _, t) in enumerate(L) if _BG_END.fullmatch(t)), None)
    if not first or L[first][2] != 'ДОПЪЛНИТЕЛНИ РАЗПОРЕДБИ':
        return
    if any(t.startswith(('Чл.', '§')) for _, _, t in method):
        return
    articles = _ordered(A, L[:first], L[first][0], 2, _BG_ART, [], 'art:')
    pars = _ordered(A, L[first:], end, 0, _BG_PAR, [], 'par:')
    annex = _ordered(A, fin, last, 0, _BG_ART, ['ann:2'], 'art:')
    if not articles or not pars or not annex:
        return
    if any(p['path'][0] in members for p in articles + pars + annex):
        return
    starts = {p['s']: p for p in articles + pars}
    pieces = [_piece('preamble', s, L[2][0], A)]
    for i, (a, _, t) in enumerate(L):
        if a in starts:
            pieces.append(starts[a])
        elif t.startswith(('Чл.', '§')):
            return
        elif _BG_DIV.fullmatch(t) or _BG_END.fullmatch(t):
            if i < first:
                if (not _BG_DIV.fullmatch(t) or i+2 >= first or not L[i+1][2][:1].isupper()
                        or L[i+1][2].startswith(('Чл.', 'Глава ', 'Раздел '))
                        or not (_BG_ART.match(L[i+2][2]) or _BG_DIV.fullmatch(L[i+2][2]))):
                    return
                b = L[i+2][0]
            else:
                if not _BG_END.fullmatch(t) or i+1 == len(L) or not _BG_PAR.match(L[i+1][2]):
                    return
                b = L[i+1][0]
            if pieces[-1]['kind'] == 'provision' and pieces[-1]['e'] > a:
                pieces[-1]['e'] = trim(A, pieces[-1]['s'], a)[1]
            pieces.append(_piece('heading', a, b, A, role='division_heading', printed_division=t))
        elif t.startswith(('Глава ', 'Раздел ')):
            return
    if (not any(t.startswith('Финансови правила по бюджета на Народното събрание')
                for a, _, t in fin if a < annex[0]['s']) or
            sum(t.startswith(('Чл.', '§')) for _, _, t in fin) != len(annex)):
        return
    heading = _piece('heading', fin[0][0], annex[0]['s'], A)
    pieces.extend([_piece('signature', sign[0][0], stop, A), _annex(A, method, tail),
                   _piece('annex', fin[0][0], last, A, children=[heading] + annex)])
    if _covers(A, s, e, pieces):
        return pieces


def _order_member(A, s, e, cuts, front):
    """Shared blocks describe envelopes. A whole order's leading envelope
    includes the enacted text, unlike a dedicated file of front matter."""
    kinds = [k for _, _, k in cuts]
    if front:
        if kinds not in (['preamble', 'enacting_words'], ['preamble', 'enacting_words', 'heading']):
            return
        return [dict(kind=k, s=s+a, e=s+b) for a, b, k in cuts]
    if kinds[:1] != ['preamble'] or kinds[-1] != 'annex':
        return
    parts = [dict(kind='provision', s=s, e=s+cuts[0][1], orig=True)]
    for i, (lo, hi, kind) in enumerate(cuts[1:], 1):
        a, b = s+lo, s+hi
        if kind == 'signature' and i == 1:
            parts.append(dict(kind=kind, s=a, e=b))
        elif kind == 'annex':
            parts.append(dict(_annex(A, _lines(A, a, b), b), s=a, e=b))
        else:
            return
    if _covers(A, s, e, parts):
        return parts


_YE_MEMBER = re.compile(r'(مادة *\(([1-9][0-9]*)\)) *:')
_MX_MEMBER = re.compile(r'(Art[ií]culo ([1-9][0-9]*)-([1-9][0-9]*)\.)(?=\s)')
_CR_POINT = re.compile(r'(([1-9][0-9]*)º)—')
PATTERNS.extend([_YE_MEMBER, _MX_MEMBER, _CR_POINT])


def _numbered_envelope(A, s, e, c, unit, cc):
    """Validate a shared envelope against the catalogue, file and printed number."""
    path, file = c['path'], c.get('file') or ''
    cuts = boundaries.resplit_unlabelled(A[s:e].decode('utf-8'), country=cc)
    kinds = [k for _, _, k in cuts]
    if 'provision' not in kinds:
        return
    parts = [dict(kind=k, s=s+a, e=s+b) for a, b, k in cuts]
    orig = parts[kinds.index('provision')]
    orig['orig'] = True
    text = A[orig['s']:orig['e']].decode('utf-8')
    if unit == 'n:ye' and kinds == ['provision', 'division']:
        m = _YE_MEMBER.match(text)
        if not m or path != ['art:' + m[2]] or not file.endswith('/مادة-' + m[2].zfill(3) + '.md'):
            return
        title = A[parts[1]['s']:e].decode('utf-8')
        label = boundaries.unlabelled_marker(title)
        if not label or label not in title:
            return
        parts[1].update(kind='heading', role='division_heading', printed_division=label)
        orig['label'] = m[1]
    elif unit == 's:mx-chh' and kinds == ['note', 'provision']:
        m = _MX_MEMBER.match(text)
        if (not m or path != ['art:' + m[2] + '-' + m[3]]
                or not file.endswith('/art-' + m[2].zfill(3) + '-' + m[3] + '.md')):
            return
        orig['label'] = m[1]
    elif unit == 'n:cg' and kinds == ['preamble', 'provision']:
        if path != ['art:1'] or not file.endswith('/art-001.md') or not text.startswith('Article premier :'):
            return
        orig['label'] = 'Article premier'
    elif (unit == 'n:cr' and path == ['art:1'] and file.endswith('/articulo-1.md')
          and kinds[:2] == ['preamble', 'enacting_words'] and not c['_members'].keys() - {'art:1'}):
        # The first point keeps the only indexed address. Further points of
        # the same resolution do not increase the count of indexed members.
        if len(parts) > 3 and all(k == 'provision' for k in kinds[2:]):
            for i, part in enumerate(parts[2:], 1):
                m = _CR_POINT.match(A[part['s']:part['e']].decode('utf-8'))
                if not m or m[2] != str(i):
                    return
                part['label'] = m[1]
                if i > 1:
                    part.update(path=['art:' + m[2]], count=False, point=True)
        elif kinds[2:] != ['provision', 'signature'] or not text.startswith('Aceptar y ratificar '):
            return
    else:
        return
    if _covers(A, s, e, parts):
        return parts


_CR_RESOLUTION = re.compile(r'resoluciones/[0-9]{4}/[^/]+/articulo-1\.md')
_CR_NUMBER = re.compile(r'([IVXLCDM]+|[0-9]+)([º°.]?)([-—] ?| |$)')
_CR_CLOSE = re.compile(r'PUBLÍQUESE(?: Y NOTIFÍQUESE|, NOTIFÍQUESE Y COMUNÍQUESE)?\.?')
PATTERNS.extend([_CR_RESOLUTION, _CR_NUMBER, _CR_CLOSE])


def _resolution(A, s, e, c):
    """A single indexed resolution with recitals and numbered operative points.

    Roman numbering may restart at I after the reasons. Only the new run
    below the independent deciding line supplies addresses. A different
    scheme, contested quotation, gap or competing article cancels the run.
    """
    if (not _CR_RESOLUTION.fullmatch(c.get('file') or '') or c['_members'] != {'art:1': A}
            or A[:s].strip() or A[e:].strip() or A.find(b'RESUELVE:', s, e) < 0):
        return
    rows = list(boundaries._rows(A[s:e].decode(), 'CR'))
    words = [i for i, r in enumerate(rows) if r.hit == ('enacting', 'es', 'RESUELVE:')]
    if len(words) != 1:
        return
    i, = words
    if (i < 4 or i+1 == len(rows) or rows[i].raw != 'RESUELVE:' or not rows[0].raw.isupper()
            or not rows[i-1].raw.isupper() or len(rows[i-1].raw) < 8
            or not any(not r.quoted and r.raw.upper().rstrip(':') in ('CONSIDERANDO', 'CONSIDERANDOS')
                       for r in rows[1:i-2])
            or any(r.quoted for r in rows[i-1:])):
        return
    close = e
    if (rows[-1].hit and rows[-1].hit[:2] == ('signature', 'es')
            and _CR_CLOSE.fullmatch(rows[-1].raw) and rows[-2].raw.endswith('.')
            and execution_formula.execution_line(rows[-1].raw, langs=('es',)) == 'es'):
        close = s + rows.pop().start
    if any(r.hit and not r.quoted and j != i for j, r in enumerate(rows)):
        return
    parts = [dict(kind='preamble', s=s, e=s+rows[i].start),
             dict(kind='enacting_words', s=s+rows[i].start, e=s+rows[i+1].start)]
    style = None
    for j, row in enumerate(rows[i+1:]):
        m = _CR_NUMBER.match(row.raw)
        if not m:
            if not j or row.raw.startswith(('#', '>', '«', '“')):
                return
            continue
        roman = not m[1].isdigit()
        current = roman, m[2], m[3]
        index = len(parts)-1
        if (style is not None and style != current or not m[2] or roman and m[2] != '.'
                or m[1] != (label_numbers.to_roman(index) if roman else str(index))
                or not row.raw[m.end():m.end()+1].isupper()):
            return
        style = current
        part = dict(kind='provision', s=s+row.start, e=close, label=m[1]+m[2])
        if index == 1:
            part['orig'] = True
        else:
            parts[-1]['e'] = part['s']
            part.update(path=['art:' + str(index)], count=False, point=True)
        parts.append(part)
    if close < e:
        parts.append(dict(kind='signature', s=close, e=e))
    if _covers(A, s, e, parts):
        return parts


_ITALIAN_CONTENTS = re.compile(
    r'-\s+(?:(?:Titolo|Capo|Sezione|Libro|Parte)\s+[IVXLCDM]+\b[^\n]*?\s+)?'
    r'\(Art\.\s+([1-9]\d*)\.\)', re.I)
PATTERNS.append(_ITALIAN_CONTENTS)


_IT_TREATY = re.compile(r"normativa/legge/\d{4}/\d+/allegati/"
                         r"(accordo|trattato|convenzione|protocollo|allegato)/art-00([12])\.md")
PATTERNS.append(_IT_TREATY)


def _treaty_article(A, number):
    rows = list(boundaries._rows(A.decode(), "IT"))
    if any(r.quoted or r.raw != r.text or r.raw.startswith(">") or boundaries._FLAT_EDIT.search(r.text)
           or boundaries._TEMPLATE.search(r.text) for r in rows):
        return
    marked = [i for i, r in enumerate(rows) if r.hit]
    if not marked:
        return
    i = marked[-1]
    r = rows[i]
    label = r.hit[2]
    if (r.hit[0] != "provision" or not re.fullmatch(r"(?:Art\.|Articolo) +" + number + r"\.?", label, re.I)
            or (r.text != label and not re.fullmatch(re.escape(label) + r" +[-–] +[A-ZÀ-Ý].{1,75}", r.text))
            or i+1 == len(rows) or not any(ch.isalpha() for ch in rows[i+1].text)):
        return
    if number == "2":
        return i == 0
    if len(marked) == 2 and marked[0] == 0 and rows[0].text.lower() == "allegato" and rows[0].hit[0] == "annex":
        return rows, i, 1
    if len(marked) == 1:
        return rows, i, 0


def _treaty_opening(A, s, e, c):
    """The local article sequence restarts inside a ratified agreement.

    Bare attachment directories can have the very same catalogue path as
    the ratifying law. Require the next printed member in this directory;
    retain the original address, including any pending collision.
    """
    file = c.get("file") or ""
    m = _IT_TREATY.fullmatch(file)
    members = c.get("_members") or {}
    if (not m or m[2] != "1" or c.get("path") != ["art:1"] or members.get(file) != A
            or A[:s].strip() or A[e:].strip()):
        return
    second = members.get(file.removesuffix("1.md") + "2.md")
    if not second or not _treaty_article(second, "2"):
        return
    first = _treaty_article(A[s:e], "1")
    if not first:
        return
    rows, i, title = first
    if i < title + 2:
        return
    genre = rows[title].text.split()[0].lower()
    if (genre not in ("accordo", "convenzione", "trattato", "protocollo") or m[1] not in (genre, "allegato")
            or not re.search(r"\bhanno (?:convenuto|concordato|stabilito) (?:quanto segue|le seguenti disposizioni):$",
                             rows[i-1].text, re.I)):
        return
    at = s + rows[title].start
    start = s + rows[i].start
    out = [_piece("heading", s, at, A)] if title else []
    out += [_piece("preamble", at, start, A), _piece("provision", start, e, A, orig=True, label=rows[i].hit[2])]
    if _covers(A, s, e, out):
        return out


def _italian_attachment(path, file):
    """A nested first article: the path describes its containing instrument.

    A long directory name can be shortened to several catalogue components;
    require their entire joined prefix, up to a word boundary.
    """
    if len(path) < 2 or path[-1] != 'art:1' or not file.endswith('/art-001.md'):
        return False
    directory = file.rsplit('/', 2)[-2]
    prefix = '-'.join(path[:-1]).replace(':', '-')
    if len(path) == 2 and re.fullmatch(r'protocollo:\d+', path[0]):
        return directory == prefix
    return (prefix.startswith(('atto-aggiuntivo-', 'accordo-', 'convenzione-', 'istituzione-di-'))
            and (directory == prefix or directory.startswith(prefix + '-')))


_FM_MEMBER = re.compile(r'public-laws/congress-([1-9]\d*)/public-law-\1-\d+/whole-act\.md')
_FM_SECTION = re.compile(r'^[1-9]\d? +(Section ([1-9]\d*)\.)(?= )')
PATTERNS.extend([_FM_MEMBER, _FM_SECTION])


def _congress(A, s, e):
    """Printed line counters restart on each page, section numbers do not.

    Keep quotations (including their original numbers) inside the amending
    section. Require a complete numbered run and a final commencement clause.
    """
    cuts = boundaries.resplit_unlabelled(A[s:e].decode('utf-8'), country='FM')
    if [k for _, _, k in cuts] != ['preamble', 'enacting_words', 'provision']:
        return
    a = s + cuts[2][0]
    lines = _lines(A, a, e)
    if any(re.match(r'^(?:\d+ +)?Section +\d', line, re.I) and not _FM_SECTION.match(line)
           for _, _, line in lines):
        return
    sections = _ordered(A, lines, e, 0, _FM_SECTION, [], 'sec:')
    if not sections or sections[0]['s'] != a:
        return
    last = sections[-1]
    final_line = A[last['s']:last['e']].split(b'\n', 1)[0].decode('utf-8').strip()
    if not _FM_SECTION.sub('', final_line).startswith(' This act shall become law'):
        return
    return [dict(kind=k, s=s+x, e=s+y) for x, y, k in cuts[:2]] + sections


def loose_order(A, s, e, c, rec):
    """Bind a shared enacting frame in a single loose text (no siblings)."""
    if c.get('path') != ['text'] or any(c.get(k) for k in ('context', 'label_raw', 'reserved')):
        return
    unit, file = rec['unit'], rec['path']
    if unit == 'n:do' and re.fullmatch(r'resoluciones/[0-9]{4}/resolucion-[0-9]+-[0-9]+/texto[.]md', file):
        country = 'DO'
    elif unit == 'n:za' and re.fullmatch(r'act/[0-9]{4}/[0-9]+/text[.]md', file):
        country = 'ZA'
    else:
        return
    cuts = boundaries.resplit_unlabelled(A[s:e].decode('utf-8'), country=country)
    pieces = [dict(kind=k, s=s+x, e=s+y) for x, y, k in cuts]
    kinds = [k for _, _, k in cuts]
    if kinds[:3] != ['preamble', 'enacting_words', 'provision']:
        return
    a = pieces[2]['s']
    if country == 'DO':
        if (kinds[3:] in (['signature'], ['signature', 'furniture', 'heading'])
                and A[a:pieces[2]['e']].startswith('Único: '.encode())):
            pieces[2].update(path=c['path'], label='Único:')
            return pieces
        return
    if len(kinds) != 3 or not A[a:e].startswith(b'1. '):
        return
    # Short amending acts with a final short-title section. Do not number
    # quoted insertions, or accept a gap or restart in the printed sequence.
    lines = [(x, v) for x, _, v in _lines(A, a, e) if re.match(r'^(?:· *)?[0-9]+[.]', v)]
    if len(lines) == 2 and re.match(r'^(?:· *)?2[.] This Act shall be called ', lines[1][1]):
        b = lines[1][0]
        return pieces[:2] + [dict(kind='provision', s=a, e=b, label='1.', path=['sec:1']),
                             dict(kind='provision', s=b, e=e, label='2.', path=['sec:2'])]


def _attachment_titles(A, s, e):
    cuts = boundaries.resplit_unlabelled(A[s:e].decode('utf-8'), country='ID')
    if len(cuts) < 2 or any(k != 'annex' for _, _, k in cuts):
        return
    titles, pieces = set(), []
    for x, y, _ in cuts:
        a, b = s + x, s + y
        lines = _lines(A, a, b)
        vals = [v for _, _, v in lines][int(x == 0):]
        if len(vals) != 4 or vals[-1] != 'NASKAH ' + vals[-2] or vals[-2] in titles:
            return
        titles.add(vals[-2])
        pieces.append(dict(_annex(A, lines, b), s=a, e=b))
    if _covers(A, s, e, pieces):
        return pieces


def _section_table(text, members):
    """A sequence of numbered blocks, each with a caption and referenced rows."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines or lines[0] != '# Inhaltsübersicht':
        return False
    block = row = wraps = 0
    for line in lines[1:]:
        if line == f'Abschnitt {block + 1}' and not wraps:
            block += 1
            wraps = 1
        elif block and wraps != 1 and re.fullmatch(rf'\| § {row + 1} \| [^|]+ \|', line):
            row += 1
            if f'par:{row}' not in members:
                return False
            wraps = 0
        elif 1 <= wraps <= 3 and re.fullmatch(r'[^\W\d_][\w ,\-]{1,79}', line):
            wraps += 1
        else:
            return False
    return wraps == 0 and row >= 2


def _collective_assent(text):
    """In a collective contract Aggiunto can qualify an office, not an edit."""
    rows = list(boundaries._rows(text, 'IT'))
    hits = [j for j, r in enumerate(rows) if r.hit]
    if len(hits) != 1:
        return ()
    i = hits[0]
    if (i < 7 or len(rows) < i+5 or rows[i].text != 'Art. 1.'
            or not rows[0].text.startswith('CONTRATTO COLLETTIVO NAZIONALE DI LAVORO DEL ')
            or not rows[1].text.startswith('Il giorno ') or rows[2].text != 'tra'
            or not rows[3].text.startswith("l'ASSOCIAZIONE ") or not rows[i-1].text.endswith('.')
            or rows[i+1].text != 'CONTRATTO' or rows[i+2].text != 'Il presente contratto consta di:'
            or not rows[i+3].text.startswith('a) ') or not rows[i+4].text.startswith('b) ')):
        return ()
    office = False
    stack = []
    for j, r in enumerate(rows):
        if (r.quoted or r.raw != r.text or r.raw.startswith(('>', '|', '```'))
                or boundaries._TEMPLATE.search(r.text) or boundaries._FLAT_REF.search(r.text)
                or boundaries._FLAT_EDIT.search(r.text) or boundaries._FLAT_TOC.search(r.text)):
            return ()
        boundaries._quotes(stack, r.raw)
        intro = boundaries.absorb._INSERT.search(r.text)
        if intro:
            if (office or not 4 < j < i-1 or rows[j-1].text != 'e'
                    or not r.text.startswith('la FEDERAZIONE ')
                    or not r.text[:intro.start()].endswith('Segretario Generale ')
                    or not re.fullmatch(r"Aggiunto, on[.]le [^:;]+:", intro[0])):
                return ()
            office = True
    if stack or not office:
        return ()
    return boundaries.partition(text, [(rows[i].start, 'provision')], 'preamble')


def _treaty_assent(text):
    """Agreement, not an insertion: the parties introduce the treaty itself.

    Keep all shared chapter/sequence and byte checks. Only the final assent
    before the export separator can license the otherwise ambiguous colon.
    The caller verifies the journal, inline columns and every article number.
    """
    rows = list(boundaries._rows(text, 'RO'))
    hits = [j for j, r in enumerate(rows) if r.hit]
    if not hits or hits[0] < 3:
        return ()
    i = hits[0]
    if (not rows[i].text.startswith('Capitolul 1') or rows[i-1].raw != '+'
            or not rows[i-2].text.endswith(' au convenit următoarele:')
            or not re.search(r'(?i)\bpăr[ţț]ile\b', rows[i-2].text)
            or 'MONITORUL OFICIAL' not in text[:1024]):
        return ()
    for j, r in enumerate(rows):
        if (r.quoted or r.raw.startswith(('>', '|', '```')) or boundaries._FLAT_TOC.search(r.text)
                or boundaries._FLAT_EDIT.search(r.text)
                or re.search(r'(?i)\b(se modifică|se introduc)\b.*[:;]$', r.text)
                or j < i and (boundaries._FLAT_REF.search(r.text) or boundaries._QUOTES.search(r.text))):
            return ()
        intro = boundaries.absorb._INSERT.search(r.text)
        if intro and (j != i-2 or intro[0] != 'următoarele:'):
            return ()
    return boundaries._blocks(text, rows, 'preamble', boundaries._sequence(rows, hits, 'ro'))


def _flat_member(A, s, e, c, unit):
    """Bind shared byte cuts only in unstructured, single-chunk members.

    An article member must retain its own first address. A bare text file
    may yield a run, but never borrow addresses held by other members.
    Parallel versions and continuations are not flat hosts. Nested members
    must retain their full scope, even when the first number starts again.
    """
    if (not c or 'context' in c or c.get('_members') is None
            or any(c.get(x) for x in ('contents', 'form', 'reserved', 'join'))):
        return
    path, file, raw = c.get('path') or [], c.get('file') or '', c.get('label_raw')
    cc = unit.split(':')[-1].split('-')[0].upper()
    if raw and unit == 'n:hu' and len(path) == 1 and path[0].startswith('art:'):
        # The catalogue sometimes takes the number of the prefixed division
        # for the section number. Accept only the shared caption boundary,
        # and require the printed section, filename and address to agree.
        text = A[s:e].decode('utf-8')
        points = boundaries.split_points(text, 'hu', 'HU')
        if (len(points) != 1 or points[0].kind != 'provision'
                or not text.startswith('## ' + raw + ' ')):
            return
        a = s + points[0].offset
        marker = boundaries.unlabelled_marker(A[a:e].decode('utf-8'))
        num = _OPEN_HU.fullmatch(marker)
        if num and path == ['art:' + num[1]] and file.endswith('/' + num[1] + '-paragrafus.md'):
            return [dict(kind='heading', s=s, e=a, role='division_heading', printed_division=raw),
                    dict(kind='provision', s=a, e=e, orig=True, label=marker)]
        return
    if raw and not (unit == 'n:th' and re.fullmatch(r'หมวด [๐-๙]+', raw)
                    and A[s:e].split(b'\n', 1)[0].rstrip() == ('## ' + raw).encode()):
        return
    if (cc == 'ID' and unit.startswith('l:') and len(path) == 2 and path[1] == 'ann'
            and re.fullmatch('z:[0-9]+', path[0]) and file.endswith('/z' + path[0][2:] + '-lampiran.md')):
        return _attachment_titles(A, s, e)
    if (unit == 'n:de' and path == ['inhaltsuebersicht']
            and file.endswith('/inhaltsuebersicht.md') and _section_table(A[s:e].decode(), c['_members'])):
        return [dict(kind='note', s=s, e=e, role='arrangement')]
    if (unit == 'n:rs' and path == ['obrazlozenje'] and file.startswith('predlog/')
            and file.endswith('/obrazlozenje.md') and {'art:1', 'art:2'} <= c['_members'].keys()):
        # The explanatory memorandum to the bill can reproduce earlier
        # articles after the reasons. They do not enact new provisions.
        lines = A[s:e].decode().splitlines()
        if (len(lines) >= 4 and lines[0].strip() == 'О Б Р А З Л О Ж Е Њ Е'
                and lines[1].startswith('I. УСТАВНИ ОСНОВ ')
                and lines[2].startswith('II. РАЗЛОЗИ ЗА ДОНОШЕЊЕ ЗАКОНА ')
                and lines[3].startswith('III. ОБЈАШЊЕЊЕ ПОЈЕДИНАЧНИХ РЕШЕЊА ')):
            return [dict(kind='note', s=s, e=e, role='explanatory_note')]
        return
    if unit == 'n:it' and path == ['struttura'] and file.endswith('/struttura.md'):
        # Each Markdown row must refer to an existing article member. This
        # is a separate contents file, not the headings of that article.
        lines = [v.strip() for v in A[s:e].decode('utf-8').splitlines() if v.strip()]
        if (len(lines) >= 2 and any(not v.lstrip('- ').startswith('(') for v in lines)
                and all((m := _ITALIAN_CONTENTS.fullmatch(v)) and 'art:' + m[1] in c['_members'] for v in lines)):
            return [dict(kind='note', s=s, e=e, role='arrangement')]
        return
    if (unit == 'n:fm' and path == ['text'] and _FM_MEMBER.fullmatch(file)
            and not c['_members']):
        return _congress(A, s, e)
    if (unit == 's:de-nw' and path == ['art:0'] and file.endswith('/000-eingang.md')
            and 'par:1' in c['_members']):
        cuts = boundaries.resplit_unlabelled(A[s:e].decode('utf-8'), country=cc)
        if [k for _, _, k in cuts] == ['preamble', 'division']:
            a = s + cuts[1][0]
            label = boundaries.unlabelled_marker(A[a:e].decode('utf-8'))
            if label:
                return [dict(kind='preamble', s=s, e=a),
                        dict(kind='heading', s=a, e=e, role='division_heading', printed_division=label)]
        return
    if (unit in ('n:ye', 's:mx-chh', 'n:cg', 'n:cr') and len(path) == 1 and path[0].startswith('art:')
            and (unit not in ('n:cg', 'n:cr') or path == ['art:1'])):
        parts = _numbered_envelope(A, s, e, c, unit, cc)
        if parts:
            return parts
        if unit == 'n:cr':
            decision = _resolution(A, s, e, c)
            if decision:
                return decision
    front = (unit in ('n:kn', 'n:za') and path == ['pre-matter']
             and file.endswith('/front-matter.md') and 'sec:1' in c['_members'])
    order = path == ['text'] and ((unit in ('n:pt', 'n:tl') and file.endswith('/texto.md'))
                                  or (unit == 'n:tz' and file.endswith('/text.md')))
    if front or order:
        cuts = boundaries.resplit_unlabelled(A[s:e].decode('utf-8'), country=cc)
        parts = _order_member(A, s, e, cuts, front)
        if parts:
            return parts
    if (unit == "n:kr" and path == ["text"] and file.endswith("/text.md")
            and not raw and not c["_members"]):
        return _kr_edition(A, s, e)
    if unit == 'n:bg' and path == ['text-text'] and _BG_FULL.fullmatch(file):
        if _BG_EDITION.fullmatch(file):
            framed = _assembly_rules(A, s, e, c['_members'])
            if framed:
                return framed
        if not raw and not c['_members']:
            return _bg_book(A, s, e)
    if unit == 's:us-il' and path and path[0].startswith('doc:'):
        return _code_member(A, s, e, path, file)
    treaty = (unit == 'n:ro' and path == ['text'] and file.startswith('tratat/')
              and file.endswith('/text.md') and not A[s:e].startswith(b'# Text'))
    edition = None
    if path == ['as-enacted'] or unit == 'n:ro' and path == ['text'] and not treaty:
        edition = _edition_run(A, s, e, c, unit)
        if not edition or not _covers(A, s, e, edition):
            return
        if unit != 'n:ro':
            return edition
    if cc not in {'TR', 'CR', 'FR', 'ES', 'AR', 'BR', 'PT', 'IT', 'US', *_LOCAL_MARK}:
        return
    circular = (unit == 'n:tr' and path == ['karar'] and file.startswith('election/ysk/norm/')
                and '-genelge' in file and file.endswith('/karar.md'))
    protocol = unit == 'n:it' and _italian_attachment(path, file)
    bare = path == ['text'] or circular
    if not protocol and (len(path) != 1 or not (bare or re.fullmatch(
            r'sec:[1-9]\d*' if cc == 'TH' else r'art:[1-9]\d*', path[0]))):
        return
    if cc in _LOCAL_MARK and (unit != 'n:' + cc.lower() or (cc == 'RO') != bare):
        return
    text = A[s:e].decode('utf-8')
    cuts = boundaries.resplit_unlabelled(text, country=cc)
    if treaty and not cuts:
        cuts = _treaty_assent(text)
    if (not cuts and unit == 'n:it' and path == ['art:1'] and not raw
            and re.search(r'/allegati/ccnl-[^/]+/art-001[.]md$', file)):
        cuts = _collective_assent(text)
    if not cuts or cuts[0][2] not in ('division', 'provision', 'heading', 'preamble', 'enacting_words'):
        return _edition_divisions(A, s, e, edition) if edition else None
    if (protocol and not path[0].startswith('protocollo:')
            and [part[2] for part in cuts] != ['preamble', 'provision']):
        return
    if treaty:
        if cuts[0][2] != 'preamble' or 'MONITORUL OFICIAL' not in text[:1024]:
            return
        # Inline article headings use a column gap instead of an isolated line.
        heads = [(x, _RO_TREATY.match(t)) for x, _, t in _lines(A, s, e) if t.startswith('Articolul ')]
        if (len(heads) < 2 or [x for x, _ in heads] != [s+lo for lo, _, k in cuts if k == 'provision']
                or any(not m or m[1] != str(j) for j, (_, m) in enumerate(heads, 1))):
            return
    if edition and [lo+s for lo, _, k in cuts if k == 'provision'] != [p['s'] for p in edition[1:]]:
        return _edition_divisions(A, s, e, edition) if edition else None
    if raw and cuts[0][2] not in ('heading', 'division'):
        return
    pieces, addresses = [], set()
    for lo, hi, kind in cuts:
        a, b = s + lo, s + hi
        part = dict(kind=kind, s=a, e=b)
        if kind == 'division':
            part.update(kind='heading', role='division_heading')
            block = A[a:b].decode('utf-8')
            label = boundaries.unlabelled_marker(block)
            if label and label in block:
                part['printed_division'] = label
        elif kind == 'provision':
            marker = boundaries.unlabelled_marker(A[a:b].decode('utf-8')).rstrip(' :–—─-')
            key = re.sub(r'\s+([º°])$', r'\1', marker.removesuffix('.'))
            match = _LOCAL_MARK.get(cc, _OPEN_ART).fullmatch(key)
            if not match or not match[1].isdigit():
                return
            address = 'sec:' + str(int(match[1])) if cc == 'TH' else 'art:' + match[1]
            if circular and address != 'art:' + str(len(addresses)+1):
                return
            if address in addresses or (addresses and (protocol or cc in _LOCAL_MARK and not bare)):
                return
            if not addresses and not bare:
                if address != path[-1]:
                    return
                part['orig'] = True
            else:
                if address in c['_members']:
                    return
                part['path'] = [address]
            part['label'] = marker
            addresses.add(address)
        elif kind == 'annex':
            part = dict(_annex(A, _lines(A, a, b), b), s=a, e=b)
        elif kind not in ('signature', 'heading', 'preamble', 'enacting_words'):
            return
        pieces.append(part)
    if addresses and _covers(A, s, e, pieces):
        return pieces


_CH_INDEX_ITEM = re.compile(r'(?:^| )Anhang ([0-9]+|[IVXLCDM]+) *: +')


def _ch_register(A, s, e, c, unit):
    """One final line of attachment titles in a cantonal member, not the attachments."""
    f = c.get('file') or ''
    lines = _lines(A, s, e)
    if len(lines) < 4 or lines[-2][2] != 'Anhänge':
        return
    a, b, _ = lines[-2]
    start, _, text = lines[-1]
    items = list(_CH_INDEX_ITEM.finditer(text))
    if (not items or items[0].start() or len(items) > 50 or len(items) != text.count('Anhang ')
            or any(r.quoted or boundaries._FLAT_EDIT.search(r.text) or boundaries._TEMPLATE.search(r.text)
                   for r in boundaries._rows(A[s:e].decode(), 'CH'))):
        return
    style = items[0][1]
    for i, item in enumerate(items, 1):
        number = label_numbers.to_roman(i) if style == 'I' else str(i).zfill(len(style))
        title = text[item.end():items[i].start() if i < len(items) else len(text)]
        if (style not in ('I', '01', '1') or item[1] != number or not title[:1].isupper()
                or len(title) > 200 or title.endswith(('.', ':', ';', ','))
                or boundaries.absorb.match_line(item[0].lstrip()) != ('annex', 'de/nl', 'Anhang ' + number)):
            return
    lead = [line for _, _, line in lines[:-2]]
    if unit == 's:ch-lu':
        m = re.fullmatch(r'# § (\d+) .+', lead[0])
        if (not m or c.get('path') != ['art:' + m[1]] or not f.endswith('/art-' + m[1].zfill(3) + '.md')
                or not lead[1].startswith('1 ') or not lead[-1].endswith('.')):
            return
        out = [_piece('provision', s, a, A, orig=True)]
    elif c.get('path') != ['sig'] or not f.endswith('/schluss.md'):
        return
    elif unit == 's:ch-ag':
        if not (len(lead) == 6 and re.fullmatch(r'Aarau, \d{1,2}\. \w+ \d{4}', lead[0])
                and lead[1:3] == ['Regierungsrat Aargau', 'Landammann']
                and lead[4] in ('Staatsschreiber', 'Staatsschreiberin')):
            return
        out = [_piece('signature', s, a, A, orig=True)]
    elif unit == 's:ch-sg':
        # The publisher files transitional rules under schluss, not an execution.
        title = re.fullmatch(r'Übergangsbestimmung des ([IVX]+)\. Nachtrags vom \d{1,2}\. \w+ \d{4}', lead[0])
        if not (title and len(lead) == 5 and re.fullmatch(r'[IVX]+\.', lead[1])
                and lead[2] == 'Dieser Nachtrag wird wie folgt angewendet:'
                and lead[3].startswith('1. ') and lead[4].startswith('2. ') and lead[4].endswith('.')):
            return
        out = [_piece('heading', s, lines[1][0], A, role='division_heading'),
               _piece('provision', lines[1][0], a, A, label=lead[1],
                      path=['nachtrag:' + title[1].lower(), 'sec:' + lead[1][:-1].lower()])]
    else:
        return
    return out + [_piece('heading', a, b, A, role='arrangement'),
                  _piece('note', start, e, A, role='arrangement')]


def _publisher_index(A, s, e, c, unit):
    """Dedicated exports: a division register or consecutive numbered appendices."""
    f = c.get('file') or ''
    if unit == 's:au-sa' and c.get('path') == ['headings'] and f.endswith('/headings.md'):
        rows = []
        for a, b, line in _lines(A, s, e):
            label, _, title = line.partition('—')
            if not title.strip():
                return
            if label != division_marker(line):
                # An inserted level may have a second letter after its number.
                if not (re.search(r'[0-9][A-Z]{2}$', label) and label[:-1] == division_marker(label[:-1])):
                    return
            rows.append(_piece('heading', a, b, A, role='division_heading', printed_division=label))
        if len(rows) > 1:
            return rows
    if unit == 'n:hr' and c.get('path') == ['ann'] and f.endswith('/prilog.md'):
        lines = _lines(A, s, e)
        starts = []
        for i, (_, _, line) in enumerate(lines):
            if not line.startswith('PRILOG '):
                continue
            label = 'PRILOG ' + label_numbers.to_roman(len(starts) + 1)
            if line != label + '.' or boundaries.absorb.match_line(line) != ('annex', 'hr', label):
                return
            starts.append(i)
        if len(starts) > 1 and starts[0] == 0 and all(b > a + 1 for a, b in zip(starts, starts[1:] + [len(lines)])):
            return [_annex(A, lines[i:i+1], end) for i, end in zip(starts, [lines[j][0] for j in starts[1:]] + [e])]


def _front_display(A, s, e, kind, c, unit):
    """Bracket a display by file layout, not by the wording of its title.

    In 0-uvod the file ends before the operative articles. In the municipal
    one-file format require the actual I / II series as the right witness.
    """
    name = (c.get('file') or '').split('/')[-1]
    key = kind, c.get('path'), name
    front = unit == 'n:me' and key == ('preamble', ['pre:0'], '0-uvod.md')
    if not front and not (unit == 'l:rs' and key == ('provision', ['text'], 'tekst.md')):
        return
    lines = _lines(A, s, e)
    if not lines or not lines[0][2].startswith(('На основу ', 'Na osnovu ')):
        return
    verbs = (('donijelo je', 'donijela je', 'donio je', 'донијела је', 'донијело је', 'донио је')
             if front else ('доноси',))
    start = next((j+1 for j, (_, _, t) in enumerate(lines[:8]) if t.endswith(verbs)), None)
    stop = len(lines)
    if not front:
        points = [(j, t) for j, (_, _, t) in enumerate(lines) if t in ('I', 'II')]
        if ([t for _, t in points] != ['I', 'II'] or points[0][0]+1 >= points[1][0]
                or points[1][0]+1 >= len(lines)):
            return
        stop = points[0][0]
    if not start or not start < stop <= start + 8:
        return
    # In all-caps Montenegrin text the second letter of a digraph
    # can remain in lower case. Do not change any source bytes.
    block = [(a, t.replace('Nj', 'NJ').replace('Lj', 'LJ').replace('Dž', 'DŽ'))
             for a, _, t in lines[start:stop]]
    if (not boundaries._flat_title(block) or any(not t.isupper() or t.endswith('.') or
            boundaries.absorb.match_line(t) for _, t in block)):
        return
    end = e if front else lines[stop][0]
    pieces = [_piece('preamble', s, lines[start][0], A, orig=front),
              _piece('heading', lines[start][0], end, A)]
    if not front:
        pieces.append(_piece('provision', end, e, A, orig=True))
    return pieces


def _designation(A, s, e, c):
    path, file, raw = c.get('path') or [], c.get('file') or '', c.get('label_raw')
    if len(path) == 1 and path[0].startswith('sec:'):
        # The Markdown file title repeats the section's own designation.
        # Keep one legal address, attached to the printed text, not the wrapper.
        number = path[0][4:]
        if (number.isascii() and number.isdigit() and raw == 'Section ' + number
                and file.rsplit('/', 1)[-1] == 'sec-' + number.zfill(3) + '.md'):
            lines = _lines(A, s, e)
            if len(lines) >= 2 and lines[0][2] == '# ' + raw:
                cut, _, body = lines[1]
                label = printed_label(body, 'en')
                if (label in ('SECTION ' + number + '.', 'SEC. ' + number + '.')
                        and body.startswith(label + ' ') and body[len(label):].strip()):
                    pieces = [dict(kind='furniture', s=s, e=cut, role='repeated_designation'),
                              dict(kind='provision', s=cut, e=e, orig=True, label=label)]
                    if _covers(A, s, e, pieces):
                        return pieces
        return


def _export_attachment(A, s, e, c):
    """The catalogue id is a member reference, not a printed article number.

    Require agreement between filename, address and reference, then the
    attachment's own full designation. Retain a possible collection heading
    separately. Do not flatten multiple instruments or internal structure.
    """
    ref = re.search(r'/(LEGIARTI([0-9]{12}))\.md\Z', c.get('file') or '')
    if not ref or c.get('path') != ['legiarti:' + str(int(ref[2]))]:
        return
    lines = _lines(A, s, e)
    if len(lines) < 3 or lines[0][2] != '# Article ' + ref[1]:
        return
    i = 2 if lines[1][2] == 'ANNEXES' else 1
    if i + 1 >= len(lines):
        return
    label = lines[i][2]
    if (not re.fullmatch(r'ANNEXE(?: (?:[IVXL]+|[1-9][0-9]*))?', label)
            or boundaries.absorb.match_line(label) != ('annex', 'fr', label)
            or any(row.hit for row in boundaries._rows(A[lines[i+1][0]:e].decode(), 'FR'))):
        return
    parts = [_piece('note', s, lines[0][1], A, role='publisher_line')]
    if i == 2:
        parts.append(_piece('heading', lines[1][0], lines[1][1], A, role='division_heading'))
    parts.append(_piece('annex', lines[i][0], e, A, orig=True, label=label))
    return parts


def _decree_front(A, s, e, c, unit):
    """Separate the published heading and declaration around French recitals.

    The named authority *opens* the recitals. Require both ends of this
    sequence and the actual first article in the same language directory.
    """
    file = c.get('file') or ''
    members = c.get('_members') or {}
    sibling = file.rpartition('/')[0] + '/art-001.md'
    art = members.get('art:1')
    if (c.get('path') != ['pre'] or not art or members.get(sibling) != art
            or A[:s].strip() or A[e:].strip() or e-s > 32768):
        return
    rows = list(boundaries._rows(A[s:e].decode(), unit[2:].upper()))
    if len(rows) < 4:
        return
    title, authority, *recitals, clause = rows
    president = 'Le Président de la République,'
    office = president
    if unit == 'n:dz':
        match = re.fullmatch(r'decret-(executif|presidentiel)/(\d{4})/(\d\d)-\d+/visas\.md', file)
        if (not match or match[2][-2:] != match[3] or title.raw != '# Visas'
                or clause.raw != 'Décrète :' or not re.match(rb'# Art\. 1\r?\n\s*\S', art)):
            return
        if match[1] == 'executif':
            office = 'Le Premier ministre,'
    else:
        path = re.fullmatch(r'decrets/(\d{4})/\d{4}-\d{4}/(\d{4})-[^/]+/fr/preambule\.md', file)
        label = re.match(r'Décret( [Pp]résidentiel)? n° (\d{4})-([1-9]\d{0,3}) du \d', title.raw)
        enact = re.fullmatch(r'Prend le décret( [Pp]résidentiel)? dont la teneur suit ?:', clause.raw)
        if (not path or not label or (path[1], path[2]) != (label[2], label[3].zfill(4))
                or not re.match(r'Article premier\.? [–-] \S', art[:96].decode('utf-8', 'ignore'))
                or (not enact and (clause.raw != 'Décrète :' or label[1]))
                or (enact and bool(enact[1]) != bool(label[1]))):
            return
    if (authority.raw != office or authority.hit != ('signature', 'fr', office)
            or any(r.quoted or r.hit and r is not authority or boundaries._TEMPLATE.search(r.raw)
                   or re.search(r'[«»“”„"]|^>', r.raw) for r in rows)
            or not any(r.raw.startswith('Vu ') for r in recitals)
            or not recitals[-1].raw.endswith((';', ',', '.'))
            or any(not re.match(r'(?:Vu|Sur (?:le rapport|proposition)|Considérant|Après|Et vu) \S', r.raw)
                   for r in recitals)):
        return
    a, b = s + authority.start, s + clause.start
    return [_piece('heading', s, a, A), _piece('preamble', a, b, A, orig=True),
            _piece('enacting_words', b, e, A)]


def _promulgation(A, s, e, c):
    """The two chambers' approval precedes the President's enacting words.

    This file ends with the introduction to the statute. The actual first
    article must be a separate, unique member, not part of this address.
    """
    if (c.get('path') != ['pre'] or not (c.get('_members') or {}).get('art:1')
            or not re.fullmatch(r'normativa/legge/\d{4}/\d+/preambolo\.md', c.get('file') or '')
            or A[:s].strip() or A[e:].strip() or e-s > 220):
        return
    lines = _lines(A, s, e)
    if len(lines) not in (3, 4) or lines[-2][2] != 'IL PRESIDENTE DELLA REPUBBLICA':
        return
    approval = ' '.join(t for _, _, t in lines[:-2])
    if (not re.fullmatch(r'La Camera dei deputati ed il Senato della Repubblica hanno approvato[;:]', approval)
            or not re.fullmatch(r'(?:Promulga|PROMULGA) la seguente legge:', lines[-1][2])):
        return
    at = lines[-2][0]
    return [_piece('preamble', s, at, A, orig=True), _piece('enacting_words', at, e, A)]


def _fiscal_annexes(A, s, e, c):
    """French decree subscription followed by a complete annual credit schedule.

    The chapter numbers repeat *within* the flattened tables, under column
    heads for parts and articles. They are not divisions of the decree.
    """
    path = re.fullmatch(r'decrets/(\d{4})/\d{4}-\d{4}/\d{4}-repartition-des-credits-'
                        r'octroi-de-credits-complementaires/fr/fin\.md', c.get('file') or '')
    if (not path or c.get('path') != ['fin'] or c.get('label_raw') or A[:s].strip() or A[e:].strip()
            or e-s > 250000):
        return
    L = _lines(A, s, e)
    lines = [t for _, _, t in L]
    starts = [i for i, text in enumerate(lines) if text.startswith('TABLEAU ')]
    if len(starts) != 4 or not 2 <= starts[0] <= 5:
        return
    date, *posts, signer = lines[:starts[0]]
    name = r"[A-ZÀ-Ý][^\W\d_]*(?:['’ -][^\W\d_]+){1,6}"
    if (not re.fullmatch(r'Tunis, le \d{1,2} [a-zéû]+ ' + path[1] + r'\.', date)
            or not re.fullmatch(name, signer)):
        return
    if len(posts) > 1:
        if (posts[0] != 'Pour Contreseing'
                or not re.fullmatch(r'L[ea] ministre des finances ' + name + ' Le Chef du Gouvernement',
                                    ' '.join(posts[1:]))):
            return
    elif posts and posts[0] not in ('Le Chef du Gouvernement', 'Le Président de la République par intérim'):
        return
    chapter = re.compile(r'(?i)^Chapitre (?:premier|\d+) *[-–:]')
    for row in boundaries._rows(A[s:e].decode(), 'TN'):
        if (row.quoted or boundaries._TEMPLATE.search(row.raw)
                or re.search(r'[«»“”„]|^>|^(?:Annexe|Formulaire|Décret|Article|Art)\b', row.raw, re.I)
                or ('"' in row.raw and not row.raw.startswith('TABLEAU '))
                or row.hit and not (chapter.match(row.text) or row.text in ('TITRE I', 'TITRE II'))):
            return
    titles = ["VIREMENT DE CREDITS DE PARTIE A PARTIE ET D'ARTICLE A ARTICLE",
              'REPARTITION DES CREDITS COMPLEMENTAIRES',
              "REPARTITION DES CREDITS D'ENGAGEMENT ET DES CREDITS DE PAIEMENT",
              "CREDITS D'ENGAGEMENT ET CREDITS DE PAIEMENT COMPLEMENTAIRES"]
    out = [_piece('signature', s, L[starts[0]][0], A, orig=True)]
    for i, a in enumerate(starts):
        b = starts[i+1] if i < 3 else len(L)
        if b-a < 7:
            return
        h = a+1 if lines[a+1].startswith('TITRE ') else a+2
        title = ' '.join(lines[a:h]).replace('PARTIEET', 'PARTIE ET').replace('’', "'")
        label = 'TABLEAU "' + 'ABCD'[i] + '"'
        if (title != label + ' : ' + titles[i] + " POUR L'ANNEE " + str(int(path[1])-1)
                or lines[h] != ('TITRE I' if i < 2 else 'TITRE II') or lines[h+1] != '(En Dinars)'
                or not lines[h+2].startswith(('Numéros des Parties Numéros des Articles Désignation',
                                              'Numéros des Parties Numéros des Articles DESIGNATION',
                                              'N° des N° des DESIGNATION DES CHAPITRES ET DES ARTICLES'))
                or not any(chapter.match(t) for t in lines[h+3:b-1])
                or not any(re.match(r'^\d+ .*\d$', t) for t in lines[h+3:b-1])
                or not re.fullmatch(r'(?i)TOTAL (?:G[EÉ]N[EÉ]RAL|DU CHAPITRE \d+) (?:= )?\d[\d ]*', lines[b-1])):
            return
        heading = _piece('heading', L[a][0], L[h][0], A)
        table = _piece('table', L[h][0], L[b-1][1], A)
        out.append(dict(kind='annex', label=label, s=heading['s'], e=table['e'], children=[heading, table]))
    return out


def _regulation_display(A, s, e, c):
    """A numbered display above an independently addressed regulation article."""
    f = re.fullmatch(r'pravilnik/(\d{4})/[\d-]+/clan-(\d+)\.md', c.get('file') or '')
    if not f or A[:s].strip() or A[e:].strip() or c.get('path') != ['art:' + str(int(f[2]))]:
        return
    label = f'Члан {int(f[2])}.'
    L = _lines(A, s, e)
    if (not 3 <= len(L) <= 20 or L[1][2] != '# ' + label
            or c.get('label_raw') not in (None, '', label)):
        return
    title = re.fullmatch(r'([IVXL]+\.) (?:ПРЕЛАЗНЕ И ЗАВРШНЕ|ЗАВРШНЕ|ОСНОВНЕ|УВОДНЕ) ОДРЕДБЕ', L[0][2])
    if not title:
        return
    rows = list(boundaries._rows(A.decode(), 'RS'))
    if any(r.quoted or boundaries._TEMPLATE.search(r.raw) or (r.hit and r.text != label)
           or boundaries.absorb._INSERT.search(r.text) for r in rows):
        return
    t = [x[2] for x in L]
    j = next((i for i in range(2, len(t)) if t[i].startswith('Број ')), len(t))
    if j < 3 or any(re.match(r'[„«“"]|#|[IVXL]+\.|Прилог|Прилози|НАПОМЕНА|Министар,|У Београду,|Образац|Члан ', x)
                    or x.endswith('с.р.') for x in t[2:j]):
        return
    out = [_piece('heading', s, L[1][0], A, role='division_heading', printed_division=title[1]),
           _piece('provision', L[1][0], L[j][0] if j < len(L) else e, A, orig=True, label=label)]
    if j == len(t):
        return out
    if (len(t) < j + 4 or not re.fullmatch(
            r'Овај правилник ступа на снагу (?:осмог|наредног) дана од дана објављивања у '
            r'"Службеном гласнику Републике Србије"\.', t[j-1])
            or not re.fullmatch(r'Број [0-9/-]+', t[j])
            or not re.fullmatch(r'У Београду, \d{1,2}\. [а-яђјљњћџ]+ ' + f[1] + r'\. године', t[j+1])
            or t[j+2] not in ('Министар,', 'Директор,', 'Председник Комисије,')
            or not re.fullmatch(r'[\w .-]+, с\.р\.', t[j+3])):
        return
    out.append(_piece('signature', L[j][0], L[j+3][1], A))
    j += 4
    if j == len(t):
        return out
    if (len(t) < j + 3 or t[j] != 'Прилози'
            or not t[j+1].startswith('НАПОМЕНА ИЗДАВАЧА: Правилником о изменама Правилника ')):
        return
    out.extend([_piece('heading', *L[j][:2], A), _piece('note', *L[j+1][:2], A, role='editorial')])
    for i in range(j+2, len(t)):
        name = f'Прилог {i-j-1}'
        if not t[i].startswith(name + ' - ') or 'Образац' in t[i]:
            return
        out.append(_piece('annex', *L[i][:2], A, label=name))
    return out


def _resolution_commencement(A, s, e, c):
    """A consecutive, fully printed commencement in a numbered resolution file."""
    m = re.fullmatch(r'resolucoes/[^/]+/[^/]+/art-(\d{3})\.md', c.get('file') or '')
    if not m or not (n := int(m[1])) or A[:s].strip() or A[e:].strip():
        return
    addr, nxt = f'art:{n}', f'art:{n+1}'
    index = c.get('_members') or {}
    if c.get('path') != [addr] or index.get(addr) != A or nxt in index:
        return
    lines = _lines(A, s, e)
    label = f'Art. {n+1}'
    if (len(lines) < 3 or not lines[0][2].startswith(f'# Artigo {n}.º (')
            or not lines[0][2].endswith(')') or not lines[-2][2].endswith('.')
            or lines[-1][2] != label + ' A presente Resolução entra em vigor na data da sua publicação.'
            or any(re.search('[«»“”„"]', t) or boundaries._FLAT_EDIT.search(t)
                   or boundaries._TEMPLATE.search(t) or boundaries.absorb._INSERT.search(t)
                   for _, _, t in lines)
            or any(re.match(r'(?:#|Art(?:igo|\.)|ANEXO)', t) for _, _, t in lines[1:-1])):
        return
    return [_piece('provision', s, lines[-1][0], A, orig=True),
            _piece('provision', lines[-1][0], e, A, path=[nxt], label=label)]


def _oic_prospectuses(A, s, e, members):
    """A series of prospectuses between identical presidential subscriptions.
    Require the references in *both* directions before trusting the inline cuts.
    """
    tail = A.rfind(b'\n', s, e) + 1
    seal = A[tail:e]
    if (tail <= s or not re.fullmatch(r'O Presidente da República, [A-ZÀ-Þ][\w .-]+\.',
                                       seal.decode('utf8', 'replace'))
            or not A.startswith(seal + b' ANEXO I ', s)):
        return
    cuts = [m.start() for m in re.compile(rb'\bANEXO\b').finditer(A, s, tail)]
    if not 2 <= len(cuts) <= 3:
        return
    out = [_piece('signature', s, cuts[0], A, orig=True)]
    captions = ['Prospecto Simplificado', 'Prospecto Completo', 'Prospecto']
    pattern = (r'ANEXO ([IV]+) A QUE SE REFERE O (?:N\.º [1-9]\d* DO )?ARTIGO '
               r'([1-9]\d*)\.º DO REGIME JURÍDICO DOS OIC')
    for i, (a, end) in enumerate(zip(cuts, cuts[1:] + [tail])):
        lines = _lines(A, a, end)
        m = re.fullmatch(pattern, lines[0][2])
        if (not m or m[1] != label_numbers.to_roman(i+1) or A[a-2:a] != b'. '
                or len(lines) < 3 or lines[1][2] != captions[i].upper() or not lines[-1][2].endswith('.')):
            return
        source = (members.get('art:'+m[2]) or b'').decode('utf8', 'replace')
        if (not source.startswith(f'# Artigo {m[2]}.º ({captions[i]})\n')
                or not re.search(r'\bAnexo ' + m[1] + r'\b', source)):
            return
        ann = _annex(A, [(a, lines[1][1], '')], end)
        ann['label'] = 'ANEXO ' + m[1]
        out.append(ann)
    return out + [_piece('signature', tail, e, A)]


def _final_attachment(A, s, e, c, unit):
    """A subscribed resolution/decree followed by its referenced attachment."""
    from datetime import date
    members = c.get('_members') or {}
    path = re.fullmatch(r'([a-z-]+)/([12]\d{3})/\d+[^/]*/formula-final\.md', c.get('file') or '')
    if (not path or c.get('path') != ['sig'] or A[:s].strip() or A[e:].strip()
            or not members or any(k.startswith('ann:') for k in members)):
        return
    if unit == 'n:ao' and path[1] == 'decretos-legislativos-presidenciais':
        return _oic_prospectuses(A, s, e, members)
    L = _lines(A, s, e)
    first = (members.get('art:1') or b'').decode('utf8', 'replace')
    if len(L) < 3 or not first.startswith('# Artigo 1.º '):
        return
    months = boundaries.furniture._MONTHS['pt'].split('|')
    stamp = r'(\d{1,2}) de (\w+) de ' + path[2]
    name = r'[A-ZÀ-Þ][\w .-]+\.'

    def dated(before, after, line):
        if m := re.fullmatch(before + stamp + after, line):
            try:
                return date(int(path[2]), months.index(m[2].lower())+1, int(m[1]))
            except ValueError:
                pass

    if unit == 'n:mz' and path[1] == 'resolucoes' and L[0][2] == '# Fórmula final':
        if (len(L) >= 7 and dated('Aprovada pelo Conselho de Ministros, aos ', r'\.', L[1][2])
                and L[2][2] == 'Publique-se.' and re.fullmatch('(?:A Primeira-Ministra|O Primeiro-Ministro), '+name, L[3][2])
                and re.fullmatch(r'Estratégia Nacional de [\w -]+ \d{4} – \d{4}', L[4][2])
                and '\nÉ aprovada a ' + L[4][2] + ', em anexo, que é parte integrante da presente Resolução.'
                in first.replace(' para o período ', ' ')
                and L[5][2] == 'Sumário Executivo' and L[6][2].startswith('A Estratégia Nacional ')):
            return [_piece('signature', s, L[3][1], A, orig=True), _annex(A, L[4:], e)]
        return
    if L[0][2] != '# Aprovação, promulgação e assinaturas':
        return
    if unit == 'n:mz' and path[1] == 'diplomas-ministeriais':
        if (len(L) >= 5 and dated('Aprovado pelo Ministro da [\\w -]+, em ',
                                  r'\. — A Ministra da [\w -]+, '+name, L[1][2])
                and L[1][2].split('Ministro da ')[1].split(',')[0] == L[1][2].split('Ministra da ')[1].split(',')[0]
                and first.startswith('# Artigo 1.º (É aprovada de Revisores Especialistas Independentes)')
                and '\ne os respectivos anexos, que são parte integrante do presente Diploma Ministerial.' in first
                and L[2][2].startswith('Directiva de Revisores Especialistas Independentes dos Estudos')
                and L[3][2] == 'I. Disposições Gerais' and L[4][2].startswith('1. Objecto A presente directiva ')):
            return [_piece('signature', s, L[1][1], A, orig=True), _annex(A, L[2:], e)]
    if unit == 'n:cv' and path[1] == 'resolucoes':
        approval = dated('Aprovada em Conselho de Ministros, aos ', r'\. ─ O Primeiro-Ministro, '+name, L[1][2])
        title = (r'ANEXO \(A que se refere o artigo 1\.º\) NOTA CONCEPTUAL [A-ZÀ-Ü ]+?'
                 r'(?= ENQUADRAMENTO/JUSTIFICAÇÃO \w)')
        match = re.match(r'(Cabo Verde — \d+ de \w+ de \d{4} \d+) (' + title + ')', L[2][2])
        if (not approval or not match or not first.splitlines()[-1].startswith('A presente Resolução aprova ')
                or 'conforme a nota conceptual publicada em anexo à presente Resolução' not in first):
            return
        published = dated('Cabo Verde — ', r' \d+', match[1])
        a = A.find(match[0].encode(), L[2][0], L[2][1])
        if published and published >= approval and a >= 0:
            b = a + len(match[1].encode()) + 1
            ann = _annex(A, [(b, b+len(match[2].encode()), '')], e)
            ann['label'] = 'ANEXO'
            return [_piece('signature', s, L[1][1], A, orig=True), _piece('furniture', a, b, A), ann]


def split_file(A, s, e, kind, c, *, last=True, unit=""):
    if (unit in ('n:mz', 'n:cv', 'n:ao') and kind == 'signature' and last and c
            and not any(c.get(x) for x in ('context', 'contents', 'form', 'reserved', 'join'))):
        parts = _final_attachment(A, s, e, c, unit)
        if parts and _covers(A, s, e, parts):
            return parts
    if (unit == 'n:mz' and kind == 'provision' and last and c
            and not any(c.get(x) for x in ('context', 'contents', 'form', 'reserved', 'join'))):
        parts = _resolution_commencement(A, s, e, c)
        if parts and _covers(A, s, e, parts):
            return parts
    if (unit == 'n:ie' and last and kind == 'provision' and c and c.get('_members') is not None
            and not any(c.get(x) for x in ('context', 'contents', 'form', 'reserved', 'join'))):
        parts = _ie_subscription(A, s, e, c)
        if parts and _covers(A, s, e, parts):
            return parts
    if (unit == 'n:rs' and last and kind == 'provision' and c and c.get('_members') is not None
            and not any(c.get(x) for x in ('context', 'contents', 'form', 'reserved', 'join'))):
        draft = c['_members'].get('rs:draft')
        if draft and _single_bill_chunk(c, draft, 'text'):
            parts = _short_amendment(A, s, e)
            if parts and _covers(A, s, e, parts):
                return parts
        memo = c['_members'].get('rs:reasons')
        if memo and _single_bill_chunk(c, memo, 'obrazlozenje'):
            parts = _bill_reasons(A, s, e)
            if parts and _covers(A, s, e, parts):
                return parts
        parts = _regulation_display(A, s, e, c)
        if parts and _covers(A, s, e, parts):
            return parts
    if (unit == 'n:tn' and last and kind == 'signature' and c
            and not any(c.get(x) for x in ('context', 'contents', 'form', 'reserved', 'join'))):
        parts = _fiscal_annexes(A, s, e, c)
        if parts and _covers(A, s, e, parts):
            return parts
    if (unit == 'n:fr' and last and kind == 'provision' and c and c.get('_members') is not None
            and not any(c.get(x) for x in ('context', 'contents', 'form', 'reserved', 'join'))):
        parts = _export_attachment(A, s, e, c)
        if parts and _covers(A, s, e, parts):
            return parts
    if (unit == 'n:ph' and kind == 'provision' and last and c and c.get('_members') is not None
            and not any(c.get(x) for x in ('context', 'contents', 'form', 'reserved', 'join'))):
        same = _designation(A, s, e, c)
        if same:
            return partition_members(A, s, e, kind, c, same, last=last, unit=unit)
    if (last and c and unit in ('s:ch-ag', 's:ch-lu', 's:ch-sg') and c.get('_members') is not None
            and not any(c.get(x) for x in ('context', 'contents', 'form', 'reserved', 'join'))):
        register = _ch_register(A, s, e, c, unit)
        if register and _covers(A, s, e, register):
            return register
    if last and c and unit in ('s:au-sa', 'n:hr') and not c.get('context'):
        index = _publisher_index(A, s, e, c, unit)
        if index and _covers(A, s, e, index):
            return index
    pieces = _structural(A, s, e, kind, c, regional=bool(_region(unit)))
    if (not pieces and unit in ('n:it', 'n:dz', 'n:tn') and kind == 'preamble' and last and c
            and not any(c.get(x) for x in ('context', 'contents', 'form', 'reserved', 'join'))):
        front = _promulgation(A, s, e, c) if unit == 'n:it' else _decree_front(A, s, e, c, unit)
        if front and _covers(A, s, e, front):
            return front
    if (not pieces and unit in ('n:me', 'l:rs') and last and c and c.get('_members') is not None
            and not any(c.get(x) for x in ('context', 'contents', 'form', 'reserved', 'join'))):
        display = _front_display(A, s, e, kind, c, unit)
        if display and _covers(A, s, e, display):
            pieces = display
    if unit == 'n:tr' and kind == 'provision' and c:
        pieces = _division_tail(A, c, pieces)
        pieces = _printed_member(A, s, e, c, pieces) or _member_front(A, s, e, c)
    if kind == 'provision' and last and c:
        if not pieces:
            pieces = _flat_member(A, s, e, c, unit)
            if (not pieces and unit == "n:it" and "context" not in c
                    and not any(c.get(k) for k in ("contents", "form", "reserved", "join", "label_raw"))):
                pieces = _treaty_opening(A, s, e, c)
        elif (unit == 'n:bg' and c.get('path') == ['text-text'] and _BG_FULL.fullmatch(c.get('file') or '')
              and not c.get('label_raw') and c.get('_members') == {}
              and [p['kind'] for p in pieces] == ['provision', 'heading', 'note']
              and any(_BG_NUMBER.match(r.text) for r in _bg_rows(A[pieces[-1]['s']:e].decode()))):
            # A final article of a short book is not a trailing note.
            pieces = _flat_member(A, s, e, c, unit)
        elif (unit == 'n:ro' and c.get('path') == ['text'] and (c.get('file') or '').endswith('/text.md')
              and [p['kind'] for p in pieces] == ['provision', 'heading', 'note']
              and A[s:e].startswith(b'# Text')):
            # A chapter of a numbered text export is not a terminal note.
            pieces = _flat_member(A, s, e, c, unit)
        elif (unit == 'n:cr' and pieces[-1].get('orig') and pieces[-1]['kind'] == 'provision'
              and all(p['kind'] in ('preamble', 'enacting_words', 'heading') for p in pieces[:-1])):
            richer = _flat_member(A, s, e, c, unit)
            if richer and any(p.get('orig') and p['s'] == pieces[-1]['s'] for p in richer):
                if (any(p.get('printed_division') for p in richer) or
                        sum(p['kind'] == 'provision' for p in richer) > 1 and
                        any(p['kind'] == 'enacting_words' for p in richer)):
                    pieces = richer
        if unit == 'n:cr' and (not pieces or (
                [p['kind'] for p in pieces] == ['heading', 'provision']
                and pieces[0].get('role') == 'division_heading' and pieces[1].get('orig'))):
            # Refine only the same article seam. The catalogue can separate
            # an editorial note missed by the flat heading, or supply the
            # printed labels of an otherwise anonymous division/article.
            cat = _catalogue_article(A, s, e, c)
            if not pieces:
                pieces = cat
            elif (cat and cat[0].get('printed_division') and cat[-1]['s'] == pieces[-1]['s']
                  and pieces[-1].get('label', cat[-1]['label']) == cat[-1]['label']
                  and pieces[0].get('printed_division', cat[0]['printed_division']) == cat[0]['printed_division']):
                pieces = cat
    return partition_members(A, s, e, kind, c, pieces, last=last, unit=unit)
