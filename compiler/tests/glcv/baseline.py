"""B1 baseline (work/glc/B1.md): rows 2 to 6 computed from a builder's bundle, the same code for
every verifier, after row 1 (the bundle itself). Rows 7 (up to 100 nodes read against the source) and
8 (open flags) are the verifier's: `spot` only lists up to 100 seeded nodes to read.
A row with nothing to count FAILS ("uncomputed"); it is never a pass.

  python -m glcv.baseline --bundle /data/lint/ast-store/<job>/b1/bundle.json \
         --rerun <folder of a second run at the same commit, same store paths> --out <file.json>

Not read: packed stores (a store path is a folder with manifest.json, tables/, blobs/). A text
whose method is not `as_received` cannot be re-extracted here: it must be equal in the rerun.
"""
import argparse, atexit, hashlib, importlib, importlib.util, io, json, os, random, re, shutil
import subprocess, sys, tarfile, tempfile
from collections import defaultdict
from .bundle import Bundle
from . import checks as C

FIELDS = ("branch", "commit", "harness", "identity", "eligible", "seed", "sample", "store", "source_map")
HEX40 = re.compile(r"[0-9a-f]{40}")
SAMPLE = 2000
REPO = "/data/lint/glc.git"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def row(name, num, den, threshold, compares, exceptions=(), **kw):
    ok = den > 0 and num >= threshold * den
    r = dict(check=name, status="pass" if ok else "fail", value=num, den=den, threshold=threshold,
             compares=compares, exceptions=list(exceptions) if name == "nothing_lost" else list(exceptions)[:200],
             exceptions_total=len(exceptions))
    if den == 0:
        r["reason"] = "uncomputed: nothing to count"
    r.update(kw)
    return r


def load_core(repo, pin):
    """The identity core's key functions exactly as committed at `pin`, never a working tree."""
    tmp = tempfile.mkdtemp(prefix="glc-ids-")
    atexit.register(shutil.rmtree, tmp, True)
    data = subprocess.run(["git", "--git-dir", repo, "archive", pin, "compiler/ids"],
                          check=True, capture_output=True).stdout
    tarfile.open(fileobj=io.BytesIO(data)).extractall(tmp, filter="data")
    name, d = "glc_ids_" + pin[:12], os.path.join(tmp, "compiler", "ids")
    spec = importlib.util.spec_from_file_location(name, os.path.join(d, "__init__.py"),
                                                  submodule_search_locations=[d])
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return importlib.import_module(name + ".keys")


def read_inputs(path):
    base = os.path.dirname(os.path.abspath(path))
    with open(path, encoding="utf-8") as f:
        man = json.load(f)
    miss = [k for k in FIELDS if k not in man]
    if miss:
        raise ValueError("bundle.json lacks: " + ", ".join(miss))
    with open(os.path.join(base, man["source_map"]), encoding="utf-8") as f:
        smap = [json.loads(l) for l in f if l.strip()]
    return base, man, smap, {s: Bundle.load(os.path.join(base, s)) for s in man["store"]}


