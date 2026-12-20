"""Formex 4 file -> AST rows (source, acquisition, text, rendition, tree, node, reference, stated_count).

The text is the character data of the XML member in document order (markup stripped), each piece NFC with
line ends as LF (CR LF and a lone CR, literal or from a character reference, become LF after references are
expanded: the P1 text-layer rule, kept for compatibility), and a line break put before a block element when
the text so far does not end in white space. Element extents are the hull of their non-blank pieces; nodes come
from the lookup table (table.py). Amendment marks (processing instructions, marks.py) are attached to the
deepest node holding their words as evidence; they never change the tree."""
import hashlib, re, unicodedata
from . import ADAPTER_VERSION
from .scan import scan, text_of
from .table import NODE, TRANSPARENT, INLINE, LABEL, MODEL, BLOCK, EDITORIAL, ROOTS
from .labels import canon, heading_label, free_heading, BULLET, GRAMMAR
from .labels import COLUMN_CODE, in_column_group, PART_SUBTITLE
from .marks import pis, pair_detail, unmatched_count

PARSER = "fmx-" + ADAPTER_VERSION


def _impl_digest():
    """sha256 over the source of every module that shapes the tree, so two builds share a tree id only when
    the same implementation made them, whatever the version string."""
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    h = hashlib.sha256()
    for name in ("__init__.py", "scan.py", "../common/xmlspan.py", "table.py", "labels.py", "marks.py", "adapter.py"):
        with open(os.path.join(here, name), "rb") as f:
            b = f.read()
        h.update(name.encode() + b"\0" + str(len(b)).encode() + b"\0" + b)
    return h.hexdigest()


IMPL = _impl_digest()
FORMAT = "publisher_structured"
RECIPE = "fmx@" + ADAPTER_VERSION
SCHEMA_VERSION = "ast/1"
_SPEC = None


def build_spec():
    """A fresh copy of the four tree-key digests of identity/1 (table 30): schema version text, adapter code
    (scanner, lookup table, adapter), rules (amendment-mark rules, package version) and labels code."""
    global _SPEC
    if _SPEC is None:
        import os
        here = os.path.dirname(os.path.abspath(__file__))
        rd = lambda *n: b"".join(open(os.path.join(here, x), "rb").read() for x in n)
        _SPEC = {"schema": sha(SCHEMA_VERSION.encode()), "adapter": sha(rd("adapter.py", "scan.py", "../common/xmlspan.py", "table.py")),
                 "rules": sha(rd("marks.py", "__init__.py")), "labels": sha(rd("labels.py"))}
    return dict(_SPEC)
WORDS = {k for k, v in MODEL.items() if v == "words"}
CONTAINERS = {k for k, v in MODEL.items() if v == "container"}
NO_CHILDREN = {k for k, v in MODEL.items() if v in ("leaf", "opaque")}
LABELLED = ("division", "provision", "paragraph", "subparagraph", "point", "indent", "annex")
WS = " \t\n\r\x0b\x0c"   # the blanks of bytes.strip(), so the replay and the extents agree
HEAD_NAMES = {"TITLE", "STI.ART", "TI.BLK", "TI", "STI"}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def kind_of(els, e):
    """-> ("node", kind) | ("label", None) | ("pass", None) | ("unparsed", None)."""
    n = e.name
    if e.ns:
        # a name bound to another vocabulary is never read as Formex, whatever its spelling
        return ("unparsed", None)
    if e.parent < 0 and n in ROOTS:
        return ("pass", None)
    if n in LABEL:
        return ("label", None)
    if n in NODE:
        return ("node", NODE[n])
    if n in TRANSPARENT or n in INLINE:
        return ("pass", None)
    return ("unparsed", None)


