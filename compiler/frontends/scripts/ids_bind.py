"""Bind a script family bundle to the identity contract (compiler/ids, identity/1).

Reads the bundle tables and text blobs without changing them and returns, per row, the keys
of compiler.ids:
  tree       q: acquisition_key(source sha, holding, path, "commit", commit)
             m: rendition_key(x:, "marked_text", [(text sha, recipe(file path))])
             t: tree_key(w:, x:, m:, build_spec)  (four digests, see build_spec())
  node       n: node_key(t:, ord path), c: content_key(own words), b: subtree_key(...)
  provision  e: pexpr_key(enacted_text(spans)), p: from resolver.resolve (one call per tree, the
             occurrences of its provisions without identity_pending); a parser never mints p:
Work and expression keys come from the registry in a fixed order (work address; act and expression);
the resolver orders its own rows, so the result does not depend on the order of the input rows.
Persisted content and subtree keys, and node keys under the persisted tree key, are compared with
this recompute (persisted_equal / persisted_mismatch).

Enacted words of a provision (the choice for the expression key): the provision's span minus
its printed label and the markdown heading marks, i.e. the rest of the heading line after the
label (the paragraph title) followed by the body after the heading line. A counted provision skips only editorial headings
and blank lead lines. A printed label not found at the lead preserves the whole extent.
Own words of a node (content key): its span minus the spans of its children.
Rows pending identity (address collisions) get no p:; they are counted by group. A crosswalk
"ambiguous" row needs two minted candidates, and a withheld group has none, so none is written."""
from __future__ import annotations

import unicodedata
import hashlib
import os

from ..common.enacted_spans import enacted_spans as _shared_enacted_spans

RECIPE = "scripts_b1@1"
FORMAT = "marked_text"


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def file_spec(spec, path):
    """The four digests of one file's tree. Per-file holdings can hold two files with the same
    bytes in one act (two deleted articles, a duplicated folder): work, expression and rendition
    are then equal, so the rules digest is bound to the NFC file path, as the jp_git adapter does,
    and each file keeps its own tree key."""
    path = unicodedata.normalize("NFC", path)
    return dict(spec, rules=_sha((spec["rules"] + "\0scripts:file\0" + path).encode()))


def recipe(path):
    """The rendition recipe of one file: name@version with the file's configuration digest. The
    crosswalk tells trees apart by (generation, work, version, rendition), so two files of one act
    with the same bytes need two renditions; the digest is sha256 of the NFC file path."""
    path = unicodedata.normalize("NFC", path)
    return RECIPE + ":" + _sha(("scripts:file\0" + path).encode())[:32]


def build_spec(pkg_dir, schema_version):
    """The four tree-key digests: schema version text, adapter, rules, labels code (sha256)."""
    def rd(*names):
        parts = []
        for x in names:  # declared order; each file closed before the next is opened
            with open(os.path.join(pkg_dir, x), "rb") as fh:
                parts.append(fh.read())
        return b"".join(parts)

    return {"schema": _sha(schema_version.encode()), "adapter": _sha(rd("b1.py", "east.py", "../common/cjk_numerals.py",
                                 "../common/execution_formula.py")),
            "rules": _sha(rd("hook.py")), "labels": _sha(rd("labels.py", "numerals.py", "../common/label_numbers.py"))}


class Bound:
    def __init__(self):
        self.tree, self.node, self.minted = {}, {}, {"work": {}, "expression": {}, "provision": {}}
        self.errors, self.counts, self.pending = {}, {}, {}

    def err(self, code):
        self.errors[code] = self.errors.get(code, 0) + 1

    def inc(self, k, n=1):
        self.counts[k] = self.counts.get(k, 0) + n


def _role(s):
    return len(s) > 3 and s[3] is not None


def _extent(n, kids, _depth=0):
    """[[text, start, end]] where the node lies, as the harness reads it (glcv checks.Index.extent):
    its plain segments; or, when its segments are role-marked pieces (lead_in, between, closing), in
    each text the hull of those pieces and of its children's extents, recursively (a lead-in
    paragraph inside a lead-in provision still holds its items)."""
    sg = n["segments"]
    if not any(_role(s) for s in sg):
        return [list(s[:3]) for s in sg]
    hull = {}
    for s in sg:
        a, b = hull.get(s[0], (s[1], s[2]))
        hull[s[0]] = (min(a, s[1]), max(b, s[2]))
    if _depth < 200:
        for c in kids.get(n["node_key"], []):
            for t, s, e in _extent(c, kids, _depth + 1):
                if t in hull:
                    a, b = hull[t]
                    hull[t] = (min(a, s), max(b, e))
    return [[t, a, b] for t, (a, b) in hull.items()]


