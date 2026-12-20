"""Shard runner for the UN treaty PDF front end.
    python -m compiler.frontends.un_pdf.shards --frozen frozen.json --gen GEN --plan       (write GEN/FROZEN.json, GEN/shards/sNN.txt)
    python -m compiler.frontends.un_pdf.shards --gen GEN --shard s00 [--workers N]         (build one shard)
A shard is built in GEN/_work/sNN and moved to GEN/sNN only when it is complete and green (no errors,
every validator and replay check passing); otherwise it stays in GEN/_work/sNN and the exit code is 1.
Blobs are written to disk as they are produced (never all held in memory). stats.jsonl holds one line per
emitted tree; attempts.jsonl holds one line per input file (emitted, notread or error)."""
import argparse, hashlib, json, os, shutil, sys, time
from collections.abc import MutableMapping
from compiler.frontends.un_pdf import run as R
from compiler.frontends.un_pdf import adapter
from compiler.frontends.un_pdf import extract as X
from glcv import keys
from glcv.bundle import Bundle, canon

SHARD_SIZE = 2000


class DiskBlobs(MutableMapping):
    """sha256 -> bytes, kept as files in one directory; a value is written once, when set."""
    def __init__(self, d):
        self.d = d
        os.makedirs(d, exist_ok=True)
        self._names = {n for n in os.listdir(d) if not n.endswith(".tmp")}
        self._cache, self._cached = {}, 0      # small read cache: the texts are read once per node

    def __getitem__(self, h):
        if h not in self._names:
            raise KeyError(h)
        if h in self._cache:
            return self._cache[h]
        with open(os.path.join(self.d, h), "rb") as f:
            data = f.read()
        if len(data) <= 8 << 20:
            while self._cache and self._cached + len(data) > 256 << 20:
                k = next(iter(self._cache))
                self._cached -= len(self._cache.pop(k))
            self._cache[h] = data
            self._cached += len(data)
        return data

    def __setitem__(self, h, data):
        if h in self._names:
            return
        p = os.path.join(self.d, h)
        with open(p + ".tmp", "wb") as f:
            f.write(data)
        os.replace(p + ".tmp", p)
        self._names.add(h)

    def __delitem__(self, h):
        raise TypeError("blobs are append only")

    def __contains__(self, h):
        return h in self._names

    def __iter__(self):
        return iter(sorted(self._names))

    def __len__(self):
        return len(self._names)