def _nfc_run(pieces):
    """NFC of a run of adjacent text pieces (no structure between them), split back into pieces.
    UAX #15 1.4: NFC pieces need not join to an NFC text, so the run is normalised as a whole. Where a
    character composes across a piece boundary (a comment or CDATA section inside a word), the composed
    character goes to the earlier piece and the later piece loses it."""
    whole = unicodedata.normalize("NFC", "".join(pieces))
    each = [unicodedata.normalize("NFC", x) for x in pieces]
    if "".join(each) == whole:
        return each
    raw = "".join(pieces)
    bounds, n = [], 0
    for x in pieces[:-1]:
        n += len(x)
        bounds.append(n)
    out, prev_raw, prev_pos = [], 0, 0
    for b in bounds:
        b2 = max(b, prev_raw)
        while b2 < len(raw):
            head = unicodedata.normalize("NFC", raw[:b2])
            if whole.startswith(head) and head + unicodedata.normalize("NFC", raw[b2:]) == whole:
                break
            b2 += 1
        pos = len(whole) if b2 >= len(raw) else len(unicodedata.normalize("NFC", raw[:b2]))
        out.append(whole[prev_pos:pos])
        prev_raw, prev_pos = b2, pos
    out.append(whole[prev_pos:])
    return out


def build_text(data, els, texts):
    """-> (text bytes, list of stripped A byte ranges per token or None when blank). Adjacent text pieces with
    no structure event between them are normalised (NFC) together."""
    ev = [(t[0], 1, j) for j, t in enumerate(texts)]
    ev += [(e.start, 0, e.i) for e in els if kind_of(els, e)[0] != "pass" or e.name in BLOCK]
    ev.sort()
    groups, run = [], []
    for _, typ, j in ev:
        if typ == 0:
            if run:
                groups.append(run); run = []
            groups.append(None)
        else:
            run.append(j)
    if run:
        groups.append(run)
    out, n, last, rng = [], 0, "\n", [None] * len(texts)
    for g in groups:
        if g is None:
            if last not in WS:
                out.append("\n"); n += 1; last = "\n"
            continue
        raw = [text_of(data, texts[j]).replace("\r\n", "\n").replace("\r", "\n") for j in g]
        for j, s in zip(g, _nfc_run(raw)):
            if not s:
                continue
            b = s.encode("utf-8")
            core = s.strip(WS)
            if core:
                lead = len(s[:len(s) - len(s.lstrip(WS))].encode("utf-8"))
                rng[j] = (n + lead, n + lead + len(core.encode("utf-8")))
            out.append(s); n += len(b); last = s[-1]
    return "".join(out).encode("utf-8"), rng


def extents(els, texts, rng):
    """Hull of non-blank token ranges for every element (None when it has no text)."""
    lo, hi = [None] * len(els), [None] * len(els)
    for j, t in enumerate(texts):
        r = rng[j]
        if r is None:
            continue
        i = t[2]
        while i >= 0:
            if lo[i] is None or r[0] < lo[i]:
                lo[i] = r[0]
            if hi[i] is None or r[1] > hi[i]:
                hi[i] = r[1]
            i = els[i].parent
    return [None if lo[i] is None else (lo[i], hi[i]) for i in range(len(els))]


# kinds whose own words around their children carry segment roles (lead_in, between, closing)
ROLE_KINDS = frozenset(("provision", "paragraph", "subparagraph", "point", "indent", "recital", "cell"))


def own_segments(sp):
    """The node's own byte pieces outside its children's intervals, in order, each with its role:
    lead_in before the first child, between two children, closing after the last. Every non-empty
    piece is kept (blank ones too), so the node's own words, and so its content key, are unchanged."""
    out, pos = [], sp.s
    for i, (cs, ce) in enumerate(sorted((c.s, c.e) for c in sp.children)):
        if cs > pos:
            out.append((pos, cs, "lead_in" if i == 0 else "between"))
        pos = max(pos, ce)
    if pos < sp.e:
        out.append((pos, sp.e, "closing"))
    return out


def has_own_words(A, pieces, lab):
    """True when the pieces hold a letter or digit beyond the node's printed label."""
    own = b" ".join(A[a:b] for a, b, _ in pieces).decode("utf-8", "replace").strip()
    lab = lab.strip() if lab else ""
    if lab and own.startswith(lab):
        own = own[len(lab):]
    return any(c.isalnum() for c in own)


class Spec:
    __slots__ = ("kind", "s", "e", "children", "label", "el", "reason", "ord", "edit", "lr", "marks")

    def __init__(self, kind, s, e, el=None, label=None, reason=None, edit=False):
        self.kind, self.s, self.e, self.el, self.label, self.reason = kind, s, e, el, label, reason
        self.children, self.edit, self.lr, self.marks = [], edit, None, []


