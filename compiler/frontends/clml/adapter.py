"""CLML file -> AST rows (source, acquisition, text, rendition, tree, node, reference, stated_count).

The text is the character data of the file in document order (markup stripped), each piece NFC with line
ends as LF, and a line break put before a block element when the text so far does not end in white space.
Element extents are the hull of their non-blank pieces; nodes come from the lookup table (table.py)."""
import datetime, hashlib, re, unicodedata
from . import ADAPTER_VERSION, meta
from .scan import scan, text_of, LEG_NS, OWN_NS, READ_NS, META_NS, DC
from .table import NODE, TRANSPARENT, INLINE, LABEL, MODEL, BLOCK, EDITORIAL
from .labels import canon, GRAMMAR

PARSER = "clml-" + ADAPTER_VERSION


def _impl_digest():
    """sha256 over the source of every module that shapes the tree (scanner, lookup table, labels, adapter),
    so two builds share a tree id only when the same implementation made them, whatever the version string."""
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    h = hashlib.sha256()
    for name in ("__init__.py", "scan.py", "table.py", "labels.py", "adapter.py", "meta.py"):
        with open(os.path.join(here, name), "rb") as f:
            b = f.read()
        h.update(name.encode() + b"\0" + str(len(b)).encode() + b"\0" + b)
    return h.hexdigest()


IMPL = _impl_digest()
FORMAT = "publisher_structured"
RECIPE = "clml@" + ADAPTER_VERSION
# second rendition component: the publisher file the text was stripped from. Equal stripped text read from
# different markup (a quotation, a paragraph, a citation around the same words) is another form, so
# another rendition and another tree; the same file gives the same key on every run.
MARKUP = "clml-markup@" + ADAPTER_VERSION


def components(text_sha, source_sha):
    return [(text_sha, RECIPE), (source_sha, MARKUP)]
SCHEMA_VERSION = "ast/1"


def build_spec():
    """A fresh copy of the four tree-key digests (read once per process)."""
    global _SPEC
    if _SPEC is None:
        _SPEC = _build_spec()
    return dict(_SPEC)


_SPEC = None


def _build_spec():
    """The four tree-key digests of identity/1 (table 30): schema version text, adapter code
    (scanner, lookup table, adapter), rules (metadata rules, package version) and labels code."""
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    rd = lambda *n: b"".join(open(os.path.join(here, x), "rb").read() for x in n)
    return {"schema": sha(SCHEMA_VERSION.encode()), "adapter": sha(rd("adapter.py", "scan.py", "table.py")),
            "rules": sha(rd("meta.py", "__init__.py")), "labels": sha(rd("labels.py"))}
NOT_HELD = "cited instrument not in the held corpus"
NODE_EXTRA = {"P1group": "division"}
WORDS = {k for k, v in MODEL.items() if v == "words"}
CONTAINERS = {k for k, v in MODEL.items() if v == "container"}
NO_CHILDREN = {k for k, v in MODEL.items() if v in ("leaf", "opaque")}
WS = " \t\n\r\x0b\x0c"   # the blanks of bytes.strip(), so the replay and the extents agree


def sha(b):
    return hashlib.sha256(b).hexdigest()


def kind_of(els, e):
    """-> ("node", kind) | ("label", None) | ("pass", None) | ("unparsed", None). Vocabulary by namespace binding:
    an element bound to another namespace is unparsed (its text is kept), whatever its local name."""
    if e.ns not in READ_NS:
        return ("unparsed", None)
    n = e.name
    if n in ("Pnumber", "ContentsNumber", "Key"):
        return ("label", None)
    if n in ("Tabular", "TableText", "table"):
        t = e if n == "Tabular" else (els[e.parent] if e.parent >= 0 else None)
        if t is not None and t.name == "Tabular" and tabular_blocks(els, t):
            # a table whose lead-in text holds numbered units: the Tabular is a division holding those
            # units and the table proper (the table content model allows rows, notes and headings only)
            return {"Tabular": ("node", "division"), "TableText": ("pass", None),
                    "table": ("node", "table")}[n]
    if n == "ListItem" and e.parent >= 0 and els[e.parent].name == "KeyListItem":
        return ("pass", None)
    if n == "Number":
        p = els[e.parent].name if e.parent >= 0 else ""
        if p in ("SecondaryPrelims", "PrimaryPrelims", "SecondaryMetadata", "Metadata"):
            return ("node", "furniture")
        return ("label", None)
    if n in NODE:
        return ("node", NODE[n])
    if n in NODE_EXTRA:
        return ("node", NODE_EXTRA[n])
    if n in TRANSPARENT or n in INLINE:
        return ("pass", None)
    return ("unparsed", None)


