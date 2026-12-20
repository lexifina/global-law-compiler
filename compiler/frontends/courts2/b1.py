"""B1 evidence for the court decisions adapter (glc-f-courts-2).

  b1.py prepare --out B1DIR     eligible list, seeded draw of 2,000, per-court sample rows + pins
  b1.py build   --out B1DIR --dest trees|rerun   one run.py per court, one shared registry
  b1.py compare --out B1DIR     keys of trees/ and rerun/ (sorted tree_id, node_key) must match
  b1.py planted --out B1DIR     harness suite on its fixture + court mutations on the sample shards
  b1.py bundle  --out B1DIR     sources.jsonl and bundle.json (written last, atomic rename)

Eligible: rows of the three claimed courts' decisions.csv whose source names a commit or release
(run.revision_of is not empty) and whose held text file exists. coe-ecthr is never opened."""
import argparse, csv, gzip, hashlib, json, os, random, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "compiler", "tests"), os.path.join(ROOT, "compiler", "frontends")]
from courts2 import run as R, bulk, common  # noqa: E402

CORPORA = "/data/lint/jud/corpora"
CSV_DIR = "/data/lint/ast-scratch/glc-f-courts-2/in"
CSV = {}  # court -> csv copy (overrides CSV_DIR/<court>.csv)
STAGE = None  # local copy of the held folders (same layout as CORPORA); files read and hashed there
REG_FROM = None  # preminted frozen registry folder (premint.py); copied into each fresh store
NAME_ROOT = None  # where the bundle folder is published (paths in bundle.json name it)
COURTS3 = ("br-tst", "hr-vsrh", "tr-danistay")
SEED, N = 20261215, 2000
MAIN = "c8b1eeddbc49de15df461fdcbdef700b6bb68baf"
HARNESS = MAIN
COUNT_BASIS = ("not_declared: decisions print no provision count; decisions.csv has no count field "
               "and the held plain-text files carry no markup or declaration field")


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def held(court):
    """Names present in the court's held text folders (one listing per known folder)."""
    dirs = {"br-tst": ["br-tst", "br-tst/texts"], "tr-danistay": ["tr-danistay"], "hr-vsrh": ["hr-vsrh/text"]}[court]
    out = set()
    for d in dirs:
        base = STAGE or CORPORA
        assert "coe-ecthr" not in d and not os.path.exists(os.path.join(base, d, "SEALED.md"))
        with os.scandir(os.path.join(base, d)) as it:
            out.update(d + "/" + e.name for e in it if e.name.endswith(".txt"))
    return out


def draw(ids):
    """The harness rule (glcv/baseline.py bundle_row): random.Random(seed).sample(eligible, N) over the
    eligible ids in their listed order, or all of them when there are N or fewer."""
    ids = list(ids)
    return random.Random(SEED).sample(ids, N) if len(ids) > N else ids


def native_lists(o):
    """bundle.json fields in the harness's own form: eligible and sample as lists of source-map ids
    (court/decision_id, eligible in file order), store as shard folders relative to the bundle."""
    with gzip.open(os.path.join(o, "eligible.txt.gz"), "rt", encoding="utf-8") as g:
        el = ["/".join(l.rstrip("\n").split("\t", 1)) for l in g if l.strip()]
    with open(os.path.join(o, "sample.txt"), encoding="utf-8") as f:
        sa = ["/".join(l.rstrip("\n").split("\t", 1)) for l in f if l.strip()]
    st = ["trees/%s/%s" % (c, s) for c in COURTS3
          for s in sorted(x for x in os.listdir(os.path.join(o, "trees", c)) if x.startswith("s"))]
    return el, sa, st


