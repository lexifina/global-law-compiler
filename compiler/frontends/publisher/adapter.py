"""Publisher XML file -> AST rows (source, acquisition, text, rendition, tree, node, reference, stated_count).

Generic over the per-format profiles (profiles.py); the logic follows the UK adapter (glc-p1-uk e5f24c8
compiler/frontends/clml/adapter.py): the text is the character data in document order (markup stripped),
each piece NFC with line ends as LF and a line break before a block element; element extents are the hull of
their non-blank pieces; nodes come from the profile's lookup table and context rules."""
import hashlib, os, unicodedata
from . import ADAPTER_VERSION
from .scan import scan, text_of
from .table import MODEL
from .labels import canon, GRAMMAR
from .profiles import PROFILES


def _impl_digest():
    """sha256 over the source of every module that shapes the tree, so two builds share a tree id only when
    the same implementation made them."""
    here = os.path.dirname(os.path.abspath(__file__))
    h = hashlib.sha256()
    for name in ("__init__.py", "scan.py", "table.py", "labels.py", "profiles.py", "adapter.py"):
        with open(os.path.join(here, name), "rb") as f:
            b = f.read()
        h.update(name.encode() + b"\0" + str(len(b)).encode() + b"\0" + b)
    return h.hexdigest()


IMPL = _impl_digest()
WORDS = {k for k, v in MODEL.items() if v == "words"}
CONTAINERS = {k for k, v in MODEL.items() if v == "container"}
NO_CHILDREN = {k for k, v in MODEL.items() if v in ("leaf", "opaque")}
LABELLED = ("division", "provision", "paragraph", "subparagraph", "point", "indent", "annex")
WS = " \t\n\r\x0b\x0c"


def parser_name(P):
    return "publisher-%s-%s" % (P.name, ADAPTER_VERSION)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def foreign_scope(P, els):
    """FLAG-30118: dispatch is by expanded name. Each element's namespace URI is computed with its scoped
    bindings (prefixes, default namespace and xmlns="" resets). An element outside the profile's native
    vocabulary, and everything below it, is renamed "{uri}local" so that no table or context rule gives it a
    native role: it becomes an opaque unparsed node (bytes kept). A document whose root has no namespace is
    the format's no-namespace edition: there "" is native too (legacy profiles). -> {element index: uri}."""
    if not P.NS or not els:
        return {}
    scope, out = [None] * len(els), {}
    native = set(P.NS)
    for e in els:
        sc = scope[e.parent] if e.parent >= 0 else {"": ""}
        if b"xmlns" in (e.raw or b""):
            sc = dict(sc)
            for k, v in e.attrs.items():
                if k == "xmlns":
                    sc[""] = v
                elif k.startswith("xmlns:"):
                    sc[k[6:]] = v
        scope[e.i] = sc
        pre = e.qname.split(":")[0] if ":" in e.qname else ""
        uri = sc.get(pre)
        if e.parent < 0 and uri == "":
            native.add("")
        up = e.parent >= 0 and e.parent in out
        if up or uri not in native:
            u = out[e.parent] if up else ("unbound:" + pre if uri is None else uri)
            out[e.i] = u
            e.name = "{%s}%s" % (u, e.qname.split(":")[-1])
    return out


class Ctx:
    """What a context rule may read: the profile, the elements, and an element's text once extents exist."""
    def __init__(self, P, data, els):
        self.P, self.data, self.els, self.A, self.ext = P, data, els, None, None
        self.foreign = foreign_scope(P, els)


    def own_text(self, i):
        if self.ext is None:   # before the text is built
            return None
        r = self.ext[i]
        return None if r is None else self.A[r[0]:r[1]].decode("utf-8")


def kind_of(cx, e):
    """-> ("node", kind) | ("label", None) | ("pass", None) | ("unparsed", None)."""
    P, n = cx.P, e.name
    if P.kind_rule is not None:
        r = P.kind_rule(cx.els, e, cx)
        if r is not None:
            return r
    if n in P.LABEL:
        return ("label", None)
    if n in P.NODE:
        return ("node", P.NODE[n])
    if n in P.TRANSPARENT or n in P.INLINE:
        return ("pass", None)
    return ("unparsed", None)