NUMBERED = {"P1", "P2", "P3", "P4", "P5", "P6", "P7", "P1group", "Pblock", "PsubBlock"}


def tabular_blocks(els, t):
    """True when a TableText child of Tabular t holds numbered units (P1..P7, groups)."""
    for c in t.children:
        if els[c].name == "TableText":
            for g in els[c].children:
                if els[g].name in NUMBERED:
                    return True
    return False


def _nfc(s):
    return unicodedata.normalize("NFC", s)


def _joins_clean(a_nfc, b_raw, b_nfc):
    """True when NFC(a + b) == NFC(a) + NFC(b) is certain from the join: b starts with a starter (also after
    decomposition) that neither composes with nor reorders against the last character of NFC(a). A starter
    can compose only with the character right before it, and no mark reorders across a starter."""
    if not a_nfc or not b_raw:
        return True
    c = b_raw[0]
    if unicodedata.combining(unicodedata.normalize("NFD", c)[:1] or c) != 0:
        return False
    x = a_nfc[-1]
    return _nfc(x + c) == x + _nfc(c) and _nfc(x + b_nfc[:1]) == x + b_nfc[:1]


def build_text(data, els, texts):
    """-> (text bytes, list of stripped A byte ranges per token or None when blank).
    The text is NFC of the whole concatenation (UAX #15: concatenation is not closed under NFC), not of each
    token. Tokens are joined into groups at the joins that are not clean; inside a group a token ends at the
    first split point at or after its raw end where NFC(left) + NFC(right) == NFC(group), so a cluster composed
    across a join belongs to the earlier token. build_text.merged counts such joins."""
    ev = [(t[0], 1, j) for j, t in enumerate(texts)]
    ev += [(e.start, 0, e.i) for e in els if kind_of(els, e)[0] != "pass" or e.name in BLOCK]
    ev.sort()
    pieces, last = [], "\n"          # (token index or -1 for an inserted separator, raw text)
    for _, typ, j in ev:
        if typ == 0:
            if last not in WS:
                pieces.append((-1, "\n")); last = "\n"
            continue
        s = text_of(data, texts[j]).replace("\r\n", "\n").replace("\r", "\n")
        if not s:
            continue
        pieces.append((j, s)); last = s[-1]
    norm = [_nfc(s) for _, s in pieces]
    out, n, rng, merged = [], 0, [None] * len(texts), 0

    def place(j, s, at):
        core = s.strip(WS)
        if j >= 0 and core:
            lead = len(s[:len(s) - len(s.lstrip(WS))].encode("utf-8"))
            rng[j] = (at + lead, at + lead + len(core.encode("utf-8")))

    i = 0
    while i < len(pieces):
        k, g = i + 1, norm[i]           # g: NFC of the group so far
        while k < len(pieces) and not _joins_clean(g, pieces[k][1], norm[k]):
            k += 1
            g = _nfc("".join(s for _, s in pieces[i:k]))
        if k == i + 1:
            full = norm[i]
            place(pieces[i][0], full, n)
        else:
            raw = "".join(s for _, s in pieces[i:k])
            full = _nfc(raw)
            cuts, b, prev = [0], 0, 0
            for m in range(i, k - 1):
                b += len(pieces[m][1])
                for q in range(b, len(raw) + 1):
                    left = _nfc(raw[:q])
                    if q == len(raw) or left + _nfc(raw[q:]) == full:
                        break
                if q > b:
                    merged += 1
                prev = max(prev, len(left))
                cuts.append(prev)
            cuts.append(len(full))
            at = n
            for m in range(i, k):
                seg = full[cuts[m - i]:cuts[m - i + 1]]
                place(pieces[m][0], seg, at)
                at += len(seg.encode("utf-8"))
        out.append(full); n += len(full.encode("utf-8"))
        i = k
    build_text.merged = merged
    return "".join(out).encode("utf-8"), rng