def prepare(o):
    csv.field_size_limit(10 ** 9)
    elig, pins, why = [], {}, {}
    for c in COURTS3:
        names, p = held(c), CSV.get(c) or os.path.join(CSV_DIR, c + ".csv")
        n = norev = nofile = 0
        with open(p, encoding="utf-8", newline="") as f:
            for k, r in enumerate(csv.DictReader(f)):
                n += 1
                if not R.revision_of(c, r):
                    norev += 1; continue
                rp = bulk.rel_path(c, r)
                if rp not in names:
                    nofile += 1; continue
                elig.append((c, r["decision_id"], k, rp))
        pins[c] = dict(csv=p, csv_sha256=sha_file(p), csv_rows=n,
                       corpus_csv="%s/%s/decisions.csv" % (CORPORA, c))
        why[c] = dict(rows=n, no_revision=norev, no_held_file=nofile, eligible=n - norev - nofile)
    elig.sort()
    lines = "".join("%s\t%s\n" % (c, i) for c, i, _, _ in elig).encode()
    with gzip.GzipFile(os.path.join(o, "eligible.txt.gz"), "wb", mtime=0) as g:
        g.write(lines)
    if os.path.exists(os.path.join(o, "seed.txt")):
        assert int(open(os.path.join(o, "seed.txt")).read()) == SEED, "seed differs from this folder's seed.txt"
    open(os.path.join(o, "seed.txt"), "w").write(str(SEED))
    ix = {"%s/%s" % (c, i): e for e in elig for c, i in [e[:2]]}
    samp = sorted(ix[x] for x in draw([x for x in ix]))
    with open(os.path.join(o, "sample.txt"), "w") as f:
        f.writelines("%s\t%s\n" % (c, i) for c, i, _, _ in samp)
    want = {}
    for c, i, k, rp in samp:
        want.setdefault(c, {})[k] = rp
    for c in COURTS3:
        rows = []
        with open(CSV.get(c) or os.path.join(CSV_DIR, c + ".csv"), encoding="utf-8", newline="") as f:
            for k, r in enumerate(csv.DictReader(f)):
                if k in want.get(c, {}):
                    rp = want[c][k]
                    rows.append(dict(r, _path=rp, _file=os.path.join(STAGE or CORPORA, rp), _row=k))
        with gzip.open(os.path.join(o, "in", c + ".jsonl.gz"), "wt", encoding="utf-8") as g:
            for r in rows:
                g.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")
        json.dump(dict(pins[c], sampled=len(rows), seed=SEED), open(os.path.join(o, "in", c + ".pin.json"), "w"),
                  sort_keys=True)
    meta = dict(eligible_rows=len(elig), eligible_sha256_of_uncompressed=hashlib.sha256(lines).hexdigest(),
                eligible_gz_sha256=sha_file(os.path.join(o, "eligible.txt.gz")),
                sample_sha256=sha_file(os.path.join(o, "sample.txt")), sample=len(samp),
                per_court=why, pins=pins,
                sample_per_court={c: len(want.get(c, {})) for c in COURTS3})
    json.dump(meta, open(os.path.join(o, "prepare.json"), "w"), indent=1, sort_keys=True)
    print(json.dumps(dict(eligible=len(elig), sample=len(samp), per=meta["sample_per_court"], why=why)))


def build(o, dest):
    d = os.path.join(o, dest)
    assert not os.path.exists(d), "fresh directory required: " + d
    os.makedirs(d)
    reg = os.path.join(d, "registry.jsonl")
    extra = []
    if REG_FROM:
        import shutil
        for f in ("registry.jsonl", "registry.jsonl.bind.jsonl", "registry.jsonl.bind.head", "idcount.json"):
            shutil.copyfile(os.path.join(REG_FROM, f), os.path.join(d, f))
        extra = ["--frozen", "--idcount", os.path.join(d, "idcount.json")]
    log = []
    for c in COURTS3:
        inp = os.path.join(o, "in", c + ".jsonl.gz")
        t0 = time.time()
        p = subprocess.run([sys.executable, os.path.join(HERE, "run.py"), "--court", c, "--sample", inp,
                            "--out", os.path.join(d, c), "--run", "run-courts2-b1", "--registry", reg,
                            "--pin", os.path.join(o, "in", c + ".pin.json")] + extra, capture_output=True, text=True)
        log.append(dict(court=c, rc=p.returncode, s=round(time.time() - t0, 1), tail=p.stdout[-400:], err=p.stderr[-400:]))
        if p.returncode:
            print(json.dumps(log[-1])); sys.exit(1)
    json.dump(log, open(os.path.join(d, "build_log.json"), "w"), indent=1)
    print(json.dumps([{k: x[k] for k in ("court", "rc", "s", "tail")} for x in log])[:1500])


