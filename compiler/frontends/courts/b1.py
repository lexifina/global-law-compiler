"""B1 evidence for the court decisions adapter (glc-f-courts).

  python -m compiler.frontends.courts.b1 prepare --out B1DIR   eligible list, seeded draw of 2,000, pinned inputs
  python -m compiler.frontends.courts.b1 build   --out B1DIR --dest trees|rerun   in-process, one shared registry
  python -m compiler.frontends.courts.b1 compare --out B1DIR   bindings of trees/ and rerun/ must match
  python -m compiler.frontends.courts.b1 planted --out B1DIR   harness suite on its fixture + court mutations
  python -m compiler.frontends.courts.b1 bundle  --out B1DIR   sources.jsonl and bundle.json (written last, atomic)

Eligible: rows of each claimed court's decisions.csv (read once from the held corpus, pinned by sha256) whose
held file resolves (inventory.resolve, the bulk build's own rule) and whose source record names a commit,
release or retrieval time (adapter.provenance). coe-ecthr and any folder with SEALED.md are never opened."""
import argparse, gzip, hashlib, json, os, random, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path[:0] = [ROOT, os.path.join(ROOT, "compiler", "tests")]
from compiler.frontends.courts import adapter, ident, inventory, run as R  # noqa: E402
from compiler.ids import keys as K  # noqa: E402

COURTS = ("br-stj", "ch-bger", "cz-ns", "cz-us", "de-bgh", "fr-ce", "nl-crvb", "nl-rvs", "pt-sta", "pt-stj", "pt-tc")
SEED, N = 20261216, 2000
# The harness is the tracked compiler/tests/glcv (+ fixtures) at the built commit, read from git. A hardcoded
# pin (c06f2ff) declared an older harness than the one that ran in b1v3 (glcv f523c07).
HARNESS_PATHS = ("compiler/tests/glcv", "compiler/tests/fixtures")


def harness_pin():
    """Last commit touching each harness path at HEAD and its tree hash; "harness" is the glcv commit."""
    out = {}
    for pth in HARNESS_PATHS:
        out[pth] = dict(commit=git("log", "-1", "--format=%H", "HEAD", "--", pth), tree=git("rev-parse", "HEAD:" + pth))
    return dict(harness=out[HARNESS_PATHS[0]]["commit"], paths=out)
RUN = "run-courts-b1"
COUNT_BASIS = ("not_declared: decisions print no provision count; decisions.csv has no count field "
               "and the held text files carry no declaration field")


def sha_file(p):
    return R.file_sha(p)


def revision_kind(court, row):
    prov = adapter.provenance(row, None, court)
    return next((f for f in K.REVISION_KINDS if prov.get(f)), None)


def eligible_of(court, rows, excluded=None):
    """(eligible [(decision_id, row index, abs path)], counts). Rows sorted by decision_id first.
    excluded, when given, receives (court, decision_id, reason) for every row left out (B1.3)."""
    out, norev, nofile = [], 0, 0
    ex = excluded if excluded is not None else []
    for k, r in enumerate(R.select(rows)):
        p = inventory.resolve(court, r)
        did = (r.get("decision_id") or "").strip()
        if p is None:
            nofile += 1; ex.append((court, did, "no held file for row")); continue
        if revision_kind(court, r) is None:
            norev += 1; ex.append((court, did, "no revision: " + adapter.GAP)); continue
        out.append(((r.get("decision_id") or "").strip(), k, p))
    return out, dict(rows=len(rows), no_held_file=nofile, no_revision=norev, eligible=len(out))


