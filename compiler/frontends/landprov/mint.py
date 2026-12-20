"""Registry keys for landing-per-provision trees (identity contract, compiler.ids on main).

Two passes, so that a run of many shards built in parallel gives one key namespace and the same keys
on every rerun:
  works:      one (work, expression) pair per act listed in FILES.tsv.gz, minted in its order (index
              order) by one registry, before any shard is built (identity/works.jsonl);
  provisions: after every shard is built, the resolver gives each provision its p: key, shard by
              shard in shard order, one call per (work, expression), with the occurrences sorted by the
              resolver itself. The five identity stores and their release manifest are written once.
The parser never makes a provision key; it records the address (ext.provision_candidate) and the
expression key (e:) of the enacted words. _hull, _lead and _enacted_spans follow compiler/frontends/
jp_git/ids_bind.py (glc-p5-jp c995b72, on main 9499c8f), copied so this family has no dependency on
another family's module."""
from __future__ import annotations

import gzip
import hashlib
import json
import os

from compiler.ids import crosswalk, lineage, manifest, registry, resolver, tombstone
from compiler.ids import keys as K

from ..common.enacted_spans import lead_end

GENERATION = "landprov-b1v2"
OBSERVED = None            # no tombstones are written on a first build


class Tally:
    def __init__(self):
        self.counts = {}

    def inc(self, k, n=1):
        self.counts[k] = self.counts.get(k, 0) + n


def _hull(n, kids):
    t = n["segments"][0][0]
    xs, todo = [s for s in n["segments"] if s[0] == t], list(kids.get(n["node_key"], []))
    while todo:
        c = todo.pop()
        xs += [s for s in c["segments"] if s[0] == t]
        todo += kids.get(c["node_key"], [])
    return [t, min(s[1] for s in xs), max(s[2] for s in xs)]


def _lead(data, a, end):
    return lead_end(data, a, end)


def _enacted_spans(data, th, seg, label, tally):
    """Kept local: common/enacted_spans (glc-tlpar ad032ac) tests the label boundary with str.isalnum, which
    is true for CJK ideographs, so an unspaced label line such as "一、本法..." or "第三条本法..." is counted
    label_not_located and its enacted words take in the label (2,163 provisions in 58 trees of the B1
    sample). Swap when the shared rule treats a CJK label end as a boundary."""
    a, end = seg[1], seg[2]
    if not label:
        tally.inc("label_counted")
        return [(th, _lead(data, a, end), end)]
    nl = data.find(b"\n", a, end)
    h_end = end if nl < 0 else nl
    i = data.find(label.encode("utf-8"), a, h_end)
    if i < 0:
        tally.inc("label_not_located")
        return [(th, a, end)]
    j = i + len(label.encode("utf-8"))
    while j < h_end and data[j:j + 1] in b" .:\t":
        j += 1
    return [(th, j, h_end), (th, min(h_end + 1, end), end)]


def printed_label(n):
    return n.get("label_raw") if n.get("label_source") == "text" and n.get("label_raw") else None


def expression_keys(nodes, blobs, tally=None):
    """e: of every provision node (in place): the enacted words over the hull of the provision and its
    descendants in the provision's first text."""
    tally = tally or Tally()
    kids = {}
    for n in nodes:
        kids.setdefault(n["parent_key"], []).append(n)
    for n in nodes:
        if n["kind"] != "provision":
            continue
        seg = _hull(n, kids)
        data = blobs[seg[0]]
        sp = _enacted_spans(data, seg[0], seg, printed_label(n), tally)
        n["expression_key"] = K.pexpr_key(K.enacted_text({seg[0]: data}, sp))
    return tally


def _sha256(b):
    return hashlib.sha256(b).hexdigest()


def _atomic(path, data):
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, path)


def _files_rows(scope):
    with gzip.open(os.path.join(scope, "FILES.tsv.gz"), "rt") as f:
        for l in f:
            p = l.rstrip("\n").split("\t")
            yield int(p[0]), p[1], p[2]


def works_path(scope):
    return os.path.join(scope, "identity", "works.jsonl")


def mint_works(scope):
    """One (work, expression) pair per act of FILES.tsv.gz, in its order, by one registry. Idempotent:
    an existing works.jsonl made from the same FILES.tsv.gz is kept."""
    fp = os.path.join(scope, "FILES.tsv.gz")
    src = _sha256(open(fp, "rb").read())
    d = os.path.join(scope, "identity")
    os.makedirs(d, exist_ok=True)
    head = os.path.join(d, "works.head.json")
    if os.path.exists(works_path(scope)) and os.path.exists(head) and \
            json.load(open(head)).get("files_tsv_sha256") == src:
        return load_works(scope)
    reg, rows, seen = registry.Registry(), [], set()
    for shard, unit, act in _files_rows(scope):
        if (unit, act) in seen:            # one act listed twice keeps its first pair
            continue
        seen.add((unit, act))
        w = reg.mint("work", "first_seen", GENERATION)
        x = reg.mint("expression", "first_seen", GENERATION)
        rows.append(dict(unit=unit, act_id=act, work=w, expression=x))
    _atomic(os.path.join(d, "works.registry.jsonl"), reg.snapshot())
    _atomic(works_path(scope), "".join(json.dumps(r, sort_keys=True) + "\n" for r in rows).encode())
    _atomic(head, json.dumps({"files_tsv_sha256": src, "acts": len(rows), "generation": GENERATION,
                              "registry_sha256": _sha256(reg.snapshot())}, sort_keys=True).encode())
    return {(r["unit"], r["act_id"]): (r["work"], r["expression"]) for r in rows}