def decision_acquisition(b, d):
    """The acquisition of a decision, joined by the decision's own key, never by text hash alone:
    among the acquisitions of the decision's source bytes, exactly one has the held path of this
    decision (<...>/<key>.txt). Equal texts under two decisions keep two paths (FLAG-20169)."""
    key = d["decision_id"].split("/", 1)[1]
    t = next(t for t in b.rows("tree") if t["tree_id"] == d["tree_id"])
    ren = next(r for r in b.rows("rendition") if r["rendition_id"] == t["rendition"])
    tx = next(x for x in b.rows("text") if x["text_sha256"] == ren["text"])
    cand = [a for a in b.rows("acquisition") if a["source_sha256"] == tx["source_sha256"]
            and (a["path"] == key + ".txt" or a["path"].endswith("/" + key + ".txt"))]
    if len(cand) != 1:
        raise ValueError("decision %s: %d acquisitions with its path" % (d["decision_id"], len(cand)))
    return cand[0]


def held_rows(o, c):
    """decision_id -> input row (with _path and _file) of the prepared input, if present."""
    p = os.path.join(o, "in", c + ".jsonl.gz")
    if not os.path.exists(p):
        return None
    with gzip.open(p, "rt") as f:
        return {r["decision_id"]: r for r in map(json.loads, f)}


def keyset(d):
    """Hashes of every binding a rerun must reproduce: decision -> tree, work, expression and
    acquisition (path, source); tree -> rendition, root, build spec; node -> tree, parent, ord,
    kind, content, subtree, segments. Stats must be present, one line per tree."""
    from glcv.bundle import Bundle
    pairs, trees, decs, nodes, stats = [], [], [], [], []
    for c in COURTS3:
        for s in sorted(os.listdir(os.path.join(d, c))):
            sd = os.path.join(d, c, s)
            b = Bundle.load(sd)
            pairs += [(n["tree_id"], n["node_key"]) for n in b.rows("node")]
            trees += [(t["tree_id"], t["work"], t["rendition"]) for t in b.rows("tree")]
            tfull = {t["tree_id"]: t for t in b.rows("tree")}
            for dr in b.rows("decision"):
                t = tfull.get(dr["tree_id"], {})
                a = decision_acquisition(b, dr)
                decs.append((dr["decision_id"], dr["tree_id"], dr.get("work") or "", dr.get("expression") or "",
                             t.get("rendition") or "", t.get("root_key") or "",
                             json.dumps(t.get("build_spec"), sort_keys=True),
                             a["acquisition_id"], a["path"], a["source_sha256"]))
            nodes += [(n["tree_id"], n["node_key"], n.get("parent_key") or "", str(n.get("ord")), n.get("kind") or "",
                       n.get("content_key") or "", n.get("subtree_key") or "",
                       json.dumps(n.get("segments"), sort_keys=True)) for n in b.rows("node")]
            p = os.path.join(sd, "stats.jsonl")
            stats += [json.loads(l) for l in open(p) if l.strip()] if os.path.exists(p) else []
    pairs.sort(); trees.sort(); decs.sort(); nodes.sort()
    h = lambda x: hashlib.sha256("\n".join("\t".join(p) for p in x).encode()).hexdigest()
    return dict(nodes=len(pairs), node_keys_sha256=h(pairs), trees=len(trees), trees_sha256=h(trees),
                decisions=len(decs), decisions_sha256=h(decs), node_rows_sha256=h(nodes),
                stats=len(stats), valid=sum(1 for s in stats if s.get("valid")),
                replay=sum(1 for s in stats if s.get("replay")), errors=sum(1 for s in stats if "error" in s),
                unparsed=sum(s.get("unparsed", 0) or 0 for s in stats))


SAME_FIELDS = ("node_keys_sha256", "trees_sha256", "decisions_sha256", "node_rows_sha256")


def compare(o):
    a, b = keyset(os.path.join(o, "trees")), keyset(os.path.join(o, "rerun"))
    same = all(a[f] == b[f] for f in SAME_FIELDS)
    stats_ok = all(x["stats"] == x["trees"] > 0 for x in (a, b))
    r = dict(trees=a, rerun=b, same_keys=same and stats_ok, same_bindings=same, stats_complete=stats_ok,
             compared=list(SAME_FIELDS))
    json.dump(r, open(os.path.join(o, "rerun_compare.json"), "w"), indent=1, sort_keys=True)
    print(json.dumps(r))


class NoOpportunity(Exception):
    """The slice has no applicable row for this fault."""


def _first(b, t, pred=lambda r: True):
    for r in b.rows(t):
        if pred(r):
            return r
    raise NoOpportunity(t)