def first_label(els, e, ext):
    """The designation element of e: a TI.ART, NO.PARAG, NO.P, NO.GR.SEQ or PREFIX child, also through the
    NP and TI.ART.WRAP wrappers (a point's NO.P sits in its NP)."""
    for c in e.children:
        ce = els[c]
        if ext[c] is None:
            continue
        if ce.ns:
            continue
        if ce.name in LABEL:
            return c
        if ce.name == "TI.ART.WRAP" or (ce.name == "NP" and e.name == "ITEM"):
            r = first_label(els, ce, ext)
            if r is not None:
                return r
    return None


def head_label(els, e, ext, A):
    """Only the heading belongs to this group. An NP following TITLE
    is a body point, not evidence of the group's designation."""
    if e.name == "GR.SEQ":
        # The entire group may be a table with its own numbered heading.
        # Never inherit a caption from a table embedded in running text.
        bodies = [i for i in e.children if ext[i]]
        if len(bodies) == 1 and ext[bodies[0]] == ext[e.i]:
            body = els[bodies[0]]
            if not body.ns and body.name == "TBL":
                e = body
    for c in e.children:
        if els[c].name != "TITLE" or els[c].ns or ext[c] is None:
            continue
        s, t = ext[c]
        # An explicit NO.P in the title has priority, but not one within
        # a footnote or list. Require the start of the title itself.
        first = c
        while True:
            first = next((i for i in els[first].children if ext[i] and ext[i][0] == s and not els[i].ns), None)
            if first is None:
                break
            if els[first].name == "NO.P":
                # A note inside NO.P belongs to the heading span, not to
                # the printed number. Keep only the preceding number.
                for i in els[first].children:
                    if els[i].name == "NOTE" and not els[i].ns and ext[i] and ext[i][0] > s:
                        return s, s + len(A[s:ext[i][0]].decode().rstrip().encode())
                return ext[first]
            if els[first].name not in ("TI", "NP", "P"):
                break
        seg = A[s:t].decode()
        if e.parent >= 0 and (code := COLUMN_CODE.match(seg)):
            parent = els[e.parent]
            if parent.name == "GR.SEQ" and not parent.ns:
                title = next((i for i in parent.children if ext[i]), None)
                if title is not None and els[title].name == "TITLE" and not els[title].ns:
                    a, b = ext[title]
                    if in_column_group(A[a:b].decode(), code[2]):
                        return s + len(seg[:code.start(1)].encode()), s + len(seg[:code.end(1)].encode())
        lab = heading_label(seg)
        if lab:
            b = s + len(seg[:seg.index(lab)].encode())
            return b, b + len(lab.encode())
        # Match a direct title paragraph at its own byte offset. A newline
        # alone might be inside a NOTE, list or other embedded material.
        if e.name == "GR.SEQ" and "\n" in seg:
            for group in els[c].children:
                if els[group].ns or els[group].name not in ("TI", "STI"):
                    continue
                for i in els[group].children:
                    if els[i].ns or els[i].name != "P" or not ext[i] or ext[i][0] <= s:
                        continue
                    a, z = ext[i]
                    part = A[a:z].decode()
                    if m := PART_SUBTITLE.match(part):
                        b = a + len(part[:m.start(m.lastindex)].encode())
                        return b, b + len(m[m.lastindex].encode())
        break
    return None


# In a container the NP owns its number. Under ITEM the point is the
# ITEM itself. Under TI the whole title remains a single heading.
_BODY = {"GR.SEQ", "DIVISION", "SUBDIV", "CONTENTS", "ENACTING.TERMS", "QUOT.S", "ANNEX", "CONS.ANNEX"}


def collect(els, ext, e, out, A, edit=False):
    """Nodes made by the children of element e (transparent and inline elements pass theirs through)."""
    for c in e.children:
        ce = els[c]
        if ext[c] is None:
            continue
        act, kind = kind_of(els, ce)
        if act == "pass" and not edit and e.name in _BODY:
            if ce.name == "NP" and first_label(els, ce, ext) is not None:
                act, kind = "node", "point"
            elif ce.name == "P":
                # Keep successive body paragraphs apart, including after
                # NO.GR.SEQ. Descendants still use the usual role spans.
                a, b = ext[c]
                heading = b - a <= 100 and free_heading(A[a:b].decode())
                act, kind = "node", "heading" if heading else "paragraph"
        if act == "pass":
            collect(els, ext, ce, out, A, edit)
        elif act == "label":
            continue
        elif act == "unparsed":
            out.append(Spec("unparsed", ext[c][0], ext[c][1], c, reason="unmapped element " + ce.name, edit=edit))
        else:
            out.append(make(els, ext, ce, kind, A, edit or ce.name in EDITORIAL))
    return out


