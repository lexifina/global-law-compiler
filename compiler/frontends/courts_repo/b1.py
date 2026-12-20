"""B1 evidence for court decisions held inside country repositories (glc-f-courts-repo).

Same steps as courts2/b1.py (prepare, build, compare, planted, bundle), over the india-law
High Court folders at one pinned commit:
  b1.py prepare --out B1DIR --stage STAGE [--repo GITDIR]   eligible list from the commit's tree,
        seeded draw of 2,000, sampled files written to STAGE from the commit (blob bytes)
  b1.py build   --out B1DIR --dest trees|rerun/trees
  b1.py compare --out B1DIR     trees/ against rerun/trees/ (same binding hashes as courts2)
  b1.py planted --out B1DIR
  b1.py countscan --out B1DIR [--repo GITDIR]   stated_scan.json over every eligible file
  b1.py bundle  --out B1DIR --stage STAGE --name-root PUBLISHED_DIR

Eligible: every path ending in ".md" under courts/high-courts/<court>/ for the 25 High Court folders,
in the tree of commit IN_COMMIT (git ls-tree -r, no path quoting). Id = decision_id
"in-hc-<court>/<path below the court folder without .md>"; the list is sorted by code point and the
draw is random.Random(seed).sample(eligible, 2000) over that list (as the shared harness redraws).
courts/supreme-court is not read (held once as jud/corpora/in-sc)."""
import gzip, hashlib, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "compiler", "tests"), os.path.join(ROOT, "compiler", "frontends")]
from courts2 import b1 as CB  # noqa: E402
from courts_repo import run as RR  # noqa: E402

PREFIX = "courts/high-courts/"
REPO = "/data/lint/corpora/india-law"  # held copy; on a build server the same commit from the GitHub repository
RERUN = os.path.join("rerun", "trees")
COMMIT = RR.IN_COMMIT  # the pinned commit of REPO (b1_lb.py points these at another repository)
GITHUB = "lexifina/india-law (same commit)"
ELIGIBLE_WHAT = "for the 25 High Court folders"
ID_FORM = "in-hc-<court>/<rest without .md>"
SCRIPT = "b1.py"  # the script the rerun command names (b1_lb.py, b1_sy.py set their own)
HELD = REPO  # folder the paths of sources.jsonl name (b1_lb.py: the published copy of the sampled blobs)
SCOPE = {"courts/supreme-court": "35,262 decisions counted once through /data/lint/jud/corpora/in-sc",
         "NCLAT": "not in india-law courts/ at this commit (only high-courts and supreme-court)",
         "Ethiopia witness index": "not a court collection; left out"}

KEY_PREFIX = {}  # optional required prefix below the series directory
COUNT_BY_SHA = {}  # decisions whose path may itself contain party names
COUNT_READ = {}  # set by b1_<k>.py: LOOSE count-word hits read as not a declaration of this decision


def folder_of(court):
    """Repository folder of a court id."""
    return PREFIX + court[6:]


def court_of(folder):
    """Court id of a folder name below PREFIX, or None when not in scope."""
    return "in-hc-" + folder if folder in RR.IN_HC else None
CB.HERE = HERE
CB.CORPORA = REPO
CB.MAIN = "145632f235f8220a3de22210a366b20ecd44675f"  # main rebased on (compiler/ids tree d2b36355)
CB.HARNESS = "2b68cdcf29152d7e9655b903ead2609d254bfb84"  # compiler/tests/glcv on main
CB.COUNT_BASIS = ("not_declared: High Court decisions print no provision count; the front matter has "
                  "'pages' (PDF pages of the portal file) only")


def decision_id(path):
    """'courts/high-courts/<c>/<rest>.md' -> ('in-hc-<c>', '<rest>') or None when not eligible."""
    if not (path.startswith(PREFIX) and path.endswith(".md")):
        return None
    c, _, rest = path[len(PREFIX):-3].partition("/")
    cid = court_of(c)
    return (cid, rest) if cid and rest and rest.startswith(KEY_PREFIX.get(cid, "")) else None