def m_flip_source(b):
    s = b.rows("source")[0]; d = bytearray(b.blobs[s["source_sha256"]]); d[len(d) // 2] ^= 1
    b.blobs[s["source_sha256"]] = bytes(d)

def m_flip_text(b):
    t = b.rows("text")[0]; d = bytearray(b.blobs[t["text_sha256"]]); d[len(d) // 2] ^= 1
    b.blobs[t["text_sha256"]] = bytes(d)

def m_drop_acq(b):
    s = b.rows("source")[0]["source_sha256"]
    b.tables["acquisition"] = [a for a in b.rows("acquisition") if a["source_sha256"] != s]

def m_drop_revision(b):
    a = b.rows("acquisition")[0]
    for f in ("commit", "release", "retrieved_at", "revision_kind"):
        a.pop(f, None)

def m_role_span(b):
    p = _first(b, "party", lambda r: r.get("role_raw"))
    t, s, e = p["role_raw"]; p["role_raw"] = [t, s + 1, e + 3]

def m_party_name_span(b):
    p = _first(b, "party"); t, s, e = p["name_span"]; p["name_span"] = [t, s, e + 7]

def m_decision_prefix(b):
    d = b.rows("decision")[0]; d["decision_id"] = "xx-court/" + d["decision_id"].split("/", 1)[1]

def m_decision_tree(b):
    d = b.rows("decision")
    if len(d) < 2:
        raise NoOpportunity("decision pair")
    d[0]["tree_id"] = d[1]["tree_id"]

def m_node_key(b):
    n = _first(b, "node", lambda r: r["parent_key"]); n["node_key"] = "n:" + "0" * 64

def m_tree_key(b):
    t = b.rows("tree")[0]; t["build_spec"] = dict(t["build_spec"], rules="0" * 64)

def m_double_text(b):
    """A leaf's span widened over its next sibling: the same bytes under two nodes."""
    kids = {}
    for n in b.rows("node"):
        if n["parent_key"]:
            kids.setdefault(n["parent_key"], []).append(n)
    for ks in kids.values():
        ks = sorted(ks, key=lambda n: n["ord"])
        if len(ks) > 1 and ks[0]["segments"] and ks[1]["segments"]:
            ks[0]["segments"][0][2] = ks[1]["segments"][0][2]; return
    raise NoOpportunity("siblings")

def m_silent_gap(b):
    """Remove a nonblank UTF-8 suffix from the last leaf and all enclosing spans."""
    by = {n["node_key"]: n for n in b.rows("node")}
    kids = {}
    for n in b.rows("node"):
        kids.setdefault(n["parent_key"], []).append(n)
    for t in b.rows("tree"):
        n = by[t["root_key"]]
        chain = [n]
        while kids.get(n["node_key"]):
            n = max(kids[n["node_key"]], key=lambda x: x["ord"]); chain.append(n)
        sg = n["segments"]
        if not sg or not isinstance(sg[-1][2], int):
            continue
        th, end = sg[-1][0], sg[-1][2]
        data = b.blobs.get(th, b"")
        # The root can include final line endings that the last leaf omits.
        last = len(data.rstrip())
        if last > end or last - sg[-1][1] < 16:
            continue
        cut = last - 8
        while data[cut] & 0xc0 == 0x80:
            cut -= 1
        if not all(x["segments"] and x["segments"][-1][0] == th
                   and x["segments"][-1][1] < cut < last <= x["segments"][-1][2] for x in chain):
            continue
        for x in chain:
            x["segments"][-1][2] = cut
        return
    raise NoOpportunity("tree ending in a leaf without trailing blanks")


def m_root_trim_ws(b):
    """Trim a white-space-only tail (or, failing that, head) from a root and every node reaching it."""
    for t in b.rows("tree"):
        root = _first(b, "node", lambda r: r["node_key"] == t["root_key"])
        sg = root and root["segments"]
        if not sg or len(sg) != 1:
            continue
        th, s0, e0 = sg[0][0], sg[0][1], sg[0][2]
        data = b.blobs.get(th, b"")
        tail = len(data) - len(data.rstrip())
        head = len(data) - len(data.lstrip())
        if tail and e0 == len(data):
            cut = len(data) - tail
            for n in b.rows("node"):
                if n["tree_id"] == t["tree_id"]:
                    for x in n["segments"] or []:
                        if x[0] == th and x[2] > cut:
                            x[2] = max(cut, x[1])
            return
        if head and s0 == 0:
            for n in b.rows("node"):
                if n["tree_id"] == t["tree_id"]:
                    for x in n["segments"] or []:
                        if x[0] == th and x[1] < head:
                            x[1] = min(head, x[2])
            return
    raise NoOpportunity("no root text with white space at an edge")


def core_tree_replay(b):
    """Trees whose tree_id differs from the core's tree_key(work, expression, rendition, digests)."""
    from compiler.ids import keys as K
    bad = []
    for t in b.rows("tree"):
        bs = dict(t.get("build_spec") or {})
        ex = bs.pop("expression", "")
        try:
            ok = K.tree_key(t.get("work"), ex, t.get("rendition"), bs) == t["tree_id"]
        except Exception:
            ok = False
        if not ok:
            bad.append(t["tree_id"])
    return bad


def m_kind_changed(b):
    """A child node's kind changed to another decision kind: its subtree key no longer recomputes."""
    n = _first(b, "node", lambda r: r["parent_key"] and r["kind"] == "paragraph"); n["kind"] = "note"


def m_child_kind_changed(b):
    """A node's own kind changed where it has children: own and parent subtree keys stale."""
    par = {r["parent_key"] for r in b.rows("node") if r["parent_key"]}
    n = _first(b, "node", lambda r: r["parent_key"] and r["node_key"] in par and r["kind"] != "facts")
    n["kind"] = "facts"


def m_ord_swap(b):
    n = _first(b, "node", lambda r: r["parent_key"] and r["ord"] == 2); n["ord"] = 1

COURT_FAULTS = [
    ("flip_source_byte", "C01_source_hash", m_flip_source),
    ("flip_text_byte", "C01_text_hash", m_flip_text),
    ("drop_acquisition", "C01_acquisition", m_drop_acq),
    ("drop_acquisition_revision", "C01_acquisition", m_drop_revision),
    ("wrong_role_raw_span", "K03_parties", m_role_span),
    ("wrong_party_name_span", "K03_parties", m_party_name_span),
    ("decision_id_prefix", "K01_decision", m_decision_prefix),
    ("decision_tree_swapped", "K01_decision", m_decision_tree),
    ("node_key_replaced", "C04_keys", m_node_key),
    ("tree_spec_changed", "C04_keys", m_tree_key),
    ("double_text", "C03_sibling_overlap", m_double_text),
    ("silent_unparsed_gap", "C03_replay", m_silent_gap),
    ("root_trim_ws_tail", "C03_replay_exact", m_root_trim_ws),
    ("ord_duplicate", "C03_ord", m_ord_swap),
    ("node_kind_changed", "C04_keys", m_kind_changed),
    ("parent_kind_changed", "C04_keys", m_child_kind_changed),
]


def _slice_ids(base):
    ids = sorted(x["tree_id"] for x in base.rows("tree"))
    keep = set(ids[:40])
    # Include a role if possible, otherwise a name. Never borrow from another court.
    parties = base.rows("party")
    nodes = {p["node"] for p in parties if p.get("role_raw")} or {p["node"] for p in parties}
    if nodes:
        eligible = {n["tree_id"] for n in base.rows("node") if n["node_key"] in nodes}
        if eligible and keep and keep.isdisjoint(eligible):
            keep.remove(max(keep))
            keep.add(min(eligible))
    return keep


def planted(o, only_probe=False):
    from glcv import planted as P
    from glcv.bundle import Bundle
    from glcv.checks import run_all
    from courts2.exact import court_checks
    from fixtures.synth import build as fx
    clean_ok, rows = P.run_suite(fx())
    harness = dict(clean_ok=clean_ok, faults=len(rows), rejected=sum(r["rejected"] for r in rows),
                   not_rejected=[r["fault"] for r in rows if not r["rejected"]])
    court = []
    for c in COURTS3:
        sd = os.path.join(o, "trees", c, "s00")
        base = Bundle.load(sd)
        keep = _slice_ids(base)
        sub = Bundle(dict(base.manifest), {}, {}, None)
        for tb in base.tables:
            rows_ = base.rows(tb)
            if tb == "tree" or tb == "node" or tb == "decision":
                rows_ = [r for r in rows_ if r["tree_id"] in keep]
            sub.tables[tb] = [json.loads(json.dumps(r)) for r in rows_]
        nk = set(n["node_key"] for n in sub.rows("node"))
        ren = set(t_["rendition"] for t_ in sub.rows("tree"))
        sub.tables["rendition"] = [r for r in sub.rows("rendition") if r["rendition_id"] in ren]
        th = set(r["text"] for r in sub.rows("rendition"))
        sub.tables["text"] = [r for r in sub.rows("text") if r["text_sha256"] in th]
        sh = set(r["source_sha256"] for r in sub.rows("text"))
        sub.tables["source"] = [r for r in sub.rows("source") if r["source_sha256"] in sh]
        sub.manifest["inventory"] = [r["source_sha256"] for r in sub.rows("source")]
        sub.tables["acquisition"] = [r for r in sub.rows("acquisition") if r["source_sha256"] in sh]
        for tb in ("party", "opinion", "docket", "decision_citation", "official_id"):
            if tb in sub.tables:
                sub.tables[tb] = [r for r in sub.rows(tb) if r.get("node", next(iter(nk))) in nk]
        if "reference" in sub.tables:  # a reference belongs to the slice of its citing node
            sub.tables["reference"] = [r for r in sub.rows("reference") if r.get("from_key") in nk]
        sub.blobs = {k: v for k, v in base.blobs.items() if k in th or k in sh}
        cres = run_all(sub)[0] + court_checks(sub)
        clean = {r["check"]: r["ok"] for r in cres}
        c_ok = [r["check"] for r in cres if r["ok"] is not True]
        core0 = core_tree_replay(sub)
        for name, check, fn in COURT_FAULTS:
            m = sub.copy()
            rej, also, err, missing, core = False, [], None, None, None
            try:
                fn(m)
                res = run_all(m)[0] + court_checks(m)
                got = {r["check"]: r["ok"] for r in res}
                also = sorted(k for k, v in got.items() if v is False and k != check)
                if any(isinstance(x, str) and x.startswith("check raised:")
                       for r in res for x in r.get("examples", [])):
                    err = "checker exception"
                elif check not in clean or check not in got:
                    err = "missing check"
                else:
                    rej = not c_ok and clean[check] is True and got[check] is False
                core = core_tree_replay(m)
            except NoOpportunity as e:
                missing = str(e)
            except Exception as e:
                err = repr(e)[:160]
            court.append(dict(court=c, fault=name, check=check, rejected=rej, also=also, error=err,
                              missing=missing, clean_fails=c_ok, clean_core_replay_bad=len(core0),
                              core_replay_rejects=None if core is None else bool(core) and not core0))
    r = dict(harness=harness, court=court, court_rejected=sum(x["rejected"] for x in court),
             court_missing=sum(x["missing"] is not None for x in court), court_faults=len(court))
    json.dump(r, open(os.path.join(o, "planted.json"), "w"), indent=1, sort_keys=True)
    print(json.dumps(dict(harness=harness, court_rejected=r["court_rejected"], court_faults=len(court),
                          court_missing=r["court_missing"], missed=[(x["court"], x["fault"], x["also"], x["error"]) for x in court if not x["rejected"]],
                          clean_fails=sorted(set(f for x in court for f in x["clean_fails"])))))


def git(*a):
    return subprocess.run(["git", "-C", ROOT] + list(a), capture_output=True, text=True).stdout.strip()


def shard_commits(o, commit):
    """FLAG-20197: every shard manifest of trees/ and rerun/ names the declared commit and a clean
    worktree; a bundle is never written otherwise."""
    bad = []
    for d in ("trees", "rerun"):
        for c in COURTS3:
            cd = os.path.join(o, d, c)
            if not os.path.isdir(cd):
                bad.append((d, c, None, "missing", None))
                continue
            for s in sorted(x for x in os.listdir(cd) if x.startswith("s")):
                m = json.load(open(os.path.join(cd, s, "manifest.json")))
                if m.get("commit") != commit or m.get("worktree_dirty") is not False:
                    bad.append((d, c, s, m.get("commit"), m.get("worktree_dirty")))
            if not any(x.startswith("s") for x in os.listdir(cd)):
                bad.append((d, c, None, "no shard", None))
    if bad:
        raise SystemExit("shard manifests disagree with commit %s: %s" % (commit, bad[:6]))


def shard_decisions(sd):
    from glcv.bundle import Bundle
    return [d["decision_id"].split("/", 1)[1] for d in Bundle.load(sd).rows("decision")]


def sample_coverage(o, read=shard_decisions):
    """FLAG-20200: for each court, the decisions in trees/ and in rerun/ are exactly the drawn
    sample rows of that court (sample.txt), each once; a bundle is never written otherwise."""
    want = {c: [] for c in COURTS3}
    for line in open(os.path.join(o, "sample.txt")):
        c, i = line.rstrip("\n").split("\t")
        want.setdefault(c, []).append(i)
    bad = []
    for d in ("trees", "rerun"):
        for c in COURTS3:
            cd = os.path.join(o, d, c)
            got = []
            if os.path.isdir(cd):
                for s in sorted(x for x in os.listdir(cd) if x.startswith("s")):
                    got += read(os.path.join(cd, s))
            if sorted(got) != sorted(want[c]) or len(set(got)) != len(got):
                bad.append((d, c, len(want[c]), len(got), len(set(want[c]) - set(got)), len(set(got) - set(want[c]))))
    extra = sorted(set(want) - set(COURTS3))
    if extra:
        bad.append(("sample", extra))
    if bad:
        raise SystemExit("shard decisions differ from the drawn sample (dir, court, want, got, absent, extra): %s" % bad[:6])


def bundle(o):
    from glcv.bundle import Bundle
    prep = json.load(open(os.path.join(o, "prepare.json")))
    cmpr = json.load(open(os.path.join(o, "rerun_compare.json")))
    pl = json.load(open(os.path.join(o, "planted.json")))
    out, checked = [], 0
    for c in COURTS3:
        held = held_rows(o, c)
        for s in sorted(x for x in os.listdir(os.path.join(o, "trees", c)) if x.startswith("s")):
            sd = os.path.join(o, "trees", c, s); b = Bundle.load(sd)
            for d in b.rows("decision"):
                a = decision_acquisition(b, d)
                path = os.path.join(CORPORA, a["path"])
                if held is not None:
                    r = held[d["decision_id"].split("/", 1)[1]]
                    assert r["_path"] == a["path"], (d["decision_id"], r["_path"], a["path"])
                    assert sha_file(r.get("_file") or path) == a["source_sha256"], d["decision_id"]
                    checked += 1
                out.append(dict(id=d["decision_id"], tree_id=d["tree_id"], source_sha256=a["source_sha256"],
                                acquisition_id=a["acquisition_id"], path=path, shard=os.path.relpath(sd, o),
                                stated_provisions=None, count_basis=COUNT_BASIS))
    out.sort(key=lambda r: r["id"])
    with open(os.path.join(o, "sources.jsonl"), "w") as f:
        for r in out:
            f.write(json.dumps(r, sort_keys=True) + "\n")
    commit = git("rev-parse", "HEAD")
    shard_commits(o, commit)
    sample_coverage(o)
    from courts2 import canon_check
    canon = []
    for c in COURTS3:
        for s in sorted(x for x in os.listdir(os.path.join(o, "trees", c)) if x.startswith("s")):
            canon.append(canon_check.check(os.path.join(o, "trees", c, s)))
    el, sa, st = native_lists(o)
    o_local, o = o, NAME_ROOT or o
    bl = dict(
        branch="glc-f-courts-2", commit=commit, worktree_dirty=bool(git("status", "--porcelain", "compiler")),
        harness=HARNESS, identity=common.CORE_PIN, main=MAIN, ids_tree=git("rev-parse", "HEAD:compiler/ids"), parser=common.PARSER, key_spec=common.KEY_SPEC,
        courts=list(COURTS3),
        eligible=el, sample=sa, store=st, source_map="sources.jsonl",
        eligible_file=dict(file=os.path.join(o, "eligible.txt.gz"), sha256_gz=prep["eligible_gz_sha256"],
                      sha256_uncompressed=prep["eligible_sha256_of_uncompressed"], rows=prep["eligible_rows"],
                      format="court<TAB>decision_id, sorted"),
        eligible_method=("rows of each claimed court's decisions.csv (copies pinned by sha256 below) whose source "
                         "names a commit or release (courts2/run.py revision_of not empty) and whose held text "
                         "file exists (courts2/bulk.py rel_path under %s); coe-ecthr never opened" % CORPORA),
        eligible_per_court=prep["per_court"], input_pins=prep["pins"],
        seed=SEED, sample_method=("random.Random(%d).sample(eligible, %d) over the eligible ids in the order listed "
                                  "(sorted court/decision_id), or all when fewer; the harness rule (glcv/baseline.py); "
                                  "sample.txt holds the drawn rows sorted" % (SEED, N)),
        sample_file=dict(file=os.path.join(o, "sample.txt"), sha256=prep["sample_sha256"], rows=prep["sample"],
                    per_court=prep["sample_per_court"]),
        store_root=os.path.join(o, "trees"),
        registry=os.path.join(o, "trees", "registry.jsonl"),
        source_map_detail=dict(file=os.path.join(o, "sources.jsonl"), sha256=sha_file(os.path.join(o_local, "sources.jsonl")),
                        rows=len(out), input_checked=checked, join="decision key -> acquisition path (decision_acquisition); each path and file sha256 checked against the prepared input row",
                        fields=["id", "tree_id", "source_sha256", "acquisition_id", "path", "shard",
                                               "stated_provisions", "count_basis"]),
        stated_counts=dict(status="N/A", reason=COUNT_BASIS),
        rerun=dict(command=("cd <clone at %s> && /data/lint/venv/bin/python compiler/frontends/courts2/b1.py "
                            "build --out %s --dest <fresh dir name>" % (commit, o)),
                   compared=("sha256 of sorted (tree_id, node_key); (tree_id, work, rendition); decision -> tree, work, expression, "
                             "rendition, root, build spec, acquisition, path, source; node -> tree, parent, ord, kind, "
                             "content, subtree, segments; stats one line per tree"),
                   result=cmpr),
        planted=dict(file=os.path.join(o, "planted.json"), harness=pl["harness"],
                     court_rejected=pl["court_rejected"], court_faults=pl["court_faults"],
                     court_missing=pl.get("court_missing"),
                     core_tree_replay="tree_id recomputed with the core tree_key per mutant (core_replay_rejects)"),
        node_keys=dict(core_recomputed=all(canon), shards=len(canon), method="courts2/canon_check.py: n = keys.node_key(t, root-relative ord path, root []), b = keys.subtree_key(c, kind, read state, ordered child (kind, b)), parent links both ways; FLAG-70212"),
        made=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    if REG_FROM:
        bl.update(registry_frozen=dict(source=REG_FROM, premint=json.load(open(os.path.join(REG_FROM, "premint.json"))),
                                       note="preminted for the full pass; every store copies it and mints nothing new"),
                  stage=dict(local_copy=STAGE, note="held files read from a local copy of %s; each sampled file's "
                                                     "sha256 is checked on that copy; paths name the held file under %s" % (CORPORA, CORPORA)),
                  built_in=o_local, published_at=o)
    tmp = os.path.join(o_local, "bundle.json.tmp")
    json.dump(bl, open(tmp, "w"), indent=1, sort_keys=True)
    os.replace(tmp, os.path.join(o_local, "bundle.json"))
    print(json.dumps(dict(commit=commit, sources=len(out), dirty=bl["worktree_dirty"])))


def main():
    global STAGE, REG_FROM, NAME_ROOT, SEED
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=["prepare", "build", "compare", "planted", "bundle"])
    ap.add_argument("--out", required=True)
    ap.add_argument("--dest", default="trees")
    ap.add_argument("--seed", type=int, help="seed of the draw (default %d)" % SEED)
    ap.add_argument("--stage", help="local copy of the held folders")
    ap.add_argument("--reg-from", help="preminted registry folder (frozen)")
    ap.add_argument("--name-root", help="folder the bundle is published at")
    ap.add_argument("--csv", action="append", default=[], help="court=path of the pinned csv copy")
    a = ap.parse_args()
    sf = os.path.join(a.out, "seed.txt")
    if a.seed is not None:
        SEED = a.seed
    elif os.path.exists(sf):
        SEED = int(open(sf).read())
    STAGE = a.stage and os.path.abspath(a.stage)
    REG_FROM = a.reg_from and os.path.abspath(a.reg_from)
    NAME_ROOT = a.name_root
    for x in a.csv:
        c, _, p = x.partition("=")
        CSV[c] = os.path.abspath(p)
    os.makedirs(os.path.join(a.out, "in"), exist_ok=True)
    {"prepare": lambda: prepare(a.out), "build": lambda: build(a.out, a.dest), "compare": lambda: compare(a.out),
     "planted": lambda: planted(a.out), "bundle": lambda: bundle(a.out)}[a.step]()


if __name__ == "__main__":
    main()