def _own(data, th, n, kids):
    """Own words (content key), as glcv checks.Index.own_pieces: the role-marked segments when the
    node has any, else its extent, minus the children's extents; pieces in text th only."""
    cut = []
    for c in kids.get(n["node_key"], []):
        cut += [(s, e) for t, s, e in _extent(c, kids) if t == th]
    base = [list(s[:3]) for s in n["segments"] if _role(s)] or _extent(n, kids)
    parts = []
    for t, s, e in base:
        if t != th:
            continue
        pos = s
        for cs, ce in sorted(cut):
            if ce <= pos or cs >= e:
                continue
            if cs > pos:
                parts.append(data[pos:cs])
            pos = max(pos, ce)
        if pos < e:
            parts.append(data[pos:e])
    return "\n".join(p.decode("utf-8") for p in parts if p)


def _enacted_spans(data, th, seg, label, b):
    return [tuple(x) for x in _shared_enacted_spans(data, th, seg, label, b)]


def _replay(src: bytes) -> bytes:
    """The as_received rule (glcv C01): UTF-8, CRLF and CR to LF, NFC."""
    try:
        s = src.decode("utf-8")
    except UnicodeDecodeError:
        return b""
    return unicodedata.normalize("NFC", s.replace("\r\n", "\n").replace("\r", "\n")).encode("utf-8")


OBSERVED_AT = "2026-12-16T00:00:00Z"   # fixed, so a rerun gives the same rows


def unread(n):
    """not_read of the subtree key: the node's words were not read as text."""
    return n.get("quality") in ("unread", "span_only") or n.get("kind") in ("formula", "figure", "unparsed")


