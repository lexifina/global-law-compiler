"""Bind a P5 Japan bundle to the identity contract (compiler/ids, identity/1).

Reads the bundle tables and text blobs without changing them and returns, per row, the keys
of compiler.ids:
  tree       q: acquisition_key(source sha, holding, path, "commit", commit)
             m: rendition_key(x:, "marked_text", [(text sha, RECIPE)])
             t: tree_key(w:, x:, m:, build_spec)  (four digests, see build_spec())
  node       n: node_key(t:, ord path), c: content_key(own words), b: subtree_key(...)
  provision  e: pexpr_key(enacted_text(spans)), p: minted (first_seen) for rows that carry a
             provisional key and no identity_pending
Minted keys come only from the registry, in a fixed order (work address; act and expression;
provisional key), so the result does not depend on the order of the input rows.

Enacted words of a provision (the choice for the expression key): the provision's span minus
its printed label and the markdown heading marks, i.e. the rest of the heading line after the
label (the paragraph title) followed by the body after the heading line. When the label is not
printed in the heading line (label_source counted), the heading line is left out entirely and
the row is counted under label_not_located.
Own words of a node (content key): its span minus the spans of its children.
Rows pending identity (address collisions) get no p:; they are counted by group. A crosswalk
"ambiguous" row needs two minted candidates, and a withheld group has none, so none is written."""
from __future__ import annotations

import unicodedata
import hashlib
import os

RECIPE = "jp_git@1"
FORMAT = "marked_text"
NOT_READ = ("unparsed", "formula", "figure")


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def build_spec(pkg_dir, schema_version):
    """The four tree-key digests: schema version text, adapter, rules, labels code (sha256)."""
    def rd(name):
        with open(os.path.join(pkg_dir, name), "rb") as f:
            return f.read()
    return {"schema": _sha(schema_version.encode()), "adapter": _sha(rd("adapter.py")),
            "rules": _sha(rd("versions.py")), "labels": _sha(rd("labels.py"))}


class Bound:
    def __init__(self):
        self.tree, self.node, self.minted = {}, {}, {"work": {}, "expression": {}, "provision": {}}
        self.errors, self.counts, self.pending = {}, {}, {}

    def err(self, code):
        self.errors[code] = self.errors.get(code, 0) + 1

    def inc(self, k, n=1):
        self.counts[k] = self.counts.get(k, 0) + n


def _extent(n, ch):
    """[text, start, end] of a node: its segment, or the hull of its role-marked pieces and its
    children's segments in the same text (a provision with a "closing" piece after its heading)."""
    sg = n["segments"]
    if len(sg[0]) < 4 or sg[0][3] is None:
        return sg[0]
    t = sg[0][0]
    xs = [s for s in sg if s[0] == t] + [c["segments"][0] for c in ch if c["segments"][0][0] == t]
    return [t, min(s[1] for s in xs), max(s[2] for s in xs)]


def _own(data, seg, kids):
    a, b = seg[1], seg[2]
    parts, pos = [], a
    for k in sorted(kids, key=lambda s: s[1]):
        if k[0] == seg[0] and a <= k[1] <= k[2] <= b:
            parts.append(data[pos:k[1]]); pos = max(pos, k[2])
    parts.append(data[pos:b])
    return "\n".join(p.decode("utf-8") for p in parts if p)


def _hull(n, kids):
    """[text, start, end] over the provision's own segments and every segment of all its
    descendants in the same text: the whole enacted extent, a last paragraph or nested point
    included (FLAG-70161). kids maps a node key to its child rows."""
    t = n["segments"][0][0]
    xs, todo = [s for s in n["segments"] if s[0] == t], list(kids.get(n["node_key"], []))
    while todo:
        c = todo.pop()
        xs += [s for s in c["segments"] if s[0] == t]
        todo += kids.get(c["node_key"], [])
    return [t, min(s[1] for s in xs), max(s[2] for s in xs)]


def _lead(data, a, end):
    """Offset after editorial lines at the start of an unlabelled extent: a markdown heading
    line ("#...") or a whole caption line "（...）", and the blank lines after them."""
    pos = a
    while pos < end:
        nl = data.find(b"\n", pos, end)
        line = data[pos:end if nl < 0 else nl].strip()
        cap = line.startswith("（".encode()) and line.endswith("）".encode()) and nl >= 0
        if line.startswith(b"#") or cap or (not line and pos > a):
            pos = end if nl < 0 else nl + 1
            continue
        break
    return pos


def _enacted_spans(data, th, seg, label, b):
    """Spans of the enacted words: without a printed label, the whole extent after editorial
    lead lines (FLAG-10216: a counted provision's first line is operative text); with one, the
    rest of the label line after the label and the body after it; a label not found on the
    first line keeps the whole extent."""
    a, end = seg[1], seg[2]
    if not label:
        b.inc("label_counted")
        return [(th, _lead(data, a, end), end)]
    nl = data.find(b"\n", a, end)
    h_end = end if nl < 0 else nl
    i = data.find(label.encode("utf-8"), a, h_end)
    if i < 0:
        b.inc("label_not_located")
        return [(th, a, end)]
    j = i + len(label.encode("utf-8"))
    while j < h_end and data[j:j + 1] in b" .:\t":
        j += 1
    return [(th, j, h_end), (th, min(h_end + 1, end), end)]