build_text.merged = 0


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


class Spec:
    __slots__ = ("kind", "s", "e", "children", "label", "el", "reason", "ord", "edit", "lr")

    def __init__(self, kind, s, e, el=None, label=None, reason=None, edit=False):
        self.kind, self.s, self.e, self.el, self.label, self.reason = kind, s, e, el, label, reason
        self.children, self.edit, self.lr = [], edit, None


def first_label(els, e, ext):
    """The designation element of e: a Pnumber or Number child (also through transparent wrappers)."""
    for c in e.children:
        ce = els[c]
        if ce.name in LABEL and kind_of(els, ce)[0] == "label" and ext[c] is not None:
            return c
    return None


def collect(els, ext, e, out, edit=False):
    """Nodes made by the children of element e (transparent and inline elements pass theirs through)."""
    for c in e.children:
        ce = els[c]
        if ext[c] is None:
            continue
        act, kind = kind_of(els, ce)
        if act == "pass":
            collect(els, ext, ce, out, edit)
        elif act == "label":
            continue
        elif act == "unparsed":
            out.append(Spec("unparsed", ext[c][0], ext[c][1], c, reason="unmapped element " + ce.name, edit=edit))
        else:
            out.append(make(els, ext, ce, kind, edit or ce.name in EDITORIAL))
    return out


def make(els, ext, e, kind, edit=False):
    s, t = ext[e.i]
    sp = Spec(kind, s, t, e.i, edit=edit)
    lab = first_label(els, e, ext)
    if lab is not None and kind in ("division", "provision", "paragraph", "subparagraph", "point", "indent", "annex"):
        sp.label = lab
        sp.lr = ext[lab]
    if kind not in NO_CHILDREN:
        collect(els, ext, e, sp.children, edit)
    return sp


def owner_at(texts, rng, pos):
    for j, r in enumerate(rng):
        if r is not None and r[0] <= pos < r[1]:
            return texts[j][2]
    return None


def wrap(sp, A, els, texts, rng):
    """Containers hold words only through children: loose non-blank stretches become children
    (a designation or title -> heading, block text -> counted paragraph, other -> furniture).
    In a table: rows, notes and headings only; in a row: cells only."""
    for c in sp.children:
        wrap(c, A, els, texts, rng)
    # publisher-added words (explanatory notes): the own words of a numbered unit there go to editorial
    # children, so nothing in that subtree is read as enacted text; the designation stays the unit's label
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
            o = owner_at(texts, rng, a2)
            nm = els[o].name if o is not None else ""
            if sp.kind == "table":
                k = "heading" if nm in LABEL or nm == "Title" else "note"
            elif nm in LABEL or nm == "Title":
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


def count_p1(els):
    return sum(1 for e in els if e.name == "P1" and e.ns in LEG_NS)


ARTICLE_HEAD = re.compile(r"(?i)article\s+[0-9ivxlc]+[a-z]?\b")


def article_divisions(els, ext, A):
    """Cross-headings (Pblock) whose designation or title reads "Article N", outside quoted text: the articles
    of a scheduled treaty or protocol, numbered by the treaty, not P1 provisions of the instrument."""
    n = 0
    for e in els:
        if e.name != "Pblock":
            continue
        p, quoted = e.parent, False
        while p is not None and p >= 0:
            if els[p].name in ("BlockAmendment", "BlockExtract"):
                quoted = True
                break
            p = els[p].parent
        if quoted:
            continue
        for c in e.children:
            if els[c].name in ("Number", "Title") and ext[c] is not None:
                s, t = ext[c]
                if ARTICLE_HEAD.match(A[s:t].decode("utf-8", "replace").strip()):
                    n += 1
                    break
    return n


UNIT_WORD = {"art": "article", "reg": "regulation", "par": "paragraph", "sec": "section", "rule": "rule"}
DESIG = re.compile(r"(?i)^\s*(article|regulation|paragraph|section|rule)s?\s+\(?([0-9]+[a-z]*|[ivxlc]+)\b\)?")
DESIG_EL = ("Text", "Number", "Reference", "Title", "Para", "SmallCaps", "Strong", "Emphasis", "th", "td")