def make(els, ext, e, kind, A, edit=False):
    s, t = ext[e.i]
    sp = Spec(kind, s, t, e.i, edit=edit)
    if kind in LABELLED:
        lab = first_label(els, e, ext)
        if lab is not None:
            sp.label, sp.lr = lab, ext[lab]
        elif kind in ("division", "annex"):
            sp.lr = head_label(els, e, ext, A)
    if kind not in NO_CHILDREN:
        collect(els, ext, e, sp.children, A, edit)
    return sp


class Owners:
    """Element owning the text token at a byte of A (token ranges increase in document order)."""
    def __init__(self, texts, rng):
        self.starts, self.ends, self.el = [], [], []
        for j, r in enumerate(rng):
            if r is not None:
                self.starts.append(r[0]); self.ends.append(r[1]); self.el.append(texts[j][2])

    def at(self, pos):
        import bisect
        i = bisect.bisect_right(self.starts, pos) - 1
        if i >= 0 and pos < self.ends[i]:
            return self.el[i]
        return None


def wrap(sp, A, els, own):
    """Containers hold words only through children: loose non-blank stretches become children
    (a designation or title -> heading, block text -> counted paragraph, other -> furniture).
    In a table: rows, notes and headings only; in a row: cells only."""
    for c in sp.children:
        wrap(c, A, els, own)
    words_ed = sp.edit and sp.kind in WORDS
    if sp.kind not in CONTAINERS and sp.kind not in ("table", "row") and not words_ed:
        return
    gaps, pos = [], sp.s
    for c in sorted(sp.children, key=lambda x: x.s):
        if c.s > pos:
            gaps.append((pos, c.s))
        pos = max(pos, c.e)
    if pos < sp.e:
        gaps.append((pos, sp.e))
    if words_ed and sp.lr is not None:
        cut = []
        for a, b in gaps:
            ls, le = sp.lr
            if ls >= b or le <= a:
                cut.append((a, b))
            else:
                cut += [(a, ls), (le, b)]
        gaps = [(a, b) for a, b in cut if b > a]
    for a, b in gaps:
        seg = A[a:b]
        core = seg.strip()
        if not core:
            continue
        a2 = a + (len(seg) - len(seg.lstrip()))
        b2 = a2 + len(core)
        if sp.kind == "row":
            k = "cell"
        elif words_ed:
            k = "editorial"
        else:
            o = own.at(a2)
            nm = els[o].name if o is not None else ""
            if sp.kind == "table":
                k = "heading" if nm in LABEL or nm in HEAD_NAMES else "note"
            elif nm in LABEL or nm in HEAD_NAMES:
                k = "heading"
            elif nm in BLOCK or nm in INLINE:
                k = "paragraph"
            else:
                k = "furniture"
            if sp.edit and k in ("paragraph", "furniture"):
                k = "editorial"
        sp.children.append(Spec(k, a2, b2, edit=sp.edit))
    if sp.kind == "table":
        for c in sp.children:
            if c.kind not in ("row", "note", "heading"):
                c.reason = c.reason or ("%s inside a table" % c.kind)
                c.kind, c.children = "note", []
    if sp.kind == "row":
        for c in sp.children:
            if c.kind != "cell":
                c.kind = "cell"
    sp.children.sort(key=lambda x: x.s)


def deepest(sp, s, e):
    for c in sp.children:
        if c.s <= s and e <= c.e:
            return deepest(c, s, e)
    return sp


def parse(data):
    """-> (text bytes, root Spec, els, ext, texts, rng). Raises ScanError on malformed input."""
    els, texts = scan(data)
    A, rng = build_text(data, els, texts)
    ext = extents(els, texts, rng)
    # The instrument spans the whole text layer, so blank bytes before the first and after the last word
    # stay inside the root (as its own blank gaps) and the tree rebuilds the text byte for byte.
    root = Spec("instrument", 0, len(A), 0)
    if els[0].name == "ANNEX" and not els[0].ns and ext[0]:
        root.children.append(make(els, ext, els[0], "annex", A))
    else:
        collect(els, ext, els[0], root.children, A)
    wrap(root, A, els, Owners(texts, rng))
    return A, root, els, ext, texts, rng


