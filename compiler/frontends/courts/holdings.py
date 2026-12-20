"""Holdings pass over one shard: decision citations matched against the decisions this build holds.

A citation resolves only when exactly one other held decision of this shard has an official id (proved in
its own identity region) printed whole, exactly as written, inside the citation span. Matches through the
court's table alone (a decision of another shard, or an identifier not proved in the target's own header)
stay ambiguous and name the held decision in the explanation; the target is set at link time, when the
other shard's bundle is loaded. A citation of the citing decision's own identifier is never resolved."""
import re

IDCH = re.compile(rb"[A-Za-z0-9:]")
# "." "/" "-" followed by an id character extend a printed docket (123/20-1, 2022000001/1/A2): a prefix
# of such a compound is not a proved alias of it (FLAG-20244)
EXT = (46, 47, 45)
OWN = "the span prints the citing decision's own identifier; not a citation of another decision"
NONE = "no held decision of this court carries this identifier as printed; other courts not checked in this build"
MULTI = "several held decisions of this court carry identifiers printed in this span"
SHARED = "an identifier printed in this span is carried by the citing decision and by another held decision; no single target"


def _idch(b):
    return b is not None and IDCH.match(bytes([b])) is not None


def whole(hay, v):
    """v occurs in hay as a whole token: no id character or '.' before, no id character after, and no
    '.', '/' or '-' joined to an id character on either side (the token is not part of a longer docket)."""
    i = 0
    while True:
        i = hay.find(v, i)
        if i < 0:
            return False
        j = i + len(v)
        pre = hay[i - 1] if i else None
        post = hay[j] if j < len(hay) else None
        post2 = hay[j + 1] if j + 1 < len(hay) else None
        pre2 = hay[i - 2] if i > 1 else None
        if not (pre is not None and (_idch(pre) or pre == 46)) and not _idch(post) \
                and not (post in EXT and _idch(post2)) and not (pre in EXT and _idch(pre2)):
            return True
        i += 1


def tokens(span, maxlen):
    """Every substring of span bounded as a whole token and at most maxlen bytes long."""
    n = len(span)
    st = [i for i in range(n) if _idch(span[i]) and (i == 0 or not (_idch(span[i - 1]) or span[i - 1] == 46))]
    en = [j for j in range(1, n + 1) if _idch(span[j - 1]) and (j == n or not (
        _idch(span[j]) or (span[j] == 46 and j + 1 < n and _idch(span[j + 1]))))]
    for i in st:
        for j in en:
            if i < j <= i + maxlen:
                yield span[i:j]


def table_ids(rows, ambiguous):
    """Identifier value (bytes) -> decision_id over the whole court table, values given to one decision only."""
    m = {}
    for r in rows:
        did = (r.get("decision_id") or "").strip()
        for col in ("official_identifier", "case_number"):
            v = (r.get(col) or "").strip()
            if v and v not in ambiguous:
                m[v.encode()] = did
    return m


def apply(court, tables, blobs, table=None):
    """Update the shard's decision-citation rows in place; return counts."""
    decs = tables.get("decision", [])
    local, own_ids = {}, {}
    for d in decs:
        for x in d.get("official_ids") or []:
            if isinstance(x, (list, tuple)) and len(x) == 2 and isinstance(x[1], str) and x[1].strip():
                local.setdefault(x[1].encode(), set()).add(d["decision_id"])
    by_tree = {d.get("tree_id"): d["decision_id"] for d in decs}
    node_tree = {n["node_key"]: n.get("tree_id") for n in tables.get("node", [])}
    table = table or {}
    maxlen = max([len(v) for v in local] + [len(v) for v in table] + [1])
    cnt = dict(checked=0, resolved=0, other_shard=0, own_id=0, multiple=0, none=0)
    for r in tables.get("reference", []):
        if r.get("cited_as") is None or r.get("parallel_of"):
            continue
        ext = r.setdefault("ext", {})
        t, s, e = r["span"]
        span = (blobs.get(t) or b"")[s:e]
        me = by_tree.get(node_tree.get(r.get("from_key")))
        hit, thit, own, shared = set(), set(), False, set()
        for tok in set(tokens(span, maxlen)):
            mine, others = False, set()
            for did in local.get(tok, ()):
                if did == me:
                    own = mine = True
                elif whole(span, tok):
                    hit.add(did); others.add(did)
            tv = table.get(tok)
            if tv is not None:
                full = "%s/%s" % (court, tv)
                if full == me:
                    own = mine = True
                elif full not in hit and whole(span, tok):
                    thit.add(full); others.add(full)
            if mine and others:
                shared |= others
        thit -= hit
        cnt["checked"] += 1
        ext["holdings_checked"] = True
        ext["holdings_scope"] = "court"
        if shared:
            # the identifier is the citing decision's own as well as another's: never pick the other one (as the
            # pilot, p6courts/holdings.py; FLAG test regressions/test_shared_self_b.py)
            r["resolution"], r["candidates"], r["explanation"] = "ambiguous", sorted(hit | thit), SHARED
            r.pop("target_decision", None)
            cnt["multiple"] += 1
        elif len(hit) == 1 and not thit:
            r["resolution"], r["target_decision"] = "resolved", next(iter(hit))
            r.pop("explanation", None); r.pop("candidates", None)
            cnt["resolved"] += 1
        elif len(hit | thit) > 1:
            r["resolution"], r["candidates"], r["explanation"] = "ambiguous", sorted(hit | thit), MULTI
            cnt["multiple"] += 1
        elif thit:
            did = next(iter(thit))
            r["resolution"] = "ambiguous"
            r["explanation"] = ("the court table gives this identifier to held decision %s (not proved in this "
                                "shard); target set at link time" % did)
            ext["held_decision"] = did
            cnt["other_shard"] += 1
        elif own:
            r["resolution"], r["explanation"] = "ambiguous", OWN
            cnt["own_id"] += 1
        else:
            r["resolution"], r["explanation"] = "ambiguous", NONE
            cnt["none"] += 1
    return cnt