def load_works(scope):
    with open(works_path(scope)) as f:
        return {(r["unit"], r["act_id"]): (r["work"], r["expression"]) for r in map(json.loads, f)}


def bind_provisions(reg, cw, lin, tomb, nodes, trees, blobs, tally):
    """Expression keys and p: keys of the provision nodes of one shard (in place)."""
    expression_keys(nodes, blobs, tally)
    tr = {t["tree_id"]: (t["work"], t["build_spec"]["expression"]) for t in trees}
    groups = {}
    for n in nodes:
        if n["kind"] == "provision":
            groups.setdefault(tr[n["tree_id"]], []).append(n)
    by_node = {}
    for wx in sorted(groups):
        occs = [resolver.occurrence(n["node_key"], n["ext"]["provision_candidate"], n["expression_key"],
                                    printed_label(n)) for n in groups[wx]]
        for r in resolver.resolve(reg, cw, lin, tomb, GENERATION, wx[0], wx[1], None, occs,
                                  observed_at=OBSERVED):
            if r["new_occurrence"] is not None:
                by_node[r["new_occurrence"]] = r
    for ns in groups.values():
        for n in ns:
            r = by_node[n["node_key"]]
            tally.inc("resolver_" + r["outcome"])
            if r["provision_key"] is not None:
                n["provision_key"] = r["provision_key"]
            else:
                n.pop("provision_key", None)


def _canon(r):
    return json.dumps(r, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def _jsonl(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def resolve_all(scope, shards):
    """The p: keys of every built shard, in shard order, by the registry that minted the works; then the
    five identity stores and their release manifest under <scope>/identity/. Each shard's node table is
    rewritten with the keys (the shard validator ran before; the keys are recorded in the shard manifest
    as added after it)."""
    d = os.path.join(scope, "identity")
    reg = registry.from_blob(open(os.path.join(d, "works.registry.jsonl"), "rb").read())
    cw, lin, tomb = crosswalk.Crosswalk(reg), lineage.Lineage(), tombstone.Tombstones()
    tally, done = Tally(), []
    for s in sorted(shards):
        sd = os.path.join(scope, "s%02d" % s)
        if not os.path.exists(os.path.join(sd, "stats.jsonl")):
            tally.inc("shard_missing")
            continue
        tp = os.path.join(sd, "tables", "node.jsonl")
        nodes, trees = _jsonl(tp), _jsonl(os.path.join(sd, "tables", "tree.jsonl"))
        need = {th for n in nodes if n["kind"] == "provision" for th in [n["segments"][0][0]]}
        blobs = {h: open(os.path.join(sd, "blobs", h), "rb").read() for h in sorted(need)}
        before = tally.counts.get("provisions", 0)
        bind_provisions(reg, cw, lin, tomb, nodes, trees, blobs, tally)
        tally.inc("provisions", sum(1 for n in nodes if n["kind"] == "provision"))
        data = "".join(_canon(r) + "\n" for r in nodes).encode()
        if os.path.exists(tp):
            _atomic(tp, data)
        mp = os.path.join(sd, "manifest.json")
        m = json.load(open(mp, encoding="utf-8"))
        m["identity"] = {"generation": GENERATION, "keys_added_after_shard_validator": True,
                         "node_table_sha256": _sha256(data),
                         "provisions": tally.counts.get("provisions", 0) - before}
        _atomic(mp, json.dumps(m, sort_keys=True, indent=1).encode())
        done.append(s)
    stores = {"registry": reg.snapshot(), "aliases": cw.alias_snapshot(), "occurrences": cw.snapshot(),
              "lineage": lin.snapshot(), "tombstones": tomb.snapshot()}
    m = manifest.build(GENERATION, stores)
    if manifest.check(m, stores) is not None:
        raise RuntimeError("identity manifest refused: %s" % manifest.check(m, stores))
    for name, blob in stores.items():
        _atomic(os.path.join(d, name + ".jsonl"), blob)
    _atomic(os.path.join(d, "manifest.json"), json.dumps(m, sort_keys=True, indent=1).encode())
    summary = {"generation": GENERATION, "shards": done, "tally": dict(sorted(tally.counts.items())),
               "stores": {k: {"sha256": _sha256(v), "rows": len(v.splitlines())} for k, v in stores.items()},
               "registry_head": reg.head()}
    _atomic(os.path.join(d, "summary.json"), json.dumps(summary, sort_keys=True, indent=1).encode())
    return summary