def build_text(cx, texts, starts):
    """-> (text bytes, stripped byte range per token or None when blank). starts: element starts that get a
    line break before them (non-pass elements and block elements, decided on element names only)."""
    data = cx.data
    ev = [(t[0], 1, j) for j, t in enumerate(texts)] + [(s, 0, -1) for s in starts]
    ev.sort()
    out, n, last, rng = [], 0, "\n", [None] * len(texts)
    for _, typ, j in ev:
        if typ == 0:
            if last not in WS:
                out.append("\n"); n += 1; last = "\n"
            continue
        s = unicodedata.normalize("NFC", text_of(data, texts[j]).replace("\r\n", "\n").replace("\r", "\n"))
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


def first_label(cx, e, ext):
    """The designation element of e: a LABEL child, also inside a transparent wrapper (GII metadaten)."""
    P, els = cx.P, cx.els
    for c in e.children:
        ce = els[c]
        if ce.name in P.LABEL and ext[c] is not None:
            return c
        if ce.name in P.TRANSPARENT and kind_of(cx, ce)[0] == "pass" and ce.name not in P.BLOCK:
            r = first_label(cx, ce, ext)
            if r is not None:
                return r
    return None


def collect(cx, ext, e, out, edit=False):
    """Nodes made by the children of element e (transparent and inline elements pass theirs through)."""
    els = cx.els
    for c in e.children:
        ce = els[c]
        if ext[c] is None:
            continue
        act, kind = kind_of(cx, ce)
        if act == "pass":
            collect(cx, ext, ce, out, edit)
        elif act == "label":
            continue
        elif act == "unparsed":
            why = ("foreign namespace " if c in cx.foreign else "unmapped element ") + ce.name
            out.append(Spec("unparsed", ext[c][0], ext[c][1], c, reason=why, edit=edit))
        else:
            ed = edit or ce.name in cx.P.EDITORIAL or kind == "editorial"
            if (not ed and kind in LIFT_FROM) or (ed and kind in ("editorial", "note") and cx.P.ANCHOR):
                lifted = split_leaf(cx, ext, ce, kind, ed)
                if lifted is not None:
                    out.extend(lifted)
                    continue
            out.append(make(cx, ext, ce, kind, ed))
    return out


LIFT_FROM = ("heading", "enacting_words", "signature", "furniture", "party")


def _targets(cx):
    """Ids named by a note call (profile ANCHOR attribute) in this file."""
    if getattr(cx, "_tg", None) is None:
        tg = set()
        for x in cx.els:
            a = cx.P.ANCHOR.get(x.name)
            if a and x.attrs.get(a) and not x.attrs.get(cx.P.REF.get(x.name, "") or "\0"):
                tg.add(x.attrs[a])
        cx._tg = tg
    return cx._tg


def _editorial_inside(cx, ext, e, acc, only_targets):
    """Top-most publisher-note elements (profile EDITORIAL) with text below element e; inside an editorial
    leaf only notes that a note call names (the leaf is publisher text already)."""
    for c in e.children:
        ce = cx.els[c]
        if ext[c] is None:
            continue
        if ce.name in cx.P.EDITORIAL and (not only_targets or ce.attrs.get("id") in _targets(cx)):
            acc.append(c)
        else:
            _editorial_inside(cx, ext, ce, acc, only_targets)
    return acc


def _trim(A, a, b):
    while a < b and A[a:a + 1] in (b" ", b"\t", b"\n", b"\r", b"\x0b", b"\x0c"):
        a += 1
    while b > a and A[b - 1:b] in (b" ", b"\t", b"\n", b"\r", b"\x0b", b"\x0c"):
        b -= 1
    return a, b