def designations(els, ext, A):
    """-> (numbers of the P1 provisions outside quoted text, {(word, number): construct}) where construct names the first
    element (not a P1) whose text begins with a designation such as "Article 11" or "paragraph (4)",
    with its three nearest ancestors and whether it lies in quoted text (BlockAmendment, BlockExtract);
    a quoted P1 is entered under ("*", number)."""
    p1, found = set(), {}
    for e in els:
        if ext[e.i] is None:
            continue
        if e.name != "P1" and e.name not in DESIG_EL:
            continue
        anc, p = [], e.parent
        while p is not None and p >= 0:
            anc.append(els[p].name)
            p = els[p].parent
        quoted = "BlockAmendment" in anc or "BlockExtract" in anc
        q = " (quoted text)" if quoted else ""
        if e.name == "P1":
            for c in e.children:
                if els[c].name == "Pnumber" and ext[c] is not None:
                    s, t = ext[c]
                    num = canon(A[s:t].decode("utf-8", "replace"))
                    if not quoted:
                        p1.add(num)
                    else:
                        found.setdefault(("*", num), "P1 in %s%s" % ("/".join(reversed(anc[:3])), q))
                    break
            continue
        s, t = ext[e.i]
        m = DESIG.match(A[s:min(t, s + 80)].decode("utf-8", "replace"))
        if not m:
            continue
        key = (m.group(1).lower(), m.group(2).lower())
        if key in found:
            continue
        found[key] = "%s in %s%s" % (e.name, "/".join(reversed(anc[:3])), q)
    return p1, found


def unit_basis(units, desig):
    """Legacy numbered units ('art:11') -> the file construct holding each one: 'P1' when a P1 provision
    carries that number, else the construct from designations(); None when the file shows neither."""
    p1, found = desig
    out = {}
    for u in sorted(units):
        w, _, n = u.partition(":")
        n = n.lower()
        if n in p1:
            out[u] = "P1"
        else:
            out[u] = found.get((UNIT_WORD.get(w, w), n)) or found.get(("*", n))
    return out


def parse(data):
    """-> (text bytes, root Spec, els, ext, texts, rng). Raises ScanError on malformed input."""
    els, texts = scan(data)
    A, rng = build_text(data, els, texts)
    ext = extents(els, texts, rng)
    root_el = els[0]
    # the root spans the whole text, blank lead and tail included, so the tree rebuilds every byte of it
    root = Spec("instrument", 0, len(A), 0)
    collect(els, ext, root_el, root.children)
    wrap(root, A, els, texts, rng)
    return A, root, els, ext, texts, rng


def stated(els):
    v = els[0].attrs.get("NumberOfProvisions")
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


REF_GRAMMAR = "gb-clml-ref/1"
AUTH = {"www.legislation.gov.uk", "legislation.gov.uk"}
# FLAG-60103: the publisher cites both its identifier form (/id/type/year/number) and its document form
# (/type/year/number[/version or part]); both name the same instrument. Regnal years take two segments.
ID_PATH = re.compile(r"(?:/id)?/([a-z]+)/((?:[A-Z][A-Za-z0-9]*/)?[0-9][0-9A-Za-z-]*)/([0-9][0-9A-Za-z-]*)(/.*)?")
EU_PATH = re.compile(r"/(id/)?(eur|eudn|eudr|eut|european)/.*")


def remove_dot_segments(path):
    """RFC 3986 s.5.2.4: the path a resolver dereferences once "." and ".." segments are removed."""
    inp, out = path, []
    while inp:
        if inp.startswith("../"):
            inp = inp[3:]
        elif inp.startswith("./"):
            inp = inp[2:]
        elif inp.startswith("/./"):
            inp = "/" + inp[3:]
        elif inp == "/.":
            inp = "/"
        elif inp.startswith("/../"):
            inp = "/" + inp[4:]
            if out:
                out.pop()
        elif inp == "/..":
            inp = "/"
            if out:
                out.pop()
        elif inp in (".", ".."):
            inp = ""
        else:
            j = inp.find("/", 1)
            j = len(inp) if j < 0 else j
            out.append(inp[:j])
            inp = inp[j:]
    return "".join(out)