def count_articles(els):
    return sum(1 for e in els if e.name == "ARTICLE" and not e.ns)


# ---- references ---------------------------------------------------------------------------------
REF_GRAMMAR = "eu-fmx-ref/1"
NOT_HELD = "cited instrument not in the held corpus"
ELI = re.compile(r"(?i)^https?://data\.europa\.eu/eli/(reg|dir|dec|reg_impl|dir_impl|dec_impl|reg_del|dir_del|"
                 r"dec_del)/(\d{4})/(\d+)(/.*)?$")
ELI_TYPE = {"reg": "R", "dir": "L", "dec": "D"}
CELEX_URI = re.compile(r"(?i)celex(?::|=|%3A)\s*([0-9A-Z()/.\-]+)")
CELEX_ACT = re.compile(r"(?i)^([0-9]\d{4}[A-Z]{1,2}[0-9A-Z()]+|1\d{4}[A-Z]{1,2}/TXT)$")
CELEX_CONS = re.compile(r"(?i)^0(\d{4}[A-Z]{1,2}[0-9A-Z()]+)-(\d{8})$")
EU_HOSTS = ("eur-lex.europa.eu", "data.europa.eu", "publications.europa.eu", "op.europa.eu")


def host_of(u):
    return re.sub(r"(?i)^[a-z][a-z0-9+.\-]*://", "", u.strip()).split("/")[0].split("?")[0].split(":")[0].lower()


def eu_host(u):
    h = host_of(u)
    return any(h == x or h.endswith("." + x) for x in EU_HOSTS)


def celex_of_uri(u):
    """-> (form, celex or None, consolidation date or None): 'eli' / 'celex' when an address of the EU publisher
    names an EU act, 'eu' for another EU address, 'external' for a site outside the EU publisher (a CELEX number
    there is not read as the publisher's), '' when there is no URI. A consolidation number 0YYYY...-YYYYMMDD
    names its basic act 3YYYY... (the instrument only, never a version)."""
    if not u:
        return "", None, None
    if not eu_host(u):
        return "external", None, None
    m = ELI.match(u.strip())
    if m:
        t = ELI_TYPE.get(m.group(1).split("_")[0].lower())
        if t:
            return "eli", "3%s%s%04d" % (m.group(2), t, int(m.group(3))), None
    m = CELEX_URI.search(u)
    if m:
        c = m.group(1).upper().split("&")[0]
        k = CELEX_CONS.match(c)
        if k:
            return "celex", "3" + k.group(1), k.group(2)
        if CELEX_ACT.match(c):
            return "celex", c, None
    return "eu", None, None


def references(els, ext):
    """Every marked reference with words: LINK (a URI), REF.DOC.OJ (an Official Journal citation),
    REF.DOC (a document citation)."""
    for e in els:
        if ext[e.i] is not None and not e.ns and e.name in ("LINK", "REF.DOC.OJ", "REF.DOC"):
            yield e


def addresses_without_words(els, ext):
    """Marked addresses (LINK, REF.DOC with URI) in the Formex namespace that enclose no words of the text
    (for example a LINK around a note marker). They are not reference rows (a reference needs a word span);
    they are listed in the tree's extraction audit by raw byte interval of the member, with the URI."""
    for e in els:
        if ext[e.i] is None and not e.ns and (e.name == "LINK" or e.name == "REF.DOC") and e.attrs.get("URI"):
            yield e