def split_leaf(cx, ext, e, kind, edit=False):
    """A leaf (a heading, say) holding a publisher note: the note is not part of the leaf's words. The note
    becomes an editorial sibling in the same container and the leaf keeps the stretches around it, so
    spans stay disjoint and the note can be the target of a note call (FLAG-10219). None: nothing to lift."""
    notes = _editorial_inside(cx, ext, e, [], edit)
    if not notes:
        return None
    A = cx.A
    s, t = ext[e.i]
    pieces, pos = [], s
    spans = sorted((ext[n][0], ext[n][1], n) for n in notes)
    for a, b, n in spans:
        if a > pos:
            pieces.append(("leaf", pos, a, None))
        pieces.append(("note", a, b, n))
        pos = max(pos, b)
    if pos < t:
        pieces.append(("leaf", pos, t, None))
    out, first = [], True
    for what, a, b, n in pieces:
        if what == "note":
            out.append(make(cx, ext, cx.els[n], "editorial", True))
            continue
        a, b = _trim(A, a, b)
        if b <= a:
            continue
        sp = Spec(kind, a, b, e.i if first else None, edit=edit)
        if not first:
            sp.reason = "%s continued after a publisher note" % kind
        first = False
        out.append(sp)
    if first:       # the leaf held nothing but notes: keep its element on the first note
        out[0].reason = out[0].reason or "%s held only a publisher note" % kind
    return out


def make(cx, ext, e, kind, edit=False):
    s, t = ext[e.i]
    sp = Spec(kind, s, t, e.i, edit=edit)
    lab = first_label(cx, e, ext)
    if lab is not None and kind in LABELLED:
        sp.label = lab
        sp.lr = ext[lab]
    if kind not in NO_CHILDREN:
        collect(cx, ext, e, sp.children, edit)
    return sp


def owner_at(texts, rng, pos):
    for j, r in enumerate(rng):
        if r is not None and r[0] <= pos < r[1]:
            return texts[j][2]
    return None


def wrap(cx, sp, A, texts, rng):
    """Containers hold words only through children: loose non-blank stretches become children
    (a designation or title -> heading, block text -> paragraph, other -> furniture).
    In a table: rows, notes and headings only; in a row: cells only."""
    P, els = cx.P, cx.els
    for c in sp.children:
        wrap(cx, c, A, texts, rng)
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
        # a gap may hold several owners (designation, then title): split it at each owner change
        for a2, b2, nm in _pieces(cx, a, b):
            if sp.kind == "row":
                k = "cell"
            elif words_ed:
                k = "editorial"
            elif sp.kind == "table":
                k = "heading" if nm in P.HEADING else "note"
            elif nm in P.HEADING:
                k = "heading"
            elif nm in P.BLOCK or nm in P.INLINE:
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


def _role_el(els, i, P):
    """The nearest element at or above i that has a role (heading, label or block), else i itself."""
    j = i
    while j is not None and j >= 0:
        n = els[j].name
        if n in P.HEADING or n in P.LABEL or n in P.BLOCK:
            return j
        j = els[j].parent
    return i


def _pieces(cx, a, b):
    """Non-blank stretches of A[a:b], one per role element (a designation, a title, each block)
    -> (s, e, element name). Tokens never straddle a gap: gaps lie between hulls of tokens."""
    import bisect
    toks, starts = cx.toks, cx.tstarts
    out = []
    for k in range(bisect.bisect_left(starts, a), len(toks)):
        s, e, o = toks[k]
        if s >= b:
            break
        if e > b:
            continue
        r = _role_el(cx.els, o, cx.P)
        if out and out[-1][3] == r:
            out[-1][1] = e
        else:
            out.append([s, e, cx.els[r].name if r is not None and r >= 0 else "", r])
    return [(s, e, nm) for s, e, nm, _ in out]


def deepest(sp, s, e):
    for c in sp.children:
        if c.s <= s and e <= c.e:
            return deepest(c, s, e)
    return sp


