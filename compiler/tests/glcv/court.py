"""Court-specific checks for decision trees (tables 5, 14, 15, 16, 21, 26)."""
import re
import unicodedata
from collections import defaultdict
from .checks import Result, _empty, bare, _boundary

def _desc(ix, root):
    out, stack = [], [root]
    while stack:
        n = stack.pop()
        out.append(n)
        stack.extend(ix.children.get(n.get("node_key"), []))
    return out

def _root_of_tree(ix, tid):
    t = ix.trees.get(tid)
    return ix.by_key.get(t.get("root_key")) if t else None

def k02_operative(ix):
    """At most one operative_part per decision (separate opinions aside); it lies under the decision
    root or its reasoning, never inside an opinion of another author."""
    bad, rows = [], ix.b.rows("decision")
    for d in rows:
        r = _root_of_tree(ix, d.get("tree_id"))
        if r is None:
            continue
        ops = [n for n in _desc(ix, r) if n.get("kind") == "operative_part"]
        top = [n for n in ops if not _under(ix, n, "opinion")]
        if len(top) > 1:
            bad.append((d.get("decision_id"), "operative_part", len(top)))
    return Result("K02_operative", len(rows) - len(bad), len(rows), bad)

def _under(ix, n, kind):
    cur = ix.by_key.get(n.get("parent_key")) if n.get("parent_key") else None
    while cur is not None:
        if cur.get("kind") == kind:
            return True
        cur = ix.by_key.get(cur.get("parent_key")) if cur.get("parent_key") else None
    return False

OPINION_TYPES = {"majority", "plurality", "concurrence", "dissent", "partial_dissent", "per_curiam",
                 "unspecified"}
OPINION_RAW = ("type_raw", "author_raw", "joined_raw", "joined_scope_raw")
PARTY_ROLES = {"applicant", "respondent", "appellant", "claimant", "defendant", "state", "intervener", "other"}

def _ancestor(ix, n, kind):
    cur = ix.by_key.get(n.get("parent_key")) if n.get("parent_key") else None
    while cur is not None and cur.get("kind") != kind:
        cur = ix.by_key.get(cur.get("parent_key")) if cur.get("parent_key") else None
    return cur

def _raw_evidence(ix, row, fields, n, bad, key, also=None):
    """Every optional raw field that is present is a strict span inside the node it describes (or,
    for a party's role, inside the header that holds the party)."""
    from .checks import _span3
    within = list(ix.extent(n)) + (list(ix.extent(also)) if also is not None else [])
    for f in fields:
        if f in row and row[f] is not None:
            why = _span3(ix, row[f], within=within)
            if why:
                bad.append((key, f + ": " + why))
            elif f == "role_raw":
                t, start, end = row[f]
                raw = ix.text_bytes(t)
                if _cuts_role_word(raw, start) or _cuts_role_word(raw, end):
                    bad.append((key, "role_raw cuts a Latin word"))

def _cuts_role_word(raw, edge):
    """A UTF-8 byte boundary can still bisect a printed label. Limit this
    necessary (not sufficient) check to Latin letters; adjacent letters in
    scripts without interword spaces need not belong to the same word."""
    if not 0 < edge < len(raw):
        return False
    a, b = edge - 1, edge + 1
    while a > 0 and edge - a < 4 and not _boundary(raw, a):
        a -= 1
    while b < len(raw) and b - edge < 4 and not _boundary(raw, b):
        b += 1
    left, right = _strict(raw, a, edge), _strict(raw, edge, b)
    if not left or not right:
        return False
    def latin(c):
        return c.isalpha() and unicodedata.name(c, "").startswith("LATIN ")
    return ((latin(left) and (latin(right) or unicodedata.combining(right)))
            or (unicodedata.combining(left) and latin(right)))