def resolve(e, held, own):
    """-> dict of resolution fields for one marked reference. held: celex numbers of held works."""
    a = e.attrs
    if e.name == "LINK" or (e.name == "REF.DOC" and a.get("URI")):
        u = a.get("URI") or ""
        form, cx, cdate = celex_of_uri(u)
        r = {"uri": u[:500]}
        if cdate:
            r["consolidation_date"] = cdate
        if cx is not None and cx == own:
            r.update(resolution="self", target_instrument=work_of(own))
        elif cx is not None and cx in held:
            r.update(resolution="resolved", target_instrument=work_of(cx))
        elif cx is not None:
            r.update(resolution="not_held", explanation=NOT_HELD + " (CELEX %s)" % cx)
        elif form == "eu":
            r.update(resolution="not_held", explanation="EU publisher address that names no act: " + u[:200])
        elif form == "external":
            r.update(resolution="out_of_scope", explanation="address outside the EU publisher: " + u[:200])
        else:
            r.update(resolution="ambiguous", explanation="reference marked without an address")
        return r
    if e.name == "REF.DOC.OJ":
        oj = {k: a[k] for k in ("COLL", "NO.OJ", "DATE.PUB", "PAGE.FIRST", "PAGE.LAST") if a.get(k)}
        return dict(oj=oj, resolution="not_held",
                    explanation="Official Journal citation (series, issue, page); the cited act is not resolved "
                                "to a held work by this grammar")
    return dict(resolution="ambiguous", explanation="document citation without an address",
                doc={k: a[k] for k in ("COLL", "NO.DOC", "DATE.PUB", "CONTEXT") if a.get(k)})


LICENCE = ("European Union, Publications Office of the European Union; reuse authorised under Commission "
           "Decision 2011/833/EU: https://eur-lex.europa.eu/content/legal-notice/legal-notice.html")
HOLDING = "/data/lint/intl/corpora/eu-legislation/"
# the publisher's reuse terms as read and held (copy and response headers in the collection lane's folder)
TERMS = dict(address="https://op.europa.eu/en/web/about-us/legal-notices", address_basis="og:url of the held copy",
             read_on="2026-12-14T14:28:13Z", sha256="501c910f7a328509980db32dda2566decfbd5f5b0b04853c1ca61e205ea068bd",
             held_copy="/data/lint/work/lanes/L28/eu-legislation/copyright.html")
# what the holding allows: internal collection, not publication (corpus README); display is undecided
RIGHTS = dict(hold="yes", process_internally="yes", show_in_explorer="unknown", release_outside="no")


_DAY = re.compile(r"\d{4}-\d{2}-\d{2}")


def calendar_ok(v):
    """A day that exists in the calendar; shape-only values such as 2026-02-29 are never a key."""
    import datetime
    if not isinstance(v, str) or not _DAY.fullmatch(v):
        return False
    try:
        datetime.date.fromisoformat(v)
    except ValueError:
        return False
    return True


def expression_of(rec):
    """-> (expression, basis). A consolidation carries its version date; a record without a valid date
    (an official-journal edition) is named by its file: "ed-" + the zip's sha256[:16]."""
    v = rec.get("version_date")
    if calendar_ok(v):
        return v, "version_date"
    return "ed-" + (rec.get("sha256") or "")[:16], "file_sha256"


def own_celex(rec):
    """-> (celex of the work the zip's trees belong to, celex it is listed under or None). The listing record
    owns the zip when the zip is that act or a consolidation of it (0YYYY...-YYYYMMDD of 3YYYY...). Otherwise
    (a publication bundle such as an Official Journal issue of the treaties, listed under one of the works it
    contains) the zip's own number names the work, so no member is credited to the listing act."""
    c, r = rec["celex"], rec.get("record_celex")
    if not r or r == c:
        return c, None
    k = CELEX_CONS.match(c)
    if k and r == "3" + k.group(1):
        return r, None
    return c, r


def work_of(celex):
    return "w:eu/" + celex


def utc(v):
    """'2026-12-14T16:59:12.953424+00:00' -> '2026-12-14T16:59:12.953424Z'."""
    if not v:
        return None
    return v[:-6] + "Z" if v.endswith("+00:00") else v


def mark_range(texts, rng, starts, lo, hi):
    """Text range of the words between two marker byte positions of the source, or None."""
    import bisect
    j = bisect.bisect_left(starts, lo)
    s = e = None
    while j < len(texts) and texts[j][1] <= hi:
        r = rng[j]
        if r is not None:
            s = r[0] if s is None else s
            e = r[1]
        j += 1
    return None if s is None else (s, e)


# ---- rows -----------------------------------------------------------------------------------------
MARK_KEYS = (("doc", "ACTIVE.DOC"), ("loc", "ACTIVE.LOC"), ("action", "ACTION"), ("level", "LEVEL"),
             ("id", "ID"))


