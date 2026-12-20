"""Holdings pass over one shard: decision citations matched against the decisions this build holds
(FLAG-60111, K06). Ported from the courts frontend (compiler/frontends/courts/holdings.py at d8f1b277).

A citation resolves only when exactly one other held decision of the citing court in this shard has an
official id (proved in its own identity region) printed whole, exactly as written, inside the citation
span. Matches through the court catalogue (decisions.csv) alone, as for a decision of another shard or a
number the held copy does not print in its identity region, stay ambiguous and name the held decision in
ext.held_decision; the target is set at link time. A citation of the citing decision's own identifier is
never resolved. Other courts' holdings are not looked up in this build: their citations stay ambiguous."""
import csv
import os
import re

IDCH = re.compile(rb"[A-Za-z0-9:]")
# "." "/" "-" followed by an id character extend a printed docket (123/20-1): a prefix of such a compound
# is not a proved alias of it (FLAG-20244)
EXT = (46, 47, 45)
OWN = "the span prints the citing decision's own identifier; not a citation of another decision"
NONE = ("no held decision of this court carries this identifier as printed; other courts not checked "
        "in this build")
MULTI = "several held decisions of this court carry identifiers printed in this span"
SHARED = "an identifier printed in this span is carried by the citing decision and by another held decision; no single target"
LINK = ("the court catalogue gives this identifier to held decision %s (not proved in this shard); "
        "target set at link time")


def _idch(b):
    return b is not None and IDCH.match(bytes([b])) is not None


def whole(hay, v):
    """v occurs in hay as a whole token: no id character or "." before, no id character after, and no
    ".", "/" or "-" joined to an id character on either side (the token is not part of a longer docket)."""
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


def _values(r):
    """Catalogue identifiers of one row: case numbers (split as adapter._dockets) and the official
    identifier, except publisher paths ("/doc/B4984CED3A" in pl-nsa), which are not identifiers."""
    from p6courts.adapter import _dockets
    out = list(_dockets(r))
    v = (r.get("official_identifier") or "").strip()
    if v and not v.startswith("/") and v not in out:
        out.append(v)
    return out


def table_ids(rows):
    """Identifier value (bytes) -> catalogue decision_id over the court table. A value the table gives to
    more than one decision names no single decision (FLAG-70412): it maps to a tuple of
    (decision_id, date, decision_type) for every such decision, so a citation of it is reported with all
    candidates and never resolved to one of them."""
    m, info, shared = {}, {}, {}
    for r in rows:
        did = (r.get("decision_id") or "").strip()
        info_r = (did, (r.get("date") or "").strip(), (r.get("decision_type") or "").strip())
        info[did] = info_r
        for v in _values(r):
            k = v.encode()
            if k in m and m[k] != did:
                shared.setdefault(k, {m[k]: info[m[k]]})[did] = info_r
            m.setdefault(k, did)
    for k, ds in shared.items():
        m[k] = tuple(sorted(ds.values()))
    return m


_TABLES = {}


def court_table(hd):
    """table_ids of the holding's decisions.csv, read once per process; {} when there is none."""
    if hd not in _TABLES:
        p = os.path.join(hd, "decisions.csv")
        if os.path.exists(p):
            csv.field_size_limit(1 << 30)
            with open(p, newline="", encoding="utf-8") as fh:
                _TABLES[hd] = table_ids(csv.DictReader(fh))
        else:
            _TABLES[hd] = {}
    return _TABLES[hd]


def apply(tables, blobs, catalogues=None):
    """Update the shard's decision-citation rows in place; return counts. catalogues: court -> table_ids.
    Each citation is checked against the held decisions of the citing decision's own court only."""
    decs = tables.get("decision", [])
    catalogues = catalogues or {}
    local = {}
    for d in decs:
        for x in d.get("official_ids") or []:
            if isinstance(x, (list, tuple)) and len(x) == 2 and isinstance(x[1], str) and x[1].strip():
                local.setdefault((d["court_id"], x[1].encode()), set()).add(d["decision_id"])
    by_tree = {d.get("tree_id"): d for d in decs}
    node_tree = {n["node_key"]: n.get("tree_id") for n in tables.get("node", [])}
    maxlen = max([len(v) for _, v in local] + [len(v) for t in catalogues.values() for v in t] + [1])
    cnt = dict(checked=0, resolved=0, other_shard=0, own_id=0, multiple=0, none=0)
    for r in tables.get("reference", []):
        if r.get("cited_as") is None or r.get("parallel_of"):
            continue
        me = by_tree.get(node_tree.get(r.get("from_key")))
        if me is None:
            continue
        court, mid = me["court_id"], me["decision_id"]
        table = catalogues.get(court) or {}
        ext = r.setdefault("ext", {})
        t, s, e = r["span"]
        span = (blobs.get(t) or b"")[s:e]
        hit, thit, own, detail, multi, shared = set(), set(), False, {}, False, set()
        for tok in set(tokens(span, maxlen)):
            if not whole(span, tok):
                continue
            mine, others = False, set()
            for did in local.get((court, tok), ()):
                if did == mid:
                    own = mine = True
                else:
                    hit.add(did); others.add(did)
            tv = table.get(tok)
            if isinstance(tv, tuple):
                multi = True
                for did, date, dtype in tv:
                    full = "%s/%s" % (court, did)
                    if full == mid:
                        own = mine = True
                    else:
                        thit.add(full); others.add(full)
                        detail[full] = dict(decision=full, date=date, decision_type=dtype, identifier=tok.decode())
            elif tv is not None:
                full = "%s/%s" % (court, tv)
                if full == mid:
                    own = mine = True
                else:
                    thit.add(full); others.add(full)
            if mine and others:
                shared |= others
        thit -= hit
        cnt["checked"] += 1
        ext["holdings_checked"] = True
        ext["holdings_scope"] = "court"
        if shared:
            # the identifier is the citing decision's own as well as another's: never pick the other one
            r["resolution"], r["candidates"], r["explanation"] = "ambiguous", sorted(hit | thit), SHARED
            r.pop("target_decision", None)
            if detail:
                ext["candidate_detail"] = [detail[k] for k in sorted(detail)]
            cnt["multiple"] += 1
        elif len(hit) == 1 and not thit:
            r["resolution"], r["target_decision"] = "resolved", next(iter(hit))
            r.pop("explanation", None); r.pop("candidates", None)
            cnt["resolved"] += 1
        elif len(hit | thit) > 1 or (multi and thit):
            r["resolution"], r["candidates"], r["explanation"] = "ambiguous", sorted(hit | thit), MULTI
            if detail:
                ext["candidate_detail"] = [detail[k] for k in sorted(detail)]
            cnt["multiple"] += 1
        elif thit:
            did = next(iter(thit))
            r["resolution"], r["explanation"] = "ambiguous", LINK % did
            ext["held_decision"] = did
            cnt["other_shard"] += 1
        elif own:
            r["resolution"], r["explanation"] = "ambiguous", OWN
            cnt["own_id"] += 1
        else:
            r["resolution"], r["explanation"] = "ambiguous", NONE
            cnt["none"] += 1
    return cnt