def prepare(o):
    elig, pins, why, sorted_rows, excl = [], {}, {}, {}, []
    for c in COURTS:
        assert not inventory.excluded(c), c
        csvp = os.path.join(inventory.ROOT, c, "decisions.csv")
        sha = sha_file(csvp)
        _, rows = inventory.table(c)
        assert sha_file(csvp) == sha, "decisions.csv changed while read: " + c
        e, why[c] = eligible_of(c, rows, excl)
        elig += [(c, i, k, p) for i, k, p in e]
        sorted_rows[c] = R.select(rows)
        amb = sorted(inventory.ambiguous_ids(rows))
        ap = os.path.join(o, "in", c + ".ambiguous.json")
        json.dump(amb, open(ap, "w"), ensure_ascii=False)
        pins[c] = dict(csv=csvp, csv_sha256=sha, csv_rows=len(rows), ambiguous=ap, ambiguous_values=len(amb),
                       ambiguous_sha256=sha_file(ap))
    elig.sort()
    lines = "".join("%s\t%s\n" % (c, i) for c, i, _, _ in elig).encode()
    with gzip.GzipFile(os.path.join(o, "eligible.txt.gz"), "wb", mtime=0) as g:
        g.write(lines)
    excl.sort()
    xl = "".join("%s\t%s\t%s\n" % x for x in excl).encode()
    with gzip.GzipFile(os.path.join(o, "excluded.txt.gz"), "wb", mtime=0) as g:
        g.write(xl)
    draw = random.Random(SEED).sample(range(len(elig)), min(N, len(elig)))
    samp = sorted(elig[j] for j in draw)
    with open(os.path.join(o, "sample.txt"), "w") as f:
        f.writelines("%s\t%s\n" % (c, i) for c, i, _, _ in samp)
    per = {}
    for c, i, k, p in samp:
        r = dict(sorted_rows[c][k])
        assert (r.get("decision_id") or "").strip() == i
        r.update(_file=p, _path=os.path.relpath(p, inventory.ROOT), _row=k, _sha256=sha_file(p))
        per.setdefault(c, []).append(r)
    for c in COURTS:
        with gzip.GzipFile(os.path.join(o, "in", c + ".jsonl.gz"), "wb", mtime=0) as g:
            for r in per.get(c, []):
                g.write((json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n").encode())
        pins[c]["sampled"] = len(per.get(c, []))
        pins[c]["sample_rows_sha256"] = sha_file(os.path.join(o, "in", c + ".jsonl.gz"))
    meta = dict(eligible_rows=len(elig), eligible_sha256_of_uncompressed=hashlib.sha256(lines).hexdigest(),
                eligible_gz_sha256=sha_file(os.path.join(o, "eligible.txt.gz")),
                excluded_rows=len(excl), excluded_sha256_of_uncompressed=hashlib.sha256(xl).hexdigest(),
                excluded_gz_sha256=sha_file(os.path.join(o, "excluded.txt.gz")),
                sample_sha256=sha_file(os.path.join(o, "sample.txt")), sample=len(samp), seed=SEED,
                per_court=why, pins=pins, sample_per_court={c: len(per.get(c, [])) for c in COURTS})
    json.dump(meta, open(os.path.join(o, "prepare.json"), "w"), indent=1, sort_keys=True)
    print(json.dumps(dict(eligible=len(elig), sample=len(samp), per=meta["sample_per_court"], why=why))[:3000])


def sample_rows(o, c):
    p = os.path.join(o, "in", c + ".jsonl.gz")
    with gzip.open(p, "rt", encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def build(o, dest):
    """One shard s00 per court (the sample has under 2,000 rows per court), one registry for all courts.
    Each input row's file is checked: it resolves to the prepared path and its sha256 is unchanged."""
    prep = json.load(open(os.path.join(o, "prepare.json")))
    d = os.path.join(o, dest)
    assert not os.path.exists(d), "fresh directory required: " + d
    os.makedirs(d)
    minter = ident.Minter(os.path.join(d, "registry.jsonl"))
    log = []
    for c in COURTS:
        pin = prep["pins"][c]
        assert sha_file(pin["ambiguous"]) == pin["ambiguous_sha256"], c
        amb = frozenset(json.load(open(pin["ambiguous"])))
        rows = sample_rows(o, c)
        sel = []
        for r in rows:
            assert inventory.resolve(c, r) == r["_file"], (c, r["decision_id"])
            assert sha_file(r["_file"]) == r["_sha256"], ("held file changed", c, r["decision_id"])
            sel.append({k: v for k, v in r.items() if not k.startswith("_")})
        sel = R.select(sel)
        if not sel:
            continue
        t0 = time.time()
        out = os.path.join(d, c, "s00")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        m = R.write_shard(c, pin["csv_rows"], sel, out, RUN, "s00", pin["csv_sha256"],
                          "b1 sample (seed %d), %d rows" % (SEED, len(sel)), minter, amb)
        log.append(dict(court=c, rows=len(sel), s=round(time.time() - t0, 1), trees=m["trees"]["emitted"],
                        valid=m["trees"]["validator_ok"], replay=m["trees"]["replay_ok"], bundle_ok=m["bundle_ok"],
                        failed=[k for k, v in m["verdicts"].items() if not v["ok"]]))
    json.dump(log, open(os.path.join(d, "build_log.json"), "w"), indent=1)
    print(json.dumps(log)[:3000])


def decision_acquisition(b, d):
    """The acquisition of a decision, joined by the decision's own key, never by text hash alone: among the
    acquisitions of the tree's source bytes exactly one has a held path whose file name is <key>.<ext>."""
    key = d["decision_id"].split("/", 1)[1]
    t = next(t for t in b.rows("tree") if t["tree_id"] == d["tree_id"])
    ren = next(r for r in b.rows("rendition") if r["rendition_id"] == t["rendition"])
    acq = {a["acquisition_id"]: a for a in b.rows("acquisition")}
    bound = (d.get("ext") or {}).get("acquisition")
    if bound is not None:   # FLAG-70305: explicit binding, validated against a matching (text, acquisition) row
        if bound in acq and any(x["text_sha256"] == ren["text"] and x["acquisition"] == bound
                                and x["source_sha256"] == acq[bound]["source_sha256"] for x in b.rows("text")):
            return acq[bound]
        raise ValueError("decision %s: bound acquisition %s has no matching text row" % (d["decision_id"], bound))
    cand = [acq[x["acquisition"]] for x in b.rows("text") if x["text_sha256"] == ren["text"]
            and x["acquisition"] in acq and acq[x["acquisition"]]["source_sha256"] == x["source_sha256"]
            and os.path.splitext(os.path.basename(acq[x["acquisition"]]["path"]))[0] == key]
    if len(cand) != 1:
        raise ValueError("decision %s: %d acquisitions with its path" % (d["decision_id"], len(cand)))
    return cand[0]


def shards(d, c):
    cd = os.path.join(d, c)
    return [os.path.join(cd, s) for s in sorted(os.listdir(cd)) if s.startswith("s") and not s.endswith(".tmp")] \
        if os.path.isdir(cd) else []


def keyset(d):
    """Hashes of every binding a rerun must reproduce: decision -> tree, work, expression, rendition, root,
    build spec, acquisition (id, path, source); tree -> work, rendition; node -> tree, parent, ord, kind, content,
    subtree, segments. Stats must be present, one line per attempted row, one tree per emitted line."""
    from glcv.bundle import Bundle
    pairs, trees, decs, nodes, stats = [], [], [], [], []
    for c in COURTS:
        for sd in shards(d, c):
            b = Bundle.load(sd)
            pairs += [(n["tree_id"], n["node_key"]) for n in b.rows("node")]
            trees += [(t["tree_id"], t.get("work") or "", t["rendition"]) for t in b.rows("tree")]
            tfull = {t["tree_id"]: t for t in b.rows("tree")}
            ren = {r["rendition_id"]: r for r in b.rows("rendition")}
            for dr in b.rows("decision"):
                t = tfull.get(dr["tree_id"], {})
                r = ren.get(t.get("rendition"), {})
                a = decision_acquisition(b, dr)
                decs.append((dr["decision_id"], dr["tree_id"], r.get("work") or "", r.get("expression") or "",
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
    em = [s for s in stats if "error" not in s]
    return dict(nodes=len(pairs), node_keys_sha256=h(pairs), trees=len(trees), trees_sha256=h(trees),
                decisions=len(decs), decisions_sha256=h(decs), node_rows_sha256=h(nodes),
                stats=len(stats), stats_emitted=len(em), validator_ok=sum(1 for s in em if s.get("validator_ok")),
                replay_ok=sum(1 for s in em if s.get("replay") == "ok"), errors=len(stats) - len(em),
                unparsed=sum(s.get("unparsed", 0) or 0 for s in em),
                provisions=sum(s.get("provisions", 0) or 0 for s in em))


SAME_FIELDS = ("node_keys_sha256", "trees_sha256", "decisions_sha256", "node_rows_sha256")


def compare(o):
    a, b = keyset(os.path.join(o, "trees")), keyset(os.path.join(o, "rerun"))
    same = all(a[f] == b[f] for f in SAME_FIELDS)
    stats_ok = all(x["stats_emitted"] == x["trees"] == x["decisions"] > 0 for x in (a, b))
    r = dict(trees=a, rerun=b, same_keys=same and stats_ok, same_bindings=same, stats_complete=stats_ok,
             compared=list(SAME_FIELDS))
    json.dump(r, open(os.path.join(o, "rerun_compare.json"), "w"), indent=1, sort_keys=True)
    print(json.dumps(dict(same_keys=r["same_keys"], trees=a["trees"], nodes=a["nodes"], stats=a["stats"]))[:2000])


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

def m_ord_swap(b):
    n = _first(b, "node", lambda r: r["parent_key"] and r["ord"] == 2); n["ord"] = 1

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


def core_tree_replay(b):
    """Trees whose tree_id differs from the core's tree_key(work, expression, rendition, digests)."""
    ren = {r["rendition_id"]: r for r in b.rows("rendition")}
    bad = []
    for t in b.rows("tree"):
        bs = dict(t.get("build_spec") or {})
        ex = bs.pop("expression", "")
        w = t.get("work") or ren.get(t.get("rendition"), {}).get("work")
        try:
            ok = K.tree_key(w, ex, t.get("rendition"), bs) == t["tree_id"]
        except Exception:
            ok = False
        if not ok:
            bad.append(t["tree_id"])
    return bad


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
    ("ord_duplicate", "C03_ord", m_ord_swap),
]


def _slice_ids(base):
    ids = sorted(x["tree_id"] for x in base.rows("tree"))
    keep = set(ids[:40])
    parties = base.rows("party")
    nodes = {p["node"] for p in parties if p.get("role_raw")} or {p["node"] for p in parties}
    if nodes:
        elig = {n["tree_id"] for n in base.rows("node") if n["node_key"] in nodes}
        if elig and keep and keep.isdisjoint(elig):
            keep.remove(max(keep)); keep.add(min(elig))
    # A mutation must start from a valid slice. Resolved citations can point
    # outside the initial forty, including through another retained target.
    by_id = {d['decision_id']: d['tree_id'] for d in base.rows('decision')}
    owner = {n['node_key']: n['tree_id'] for n in base.rows('node')}
    links = {}
    for ref in base.rows('reference'):
        target = by_id.get(ref.get('target_decision'))
        if target:
            links.setdefault(owner.get(ref.get('from_key')), set()).add(target)
    todo = list(keep)
    while todo:
        for target in links.get(todo.pop(), ()):
            if target not in keep:
                keep.add(target)
                todo.append(target)
    return keep


def _slice(base):
    from glcv.bundle import Bundle
    keep = _slice_ids(base)
    sub = Bundle(dict(base.manifest), {}, {}, None)
    for tb in base.tables:
        rs = base.rows(tb)
        if tb in ("tree", "node", "decision"):
            rs = [r for r in rs if r["tree_id"] in keep]
        sub.tables[tb] = [json.loads(json.dumps(r)) for r in rs]
    nk = set(n["node_key"] for n in sub.rows("node"))
    ren = set(t["rendition"] for t in sub.rows("tree"))
    sub.tables["rendition"] = [r for r in sub.rows("rendition") if r["rendition_id"] in ren]
    th = set(r["text"] for r in sub.rows("rendition"))
    sub.tables["text"] = [r for r in sub.rows("text") if r["text_sha256"] in th]
    sh = set(r["source_sha256"] for r in sub.rows("text"))
    sub.tables["source"] = [r for r in sub.rows("source") if r["source_sha256"] in sh]
    sub.manifest["inventory"] = [r["source_sha256"] for r in sub.rows("source")]
    sub.tables["acquisition"] = [r for r in sub.rows("acquisition") if r["source_sha256"] in sh]
    for tb in ("party", "opinion", "docket", "decision_citation", "official_id", "reference", "notread"):
        if tb in sub.tables:
            sub.tables[tb] = [r for r in sub.rows(tb) if r.get("node", r.get("from_key")) is None or r.get("node", r.get("from_key")) in nk]
    sub.blobs = {k: v for k, v in base.blobs.items() if k in th or k in sh}
    return sub


def planted(o):
    from glcv import planted as P
    from glcv.bundle import Bundle
    from glcv.checks import run_all
    from fixtures.synth import build as fx
    clean_ok, rows = P.run_suite(fx())
    harness = dict(clean_ok=clean_ok, faults=len(rows), rejected=sum(r["rejected"] for r in rows),
                   not_rejected=[r["fault"] for r in rows if not r["rejected"]])
    court = []
    for c in COURTS:
        sd = os.path.join(o, "trees", c, "s00")
        if not os.path.isdir(sd):
            continue
        sub = _slice(Bundle.load(sd))
        cres = run_all(sub)[0]
        clean = {r["check"]: r["ok"] for r in cres}
        c_ok = [r["check"] for r in cres if r["ok"] is not True]
        core0 = core_tree_replay(sub)
        for name, check, fn in COURT_FAULTS:
            m = sub.copy()
            rej, also, err, missing, core = False, [], None, None, None
            try:
                fn(m)
                res = run_all(m)[0]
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
    applicable = [x for x in court if x["missing"] is None]
    r = dict(harness=harness, court=court, court_faults=len(court), court_missing=len(court) - len(applicable),
             court_applicable=len(applicable), court_rejected=sum(x["rejected"] for x in applicable))
    json.dump(r, open(os.path.join(o, "planted.json"), "w"), indent=1, sort_keys=True)
    print(json.dumps(dict(harness=harness, court_rejected=r["court_rejected"], applicable=len(applicable),
                          court_faults=len(court), missing=sorted(set((x["fault"], x["missing"]) for x in court if x["missing"])),
                          missed=[(x["court"], x["fault"], x["also"], x["error"]) for x in applicable if not x["rejected"]],
                          clean_fails=sorted(set(f for x in court for f in x["clean_fails"]))))[:3500])


def git(*a):
    return subprocess.run(["git", "-C", ROOT] + list(a), capture_output=True, text=True).stdout.strip()


def bundle(o):
    from glcv.bundle import Bundle
    prep = json.load(open(os.path.join(o, "prepare.json")))
    cmpr = json.load(open(os.path.join(o, "rerun_compare.json")))
    pl = json.load(open(os.path.join(o, "planted.json")))
    out, checked = [], 0
    for c in COURTS:
        held = {r["decision_id"]: r for r in sample_rows(o, c)}
        for sd in shards(os.path.join(o, "trees"), c):
            b = Bundle.load(sd)
            for d in b.rows("decision"):
                a = decision_acquisition(b, d)
                r = held[d["decision_id"].split("/", 1)[1]]
                assert r["_path"] == a["path"], (d["decision_id"], r["_path"], a["path"])
                assert sha_file(r["_file"]) == a["source_sha256"] == r["_sha256"], d["decision_id"]
                checked += 1
                out.append(dict(id=d["decision_id"], tree_id=d["tree_id"], source_sha256=a["source_sha256"],
                                acquisition_id=a["acquisition_id"], path=r["_file"], shard=os.path.relpath(sd, o),
                                stated_provisions=None, count_basis=COUNT_BASIS))
    out.sort(key=lambda r: r["id"])
    with open(os.path.join(o, "sources.jsonl"), "w") as f:
        for r in out:
            f.write(json.dumps(r, sort_keys=True) + "\n")
    commit = git("rev-parse", "HEAD")
    hp = harness_pin()
    el, sa, store = harness_shape(o, out)
    bl = dict(
        branch="glc-f-courts", commit=commit, worktree_dirty=bool(git("status", "--porcelain", "--untracked-files=no", "compiler")),
        harness=hp["harness"], harness_paths=hp["paths"], identity=ident.CORE_PIN, parser=adapter.PARSER, implementation=adapter.IMPL,
        key_spec=ident.KEY_SPEC, courts=list(COURTS),
        eligible=el, eligible_file=dict(file=os.path.join(o, "eligible.txt.gz"), sha256_gz=prep["eligible_gz_sha256"],
                      sha256_uncompressed=prep["eligible_sha256_of_uncompressed"], rows=prep["eligible_rows"],
                      format="court<TAB>decision_id, sorted"),
        eligible_method=("rows of each claimed court's decisions.csv under %s (pinned by sha256 below) whose held "
                         "file resolves (courts/inventory.py resolve) and whose source record names a commit, release "
                         "or retrieval time (courts/adapter.py provenance); coe-ecthr never opened" % inventory.ROOT),
        eligible_per_court=prep["per_court"], input_pins=prep["pins"],
        excluded=dict(file=os.path.join(o, "excluded.txt.gz"), sha256_gz=prep["excluded_gz_sha256"],
                      sha256_uncompressed=prep["excluded_sha256_of_uncompressed"], rows=prep["excluded_rows"],
                      format="court<TAB>decision_id<TAB>reason, sorted; every table row not eligible (B1.3)"),
        seed=SEED, sample_method=("random.Random(%d).sample(eligible, %d) over the sorted eligible "
                                  "list; the drawn rows sorted" % (SEED, N)),
        sample=sa, sample_file=dict(file=os.path.join(o, "sample.txt"), sha256=prep["sample_sha256"], rows=prep["sample"],
                    per_court=prep["sample_per_court"]),
        store=store, store_root=os.path.join(o, "trees"), rerun_view=os.path.join(o, "rerun_view"), registry=os.path.join(o, "trees", "registry.jsonl"),
        source_map="sources.jsonl", source_map_file=dict(file=os.path.join(o, "sources.jsonl"), sha256=sha_file(os.path.join(o, "sources.jsonl")),
                        rows=len(out), input_checked=checked,
                        join="decision key -> acquisition path (decision_acquisition); path and file sha256 checked against the prepared input row",
                        fields=["id", "tree_id", "source_sha256", "acquisition_id", "path", "shard",
                                "stated_provisions", "count_basis"]),
        stated_counts=dict(status="N/A", reason=COUNT_BASIS),
        rerun=dict(command=("cd <clone at %s, compiler/ids at %s and compiler/tests/glcv+fixtures as tracked at %s> && "
                            "PYTHONPATH=. /data/lint/venv/bin/python -m compiler.frontends.courts.b1 build --out %s "
                            "--dest <fresh dir name>" % (commit, ident.CORE_PIN, hp["harness"], o)),
                   compared=("sha256 of sorted (tree_id, node_key); (tree_id, work, rendition); decision -> tree, work, "
                             "expression, rendition, root, build spec, acquisition, path, source; node -> tree, parent, "
                             "ord, kind, content, subtree, segments; stats one line per tree"),
                   result=cmpr),
        planted=dict(file=os.path.join(o, "planted.json"), harness=pl["harness"], court_rejected=pl["court_rejected"],
                     court_applicable=pl["court_applicable"], court_faults=pl["court_faults"],
                     court_missing=pl["court_missing"],
                     core_tree_replay="tree_id recomputed with the core tree_key per mutant (core_replay_rejects)"),
        made=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    tmp = os.path.join(o, "bundle.json.tmp")
    json.dump(bl, open(tmp, "w"), indent=1, sort_keys=True)
    os.replace(tmp, os.path.join(o, "bundle.json"))
    print(json.dumps(dict(commit=commit, sources=len(out), checked=checked, dirty=bl["worktree_dirty"])))


def harness_shape(o, out):
    """The lists glcv.baseline reads (read_inputs, bundle_row): eligible and sample as "court/decision_id" ids
    (eligible in file order, so random.Random(seed).sample(eligible, N) redraws the sample), store as shard
    folders relative to the bundle directory (equal to each source-map row's shard), and rerun_view/trees -> rerun
    so that --rerun rerun_view joins the same shard paths onto the second build."""
    with gzip.open(os.path.join(o, "eligible.txt.gz"), "rt", encoding="utf-8") as f:
        el = ["/".join(l.rstrip("\n").split("\t")) for l in f if l.strip()]
    with open(os.path.join(o, "sample.txt"), encoding="utf-8") as f:
        sa = ["/".join(l.rstrip("\n").split("\t")) for l in f if l.strip()]
    assert len(set(el)) == len(el), "eligible ids repeat"
    want = random.Random(SEED).sample(el, N) if len(el) > N else el
    assert sorted(want) == sorted(sa), "sample is not the seeded draw over the eligible list"
    assert {r["id"] for r in out} == set(sa), "source map ids differ from the sample"
    store = sorted({r["shard"] for r in out})
    v = os.path.join(o, "rerun_view")
    os.makedirs(v, exist_ok=True)
    if not os.path.islink(os.path.join(v, "trees")):
        os.symlink(os.path.join("..", "rerun"), os.path.join(v, "trees"))
    return el, sa, store


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=["prepare", "build", "compare", "planted", "bundle"])
    ap.add_argument("--out", required=True)
    ap.add_argument("--dest", default="trees")
    a = ap.parse_args()
    os.makedirs(os.path.join(a.out, "in"), exist_ok=True)
    {"prepare": lambda: prepare(a.out), "build": lambda: build(a.out, a.dest), "compare": lambda: compare(a.out),
     "planted": lambda: planted(a.out), "bundle": lambda: bundle(a.out)}[a.step]()


if __name__ == "__main__":
    main()