def bind(tables, blob, ids, registry, generation, spec):
    """tables: {name: [rows]}; blob(sha) -> bytes; ids: module with .keys and .canon."""
    K, E = ids.keys, ids.canon.IdentityError
    b = Bound()
    acq = {r["acquisition_id"]: r for r in tables["acquisition"]}
    rend = {r["rendition_id"]: r for r in tables["rendition"]}
    trow = {r["text_sha256"]: r for r in tables["text"]}
    trees = sorted(tables["tree"], key=lambda r: acq[r["acquisition"]]["path"])
    for addr in sorted({rend[t["rendition"]]["work"] for t in trees}):
        b.minted["work"][addr] = registry.mint("work", "first_seen", generation)
    for wx in sorted({(rend[t["rendition"]]["work"], rend[t["rendition"]]["expression"]) for t in trees}):
        b.minted["expression"][wx] = registry.mint("expression", "first_seen", generation)
    work_of = {t["tree_id"]: rend[t["rendition"]]["work"] for t in trees}
    byt = {}
    for n in tables["node"]:
        byt.setdefault(n["tree_id"], []).append(n)
    texts, provs = {}, []
    for t in trees:
        a, r = acq[t["acquisition"]], rend[t["rendition"]]
        try:
            data = blob(r["text"])
            if K.text_key(data) != r["text"]:
                raise E("text_hash_mismatch")
            tr = trow.get(r["text"])
            if tr is None or tr.get("method") != "as_received":
                raise E("text_method_unsupported")
            src = blob(tr["source_sha256"])
            if K.source_key(src) != tr["source_sha256"] or tr["source_sha256"] != a["source_sha256"]:
                raise E("source_hash_mismatch")
            if _replay(src) != data:
                raise E("text_not_replayed")
            # Hashed identifiers are NFC (IDENTITY.md); the row keeps the path exactly as held.
            path = unicodedata.normalize("NFC", a["path"])
            q = (K.acquisition_key(a["source_sha256"], a["holding"], path, "commit", a["commit"]) if a.get("commit")
                 else K.acquisition_key(a["source_sha256"], a["holding"], path, "retrieved_at", a["retrieved_at"]))
            w, x = b.minted["work"][r["work"]], b.minted["expression"][(r["work"], r["expression"])]
            m = K.rendition_key(x, FORMAT, [(r["text"], recipe(a["path"]))])
            tk = K.tree_key(w, x, m, file_spec(spec, a["path"]))
        except E as e:
            b.err(e.code); continue
        texts[r["text"]] = data
        b.tree[t["tree_id"]] = {"q": q, "m": m, "t": tk, "w": w, "x": x}
        nodes = {n["node_key"]: n for n in byt.get(t["tree_id"], [])}
        kids = {}
        for n in nodes.values():
            kids.setdefault(n["parent_key"], []).append(n)
        def walk(n, path):
            # Persisted keys are compared with this recompute: content and subtree keys are
            # registry-free and must be equal; the node key is compared under the persisted tree key.
            ch = sorted(kids.get(n["node_key"], []), key=lambda c: c["ord"])
            subs = [(c["kind"], walk(c, path + [c["ord"]])) for c in ch]
            ext = _extent(n, kids)
            seg = next((x for x in ext if x[0] == r["text"]), ext[0])
            own = _own(data, r["text"], n, kids)
            c_ = K.content_key(own)
            s_ = K.subtree_key(c_, n["kind"], subs, not_read=unread(n))
            b.node[n["node_key"]] = {"n": K.node_key(tk, path), "c": c_, "b": s_}
            same = (n.get("content_key") == c_ and n.get("subtree_key") == s_
                    and n["node_key"] == K.node_key(t["tree_id"], path))
            b.inc("persisted_equal" if same else "persisted_differs")
            if not same:
                b.err("persisted_mismatch")
            if n["kind"] == "provision":
                provs.append((n, r["text"], seg))
            return s_
        try:
            walk(nodes[t["root_key"]], [])
        except E as e:
            b.err(e.code)
    for n, th, seg in provs:
        try:
            sp = _enacted_spans(texts[th], th, seg, n.get("label_raw") if n.get("label_source") == "text" else None, b)
            b.node[n["node_key"]]["e"] = K.pexpr_key(K.enacted_text({th: texts[th]}, sp))
        except E as e:
            b.err(e.code)
    # Provision keys: only the resolver mints them, one call per tree with its occurrences.
    R = ids.resolver
    cw, lin, tomb = ids.crosswalk.Crosswalk(registry), ids.lineage.Lineage(), ids.tombstone.Tombstones()
    occ_of, by_tree = {}, {}
    for n, _, _ in provs:
        ext = n.get("ext") or {}
        if n.get("provision_key"):
            b.err("parser_minted_provision_key")
        if ext.get("identity_pending"):
            g = (work_of[n["tree_id"]], ext.get("label_key"))
            b.pending.setdefault(g, 0); b.pending[g] += 1
            continue
        k = b.node.get(n["node_key"])
        if not k or "e" not in k or not ext.get("label_key"):
            b.inc("provision_without_occurrence"); continue
        o = R.occurrence(k["n"], ext["label_key"], k["e"], n.get("label_raw") or None)
        occ_of[k["n"]] = n["node_key"]
        by_tree.setdefault(n["tree_id"], []).append(o)
    path_of = {t["tree_id"]: acq[t["acquisition"]]["path"] for t in trees}
    for tid in sorted(by_tree, key=path_of.__getitem__):
        tr = b.tree.get(tid)
        if not tr:
            continue
        try:
            rows = R.resolve(registry, cw, lin, tomb, generation, tr["w"], tr["x"], tr["m"], by_tree[tid],
                             observed_at=OBSERVED_AT)
        except E as e:
            b.err(e.code); continue
        for row in rows:
            b.inc("resolver_" + str(row.get("outcome")))
            if row.get("provision_key") and row.get("new_occurrence") in occ_of:
                pk = row["provision_key"]
                b.node[occ_of[row["new_occurrence"]]]["p"] = pk
                b.minted["provision"][pk] = row["new_occurrence"]
    b.inc("trees", len(b.tree)); b.inc("nodes", len(b.node)); b.inc("provisions", len(provs))
    b.inc("pending_rows", sum(b.pending.values())); b.inc("pending_groups", len(b.pending))
    for k, v in b.minted.items():
        b.inc("minted_" + k, len(v))
    return b


def manifest_draft(ids, store, b, registry, release, schema_version, adapter_version, commit,
                   tree_digest, source_list_digest, licence):
    """A release manifest for the one unit "ee", checked by store.manifest.validate_manifest."""
    snap = registry.snapshot()
    mk = ids.registry.mark(snap)
    m = {"manifest_version": store.manifest.MANIFEST_VERSION, "release": release,
         "schema_version": schema_version, "compiler_version": adapter_version,
         "resolver_version": "none@0",
         "identity": {"contract_version": ids.CONTRACT_VERSION, "resolver_version": "none@0",
                      "hash_encoding": ids.canon.HASH_ENCODING,
                      "registry_snapshot": mk["registry_snapshot"], "registry_rows": mk["registry_rows"]},
         "rights_policy": "statute text not protected; history CC0 1.0", "overlay_digest": None,
         "licence_summary": {licence: b.counts.get("trees", 0)},
         "validation": {"identity_errors": sum(b.errors.values())}, "cut": {"commit": commit},
         "units": {"ee": {"source": {"kind": "git", "id": commit}, "adapter_version": adapter_version,
                          "build_key": store.canon.build_key(commit, adapter_version, schema_version),
                          "tree": tree_digest, "source_list": source_list_digest, "licence": licence,
                          "counts": {k: v for k, v in sorted(b.counts.items())}}}}
    store.manifest.validate_manifest(m)
    return m