def _replay(src: bytes) -> bytes:
    """The as_received rule (glcv C01): UTF-8, CRLF and CR to LF, NFC."""
    try:
        s = src.decode("utf-8")
    except UnicodeDecodeError:
        return b""
    return unicodedata.normalize("NFC", s.replace("\r\n", "\n").replace("\r", "\n")).encode("utf-8")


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
            q = K.acquisition_key(a["source_sha256"], a["holding"], a["path"], "commit", a["commit"])
            w, x = b.minted["work"][r["work"]], b.minted["expression"][(r["work"], r["expression"])]
            m = K.rendition_key(x, FORMAT, [(r["text"], RECIPE)])
            member = t["build_spec"]["digests"]["file"]   # equal bytes in two files of one act: two trees
            rules = _sha((spec["rules"] + "\0jp_git:file\0" + member).encode())
            tk = K.tree_key(w, x, m, {**spec, "rules": rules})
        except E as e:
            b.err(e.code); continue
        texts[r["text"]] = data
        b.tree[t["tree_id"]] = {"q": q, "m": m, "t": tk, "w": w, "x": x}
        nodes = {n["node_key"]: n for n in byt.get(t["tree_id"], [])}
        kids = {}
        for n in nodes.values():
            kids.setdefault(n["parent_key"], []).append(n)
        def walk(n, path):
            ch = sorted(kids.get(n["node_key"], []), key=lambda c: c["ord"])
            subs = [(c["kind"], walk(c, path + [c["ord"]])) for c in ch]
            seg = _extent(n, ch)
            own = _own(data, seg, [_extent(c, kids.get(c["node_key"], [])) for c in ch])
            c_ = K.content_key(own)
            s_ = K.subtree_key(c_, n["kind"], subs,
                               not_read=n["kind"] in NOT_READ or n.get("quality") in ("unread", "span_only"))
            b.node[n["node_key"]] = {"n": K.node_key(tk, path), "c": c_, "b": s_}
            if n["kind"] == "provision":
                provs.append((n, r["text"], seg))
            return s_
        try:
            walk(nodes[t["root_key"]], [])   # root path () (identity contract); row ord 1 is not in it
        except E as e:
            b.err(e.code)
    for n, th, seg in provs:
        try:
            sp = _enacted_spans(texts[th], th, seg, n.get("label_raw") if n.get("label_source") == "text" else None, b)
            b.node[n["node_key"]]["e"] = K.pexpr_key(K.enacted_text({th: texts[th]}, sp))
        except E as e:
            b.err(e.code)
    for n, _, _ in sorted(provs, key=lambda p: p[0].get("provision_key") or ""):
        ext = n.get("ext") or {}
        if ext.get("identity_pending"):
            g = (work_of[n["tree_id"]], ext.get("label_key"))
            b.pending.setdefault(g, 0); b.pending[g] += 1
        elif n.get("provision_key"):
            pk = registry.mint("provision", "first_seen", generation)
            b.minted["provision"][n["provision_key"]] = pk
            b.node[n["node_key"]]["p"] = pk
        else:
            b.inc("provision_without_key")
    b.inc("trees", len(b.tree)); b.inc("nodes", len(b.node)); b.inc("provisions", len(provs))
    b.inc("pending_rows", sum(b.pending.values())); b.inc("pending_groups", len(b.pending))
    for k, v in b.minted.items():
        b.inc("minted_" + k, len(v))
    return b


def manifest_draft(ids, store, b, registry, release, schema_version, adapter_version, commit,
                   tree_digest, source_list_digest, licence):
    """A release manifest for the one unit "jp", checked by store.manifest.validate_manifest."""
    snap = registry.snapshot()
    mk = ids.registry.mark(snap)
    m = {"manifest_version": store.manifest.MANIFEST_VERSION, "release": release,
         "schema_version": schema_version, "compiler_version": adapter_version,
         "resolver_version": "none@0",
         "identity": {"contract_version": ids.CONTRACT_VERSION, "resolver_version": "none@0",
                      "hash_encoding": ids.canon.HASH_ENCODING,
                      "registry_snapshot": mk["registry_snapshot"], "registry_rows": mk["registry_rows"]},
         "rights_policy": "statute text: Copyright Act art. 13; repository licence per acquisition row", "overlay_digest": None,
         "licence_summary": {licence: b.counts.get("trees", 0)},
         "validation": {"identity_errors": sum(b.errors.values())}, "cut": {"commit": commit},
         "units": {"jp": {"source": {"kind": "git", "id": commit}, "adapter_version": adapter_version,
                          "build_key": store.canon.build_key(commit, adapter_version, schema_version),
                          "tree": tree_digest, "source_list": source_list_digest, "licence": licence,
                          "counts": {k: v for k, v in sorted(b.counts.items())}}}}
    store.manifest.validate_manifest(m)
    return m