def parse(P, data):
    """-> (text bytes, root Spec, ctx, texts, rng). Raises ScanError on malformed input."""
    import bisect
    els, texts = scan(data)
    cx = Ctx(P, data, els)
    starts = [e.start for e in els if kind_of(cx, e)[0] != "pass" or e.name in P.BLOCK]
    A, rng = build_text(cx, texts, starts)
    ext = extents(els, texts, rng)
    cx.A, cx.ext = A, ext
    cx.toks = sorted((r[0], r[1], texts[j][2]) for j, r in enumerate(rng) if r is not None)
    cx.tstarts = [t[0] for t in cx.toks]
    # the instrument spans all of A, edge whitespace included, so the tree replays A exactly;
    # children keep their own (trimmed) extents
    root = Spec("instrument", 0, len(A), 0)
    collect(cx, ext, els[0], root.children)
    if P.restructure is not None:
        P.restructure(root, els, cx)
    wrap(cx, root, A, texts, rng)
    return A, root, cx, texts, rng



WORDS = {"provision", "paragraph", "subparagraph", "point", "indent", "recital", "cell"}


def mark_roles(nodes, A):
    """Table 2, segments: a node of the words model with words of its own around its children holds
    those own pieces as its segments, each marked lead_in (before the first child), between or
    closing (after the last child). Every own byte stays in a piece, so the extent is unchanged."""
    ext = {}
    for n in nodes:
        sg = n["segments"][0]
        if isinstance(sg[1], int) and isinstance(sg[2], int):
            ext[n["node_key"]] = (sg[1], sg[2])
    kids = {}
    for n in nodes:
        if n["parent_key"] is not None and n["node_key"] in ext:
            kids.setdefault(n["parent_key"], []).append(ext[n["node_key"]])
    for n in nodes:
        cut = sorted(kids.get(n["node_key"], ()))
        if not cut or n["kind"] not in WORDS or n["node_key"] not in ext:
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

def identifier_lookup(rows, value):
    """All identifier rows carrying value (FLAG-30119): one row is unique; several need disambiguation."""
    return [r for r in rows if r["identifier"] == value]