def k04_opinions(ix):
    """Exactly one opinion row per opinion node and one opinion node per row (both directions);
    opinion_type in the closed list; type_raw, author_raw and joined_raw, when given, are strict
    UTF-8 spans inside that opinion's own node."""
    bad, rows = [], ix.b.rows("opinion")
    onodes = {n.get("node_key") for n in ix.nodes if n.get("kind") == "opinion"}
    per = defaultdict(int)
    for o in rows:
        per[o.get("node")] += 1
    for k, c in per.items():
        if c > 1:
            bad.append((k, "%d opinion rows for one opinion node" % c))
    for o in rows:
        n = ix.by_key.get(o.get("node"))
        if n is None or n.get("kind") != "opinion":
            bad.append((o.get("node"), "opinion row without opinion node")); continue
        if o.get("opinion_type") not in OPINION_TYPES:
            bad.append((o.get("node"), "opinion_type not in the list"))
        _raw_evidence(ix, o, OPINION_RAW, n, bad, o.get("node"))
    for k in onodes - set(per):
        bad.append((k, "opinion node without opinion row"))
    den = len(rows) + len(onodes - set(per))
    return Result("K04_opinions", max(den - len(bad), 0), den, bad, ok=not bad)

def k01_decision_rows(ix):
    """decision_id = <court_id>/<key>; exactly one decision row per decision tree and exactly one
    decision tree per row (both directions); tree root kind decision; held_form full_text has a body
    (facts, reasoning, operative_part or paragraphs); metadata_only has no body nodes."""
    bad, rows = [], ix.b.rows("decision")
    per_tree = defaultdict(list)
    for d in rows:
        per_tree[d.get("tree_id")].append(d)
    dec_trees = [tid for tid in ix.trees if (_root_of_tree(ix, tid) or {}).get("kind") == "decision"]
    for tid in dec_trees:
        if len(per_tree.get(tid, [])) != 1:
            bad.append((tid, "decision tree with %d decision rows" % len(per_tree.get(tid, []))))
    ids = defaultdict(int)
    for d in rows:
        ids[d.get("decision_id")] += 1
    for d in rows:
        did, cid = d.get("decision_id") or "", d.get("court_id") or ""
        if ids[did] > 1:
            bad.append((did, "decision_id repeated")); continue
        if not cid or not did.startswith(cid + "/") or len(did) == len(cid) + 1:
            bad.append((did, "decision_id not court_id/key")); continue
        r = _root_of_tree(ix, d.get("tree_id"))
        if r is None or r.get("kind") != "decision":
            bad.append((did, "tree root not a decision")); continue
        body = [n for n in _desc(ix, r) if n.get("kind") in ("facts", "reasoning", "operative_part", "paragraph")]
        if d.get("held_form") == "full_text" and not body:
            bad.append((did, "full_text without body"))
        if d.get("held_form") == "metadata_only" and body:
            bad.append((did, "metadata_only with body"))
    den = len(rows) + len([t for t in dec_trees if not per_tree.get(t)])
    return Result("K01_decision", max(den - len(bad), 0), den, bad, ok=not bad)
def _strict(raw, s, e):
    """Bytes [s:e) decoded strictly: both ends on UTF-8 boundaries, nonempty, no substitution."""
    if raw is None or not (isinstance(s, int) and isinstance(e, int)) or not 0 <= s < e <= len(raw):
        return None
    if not (_boundary(raw, s) and _boundary(raw, e)):
        return None
    try:
        return raw[s:e].decode("utf-8", "strict")
    except UnicodeDecodeError:
        return None

def _docket_text(ix, sp):
    if isinstance(sp, (list, tuple)) and len(sp) == 3 and isinstance(sp[1], int) and isinstance(sp[2], int):
        raw = ix.text_bytes(sp[0]) or b""
        try:
            return raw[sp[1]:sp[2]].decode("utf-8", "strict")
        except UnicodeDecodeError:
            return None
    return None

def _party_docket(ix, p, n):
    """party.docket names a docket row (table 21) of the decision whose tree holds the party: matched
    by the docket row's id, its number_norm or its printed number_raw text."""
    v = p.get("docket")
    if not isinstance(v, str) or not v.strip():
        return "docket not a string"
    tid = n.get("tree_id")
    own = {d.get("decision_id") for d in ix.b.rows("decision") if d.get("tree_id") == tid}
    own.discard(None)
    foreign = False
    for k in ix.b.rows("docket"):
        names = {k.get("docket_id"), k.get("id"), k.get("number_norm"), _docket_text(ix, k.get("number_raw"))}
        if v not in names:
            continue
        if k.get("decision") in own:
            return None          # a row of the owning decision wins, whatever the row order
        foreign = True
    return "docket belongs to another decision" if foreign else "docket names no docket row"