def front_matter(src):
    """Fields of the leading '---' block: 'key: value', a double-quoted value read as a JSON string."""
    out, lines = {}, src.decode("utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return out
    for ln in lines[1:]:
        if ln.strip() == "---":
            break
        k, sep, v = ln.partition(":")
        if not sep:
            continue
        v = v.strip()
        if len(v) >= 2 and v[0] == v[-1] == '"':
            try:
                v = json.loads(v)
            except ValueError:
                v = v[1:-1]
        out[k.strip()] = v
    return out


def ls_tree(repo):
    p = subprocess.run(["git", "--git-dir", repo, "-c", "core.quotepath=off", "ls-tree", "-r", "-z", "--full-tree",
                        COMMIT, PREFIX], capture_output=True, check=True,
                       env=dict(os.environ, GIT_NO_LAZY_FETCH="1"))
    out = []
    for e in p.stdout.split(b"\0"):
        if e:
            meta, _, path = e.partition(b"\t")
            out.append((path.decode("utf-8"), meta.split()[2].decode()))
    return out


def cat_blobs(repo, shas):
    """sha -> bytes of each blob (git cat-file --batch)."""
    p = subprocess.run(["git", "--git-dir", repo, "cat-file", "--batch"], input=("\n".join(shas) + "\n").encode(),
                       capture_output=True, check=True, env=dict(os.environ, GIT_NO_LAZY_FETCH="1"))
    out, b, i = {}, p.stdout, 0
    while i < len(b):
        j = b.index(b"\n", i)
        sha, typ, size = b[i:j].split()
        assert typ == b"blob", (sha, typ)
        n = int(size)
        out[sha.decode()] = b[j + 1:j + 1 + n]
        i = j + 2 + n
    return out


def prepare(o, stage, repo):
    """eligible.txt.gz (one decision_id a line, sorted), seed.txt, sample.txt, in/<court>.jsonl.gz rows,
    in/<court>.pin.json, prepare.json; the sampled blobs written to STAGE/<path> and hashed."""
    import random
    os.makedirs(os.path.join(o, "in"), exist_ok=True)
    ent, per = {}, {}
    for path, sha in ls_tree(repo):
        k = decision_id(path)
        if k is None:
            continue
        did = k[0] + "/" + k[1]
        assert did not in ent, did
        ent[did] = (path, sha)
        per[k[0]] = per.get(k[0], 0) + 1
    el = sorted(ent)
    lines = "".join(i + "\n" for i in el).encode()
    with gzip.GzipFile(os.path.join(o, "eligible.txt.gz"), "wb", mtime=0) as g:
        g.write(lines)
    sf = os.path.join(o, "seed.txt")
    if os.path.exists(sf):
        assert int(open(sf).read()) == CB.SEED, "seed differs from this folder's seed.txt"
    open(sf, "w").write(str(CB.SEED))
    samp = sorted(random.Random(CB.SEED).sample(el, min(CB.N, len(el))))
    with open(os.path.join(o, "sample.txt"), "w") as f:
        f.writelines(i + "\n" for i in samp)
    blobs = cat_blobs(repo, sorted({ent[i][1] for i in samp}))
    rows, spc = {}, {}
    for i in samp:
        path, sha = ent[i]
        data = blobs[sha]
        assert hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest() == sha, i
        dst = os.path.join(stage, path)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if not (os.path.exists(dst) and open(dst, "rb").read() == data):
            with open(dst + ".tmp", "wb") as f:
                f.write(data)
            os.replace(dst + ".tmp", dst)
        c, _, key = i.partition("/")
        r = {k: v for k, v in front_matter(data).items() if not k.startswith("_")}
        r.update(decision_id=key, court_id=c, _path=path, _file=dst, _blob=sha,
                 _sha256=hashlib.sha256(data).hexdigest())
        rows.setdefault(c, []).append(r)
        spc[c] = spc.get(c, 0) + 1
    courts = sorted(rows)
    for c in courts:
        with gzip.GzipFile(os.path.join(o, "in", c + ".jsonl.gz"), "wb", mtime=0) as g:
            for r in rows[c]:
                g.write((json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n").encode())
        pin = dict(repo=REPO, commit=COMMIT, folder=folder_of(c), eligible=per[c],
                   eligible_sha256=hashlib.sha256("".join(x + "\n" for x in el if x.startswith(c + "/")).encode()).hexdigest(),
                   sampled=len(rows[c]), seed=CB.SEED)
        json.dump(pin, open(os.path.join(o, "in", c + ".pin.json"), "w"), sort_keys=True)
    meta = dict(eligible_rows=len(el), eligible_sha256_of_uncompressed=hashlib.sha256(lines).hexdigest(),
                eligible_gz_sha256=CB.sha_file(os.path.join(o, "eligible.txt.gz")),
                sample_sha256=CB.sha_file(os.path.join(o, "sample.txt")), sample=len(samp),
                per_court={c: dict(eligible=per[c]) for c in sorted(per)}, pins=dict(repo=REPO, commit=COMMIT),
                sample_per_court=spc, courts=courts)
    json.dump(meta, open(os.path.join(o, "prepare.json"), "w"), indent=1, sort_keys=True)
    print(json.dumps(dict(eligible=len(el), sample=len(samp), courts=len(courts), per=spc))[:1500])


def decision_acquisition(b, d):
    """The acquisition of a decision by its own key: the one acquisition of its source bytes whose
    path is courts/high-courts/<court>/<key>.md (equal texts under two decisions keep two paths)."""
    court, _, key = d["decision_id"].partition("/")
    want = "%s/%s.md" % (folder_of(court), key)
    t = next(t for t in b.rows("tree") if t["tree_id"] == d["tree_id"])
    ren = next(r for r in b.rows("rendition") if r["rendition_id"] == t["rendition"])
    tx = next(x for x in b.rows("text") if x["text_sha256"] == ren["text"])
    cand = [a for a in b.rows("acquisition") if a["source_sha256"] == tx["source_sha256"] and a["path"] == want]
    if len(cand) != 1:
        raise ValueError("decision %s: %d acquisitions with its path" % (d["decision_id"], len(cand)))
    return cand[0]


def shard_commits(o, commit):
    """Every shard manifest of trees/ and rerun/trees/ names the declared commit and a clean worktree."""
    bad = []
    for d in ("trees", RERUN):
        for c in CB.COURTS3:
            cd = os.path.join(o, d, c)
            shards = sorted(x for x in os.listdir(cd) if x.startswith("s")) if os.path.isdir(cd) else []
            if not shards:
                bad.append((d, c, None, "missing", None))
            for s in shards:
                m = json.load(open(os.path.join(cd, s, "manifest.json")))
                if m.get("commit") != commit or m.get("worktree_dirty") is not False:
                    bad.append((d, c, s, m.get("commit"), m.get("worktree_dirty")))
    if bad:
        raise SystemExit("shard manifests disagree with commit %s: %s" % (commit, bad[:6]))


def shard_ids(sd):
    from glcv.bundle import Bundle
    return [d['decision_id'] for d in Bundle.load(sd).rows('decision')]


def sample_coverage(o, read=shard_ids):
    """Check complete repository ids (including court and all embedded slashes) in each twin."""
    want = {c: [] for c in CB.COURTS3}
    with open(os.path.join(o, 'sample.txt'), encoding='utf-8') as f:
        for line in f:
            key = line.rstrip('\n')
            court, _, rest = key.partition('/')
            if court not in want or not rest:
                raise SystemExit('invalid repository court or key')
            want[court].append(key)
    for d in ('trees', RERUN):
        root = os.path.join(o, d)
        dirs = {c.name for c in os.scandir(root) if c.is_dir()}
        if dirs != set(want):
            raise SystemExit('unexpected courts in ' + d)
        for c in want:
            got = [k for s in os.scandir(os.path.join(root, c)) if s.name.startswith('s')
                   for k in read(s.path)]
            if sorted(got) != sorted(want[c]) or len(got) != len(set(got)):
                raise SystemExit('draw differs in %s/%s: expected %d got %d distinct %d' %
                                 (d, c, len(want[c]), len(got), len(set(got))))


def compare(o):
    a, b = CB.keyset(os.path.join(o, "trees")), CB.keyset(os.path.join(o, RERUN))
    same = all(a[f] == b[f] for f in CB.SAME_FIELDS)
    stats_ok = all(x["stats"] == x["trees"] > 0 for x in (a, b))
    r = dict(trees=a, rerun=b, same_keys=same and stats_ok, same_bindings=same, stats_complete=stats_ok,
             compared=list(CB.SAME_FIELDS))
    json.dump(r, open(os.path.join(o, "rerun_compare.json"), "w"), indent=1, sort_keys=True)
    print(json.dumps(r)[:1500])


def countscan(o, repo):
    """stated_scan.json: every eligible blob at COMMIT read and classified by courts_repo/countscan.py
    (B1.4 over the full draw, not only the sample)."""
    from courts_repo import countscan as CS
    ent = []
    for path, sha in ls_tree(repo):
        k = decision_id(path)
        if k is not None:
            ent.append((k[0] + "/" + k[1], sha))
    ent.sort()

    def items():
        for i in range(0, len(ent), 5000):
            part = ent[i:i + 5000]
            blobs = cat_blobs(repo, sorted({s for _, s in part}))
            for did, sha in part:
                yield did, blobs[sha]
    r = CS.scan(items())
    r.update(commit=COMMIT, repo=REPO)
    # LOOSE hits read by the builder: id -> what the number counts (another document, not this decision's parts)
    def reading(d):
        return COUNT_READ.get(d["id"]) or COUNT_BY_SHA.get(d["sha256"])
    rev = [dict(d, read_as=reading(d)) for d in r["unknown_ids"] if reading(d)]
    r["unknown_ids"] = [d for d in r["unknown_ids"] if not reading(d)]
    r.update(read_not_declaration=rev, unknown=len(r["unknown_ids"]),
             proven_no_declaration=r["proven_no_declaration"] + len(rev),
             proven_split=dict(no_pattern=r["proven_no_declaration"], read_not_declaration=len(rev)))
    json.dump(r, open(os.path.join(o, "stated_scan.json"), "w"), indent=1, sort_keys=True, ensure_ascii=False)
    print(json.dumps({k: r[k] for k in ("scanned", "applicable", "proven_no_declaration", "unknown")}))


def bundle(o, stage_path, **metadata):
    """courts2's bundle, then the fields in the shared harness's form: sample a list of decision ids,
    store a list of shard folders relative to the bundle, source_map the relative path of the JSONL;
    eligible stays a pinned file (15.27M ids) and bundle.native.json repeats the bundle with the list inline."""
    CB.bundle(o)
    p = os.path.join(o, "bundle.json")
    bl = json.load(open(p))
    pub = CB.NAME_ROOT or o
    stores = sorted(os.path.join("trees", c, s) for c in CB.COURTS3
                    for s in os.listdir(os.path.join(o, "trees", c)) if s.startswith("s"))
    samp = [l.rstrip("\n") for l in open(os.path.join(o, "sample.txt"), encoding="utf-8")]
    bl["eligible_file"]["format"] = "decision_id (%s), one a line, sorted by code point" % ID_FORM
    bl.update(
        branch="glc-f-courts-repo", courts=list(CB.COURTS3),
        eligible_method=("every path ending in .md under %s<court>/ %s in the tree of "
                         "%s commit %s (git ls-tree -r -z, no quoting); id = %s; not parsed: %s"
                         % (PREFIX, ELIGIBLE_WHAT, os.path.basename(REPO), COMMIT, ID_FORM, "; ".join(sorted(SCOPE)))),
        input_pins=dict(repo=REPO, commit=COMMIT, github=GITHUB,
                        per_court={c: json.load(open(os.path.join(o, "in", c + ".pin.json"))) for c in CB.COURTS3}),
        sample_method=("random.Random(%d).sample(eligible, %d) over the sorted eligible list of ids (or all if fewer); the drawn ids sorted"
                       % (CB.SEED, CB.N)),
        sample=samp, sample_file=dict(bl["sample_file"], file=os.path.join(pub, "sample.txt")),
        store=stores, store_root=os.path.join(pub, "trees"),
        source_map="sources.jsonl", source_map_meta=bl["source_map_detail"],
        rerun=dict(bl["rerun"], folder="rerun", command=(
            "cd <clone at %s> && /data/lint/venv/bin/python compiler/frontends/courts_repo/%s build --out <B1DIR> "
            "--dest <fresh dir>/trees  (harness: --rerun <fresh dir>; this bundle's rerun is %s/rerun)" % (bl["commit"], SCRIPT, pub))),
        stage=dict(local_copy=os.path.abspath(stage_path), note=("sampled files written from the commit's blobs (git cat-file, "
                   "blob sha1 checked); paths in sources.jsonl name the held file under %s" % HELD)),
        scope=dict(not_parsed=SCOPE),
        published_at=pub)
    sp = os.path.join(o, "stated_scan.json")
    if os.path.exists(sp):
        sc = json.load(open(sp, encoding="utf-8"))
        sc_sum = {k: sc[k] for k in ("scanned", "applicable", "matched", "proven_no_declaration", "unknown", "method",
                                     "classes_sha256")}
        sc_sum.update(exceptions=[d["id"] for d in sc["declared_ids"]], unknown_ids=[d["id"] for d in sc["unknown_ids"]],
                      file=os.path.join(pub, "stated_scan.json"), file_sha256=CB.sha_file(sp))
        bl.setdefault("stated_counts", {})
        if isinstance(bl["stated_counts"], dict):
            bl["stated_counts"]["direct"] = sc_sum
    bl.update(metadata)
    el = bl["eligible"]
    nat = dict(bl)
    if len(el) > 100000:
        bl["eligible"] = bl["eligible_file"]
    with open(p + ".tmp", "w") as f:
        json.dump(bl, f, indent=1, sort_keys=True)
    os.replace(p + ".tmp", p)
    with open(os.path.join(o, "bundle.native.json.tmp"), "w") as f:
        json.dump(nat, f, sort_keys=True)
    os.replace(os.path.join(o, "bundle.native.json.tmp"), os.path.join(o, "bundle.native.json"))
    print(json.dumps(dict(commit=bl["commit"], stores=len(stores), sample=len(samp), eligible=len(el))))


def fault_view(base):
    """Apply the courts2 tree draw to decision-owned dockets *as well* as decisions.

    The common mutation runner filters by node for related tables. A docket has
    no node: unrelated rows otherwise survive the slice and the unmutated
    control fails K07. Check ownership before slicing. The runner applies the
    same draw again (idempotent), then restricts node-owned tables and blobs.
    """
    from glcv.bundle import Bundle
    keep = CB._slice_ids(base)
    tables = dict(base.tables)
    owners = {d['decision_id'] for d in base.rows('decision')}
    if any(r.get('decision') not in owners for r in base.rows('docket')):
        raise ValueError('docket has no owner in full shard')
    for name in ('tree', 'node', 'decision'):
        tables[name] = [r for r in base.rows(name) if r['tree_id'] in keep]
    selected = {d['decision_id'] for d in tables['decision']}
    tables['docket'] = [r for r in base.rows('docket') if r['decision'] in selected]
    return Bundle(dict(base.manifest), tables, base.blobs)


def planted(o):
    """Run the unchanged court and generic suites, preserving the full shard."""
    import tempfile
    from glcv.bundle import Bundle
    with tempfile.TemporaryDirectory(dir=o) as work:
        for court in CB.COURTS3:
            rel = os.path.join('trees', court, 's00')
            src = os.path.abspath(os.path.join(o, rel))
            dst = os.path.join(work, rel)
            os.makedirs(os.path.dirname(dst))
            if os.path.isfile(os.path.join(src, 'tables', 'docket.jsonl')):
                fault_view(Bundle.load(src)).save(dst)
            else:
                os.symlink(src, dst)
        CB.planted(work)
        os.replace(os.path.join(work, 'planted.json'), os.path.join(o, 'planted.json'))


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=["prepare", "build", "compare", "planted", "countscan", "bundle"])
    ap.add_argument("--out", required=True)
    ap.add_argument("--dest", default="trees")
    ap.add_argument("--stage", help="folder the sampled files are written to (layout of the repository)")
    ap.add_argument("--repo", default=REPO, help="git dir holding commit COMMIT")
    ap.add_argument("--name-root", help="folder the bundle is published at")
    a = ap.parse_args()
    o = os.path.abspath(a.out)
    os.makedirs(o, exist_ok=True)
    CB.decision_acquisition = decision_acquisition
    CB.shard_commits = shard_commits
    CB.sample_coverage = sample_coverage
    CB.NAME_ROOT = a.name_root
    CB.STAGE = a.stage and os.path.abspath(a.stage)
    if a.step == "prepare":
        return prepare(o, CB.STAGE, a.repo)
    if a.step == "countscan":
        return countscan(o, a.repo)
    CB.COURTS3 = tuple(json.load(open(os.path.join(o, "prepare.json")))["courts"])
    {"build": lambda: CB.build(o, a.dest), "compare": lambda: compare(o), "planted": lambda: planted(o),
     "bundle": lambda: bundle(o, CB.STAGE)}[a.step]()


if __name__ == "__main__":
    main()