def emit(out, rec, data, held, keys, run, member, multi=False):
    """Append the rows of one XML member to out (table -> rows; out["_blobs"] sha -> bytes).
    rec: a metadata row of the corpus (celex, record_celex, version_date, path, source_url, retrieved_utc,
    sha256, role, attribution, note). multi: the bundle holds more than one main XML member."""
    A, root, els, ext, texts, rng = parse(data)
    add = lambda t, r: out.setdefault(t, []).append(r)
    blobs = out.setdefault("_blobs", {})
    h = sha(data)
    blobs[h] = data
    add("source", dict(source_sha256=h, bytes=len(data)))
    holding, apath, at = HOLDING + rec["path"], rec["path"] + "!" + member, utc(rec.get("retrieved_utc"))
    if at:
        aid = keys.acquisition_key(h, holding, apath, "retrieved_at", at)
    else:
        # no retrieval time is known: the row stays unkeyed so the acquisition check reports it
        aid = "acq:unkeyed:" + sha(("%s|%s|%s" % (h, holding, apath)).encode())[:16]
    acq = dict(acquisition_id=aid, source_sha256=h, media_type="application/xml",
               holding=holding, path=apath, robots_state="bulk_release",
               licence=LICENCE, authority="official_copy", retrieved_from=rec["source_url"],
               retrieved_at=at, observed_on=at, terms_ref=dict(TERMS), rights=dict(RIGHTS))
    ax = {k: rec[k] for k in ("attribution", "note") if rec.get(k)}
    ax.update(zip_sha256=rec.get("sha256"), member=member)
    acq["ext"] = ax
    add("acquisition", acq)
    th = sha(A)
    blobs[th] = A
    add("text", dict(text_sha256=th, acquisition=aid, source_sha256=h, extractor=PARSER,
                     offset_unit="utf8-bytes", method="markup_stripped"))
    own, listed_under = own_celex(rec)
    work = work_of(own)
    expr, ebasis = expression_of(rec)
    rend = keys.rendition_key(expr, FORMAT, [(th, RECIPE)])
    seen = out.setdefault("_rend", {})
    if rend in seen:
        # equal text and expression from another member or record: one rendition, never two trees on one key
        raise ValueError("rendition already built from %s (work %s)" % seen[rend])
    seen[rend] = (rec["path"] + "!" + member, work)
    add("rendition", dict(rendition_id=rend, work=work, expression=expr, text=th, format=FORMAT,
                          components=[[th, RECIPE]], recipe=RECIPE))
    spec = build_spec()
    tid = keys.tree_key(work, expr, rend, spec)
    digests = dict(spec, text=th, parser=PARSER, implementation=IMPL)
    tree = dict(tree_id=tid, rendition=rend, work=work, root_key=None, origin="built", first_run=run,
                build_spec={"expression": expr, "digests": digests})
    tx = {"celex": rec["celex"], "member": member, "expression_basis": ebasis}
    if ebasis != "version_date" and rec.get("version_date"):
        tx["version_date_rejected"] = rec["version_date"]
    if listed_under:
        tx["listed_under"] = listed_under
    if rec.get("role"):
        tx["role"] = rec["role"]
    tree["ext"] = tx
    add("tree", tree)

    # amendment marks -> deepest node holding their words (evidence only)
    d = pair_detail(pis(data))
    starts = [t[0] for t in texts]
    placed = 0
    for o, c, at in d["spans"]:
        r = mark_range(texts, rng, starts, o, c)
        if r is None:
            continue
        sp = deepest(root, r[0], r[1])
        mk = {k: at[a] for k, a in MARK_KEYS if at.get(a)}
        mk["span"] = [r[0], r[1]]
        sp.marks.append(mk)
        placed += 1
    tx["marks"] = {"spans": len(d["spans"]), "placed": placed, "ambiguous": len(d["ambiguous"]),
                   "conflict": len(d["conflict"]), "unmatched": unmatched_count(d)}

    nodes, seen_pk = [], {}
    stat = {"unparsed": 0, "nodes": 0}

    def designation(sp):
        if sp.lr:
            return A[sp.lr[0]:sp.lr[1]].decode()
        return None

    def mixed_case(children):
        # A case-only pair is two printed designations, not two
        # occurrences of the same point in traversal order.
        seen, collisions = {}, set()
        for c in children:
            if c.lr:
                raw = designation(c)
                k = c.kind, raw.lower()
                if seen.setdefault(k, raw) != raw:
                    collisions.add(k)
        return collisions

    def walk(sp, parent, path, ordn, lpath, kord, collisions=()):
        nk = keys.node_key(tid, path)
        sp.ord = nk
        n = dict(tree_id=tid, node_key=nk, parent_key=parent, ord=ordn, ord_source="file_order",
                 kind=sp.kind, segments=[[th, sp.s, sp.e, None]], basis="publisher_markup",
                 state_printed="text", quality="ok")
        lab = designation(sp)
        if sp.el is not None:
            e = els[sp.el]
            n["ext"] = {"element": e.name}
            if e.attrs.get("IDENTIFIER"):
                n["ext"]["identifier"] = e.attrs["IDENTIFIER"]
        if lab and BULLET.fullmatch(lab):
            n.setdefault("ext", {})["bullet"] = lab
            lab = None
        if lab:
            n["label_raw"], n["label_source"] = lab, "text"
        elif sp.kind in LABELLED:
            n["label_source"] = "counted"
        if sp.edit:
            n.setdefault("ext", {}).update(editorial_by="publisher", normative=False)
        if sp.kind == "unparsed" or sp.reason:
            n.setdefault("ext", {})["reason"] = sp.reason
            if sp.kind == "unparsed":
                n["quality"] = "parse_partial"
                stat["unparsed"] += 1
        if sp.marks:
            n.setdefault("ext", {})["amended_by"] = sp.marks
        # an unlabelled step counts only siblings of its own kind, so that removing a preamble or a
        # heading does not shift the steps of the annexes and articles after it
        step = sp.kind + ":" + (canon(lab) if lab else "#%d" % kord)
        if lab and lab != lab.lower() and (sp.kind, lab.lower()) in collisions:
            step += "~" + lab.encode().hex()
        lp = lpath + [step]
        if sp.kind in ("provision", "paragraph", "point") and not sp.edit:
            base = sha(("|".join([work] + lp)).encode())[:20]
            k = seen_pk.get(base, 0)
            seen_pk[base] = k + 1
            n["provision_key"] = "p:eu-" + base + ("" if k == 0 else "-%d" % k)
        if sp.kind in ROLE_KINDS and sp.children:
            pieces = own_segments(sp)
            if pieces and has_own_words(A, pieces, lab):
                n["segments"] = [[th, a, b, r] for a, b, r in pieces]
        nodes.append(n)
        seen_kind = {}
        mixed = mixed_case(sp.children) if len(sp.children) > 1 else ()
        for i, c in enumerate(sp.children, 1):
            seen_kind[c.kind] = seen_kind.get(c.kind, 0) + 1
            walk(c, nk, path + [i], i, lp, seen_kind[c.kind], mixed)
        return nk

    tree["root_key"] = walk(root, None, [], 1, ["member:" + canon(member)] if multi else [], 1)
    stat["nodes"] = len(nodes)
    out.setdefault("node", []).extend(nodes)
    prov = sum(1 for n in nodes if n["kind"] == "provision")
    arts = count_articles(els)
    sc = rec.get("formex_article_elements")
    stated = None
    if not multi and isinstance(sc, int) and sc == arts:
        stated = sc
        add("stated_count", dict(tree_id=tid, kind="provision", count=sc, basis="publisher_markup"))
    stat.update(stated=stated, provisions=prov, articles=arts, marks_spans=len(d["spans"]),
                marks_placed=placed, marks_ambiguous=len(d["ambiguous"]),
                marks_conflict=len(d["conflict"]), marks_unmatched=unmatched_count(d))
    nref = 0
    for e in references(els, ext):
        s, t = ext[e.i]
        dn = deepest(root, s, t)
        r = dict(ref_id="ref:%s:%d" % (tid[-16:], nref), from_key=dn.ord, span=[th, s, t], role="citation",
                 temporal_mode="unstated", basis="publisher_markup", grammar=REF_GRAMMAR, markup=e.name)
        r.update(resolve(e, held, own))
        add("reference", r)
        nref += 1
    stat["references"] = nref
    aw = [dict(source_sha256=h, start=e.start, end=e.end, element=e.name, uri=(e.attrs.get("URI") or "")[:500],
               reason="marked address encloses no words of the text", acquisition=aid)
          for e in addresses_without_words(els, ext)]
    if aw:
        tx["addresses_without_words"] = aw
    stat["addresses_without_words"] = len(aw)
    return tid, stat