DOCKET_ROLES = {"lead", "joined"}

def k07_dockets(ix):
    """Table 21: every docket row names a held decision, has role lead or joined, and its number_raw
    is a nonempty strict UTF-8 span inside the owning decision's own tree (never another decision's
    text, even when the printed bytes are the same). number_norm is conditional and is not evidence."""
    bad, rows = [], ix.b.rows("docket")
    dec = {d.get("decision_id"): d for d in ix.b.rows("decision")}
    for i, k in enumerate(rows):
        key = "%s#%d" % (k.get("decision"), i)
        d = dec.get(k.get("decision"))
        if d is None:
            bad.append((key, "docket of no held decision")); continue
        if k.get("role") not in DOCKET_ROLES:
            bad.append((key, "role not lead or joined")); continue
        sp = k.get("number_raw")
        if not (isinstance(sp, (list, tuple)) and len(sp) == 3 and all(type(x) is int for x in sp[1:])):
            bad.append((key, "number_raw not a span")); continue
        if _strict(ix.text_bytes(sp[0]), sp[1], sp[2]) is None:
            bad.append((key, "number_raw empty, out of bounds or not whole UTF-8")); continue
        r = _root_of_tree(ix, d.get("tree_id"))
        if r is None or not any(t == sp[0] and isinstance(a, int) and isinstance(b, int) and a <= sp[1] < sp[2] <= b
                                for n in _desc(ix, r) for t, a, b in ix.extent(n)):
            bad.append((key, "number_raw outside the owning decision's text"))
    return Result("K07_dockets", len(rows) - len(bad), len(rows), bad)

def _overlap(a, b):
    return (isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)) and len(a) >= 3 and len(b) >= 3
            and a[0] == b[0] and isinstance(a[1], int) and isinstance(a[2], int)
            and isinstance(b[1], int) and isinstance(b[2], int) and a[1] < b[2] and b[1] < a[2])

def _role_owner(ix, rows, bad):
    """A party's role_raw belongs to that party: it never overlaps a name_span (its own or another
    party's) and never lies inside another party's node. A shared heading in the header, outside
    every party node, stays allowed."""
    for p in rows:
        rr = p.get("role_raw")
        if _empty(rr) or not isinstance(rr, (list, tuple)) or len(rr) < 3:
            continue
        for q in rows:
            if _overlap(rr, q.get("name_span")):
                bad.append((p.get("node"), "role_raw overlaps a party name" if q is p
                            else "role_raw overlaps another party's name")); break
        else:
            for q in rows:
                if q is p or q.get("node") == p.get("node"):
                    continue
                m = ix.by_key.get(q.get("node"))
                if m is not None and any(_overlap(rr, (t, s, e)) for t, s, e in ix.extent(m)):
                    bad.append((p.get("node"), "role_raw inside another party's node")); break