def emit(out, rec, data, P, held, keys, run):
    """Append the rows of one file to out (dict table -> rows; out["_blobs"] sha -> bytes).
    rec: dict(id, work, expression, original_url, holding, path, licence, retrieved_at, stated, ref_fn)."""
    A, root, cx, texts, rng = parse(P, data)
    els, ext = cx.els, cx.ext
    parser = parser_name(P)
    add = lambda t, r: out.setdefault(t, []).append(r)
    blobs = out.setdefault("_blobs", {})
    h = sha(data)
    blobs[h] = data
    add("source", dict(source_sha256=h, bytes=len(data)))
    # Table 31: acquisition_id = hash of source_sha256, holding, path and the commit, release or
    # retrieval time (byte identity is not acquisition identity: equal files at two paths are two rows).
    # identity core: revision kind "commit" (a git-held corpus) or "release" (the manifest file's hash).
    aid = keys.acquisition_id(h, rec["holding"], rec["path"], rec.get("revision"), rec.get("release"))
    add("acquisition", dict(acquisition_id=aid, source_sha256=h, media_type="application/xml",
                            holding=rec["holding"], path=rec["path"], robots_state="bulk_release",
                            licence=rec.get("licence") or P.licence, authority="official_copy",
                            retrieved_from=rec["original_url"], retrieved_at=rec.get("retrieved_at"),
                            commit=rec.get("revision"),
                            release=None if rec.get("revision") else rec.get("release"),
                            # FLAG-70129: rights and retrieval basis of this origin (sources.RIGHTS)
                            rights=rec.get("rights") or "unknown",
                            rights_basis=rec.get("rights_basis") or "not_recorded",
                            terms_clause=rec.get("terms_clause") or "not_recorded",
                            observed_on=rec.get("observed_on"), licence_file=rec.get("licence_file"),
                            retrieval_basis=rec.get("retrieval_basis") or "not_recorded"))
    th = sha(A)
    blobs[th] = A
    add("text", dict(text_sha256=th, acquisition=aid, source_sha256=h, extractor=parser,
                     offset_unit="utf8-bytes", method="markup_stripped"))
    # FLAG-70166: equal bytes at two paths (two works, or one work filed twice) are two origins, so the
    # provisional expression name carries the holding path (date first, so ordering by date still holds)
    # and the rendition and the tree name their own acquisition. Gap (marked): provisional name, not a
    # registry-minted expression key (as pl_prov on main).
    work = rec["work"]
    expr = keys.expression(rec["expression"]) + "#" + rec["path"]
    rend = keys.rendition_id(expr, th, parser, work)   # FLAG-10223: work-scoped
    add("rendition", dict(rendition_id=rend, work=work, expression=expr, text=th, format=keys.FMT,
                          components=[th], recipe=keys.recipe(parser), acquisition=aid))
    digests = keys.build_spec_digests(IMPL, parser, GRAMMAR)
    tid = keys.tree_id(work, expr, rend, digests)
    tree = dict(tree_id=tid, work=work, acquisition=aid, rendition=rend, root_key=None, origin="built", first_run=run,
                build_spec={"expression": expr, "digests": digests, "label_grammar": GRAMMAR})
    add("tree", tree)
    nodes, seen_pk = [], {}
    stat = {"unparsed": 0}
    cc = P.cc

    def walk(sp, parent, path, ordn, lpath, quoted):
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
        elif sp.kind in LABELLED:
            n["label_source"] = "counted"
        if sp.el is not None:
            n["ext"] = {"element": els[sp.el].name}
        if sp.edit:
            n.setdefault("ext", {}).update(editorial_by="publisher", normative=False)
        if sp.kind == "unparsed" or sp.reason:
            n.setdefault("ext", {})["reason"] = sp.reason
            if sp.kind == "unparsed":
                n["quality"] = "parse_partial"
                stat["unparsed"] += 1
        q = quoted or sp.kind == "quote"
        if q and sp.kind != "quote":
            n.setdefault("ext", {})["quoted"] = True
        step = sp.kind + ":" + (canon(lab) if lab else "#%d" % ordn)
        lp = lpath + [step]
        if sp.kind in ("provision", "paragraph", "point") and not sp.edit and not q:
            base = sha(("|".join([work] + lp)).encode())[:20]
            # Provision keys are minted only by the store's resolver (IDENTITY.md, KEYS_PIN keys/1): the
            # parser keeps an address-derived candidate in ext with an explicit pending status (FLAG-70128).
            x = n.setdefault("ext", {})
            x["provision_candidate"] = "p:%s-%s" % (cc, base)
            x["identity_pending"] = "resolver_not_run"
            first = seen_pk.setdefault(base, n)
            if first is not n:
                first["ext"]["identity_pending"] = x["identity_pending"] = "address_collision"
        nodes.append(n)
        for i, c in enumerate(sp.children, 1):
            walk(c, nk, path + [i], i, lp, q)
        return nk

    import sys
    sys.setrecursionlimit(max(sys.getrecursionlimit(), 20000))
    tree["root_key"] = walk(root, None, [1], 1, [], False)
    mark_roles(nodes, A)
    out.setdefault("node", []).extend(nodes)
    prov = sum(1 for n in nodes if n["kind"] == "provision")
    sc = rec.get("stated")
    if sc is not None:
        add("stated_count", dict(tree_id=tid, kind="provision", count=sc, basis="publisher_markup"))
    stat.update(nodes=len(nodes), stated=sc, provisions=prov)
    nref = 0
    idmap = None
    if P.ref_target is not None:      # internal "#id" addresses name a metadata entry of the same file
        idmap = {}
        for e in els:
            if b"id=" in (e.raw or b""):
                a = e.attrs
                k = a.get("eId") or a.get("id")
                if k and k not in idmap:
                    idmap[k] = (e.name, a.get("href", ""))
    el_node = {}                      # element index -> node key of the node it made
    def _index(sp):
        if sp.el is not None:
            el_node.setdefault(sp.el, sp.ord)
        for c in sp.children:
            _index(c)
    _index(root)
    # FLAG-30119: a publisher identifier need not select one occurrence (USLM repeats absolute paths).
    # Every occurrence is kept as a row; a value seen more than once needs independent disambiguation
    # before any citation uses it (no first hit, no leaf fallback). Never a provision or node key.
    ia = getattr(P, "IDENT", None)
    if ia:
        occ = {}
        for e in els:
            if e.name.startswith("{"):          # foreign element (FLAG-30118): no native role
                continue
            v = e.attrs.get(ia) if ia.encode() in (e.raw or b"") else None
            if v:
                occ.setdefault(v, []).append(e)
        if occ:
            byk = {n["node_key"]: n for n in nodes}
            amb = 0
            for v, es in occ.items():
                k = len(es)
                amb += k > 1
                for e in es:
                    nk = el_node.get(e.i)
                    n = byk.get(nk)
                    if n is not None:
                        x = n.setdefault("ext", {})
                        x["official_identifier"] = v
                        if k > 1:
                            x["identifier_ambiguous"] = k
                    sg = ext[e.i]
                    add("identifier", dict(tree_id=tid, work=work, expression=expr, identifier=v,
                                           element=e.name, kind=n["kind"] if n is not None else None,
                                           node_key=nk, span=[th, sg[0], sg[1]] if sg else None,
                                           source=[e.start, e.end], occurrences=k,
                                           status="unique" if k == 1 else "needs_disambiguation"))
            stat["identifiers"] = sum(len(es) for es in occ.values())
            if amb:
                stat["identifiers_ambiguous"] = amb
    id_el = None
    nanc = 0
    for e in els:
        attr = P.REF.get(e.name)
        if attr is None or ext[e.i] is None:
            continue
        u = e.attrs.get(attr) or e.attrs.get("xlink:" + attr) or ""
        aat = P.ANCHOR.get(e.name)
        if not u and aat and e.attrs.get(aat):
            # a note call (footnote mark): table 23 anchor, never a citation row
            if id_el is None:
                id_el = {}
                for x in els:
                    if b"id=" in (x.raw or b""):
                        k = x.attrs.get("id")
                        if k and k not in id_el:
                            id_el[k] = x.i
            s, t = ext[e.i]
            nk = el_node.get(id_el.get(e.attrs[aat]))
            if nk is None:
                stat["anchor_unresolved"] = stat.get("anchor_unresolved", 0) + 1
                # residuals by the kind of the node holding the call (FLAG-10219)
                hk = deepest(root, s, t).kind
                j = e.parent
                while j is not None and j >= 0:
                    if els[j].name in P.LABEL:
                        hk = "label"
                        break
                    j = els[j].parent
                by = stat.setdefault("anchor_unresolved_by", {})
                by[hk] = by.get(hk, 0) + 1
                continue
            add("anchor", dict(tree_id=tid, note=nk, host=deepest(root, s, t).ord, span=[th, s, t],
                               mark_raw=A[s:t].decode("utf-8"), basis="publisher_markup", markup=e.name))
            nanc += 1
            continue
        if not u and e.name in P.NODE:   # a node element with no address is no citation
            continue
        target = u
        if idmap is not None:
            target = P.ref_target(idmap, e, u)
            if target is None:        # names a person, role or body (as published), not an instrument
                continue
        s, t = ext[e.i]
        d = deepest(root, s, t)
        r = dict(ref_id="ref:%s:%d" % (tid[-16:], nref), from_key=d.ord, span=[th, s, t], role="citation",
                 temporal_mode="unstated", basis="publisher_markup", grammar=P.ref_grammar, markup=e.name,
                 uri=u[:2000])
        r.update(rec["ref_fn"](target, held))
        if target != u:
            r["target_address"] = target[:2000]
        add("reference", r)
        nref += 1
    stat["references"] = nref
    if nanc:
        stat["anchors"] = nanc
    return tid, stat