def plan(frozen, gen, size=SHARD_SIZE):
    """FROZEN.json and shards/sNN.txt from the frozen input list, in its order."""
    frozen_bytes = open(frozen, "rb").read()
    fz = json.loads(frozen_bytes, object_pairs_hook=R.inventory_object)
    man, _ = R.rows()
    R.check_inventory(fz, man)
    ids = [r[0] for r in fz["ids"]]
    os.makedirs(os.path.join(gen, "shards"), exist_ok=True)
    shards = []
    for k in range(0, len(ids), size):
        name = "s%02d" % (k // size)
        data = "".join(i + "\n" for i in ids[k:k + size]).encode()
        with open(os.path.join(gen, "shards", name + ".txt"), "wb") as f:
            f.write(data)
        shards.append(dict(shard=name, n=len(ids[k:k + size]), sha256=hashlib.sha256(data).hexdigest()))
    doc = dict(manifest=fz["metadata"], manifest_sha256=fz["metadata_sha256"], rows=len(ids),
               order="frozen list order (ids sorted)", shard_size=size, shards=shards,
               frozen_list_sha256=hashlib.sha256(frozen_bytes).hexdigest())
    with open(os.path.join(gen, "FROZEN.json"), "w") as f:
        json.dump(doc, f, indent=1)
    return doc


def build(ids, man, run, wdir, workers=1):
    """Rows of the shard in memory, blobs straight to wdir/blobs. Returns (bundle, attempts)."""
    blobs = DiskBlobs(os.path.join(wdir, "blobs"))
    out, attempts = {"_blobs": blobs}, []
    todo = [(i, man[i]["path"]) for i in ids
            if os.path.getsize(os.path.join(adapter.READ_ROOT, man[i]["path"])) <= adapter.TOO_LARGE]
    got = {}
    if workers > 1:
        from multiprocessing import Pool
        with Pool(workers) as p:
            for i, ex, err, dt in p.imap_unordered(R._extract, todo, chunksize=1):
                got[i] = (ex, err, dt)
    else:
        for i, ex, err, dt in map(R._extract, todo):
            got[i] = (ex, err, dt)
    for i in ids:
        r = man[i]
        with open(os.path.join(adapter.READ_ROOT, r["path"]), "rb") as f:
            data = f.read()
        R.receipt(man, i, data)
        ex, err, dt = got.pop(i, (None, None, 0.0))
        t0 = time.time()
        try:
            tid, st = adapter.emit(out, r, data, keys, run, ex=ex, err=err)
        except RecursionError as e:
            attempts.append(dict(id=i, outcome="error", error=str(e)[:200])); continue
        st.update(id=i, tree_id=tid, sha_ok=(adapter.sha(data) == r.get("sha256")),
                  ms=int(1000 * (time.time() - t0 + dt)))
        if r.get("text_sha256"):
            st["stream_ok"] = st.get("stream_sha256") == r["text_sha256"]
        del data, ex
        st["outcome"] = "tree" if tid else "notread"
        attempts.append(st)
    out.pop("_blobs")
    b = Bundle(manifest={"key_spec": keys.REF_SPEC, "releasable": False, "run": run, "parser": adapter.PARSER,
                         "implementation": adapter.IMPL, "extractor": X.EXTRACTOR,
                         "inventory": [s["source_sha256"] for s in out.get("source", [])]}, tables=out, blobs=blobs)
    return R.finish(b), attempts


def per_tree(ix):
    """Replay of each tree on its own: tree_id -> (texts rebuilt equal, texts covered, unclassified gaps)."""
    from glcv import checks as C
    nr = {}
    for r in ix.b.rows("notread"):
        sp = r.get("span")
        if sp:
            nr.setdefault(sp[0], []).append((sp[1], sp[2]))
    res = {}
    for tid, t in ix.trees.items():
        root = ix.by_key.get(t.get("root_key"))
        if root is None:
            res[tid] = (0, 1, 0); continue
        rebuilt, gaps = C.replay_tree(ix, root)
        ok = sum(1 for txt, b_ in rebuilt.items()
                 if (ix.text_bytes(txt) or b"").strip() == b_.strip() and C.sha(ix.text_bytes(txt) or b"") == C.bare(txt))
        bad_gaps = sum(1 for g in gaps if not any(s <= g[1] and g[2] <= e for s, e in nr.get(g[0], ())))
        res[tid] = (ok, len(rebuilt), bad_gaps)
    return res


def _save(b, path):
    """manifest and tables (the blobs are already on disk)."""
    os.makedirs(os.path.join(path, "tables"), exist_ok=True)
    for t, rows in b.tables.items():
        data = "".join(canon(r) + "\n" for r in rows).encode()
        p = os.path.join(path, "tables", t + ".jsonl")
        with open(p + ".tmp", "wb") as f:
            f.write(data)
        os.replace(p + ".tmp", p)
    p = os.path.join(path, "manifest.json")
    with open(p + ".tmp", "wb") as f:
        f.write(json.dumps(b.manifest, sort_keys=True, indent=1).encode())
    os.replace(p + ".tmp", p)


def _jsonl(path, rows):
    with open(path + ".tmp", "w") as f:
        for s in rows:
            f.write(json.dumps(s, sort_keys=True) + "\n")
    os.replace(path + ".tmp", path)


def run_shard(gen, shard, run, workers=1):
    from glcv.checks import Index
    fz = json.load(open(os.path.join(gen, "FROZEN.json")), object_pairs_hook=R.inventory_object)
    ent = [s for s in fz["shards"] if s["shard"] == shard][0]
    raw = open(os.path.join(gen, "shards", shard + ".txt"), "rb").read()
    if hashlib.sha256(raw).hexdigest() != ent["sha256"]:
        raise SystemExit("shard list hash differs from FROZEN.json")
    ids = [l for l in raw.decode().splitlines() if l]
    man, msha = R.rows()
    if msha != fz["manifest_sha256"]:
        raise SystemExit("metadata hash differs from FROZEN.json")
    final, wdir = os.path.join(gen, shard), os.path.join(gen, "_work", shard)
    if os.path.exists(final):
        raise SystemExit(final + " exists")
    if os.path.exists(wdir):
        shutil.rmtree(wdir)
    t0 = time.time()
    b, attempts = build(ids, man, run, wdir, workers)
    b.manifest.update(metadata_sha256=msha, shard=shard, shard_list_sha256=ent["sha256"])
    errors = sum(1 for s in attempts if s["outcome"] == "error")
    val, rep = R.verdicts(b)
    pt = per_tree(Index(b))
    stats = []
    for s in attempts:
        if s.get("tree_id"):
            ok, den, g = pt.get(s["tree_id"], (0, 0, 0))
            stats.append(dict(s, replay_num=ok, replay_den=den, replay_gaps=g,
                              replay_ok=(den > 0 and ok == den and g == 0)))
    code = 0 if (errors == 0 and val["fail"] == 0 and rep["fail"] == 0
                 and all(s["replay_ok"] for s in stats)) else 1
    b.manifest["validator_verdict"], b.manifest["replay_verdict"] = val, rep
    b.manifest["run_record"] = R.run_record(code, time.time() - t0, workers, errors, len(ids))
    b.manifest["counts"] = dict(files=len(ids), trees=len(stats), errors=errors,
                                notread=sum(1 for s in attempts if s["outcome"] == "notread"))
    _save(b, wdir)
    _jsonl(os.path.join(wdir, "stats.jsonl"), stats)
    _jsonl(os.path.join(wdir, "attempts.jsonl"), attempts)
    line = "%d files %d errors; trees %d notread %d; validator %d/%d replay %d/%d; per-tree replay %d/%d; exit %d" % (
        len(ids), errors, len(stats), b.manifest["counts"]["notread"], val["pass"], val["pass"] + val["fail"],
        rep["pass"], rep["pass"] + rep["fail"], sum(s["replay_ok"] for s in stats), len(stats), code)
    os.makedirs(os.path.join(gen, "log"), exist_ok=True)
    with open(os.path.join(gen, "log", shard + ".log"), "a") as f:
        f.write(time.strftime("%Y-%m-%dT%H:%M:%SZ ", time.gmtime()) + line + "\n")
    if code == 0:
        os.replace(wdir, final)        # complete and green shards only are published
    print(shard, line)
    return code


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gen", required=True)
    ap.add_argument("--frozen")
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--shard")
    ap.add_argument("--size", type=int, default=SHARD_SIZE)
    ap.add_argument("--run", default="run-p8-un-gen1")
    ap.add_argument("--workers", type=int, default=1)
    a = ap.parse_args()
    if a.plan:
        d = plan(a.frozen, a.gen, a.size)
        print(d["rows"], "rows in", len(d["shards"]), "shards"); return
    sys.exit(run_shard(a.gen, a.shard, a.run, a.workers))


if __name__ == "__main__":
    main()