def k03_parties(ix):
    """Parties as published: every party row names a party node under the header; name_span lies in
    the node, ends on UTF-8 boundaries and decodes strictly (never with replacement characters); its
    words are exactly the published ones (name_raw, when given, equals them: never enriched,
    normalised or linked); no linking fields."""
    bad, rows = [], ix.b.rows("party")
    pnodes = {n.get("node_key") for n in ix.nodes if n.get("kind") == "party"}
    named = set()
    per = defaultdict(int)
    for p in rows:
        per[p.get("node")] += 1
    for k, c in per.items():
        if c > 1:
            bad.append((k, "%d party rows for one party node" % c))
    for p in rows:
        n = ix.by_key.get(p.get("node"))
        named.add(p.get("node"))
        if n is None or n.get("kind") != "party":
            bad.append((p.get("node"), "not a party node")); continue
        if not _under(ix, n, "header"):
            bad.append((p.get("node"), "party outside the header"))
        sp = list(p.get("name_span") or []) + [None] * 3
        if not any(t == sp[0] and isinstance(sp[1], int) and isinstance(sp[2], int) and s <= sp[1] < sp[2] <= e
                   for t, s, e in ix.extent(n)):
            bad.append((p.get("node"), "name_span outside the party node")); continue
        got = _strict(ix.text_bytes(sp[0]), sp[1], sp[2])
        if got is None or not got.strip():
            bad.append((p.get("node"), "name_span not a whole UTF-8 run")); continue
        if "name_raw" in p and p["name_raw"] != got:
            bad.append((p.get("node"), "name differs from the published bytes"))
        if any(f in p for f in ("person_id", "entity_id", "linked_to", "name_normalised", "wikidata")):
            bad.append((p.get("node"), "party enriched or linked"))
        if p.get("role") is not None and p.get("role") not in PARTY_ROLES:
            bad.append((p.get("node"), "role not in the list"))
        if p.get("role") is not None and _empty(p.get("role_raw")):
            bad.append((p.get("node"), "role without role_raw evidence"))
        if not _empty(p.get("docket")):
            why = _party_docket(ix, p, n)
            if why:
                bad.append((p.get("node"), why))
        _raw_evidence(ix, p, ("role_raw",), n, bad, p.get("node"), also=_ancestor(ix, n, "header"))
    _role_owner(ix, rows, bad)
    for k in pnodes - named:
        bad.append((k, "party node without party row"))
    den = len(rows) + len(pnodes - named)
    return Result("K03_parties", max(den - len(bad), 0), den, bad, ok=not bad)
def _tree_bytes(ix, tid):
    """The decision text bytes and the held source bytes (markup) its tree was built from."""
    t = ix.trees.get(tid) or {}
    rend = {r.get("rendition_id"): r for r in ix.b.rows("rendition")}.get(t.get("rendition")) or {}
    th = rend.get("text")
    trow = ix.texts.get(th) or {}
    return ix.text_bytes(bare(th) if th else None) or b"", ix.b.blobs.get(bare(trow.get("source_sha256") or "")) or b""

_IDCH = re.compile(rb"[A-Za-z0-9:]")

def _whole(hay, val, regions=None):
    """val occurs in hay as a whole token (not a prefix or part of a longer id), inside regions if given."""
    v, i = val.encode(), 0
    while True:
        i = hay.find(v, i)
        if i < 0:
            return False
        j = i + len(v)
        pre = hay[i - 1:i] if i else b""
        post, post2 = hay[j:j + 1], hay[j + 1:j + 2]
        ok = not (pre and (_IDCH.match(pre) or pre == b".")) and not (post and _IDCH.match(post)) \
            and not (post == b"." and post2 and _IDCH.match(post2))
        if ok and (regions is None or any(s <= i and j <= e for s, e in regions)):
            return True
        i += 1

def _identity_regions(ix, tid):
    """Byte ranges of the decision's identity region: its header nodes, else the bytes before the
    first facts, reasoning, operative part or opinion node."""
    nodes = [n for n in ix.tree_nodes.get(tid, [])]
    hdr = [(s, e) for n in nodes if n.get("kind") == "header" for _, s, e in ix.extent(n)
           if isinstance(s, int) and isinstance(e, int)]
    if hdr:
        return hdr
    body = [s for n in nodes if n.get("kind") in ("facts", "reasoning", "operative_part", "opinion")
            for _, s, e in ix.extent(n) if isinstance(s, int)]
    return [(0, min(body))] if body else []

_FIELD = rb"(?:ecli|identifier|docket|case[-_ ]?number|official[-_ ]?id)"
_ATTR = re.compile(rb"(?i)\b[\w:-]*" + _FIELD + rb"[\w:-]*\s*=\s*[\"']$")
_ELEM = re.compile(rb"(?i)<[\w:-]*" + _FIELD + rb"[\w:-]*(?:\s[^<>]*)?>\s*$")

def _in_markup_field(src, val):
    """val is the whole value of an identifier field in the held markup: an attribute or element
    whose name says ecli, identifier, docket, case number or official id, not running text."""
    v, i = val.encode(), 0
    while True:
        i = src.find(v, i)
        if i < 0:
            return False
        pre, post = src[max(0, i - 200):i], src[i + len(v):i + len(v) + 1]
        if (_ATTR.search(pre) and post in (b'"', b"'")) or (_ELEM.search(pre) and post == b"<"):
            return True
        i += 1