def bundle_row(man, smap, stores, repo):
    t = []
    for k in ("commit", "harness", "identity"):
        full = isinstance(man[k], str) and HEX40.fullmatch(man[k]) is not None
        t.append((full, k + " is a full commit"))
        if repo:
            t.append((full and subprocess.run(["git", "--git-dir", repo, "cat-file", "-e", man[k] + "^{commit}"],
                                              capture_output=True).returncode == 0, k + " is in the repository"))
    el, sa = list(man["eligible"]), list(man["sample"])
    t.append((len(set(el)) == len(el) and len(set(sa)) == len(sa), "ids are distinct"))
    want = random.Random(man["seed"]).sample(el, SAMPLE) if len(el) > SAMPLE else el
    t.append((len(sa) > 0 and sorted(sa) == sorted(want), "sample is the seeded draw (random.Random(seed).sample"
              "(eligible, %d), or all when fewer)" % SAMPLE))
    t.append((set(sa) <= {r.get("id") for r in smap}, "every sampled id has a source-map row"))
    # A map is a claim, not independent evidence of sharing. One input can
    # have several trees; identical bytes under distinct tree ids are fine.
    # Shared trees need a verifier to establish the bindings independently.
    sampled = set(sa)
    # P6 source_map uses the decision_id as its sample id (p6courts/b1.py).
    # Check the join separately: a permutation also has distinct tree ids.
    # Other producers may sample by file instead. This is a consistency
    # check, not independent authentication of the held decision index.
    decisions = None
    if man.get("branch") == "glc-p6-courts":
        decisions = defaultdict(list)
        for shard, store in stores.items():
            for d in store.rows("decision"):
                decisions[d.get("decision_id")].append((shard, d.get("tree_id")))
    seen = set()
    for r in smap:
        if r.get("id") not in sampled:
            continue
        tid = r.get("tree_id")
        if not tid or tid in seen:
            t.append((False, "missing or repeated sampled tree; independent binding required: %s" % tid))
        seen.add(tid)
        if decisions is not None and decisions.get(r["id"]) != [(r.get("shard"), tid)]:
            t.append((False, "sample must match exactly one stored decision: %s" % r["id"]))
    t.append((len(stores) > 0, "at least one store path"))
    for s, b in stores.items():
        t.append((b.manifest.get("commit") == man["commit"], "store %s was built at the bundle commit" % s))
    return row("bundle", sum(1 for ok, _ in t if ok), len(t), 1.0,
               "bundle.json fields, the pins against the repository, the sample against a redraw from "
               "the eligible list with the seed, distinct mapped tree ids, the store manifests' commit", [w for ok, w in t if not ok],
               eligible=len(el), sample=len(sa))


def same_tree(rows, r):
    """The map rows of one sampled id that name the same tree (one row per member file read)."""
    return [x for x in rows if x.get("tree_id") == r.get("tree_id") and x.get("shard") == r.get("shard")]


def _sources(rows):
    return {C.bare(x.get("source_sha256")) for x in rows if isinstance(x.get("source_sha256"), str)}


def _marks(ix):
    if getattr(ix, "_marks", None) is None:
        ix._marks = C.read_marks(ix)
    return ix._marks


class Sample:
    """The sampled ids bound to their trees through the source map."""
    def __init__(self, man, smap, stores):
        self.ix = {s: C.Index(b) for s, b in stores.items()}
        rows = defaultdict(list)
        for r in smap:
            rows[r.get("id")].append(r)
        self.items = [(i, rows.get(i, [])) for i in man["sample"]]

    def tree(self, r):
        ix = self.ix.get(r.get("shard"))
        t = ix.trees.get(r.get("tree_id")) if ix else None
        root = ix.by_key.get(t.get("root_key")) if t else None
        return ix, t, root

    def each(self, fn):
        """fn(ix, tree, root, map row) -> list of faults; an id with no tree is itself a fault."""
        bad = []
        for i, rows in self.items:
            why = [] if rows else ["no source-map row"]
            for r in rows:
                ix, t, root = self.tree(r)
                if root is None:
                    why += ["tree or root not in the store"]
                elif getattr(fn, "takes_rows", False):
                    why += fn(ix, t, root, r, same_tree(rows, r))
                else:
                    why += fn(ix, t, root, r)
            if why:
                bad.append([i] + why[:3])
        return len(self.items) - len(bad), len(self.items), bad


def _text_sources(ix):
    """text hash -> the bare source hashes its text rows name (built once per store)."""
    if getattr(ix, "_text_src", None) is None:
        m = defaultdict(set)
        for x in ix.b.rows("text"):
            if isinstance(x.get("text_sha256"), str) and isinstance(x.get("source_sha256"), str):
                m[x["text_sha256"]].add(C.bare(x["source_sha256"]))
        ix._text_src = m
    return ix._text_src


def _inside(folder, whole, name):
    """R when holding/path (`whole`) is folder/R and R is the file name or a path through sub-folders of the
    act folder whose every part is a plain name and whose last part is the file name; else None."""
    if not (isinstance(folder, str) and folder and isinstance(whole, str) and whole.startswith(folder + "/")):
        return None
    rel = whole[len(folder) + 1:]
    parts = rel.split("/")
    if parts[-1] != name or any(p in ("", ".", "..") for p in parts):
        return None
    return rel