def parse_uri(u):
    """-> ("id", instrument id, rest) | ("eu", None, None) | (None, None, None). Scheme, authority and the
    whole path are checked; a match inside another host or path is not a legislation.gov.uk address."""
    from urllib.parse import urlsplit
    try:
        p = urlsplit(u.strip())
    except ValueError:
        return (None, None, None)
    # the whole authority must be the publisher's host: no port, no userinfo (even empty), no other host;
    # p.port is never evaluated, since it raises on a malformed port
    if p.scheme not in ("http", "https") or p.netloc.lower() not in AUTH:
        return (None, None, None)
    # the target is the path after dot-segment removal, never a prefix that a ".." segment discards
    path = remove_dot_segments(p.path)
    # European instruments first: their paths also fit the general /type/year/number shape
    if EU_PATH.fullmatch(path):
        return ("eu", None, None)
    m = ID_PATH.fullmatch(path)
    if m:
        return ("id", "/".join(m.groups()[:3]), (m.group(4) or "").strip("/"))
    return (None, None, None)


def citations(els, ext):
    """Every marked reference: Citation with words, CitationSubRef carrying a URI, InternalLink with words."""
    for e in els:
        if ext[e.i] is None or e.ns not in OWN_NS:
            continue
        if e.name == "Citation" or e.name == "InternalLink" or (e.name == "CitationSubRef" and e.attrs.get("URI")):
            yield e


# FLAG-70135: the publisher's own statement of terms (site footer, read 2026-12-16 04:57Z, HTTP 200) and
# the licence it names (The National Archives, OGL v3.0, read the same minute, HTTP 200).
LICENCE = "Crown copyright; Open Government Licence v3.0 except where otherwise stated"
TERMS_CLAUSE = "\"All content is available under the Open Government Licence v3.0 except where otherwise stated.\""
TERMS = dict(address="https://www.legislation.gov.uk/help", address_basis="publisher site footer",
             read_on="2026-12-16T04:57:41Z",
             sha256="b91910c386430ca4a5190940ccfb98dd7640e8583a8a15abca3580f30cf69c26",
             licence_address="https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/",
             licence_sha256="f5b2b9f2af63647cde889fa6c3508f5705925295b74912c68caa28dd37e64aa5")
# "except where otherwise stated": a file may carry other terms, so release outside stays unknown (closed).
RIGHTS = dict(hold="yes", process_internally="yes", show_in_explorer="unknown", release_outside="unknown")


def mark_roles(nodes, A):
    """Table 2, segments: a node of the words model with words of its own around its children holds
    those own pieces as its segments, each marked lead_in (before the first child), between or
    closing (after the last child). Every own byte stays in a piece, so the node's extent is unchanged."""
    ext = {n["node_key"]: (n["segments"][0][1], n["segments"][0][2]) for n in nodes}
    kids = {}
    for n in nodes:
        if n["parent_key"] is not None:
            kids.setdefault(n["parent_key"], []).append(ext[n["node_key"]])
    for n in nodes:
        cut = sorted(kids.get(n["node_key"], ()))
        if not cut or MODEL.get(n["kind"]) != "words":
            continue
        th, s, e, _ = n["segments"][0]
        pieces, pos = [], s
        for cs, ce in cut:
            if cs > pos:
                pieces.append((pos, cs))
            pos = max(pos, ce)
        if pos < e:
            pieces.append((pos, e))
        own = b" ".join(A[a:b] for a, b in pieces).decode("utf-8", "replace").strip()
        lab = (n.get("label_raw") or "").strip()
        if lab and own.startswith(lab):   # the printed designation is not a lead-in
            own = own[len(lab):]
        if not any(c.isalnum() for c in own):
            continue
        first, last = cut[0][0], max(ce for _, ce in cut)
        n["segments"] = [[th, a, b, "lead_in" if b <= first else "closing" if a >= last else "between"]
                         for a, b in pieces]


def expression_of(rec):
    """FLAG-60102/70135: the version is named within its work ("made", "enacted" alone are shared by every
    file). A stand-in until the register of versions gives the key (schema table 17)."""
    return "x:gb/%s/%s" % (rec["id"], rec["version"])