def k05_official_ids(ix):
    """Official ids kept as published and proved as the decision's own: an ECLI must have the ECLI
    form; every id must occur as a whole token in the decision's identity region (header) of its
    text, or as the value of an identifier field in the held markup it was built from. An id that
    is only cited in the body, a cut prefix, or a flag saying it came from markup is not evidence."""
    bad, den = k05_failures(ix)
    return Result("K05_official_ids", den - len(bad), den, bad)

def k05_failures(ix):
    """Every K05 failure (not cut to the five examples a Result keeps) and the denominator."""
    bad, den = [], 0
    for d in ix.b.rows("decision"):
        txt, src = _tree_bytes(ix, d.get("tree_id"))
        regions = _identity_regions(ix, d.get("tree_id"))
        src_is_markup = src != txt and src.lstrip()[:1] == b"<"
        for x in (d.get("official_ids") or []) + (d.get("aliases") or []):
            den += 1
            try:
                sch, val = x
            except (TypeError, ValueError):
                bad.append((d.get("decision_id"), "official id not a (scheme, value) pair")); continue
            if not isinstance(val, str) or not val.strip():
                bad.append((d.get("decision_id"), "official id empty", sch)); continue
            if str(sch).lower() == "ecli" and not re.fullmatch(
                    r"ECLI:[A-Z]{2}:[A-Z0-9.]{1,7}:\d{4}:[A-Za-z0-9.]{1,25}", val):
                bad.append((d.get("decision_id"), "ECLI form", val)); continue
            if not (_whole(txt, val, regions) or (src_is_markup and _in_markup_field(src, val))):
                why = "official id not in the held bytes" if val.encode() not in txt + b"\0" + src else \
                    "official id not a whole token of the identity region or a markup id field"
                bad.append((d.get("decision_id"), why, val))
    return bad, den

_ECLI_MAX = re.compile(rb"(?<![A-Za-z0-9.:])ECLI:[A-Z]{2}:[A-Z0-9.]{1,7}:[0-9]{4}:[A-Za-z0-9.]+")

def _ecli_whole(data, s, e):
    """Every ECLI printed in the citing text that meets the span lies wholly inside it, measured on
    the surrounding source (dot-digit continuations included; a terminal full stop stays outside)."""
    for m in _ECLI_MAX.finditer(data):
        a, z = m.start(), m.end()
        while z > a and data[z - 1:z] == b".":
            z -= 1
        if a < e and s < z and not (s <= a and z <= e):
            return False
    return True