_KEYS = ("components", "files", "folder")


def _binding(ix, t, r):
    """The rendition ext that binds this act's members. A rendition id is keyed on its texts, so two acts holding
    the same texts share one id, each act writing its own row (H1, 18 Dec 2026: 25 of the 2,000 b17 trees). The row
    bound to this act is the one whose folder is the map row's id; rows for the act that disagree bind nothing
    (fault); with no such row, the first row of the id, as before (whose folder then differs: fault)."""
    if getattr(ix, "_rend_ext", None) is None:
        m = defaultdict(list)
        for x in ix.b.rows("rendition"):
            m[x.get("rendition_id")].append(x.get("ext") or {})
        ix._rend_ext = m
    exts = ix._rend_ext.get(t.get("rendition"), [])
    mine = [e for e in exts if set(_KEYS) <= e.keys() and e["folder"] == r.get("id")]
    if mine:
        return mine[0] if all(e == mine[0] for e in mine) else dict.fromkeys(_KEYS)
    return exts[0] if exts else {}


def _member(ix, t, root, r, rows):
    """A member manifest binds a map row to one occurrence (position, file, acquisition), not only to a digest.

    Returns "none" (the tree has no member manifest), "read", "unread" (held, not read, marked so) or "fault".
    Applies when the root lists `ext.members` (the positions read) and its rendition carries
    `components`, `files` and `folder`, one entry per member READ, in member order.
    The map may also hold rows for members held but not read; each needs a not-read row (no span)
    whose document is that member's source. Anything the check cannot read is a fault.
    1. positions are whole numbers from 1, distinct; every member read has a row; the root has one
       segment per member read, as have `files` and `components`;
    2. the row's acquisition has the row's source, and the row's path ends with the acquisition's
       path; a `file` field, when the row has one, is the path's last part;
    3. the folder is the row's id and folder/R is holding/path, where R is the member's path inside the
       folder: the file name, or (H1, 18 Dec 2026) a path through sub-folders of the act folder whose
       every part is a plain name (no empty part, `.` or `..`) and whose last part is the file name
       (a single-file act: the folder is holding/path itself and the id is that path without its
       extension);
    4. member read: `files` names this member at the member's index by R (the file name for a member
       directly in the folder, its whole path inside the folder for one in a sub-folder), `components`
       and the root segment name one text there, and a text row derives that text from the row's
       source (a `text_sha256` field, when the row has one, is that text). Text rows are written once
       per text, so a member whose bytes repeat an earlier member shares its text row: sources are
       compared, not acquisitions."""
    members = (root.get("ext") or {}).get("members")
    if not isinstance(members, list) or not members:
        return "none"
    ext = _binding(ix, t, r)
    if not {"components", "files", "folder"} <= ext.keys():
        return "none"
    try:
        files, comps, folder, seg = ext["files"], ext["components"], ext["folder"], C.segs(root)
        at = [x.get("position") for x in rows]
        if (any(type(p) is not int or p < 1 for p in at) or len(set(at)) != len(at)
                or len(set(members)) != len(members) or not set(members) <= set(at)
                or not len(seg) == len(files) == len(comps) == len(members)):
            return "fault"
        pos, src, ac = r["position"], C.bare(r["source_sha256"]), ix.acq[r["acquisition"]]
        name, whole = os.path.basename(r["path"]), ac["holding"] + "/" + ac["path"]
        if (not isinstance(src, str) or C.bare(ac["source_sha256"]) != src or r.get("file", name) != name
                or not os.path.abspath(r["path"]).endswith("/" + ac["path"])):
            return "fault"
        rel = _inside(folder, whole, name) if folder == r["id"] else None
        if not (rel is not None
                or len(members) == len(rows) == 1 and folder == whole
                and os.path.basename(folder) == name and os.path.splitext(folder)[0] == r["id"]):
            return "fault"
        rel = rel if rel is not None else name
        if pos not in members:
            return "unread" if any(not x.get("span") and x.get("document") in (src, "sha256:" + src)
                                   and isinstance(x.get("reason"), str) and x["reason"].strip()
                                   for x in ix.b.rows("notread")) else "fault"
        i = members.index(pos)
        tx = seg[i][0]
        return "read" if (isinstance(tx, str) and files[i] == rel and comps[i][0] == tx
                          and r.get("text_sha256", tx) == tx and src in _text_sources(ix).get(tx, ())) else "fault"
    except (KeyError, IndexError, TypeError, ValueError, AttributeError):
        return "fault"