def title_rows(add, els, ext, A, th, work, expr, rec):
    """Table 17 (expression) and table 25 (alias) from the publisher metadata: dc:title and dc:language
    directly under ukm:Metadata. The language is only what dc:language states, else "und"."""
    title = lang = None
    for e in els:
        if e.ns != DC or e.parent is None or e.parent < 0:
            continue
        p = els[e.parent]
        if p.name != "Metadata" or p.ns not in META_NS:
            continue
        if e.name == "title" and title is None and ext[e.i] is not None and ext[e.i][1] > ext[e.i][0]:
            title = ext[e.i]
        elif e.name == "language" and lang is None and ext[e.i] is not None:
            v = A[ext[e.i][0]:ext[e.i][1]].decode("utf-8").strip()
            lang = v or None
    x = dict(expression_id=expr, of=work, lang=lang or "und", as_at=None, revision=rec.get("commit"),
             history_kind="as_enacted" if rec["version"] in ("made", "enacted") else "unknown",
             authentic="unknown",
             ext={"lang_basis": "dc:language" if lang else "not_stated", "register": "pending",
                  "version": rec["version"]})
    if title:
        x["title_span"] = [th, title[0], title[1]]
    add("expression", x)
    if title:
        add("alias", dict(instrument=work, alias=A[title[0]:title[1]].decode("utf-8"), lang=lang or "und",
                          kind="short_title", evidence=[th, title[0], title[1]],
                          ext={"field": "dc:title", "expression": expr}))
    return A[title[0]:title[1]].decode("utf-8") if title else None


URI_VERSION = re.compile(r"(made|enacted|created|adopted|\d{4}-\d{2}-\d{2})")


def anchors(els, ext, root, el_node, bykey, doc_id):
    """The publisher's anchors in this file -> the node rows they mark: element id, shortId (several
    elements may share one, e.g. paragraph 11 of each Part of a Schedule) and the IdURI tail after the
    instrument. An element that makes no node of its own maps to the deepest node holding its words."""
    by_id, by_short, by_uri = {}, {}, {}
    for e in els:
        a = e.attrs
        if not (a.get("id") or a.get("shortId") or a.get("IdURI")) or e.name in ("InternalLink", "Citation",
                                                                                   "CitationSubRef"):
            continue
        n = el_node.get(e.i)
        if n is None:
            if ext[e.i] is None:
                continue
            s, t = ext[e.i]
            if t <= s:
                continue
            n = bykey[deepest(root, s, t).ord]
        if a.get("id"):
            by_id.setdefault(a["id"], n)
        if a.get("shortId"):
            lst = by_short.setdefault(a["shortId"], [])
            if n not in lst:
                lst.append(n)
        if a.get("IdURI"):
            form, tgt, rest = parse_uri(a["IdURI"])
            if form == "id" and tgt == doc_id and rest:
                by_uri.setdefault(rest, n)
    return by_id, by_short, by_uri


def anchor_ext(x, n, basis, anchor):
    """Evidence of the mapped place, kept in ext: the occurrence key is never cited downstream, the
    provision candidate is the identity registry's input."""
    x.update(anchor=anchor, anchor_basis=basis, target_node=n["node_key"])
    pc = (n.get("ext") or {}).get("provision_candidate")
    if pc:
        x["target_provision_candidate"] = pc


def nearest(cands, here, npath):
    """The one candidate that shares more ancestors with the citing node than every other candidate
    does (a paragraph of the Part the link stands in), else None."""
    hp = npath[here]
    depth = []
    for n in cands:
        cp = npath[n["node_key"]]
        k = 0
        while k < len(cp) and k < len(hp) and cp[k] == hp[k]:
            k += 1
        depth.append(k)
    best = max(depth)
    return cands[depth.index(best)] if depth.count(best) == 1 else None


def work_of(doc_id):
    return "w:gb/" + doc_id