def k06_decision_citations(ix):
    """Citations of decisions (table 16). Every row that is a decision citation (a cited_as, a
    parallel_of or a target_decision) is checked: cited_as required and from the list; span and
    pinpoint_raw are exact (text, start, end) triples of the citing text; a not_held row names no
    target_decision; a resolved row names a held decision whose own official id (or proved alias)
    is the cited id as a whole token, or (name_only) is reader-confirmed; parallel_of names the
    unique first form of the same citation: same citing node and text, an earlier span that does
    not overlap, itself not a later form, agreeing on resolution and target."""
    from .checks import _span3
    allowed = {"ecli", "neutral", "docket", "reporter", "name_only", "official_id"}
    held = {d.get("decision_id"): d for d in ix.b.rows("decision")}
    allrefs = ix.b.rows("reference")
    rows = [r for r in allrefs if r.get("cited_as") is not None or not _empty(r.get("parallel_of"))
            or not _empty(r.get("target_decision"))]
    nid = defaultdict(list)
    for r in allrefs:
        if isinstance(r.get("ref_id"), str) and r["ref_id"]:
            nid[r["ref_id"]].append(r)
    bad = []
    for r in rows:
        rid = r.get("ref_id")
        if any(r.get(k) is not None and not isinstance(r[k], str)
               for k in ("ref_id", "parallel_of", "cited_as", "target_decision")):
            bad.append((rid, "non-string citation field")); continue
        if rid and len(nid[rid]) > 1:
            bad.append((rid, "ref_id not unique")); continue
        if r.get("cited_as") is None:
            bad.append((rid, "decision citation without cited_as")); continue
        if r.get("cited_as") not in allowed:
            bad.append((rid, "cited_as")); continue
        n = ix.by_key.get(r.get("from_key"))
        w = _span3(ix, r.get("span"), ix.extent(n) if n is not None else None)
        if w:
            bad.append((rid, w)); continue
        if not _empty(r.get("pinpoint_raw")):
            w = _span3(ix, r.get("pinpoint_raw"), ix.extent(n) if n is not None else None)
            if w:
                bad.append((rid, "pinpoint_raw: " + w)); continue
        if r.get("signal_raw") is not None:
            w = _span3(ix, r.get("signal_raw"), ix.extent(n) if n is not None else [])
            if w:
                bad.append((rid, "signal_raw: " + w)); continue
        res, td = r.get("resolution"), r.get("target_decision")
        if res == "not_held" and not _empty(td):
            bad.append((rid, "not_held names a target_decision")); continue
        if res == "self":
            bad.append((rid, "decision citation resolved to self")); continue
        if r["cited_as"] == "ecli":
            t, s, e = r["span"]
            if not re.search(rb"(?<![A-Za-z0-9])ECLI:[A-Z]{2}:[A-Z0-9.]{1,7}:[0-9]{4}:[A-Za-z0-9.]{1,25}(?![A-Za-z0-9])", ix.text_bytes(t)[s:e]):
                bad.append((rid, "missing ECLI in citation")); continue
            if not _ecli_whole(ix.text_bytes(t), s, e):
                bad.append((rid, "ECLI cut short: the printed identifier runs past the span")); continue
        po = r.get("parallel_of")
        if po:
            cand = nid.get(po) or []
            a = cand[0] if len(cand) == 1 else None
            sp = r.get("span")
            ap = (a or {}).get("span")
            if (a is None or po == rid or a.get("parallel_of") or a.get("cited_as") is None
                    or a.get("from_key") != r.get("from_key")
                    or not (isinstance(ap, (list, tuple)) and len(ap) == 3 and all(isinstance(v, int) for v in ap[1:]))
                    or ap[0] != sp[0] or not ap[2] <= sp[1]):
                bad.append((rid, "parallel_of not the unique earlier non-overlapping first form")); continue
            if a.get("resolution") != res or a.get("target_decision") != td:
                bad.append((rid, "parallel form disagrees with its first form")); continue
            ta, tr = a.get("target_instrument"), r.get("target_instrument")
            if not _empty(ta) and not _empty(tr) and ta != tr:
                bad.append((rid, "parallel forms name different target works")); continue
        if res == "resolved":
            d = held.get(td)
            remote = getattr(ix, "corpus_decisions", {}).get(td)
            if d is not None and remote is not None and remote[0] != d:
                bad.append((rid, "target_decision held with a different row elsewhere in the corpus")); continue
            proved = None
            if d is None:
                d, target_work, proved = remote or (None, None, None)
            else:
                target_work = ix.work_of(ix.trees.get(d.get("tree_id")) or {})
            if d is None:
                bad.append((rid, "resolved decision citation without a held target_decision")); continue
            ti = r.get("target_instrument")
            if ti and ti != target_work:
                bad.append((rid, "target_instrument is not the cited decision")); continue
            if not po:
                t, s, e = r["span"]
                cited = ix.text_bytes(t)[s:e]
                ids = [x[1] for x in (d.get("official_ids") or []) + (d.get("aliases") or [])
                       if isinstance(x, (list, tuple)) and len(x) == 2 and isinstance(x[1], str) and x[1].strip()]
                if proved is not None:  # a remote target: only ids its own bundle proves (K05)
                    ids = [v for v in ids if v in proved]
                if r.get("cited_as") == "name_only":
                    if r.get("basis") != "reader_confirmed":
                        bad.append((rid, "name_only resolution not reader-confirmed")); continue
                elif not any(_whole(cited, v) for v in ids):
                    bad.append((rid, "cited id is not an official id or proved alias of the target")); continue
        elif not _empty(td):
            bad.append((rid, "target_decision on an unresolved citation")); continue
    return Result("K06_decision_citations", len(rows) - len(bad), len(rows), bad)

COURT_CHECKS = [k01_decision_rows, k02_operative, k03_parties, k04_opinions, k05_official_ids,
                k06_decision_citations, k07_dockets]