def _exact(ix, t, root, r, rows=None):
    """rows = the map rows of this id that name this tree (Sample.each passes them); a tree that
    reads several member files has one row per member, and its nodes may cite only their texts."""
    why, h = [], C.bare(r.get("source_sha256"))
    src = ix.b.blobs.get(h)
    if src is None or sha(src) != h:
        why.append("source bytes absent or hash differs")
    p = r.get("path")
    if not p or not os.path.isfile(p):
        why.append("held file not readable: %s" % p)
    else:
        with open(p, "rb") as f:
            if sha(f.read()) != h:
                why.append("held file hash differs")
    rows = rows if rows is not None else [r]
    member = _member(ix, t, root, r, rows)
    if member == "fault":
        why.append("member position, acquisition, path or source differs from rendition")
    allowed = _sources(rows)
    texts = {x.get("text_sha256") for x in ix.b.rows("text") if C.bare(x.get("source_sha256")) in allowed}
    outside, coords = set(), set()
    for n in ix.tree_nodes[t.get("tree_id")]:
        for tx, s, e, _ in C.segs(n):
            if not isinstance(tx, str) or tx not in texts:
                outside.add(str(tx)[:12])
            bad = C.span_fault(ix, tx, s, e)
            if bad:
                coords.add(bad)
    if outside:
        why.append("node text outside the mapped source: %s" % ", ".join(sorted(outside)[:3]))
    if coords:
        why.append("invalid source coordinates: %s" % "; ".join(sorted(coords)))
        return why
    if member == "unread":
        return why  # held, not read and marked so: the tree holds no text of this member to rebuild
    rebuilt, _ = C.replay_tree(ix, root)
    mine = [x for x in ix.b.rows("text") if C.bare(x.get("source_sha256")) == h]
    if not rebuilt or not mine or not ({x.get("text_sha256") for x in mine} & set(rebuilt)):
        why.append("tree reads no text of this source")
    for txt, got in rebuilt.items():
        data = ix.text_bytes(txt)
        if data is None or sha(data) != C.bare(txt) or got != data:
            why.append("tree does not rebuild text %s" % str(txt)[:12])
    for x in mine:
        if x.get("method") == "as_received" and src is not None:
            import unicodedata
            try:
                rep = unicodedata.normalize("NFC", src.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")).encode()
            except UnicodeDecodeError:
                rep = None
            if rep != ix.text_bytes(x.get("text_sha256")):
                why.append("text is not the source bytes (NFC, LF)")
    return why


_exact.takes_rows = True


def _member_loss(ix, t, root, rows):
    """Replay one coordinate space per authenticated member when a root repeats a text.

    The root owns each file's remainder independently. Do not split on child metadata
    alone: the map, acquisitions, rendition and parent edges must agree first.
    """
    from copy import copy
    from collections import ChainMap

    fault = ["tree id is not bound to distinct member occurrences"]
    _marks(ix), _text_sources(ix)  # read once: every member view below is a copy that inherits them
    members = root['ext']['members']
    if not isinstance(members, list) or any(type(p) is not int for p in members):
        return fault
    read = {}
    for r in rows:
        state = _member(ix, t, root, r, rows)
        if state == 'read':
            read[r['position']] = r
        elif state != 'unread':
            return fault
    if len(read) != len(members):
        return fault
    paths = {p: ix.acq[r['acquisition']]['path'] for p, r in read.items()}
    if len(set(paths.values())) != len(paths):
        return fault
    segments = dict(zip(members, C.segs(root)))
    groups = defaultdict(list)
    key = root['node_key']
    tid = t['tree_id']
    for n in ix.tree_nodes[tid]:
        if n is root:
            continue
        ext = n.get('ext') or {}
        pos = ext.get('member')
        if (type(pos) is not int or pos not in paths
                or ext.get('file') not in (paths[pos], os.path.basename(paths[pos]))
                or any(tx != segments[pos][0] for tx, *_ in C.segs(n))):
            return fault
        parent = ix.by_key.get(n.get('parent_key'))
        if parent is not root and (not parent or parent.get('tree_id') != tid
                                   or (parent.get('ext') or {}).get('member') != pos):
            return fault
        groups[pos].append(n)
    why = []
    for pos, seg in segments.items():
        children = [n for n in groups[pos] if n.get('parent_key') == key]
        if not children and (ix.text_bytes(seg[0]) or b"").strip():
            return fault
        part = dict(root, segments=[seg])
        view = copy(ix)
        view.children = ChainMap({key: children}, ix.children)
        view.tree_nodes = {tid: [part, *groups[pos]]}
        view._own = {}  # the full root's cached cuts belong to a different extent
        why.extend(_lost(view, t, part, read[pos]))
    return why


_BOUND = object()  # not a key a serialized map row can supply


def _lost(ix, t, root, r):
    """Credit only a source of the gap text bound to this tree, or this tree's id.

    With no map row (None or {}) no member occurrence is authenticated: the whole tree is one space.
    """
    r = r or {}
    rows = r.get(_BOUND)
    if rows and (root.get('ext') or {}).get('members'):
        texts = [tx for tx, *_ in C.segs(root)]
        if len(set(texts)) < len(texts) and not any(role for *_, role in C.segs(root)):
            return _member_loss(ix, t, root, rows)
    why = []
    mapped = _sources(rows or [r])
    if isinstance(t.get("source_sha256"), str):
        mapped = mapped & {C.bare(t["source_sha256"])}
    _, gaps = C.replay_tree(ix, root)
    for g in gaps:
        docs = mapped & _sources(x for x in ix.b.rows("text") if x.get("text_sha256") == g[0])
        docs.add(t.get("tree_id"))
        ok, notes = C.gap_marked(_marks(ix), g, docs)
        if not ok:
            why.append("text in no node and not marked unparsed: %s%s"
                       % (g, "".join("; refused mark: " + x for x in notes)))
    own = sorted((tx, s, e, n.get("node_key")) for n in ix.tree_nodes[t.get("tree_id")]
                 for tx, s, e in ix.own_pieces(n) if isinstance(s, int) and isinstance(e, int) and e > s)
    for a, b in zip(own, own[1:]):
        if a[0] == b[0] and b[1] < a[2]:
            why.append("text in two nodes: %s %s" % (a[3], b[3]))
    return why


def _loss_class(fault):
    for head, name in (("text in no node", "gap"), ("text in two nodes", "overlap"),
                       ("tree or root not in the store", "unbound"), ("no source-map row", "unbound"),
                       ("tree id is not", "unbound")):
        if str(fault).startswith(head):
            return name
    return "other"


def loss_row(sm):
    """B1.3 (v2, 16 Dec 13:55 UTC): no lost text permitted; the unit is the sampled tree, not the source id.

    One unit per distinct (shard, tree id) that the source map binds to a sampled id. A sampled id
    with no row, and a row that names no tree of the store, are one bad unit each. A tree named
    again is counted once and listed under repeated_bindings (row 1 fails on it), so padding the
    map with a clean tree cannot dilute the rate. Every bad unit is listed with all its faults,
    never cut, and counted by class (gap, overlap, unbound)."""
    total, bad, seen, again, classes = 0, [], set(), [], defaultdict(int)
    for i, mappings in sm.items:
        if not mappings:
            total += 1
            bad.append([i, None, "no source-map row"])
            classes["unbound"] += 1
        for r in mappings:
            tid = r.get("tree_id")
            named = isinstance(tid, (str, int)) and not isinstance(tid, bool)
            if named and (r.get("shard"), tid) in seen:
                again.append([i, tid])
                continue
            total += 1
            if named:
                seen.add((r.get("shard"), tid))
                ix, t, root = sm.tree(r)
                faults = ["tree or root not in the store"] if root is None else _lost(
                    ix, t, root, {**r, _BOUND: same_tree(mappings, r)})
            else:
                faults = ["tree id is not a string or number: %r" % (tid,)]
            if faults:
                bad.append([i, tid, *faults])
                for c in sorted({_loss_class(f) for f in faults}):
                    classes[c] += 1
    return row("nothing_lost", total - len(bad), total, 1.0,
               "non-blank text of each sampled tree outside every node against the not-read marks; "
               "own text of any two nodes for overlap; unit = distinct sampled tree", bad,
               unit="tree", trees_by_loss_class=dict(sorted(classes.items())),
               repeated_bindings=again[:200], repeated_bindings_total=len(again))


def _count(ix, t, root, r):
    got = sum(1 for n in ix.tree_nodes[t.get("tree_id")] if n.get("kind") == r.get("count_kind", "provision"))
    return [] if got == r.get("stated_provisions") else ["source states %s, tree has %d" % (r.get("stated_provisions"), got)]


def _shape(ix, tid):
    # the derived hashes too: a rerun that changes a node's content or subtree key is not key stability (FLAG-20174)
    return sorted(json.dumps([n.get("node_key"), n.get("parent_key"), n.get("ord"), n.get("kind"), n.get("segments"),
                              n.get("content_key"), n.get("subtree_key")], sort_keys=True) for n in ix.tree_nodes[tid])


def _unique_bindings(ix, ix2, tid):
    key = ix.trees[tid].get("root_key")
    if not key or ix2.trees[tid].get("root_key") != key:
        return False
    for index in (ix, ix2):
        if not hasattr(index, "_ambiguous_bindings"):
            seen, repeated = set(), set()
            for row in index.b.rows("tree"):
                tree_id = row.get("tree_id")
                if tree_id in seen:
                    repeated.add(tree_id)
                seen.add(tree_id)
            index._ambiguous_bindings = repeated, set(index.dup_keys)
        repeated, duplicate_keys = index._ambiguous_bindings
        if tid in repeated or (duplicate_keys and any(
                n.get("node_key") in duplicate_keys for n in index.tree_nodes[tid])):
            return False
        node = index.by_key.get(key)
        if node is None or node.get("tree_id") != tid or node.get("parent_key") is not None:
            return False
    return True


def _keys(core, again):
    def fn(ix, t, root, r):
        why, tid = [], t.get("tree_id")
        for n in ix.tree_nodes[tid]:
            p = ix.ord_path(n)
            try:   # contract: the path is the ord of every step below the root; the root's is empty
                want = core.node_key(tid, p[1:]) if p else None
            except Exception as e:
                want = "refused by the contract: %s" % e
            if want != n.get("node_key"):
                why.append("node key %s is not the contract's (%s)" % (n.get("node_key"), str(want)[:60]))
                break
        ix2 = again.get(r.get("shard")) if again is not None else None
        if again is None:
            why.append("no rerun given")
        elif ix2 is None or tid not in ix2.trees:
            why.append("the rerun gives other keys")
        elif not _unique_bindings(ix, ix2, tid):
            why.append("both builds need unique node keys and the same unique parentless root of this tree")
        elif _shape(ix, tid) != _shape(ix2, tid):
            why.append("the rerun gives other keys")
        return why
    return fn


def planted_row():
    from fixtures.synth import build
    from . import planted
    clean_ok, rows = planted.run_suite(build(), None)
    bad = [r["fault"] for r in rows if r["error"] or not r["rejected"]] + ([] if clean_ok else ["clean fixture refused"])
    return row("planted", len(rows) - len(bad) if clean_ok else 0, len(rows), 1.0,
               "every planted fault kind of the harness (all kinds, a superset of this kind of input), on the "
               "harness fixture: each rejected by its named check and the clean fixture accepted", bad)


def spot(man, sm, n=100):
    """Draw n nodes without replacement from the distinct (shard, tree, node) of the sample.

    A tree read from several member files has one map row per file: its nodes are listed once
    (under the first id in the order below), so a bundle with no repeated tree draws as before.
    """
    first = {}
    for i, rows in sm.items:
        for r in rows:
            ix, _, root = sm.tree(r)
            for x in (ix.tree_nodes[r.get("tree_id")] if root else []):
                at = (i, r.get("shard"), x.get("node_key"))
                k = (r.get("shard"), r.get("tree_id"), x.get("node_key"))
                if k not in first or str(at) < str(first[k]):
                    first[k] = at
    nodes = sorted(first.values(), key=str)
    out = []
    for i, s, k in random.Random(man["seed"]).sample(nodes, min(n, len(nodes))):
        x = sm.ix[s].by_key[k]
        out.append(dict(id=i, node_key=k, kind=x.get("kind"), label=x.get("label_raw") or x.get("label"),
                        span=sm.ix[s].extent(x)[:1], words=sm.ix[s].own_words(x)[:80]))
    return out


def _rerun_indexes(stores, rerun, commit):
    """Reject aliases of the first build, including hard-linked key tables.

    Source blobs can be shared. Distinct files alone cannot prove execution:
    the verifier must still witness the rebuild or check its receipt.
    """
    def identities(path):
        for rel in (".", "manifest.json", "tables/node.jsonl", "tables/tree.jsonl"):
            st = os.stat(os.path.join(path, rel))
            yield st.st_dev, st.st_ino

    used = {key for b in stores.values() for key in identities(b.path)}
    again = {}
    for shard in stores:
        path = os.path.join(rerun, shard)
        files = set(identities(path))
        if used.intersection(files):
            raise ValueError("rerun aliases a build or key table: " + shard)
        used.update(files)
        b = Bundle.load(path)
        if b.manifest.get("commit") != commit:
            raise ValueError("rerun commit differs: " + shard)
        again[shard] = C.Index(b)
    return again


def run(bundle, rerun=None, repo=REPO):
    base, man, smap, stores = read_inputs(bundle)
    sm = Sample(man, smap, stores)
    stated = Sample(man, [r for r in smap if r.get("stated_provisions") is not None], stores)
    stated.items = [(i, rows) for i, rows in stated.items if rows]
    rows = [bundle_row(man, smap, stores, repo),
            row("exact_source", *sm.each(_exact)[:2], 1.0, "each sampled tree rebuilt from its nodes against its "
                "text bytes; the text against the source bytes when as_received; the source hash against the "
                "held file at `path`", sm.each(_exact)[2]),
            loss_row(sm),
            row("counts", *stated.each(_count)[:2], 0.99, "stated_provisions of the source map against the number "
                "of nodes of count_kind (default provision) in the tree; ids with no stated count are left out",
                stated.each(_count)[2], sample_with_stated_count=len(stated.items), sample=len(sm.items))]
    try:
        again = _rerun_indexes(stores, rerun, man["commit"]) if rerun else None
        k = sm.each(_keys(load_core(repo, man["identity"]), again))
        rows.append(row("keys", k[0], k[1], 1.0, "each node key against node_key(tree, path) of compiler/ids at the "
                        "identity pin (tree key: written form only); keys, content and subtree keys, parents, order, kinds and spans of each "
                        "sampled tree against distinct rerun files at the same commit", k[2], rerun=rerun))
    except Exception as e:
        rows.append(row("keys", 0, len(sm.items), 1.0, "identity core and rerun at pinned commits", ["key comparison failed: %s" % e]))
    rows.append(planted_row())
    return dict(stage="B1", branch=man["branch"], commit=man["commit"], harness=man["harness"],
                identity=man["identity"], bundle=os.path.abspath(bundle), rows=rows,
                rows_1_to_6="pass" if all(r["status"] == "pass" for r in rows) else "fail",
                not_computed_here=["7 spot check: read the nodes under `spot` against the source",
                                   "8 flags: no open breaks flag on the branch"], spot=spot(man, sm))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--bundle", required=True); ap.add_argument("--rerun"); ap.add_argument("--repo", default=REPO)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    res = run(a.bundle, a.rerun, a.repo)
    with open(a.out + ".tmp", "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, ensure_ascii=False, default=str)
    os.replace(a.out + ".tmp", a.out)
    for r in res["rows"]:
        print("%-13s %-4s %s/%s" % (r["check"], r["status"], r["value"], r["den"]))
    return 0 if res["rows_1_to_6"] == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