def emit(out, rec, data, held, keys, run):
    """Append the rows of one file to out (dict table -> rows; out["_blobs"] sha -> bytes).
    rec: manifest row (id, version, sha256, original_url, holding, path, retrieved_at)."""
    A, root, els, ext, texts, rng = parse(data)
    add = lambda t, r: out.setdefault(t, []).append(r)
    blobs = out.setdefault("_blobs", {})
    h = sha(data)
    blobs[h] = data
    add("source", dict(source_sha256=h, bytes=len(data)))
    commit = rec.get("commit")
    if commit:
        aid = keys.acquisition_key(h, rec["holding"], rec["path"], "commit", commit)
    elif rec.get("retrieved_at"):
        aid = keys.acquisition_key(h, rec["holding"], rec["path"], "retrieved_at", rec["retrieved_at"])
    else:
        # no revision of the holding is known: the row is kept unkeyed so the acquisition check reports it
        aid = "acq:unkeyed:" + sha(("%s|%s|%s" % (h, rec["holding"], rec["path"])).encode())[:16]
    add("acquisition", dict(acquisition_id=aid, source_sha256=h, media_type="application/xml",
                            holding=rec["holding"], path=rec["path"], robots_state="bulk_release",
                            licence=LICENCE, terms_clause=TERMS_CLAUSE, terms_ref=dict(TERMS), rights=dict(RIGHTS),
                            authority="official_copy", retrieved_from=rec["original_url"],
                            retrieved_at=rec.get("retrieved_at"), commit=commit))
    th = sha(A)
    blobs[th] = A
    add("text", dict(text_sha256=th, acquisition=aid, source_sha256=h, extractor=PARSER,
                     offset_unit="utf8-bytes", method="markup_stripped"))
    work, expr = work_of(rec["id"]), expression_of(rec)
    comps = components(th, h)
    rend = keys.rendition_key(expr, FORMAT, comps)
    add("rendition", dict(rendition_id=rend, work=work, expression=expr, text=th, format=FORMAT,
                          components=[list(c) for c in comps], recipe=RECIPE))
    spec = build_spec()
    tid = keys.tree_key(work, expr, rend, spec)
    digests = dict(spec, text=th, parser=PARSER, implementation=IMPL)
    tree = dict(tree_id=tid, rendition=rend, work=work, root_key=None, origin="built", first_run=run,
                build_spec={"expression": expr, "digests": digests})
    ra = els[0].attrs
    tx = {k: ra[k] for k in ("RestrictExtent", "RestrictStartDate", "RestrictEndDate", "Status") if ra.get(k)}
    if tx:
        tree["ext"] = tx
    add("tree", tree)
    title = title_rows(add, els, ext, A, th, work, expr, rec)
    nodes, seen_pk, el_node, npath = [], {}, {}, {}
    stat = {"unparsed": 0, "nodes": 0, "nfc_merged_boundaries": build_text.merged}

    def walk(sp, parent, path, ordn, lpath):
        nk = keys.node_key(tid, path)
        sp.ord = nk
        n = dict(tree_id=tid, node_key=nk, parent_key=parent, ord=ordn, ord_source="file_order",
                 kind=sp.kind, segments=[[th, sp.s, sp.e, None]], basis="publisher_markup",
                 state_printed="text", quality="ok")
        lab = None
        if sp.label is not None:
            ls, le = ext[sp.label]
            lab = A[ls:le].decode("utf-8")
            n["label_raw"], n["label_source"] = lab, "text"
        elif sp.kind in ("division", "provision", "paragraph", "subparagraph", "point", "indent", "annex"):
            n["label_source"] = "counted"
        if sp.el is not None:
            n["ext"] = {"element": els[sp.el].name}
            el_node[sp.el] = n
        npath[nk] = path
        if sp.edit:
            n.setdefault("ext", {}).update(editorial_by="publisher", normative=False)
        if sp.kind == "unparsed" or sp.reason:
            n.setdefault("ext", {})["reason"] = sp.reason
            if sp.kind == "unparsed":
                n["quality"] = "parse_partial"
                stat["unparsed"] += 1
        step = (sp.kind + ":" + (canon(lab) if lab else "#%d" % ordn))
        lp = lpath + [step]
        if sp.kind in ("provision", "paragraph", "point") and not sp.edit:
            # Provision keys are minted only by the identity registry and resolver (IDENTITY.md): the
            # parser keeps its address-derived candidate in ext with an explicit pending status. A repeated
            # address in one tree marks the whole group address_collision.
            base = sha(("|".join([work] + lp)).encode())[:20]
            x = n.setdefault("ext", {})
            first = seen_pk.setdefault(base, n)
            k = seen_pk.setdefault(("n", base), 0)
            seen_pk[("n", base)] = k + 1
            x["provision_candidate"] = "uk:" + base + ("" if k == 0 else "-%d" % k)
            if first is n:
                x["identity_pending"] = "no_resolver"
            else:
                for row in (first, n):
                    row.setdefault("ext", {})["identity_pending"] = "address_collision"
        nodes.append(n)
        for i, c in enumerate(sp.children, 1):
            walk(c, nk, path + [i], i, lp)
        return nk

    tree["root_key"] = walk(root, None, [], 1, [])   # identity/1: root path empty, children by ord
    if title:
        # the title as the publisher's metadata states it (dc:title), on the instrument node itself
        nodes[0].setdefault("ext", {})["title"] = title
    mark_roles(nodes, A)
    stat["nodes"] = len(nodes)
    out.setdefault("node", []).extend(nodes)
    prov = sum(1 for n in nodes if n["kind"] == "provision")
    sc = stated(els)
    if sc is not None:
        add("stated_count", dict(tree_id=tid, kind="provision", count=sc, basis="publisher_markup"))
    stat.update(stated=sc, provisions=prov, p1=count_p1(els), article_divisions=article_divisions(els, ext, A))
    stat["_designations"] = designations(els, ext, A)
    nref = 0
    ids = {x.attrs.get("id") for x in els if x.attrs.get("id")}
    bykey = {n["node_key"]: n for n in nodes}
    by_id, by_short, by_uri = anchors(els, ext, root, el_node, bykey, rec["id"])
    for e in citations(els, ext):
        s, t = ext[e.i]
        d = deepest(root, s, t)
        r = dict(ref_id="ref:%s:%d" % (tid[-16:], nref), from_key=d.ord, span=[th, s, t], role="citation",
                 temporal_mode="unstated", basis="publisher_markup", grammar=REF_GRAMMAR, markup=e.name)
        # Publisher anchors and URI tails are evidence, not canonical provision paths.
        if e.name == "InternalLink":
            ref = e.attrs.get("Ref") or ""
            r["ref"] = ref
            x = {}
            if ref and ref in by_id:
                r.update(resolution="self", target_instrument=work)
                anchor_ext(x, by_id[ref], "id", ref)
            elif ref and ref in ids:
                r.update(resolution="self", target_instrument=work)
            elif ref and ref in by_short:
                cands = by_short[ref]
                r.update(resolution="self", target_instrument=work)
                if len(cands) == 1:
                    anchor_ext(x, cands[0], "shortId", ref)
                else:
                    # several places share the short anchor: the one in the citing node's own branch is
                    # chosen when it is the only one; otherwise every candidate is listed, none chosen
                    near = nearest(cands, d.ord, npath)
                    if near is not None:
                        anchor_ext(x, near, "shortId_nearest", ref)
                    else:
                        x.update(anchor=ref, anchor_basis="shortId_several")
                    x["anchor_candidates"] = [c["node_key"] for c in cands]
            else:
                r.update(resolution="not_found", explanation="local anchor %r not in the file" % ref)
            if x:
                r["ext"] = x
        else:
            u = e.attrs.get("URI") or ""
            r["uri"] = u
            form, tgt, rest = parse_uri(u)
            if form == "id" and tgt in held:
                r.update(resolution="resolved", target_instrument=work_of(tgt))
                if tgt == rec["id"] and rest:
                    tail = rest
                    parts = tail.split("/")
                    if parts and URI_VERSION.fullmatch(parts[-1]):
                        tail = "/".join(parts[:-1])
                    if tail in by_uri:
                        r["ext"] = {}
                        anchor_ext(r["ext"], by_uri[tail], "IdURI", tail)
            elif form == "id":
                r.update(resolution="not_held", explanation=NOT_HELD)
            elif form == "eu":
                r.update(resolution="not_held", explanation="EU instrument; not in the held UK corpus")
            elif not u:
                r.update(resolution="ambiguous", explanation="citation marked without a URI")
            else:
                r.update(resolution="ambiguous", explanation="citation URI outside the supported grammar: " + u[:200])
        add("reference", r)
        nref += 1
    stat["references"] = nref
    observed = rec.get("observed_on") or rec.get("retrieved_at") or \
        datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    ev, ve, st = meta.dates(els, h, work, observed)
    xt, st2 = meta.extent(els, ext, A, th, work)
    for t, rows in (("event", ev), ("version", ve), ("extent", xt)):
        for r in rows:
            add(t, r)
    stat.update(st, events=len(ev), versions=len(ve), extent_rows=len(xt), **st2)
    return tid, stat
