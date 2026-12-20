"""Key-store object collection on the lint server (run by push_store.sh after CURRENT is pushed).
Review rule (18 Dec): never delete a release that CURRENT points to or that any record cites; prune only objects
that no kept release manifest references (if space is still tight, compress or archive the oldest cited releases,
never delete them). Every release keeps its manifest. Objects are deleted only when no KEPT release references them
and they are older than 2 hours (an object of a push in progress has no manifest yet). Kept releases: CURRENT and the
2 before it, every release any record cites (every g:<8-64 hex> id prefix and pf-<n> generation name in the files the registries.txt globs name, in
*.json/*.jsonl under provenance-fix/k*/, and in the store column of *.parquet registers there; rescanned when a file
changes, cache store/.gc_cited.json), every g: in store/PINNED, the first release of each UTC day, and every release
published in the last K1_GC_KEEP_HOURS (default 12) hours (a record may cite a release minutes after it is superseded).
Releases whose objects are gone are appended to store/COLLECTED (the registry is append-only, so CURRENT still holds
every key they minted). usage: keys_gc.py <store> [--apply]"""
import json
import os
import sys
import time

import glob
import re

G = re.compile(rb"g:[0-9a-f]{8,64}|\bpf-[0-9]+\b")   # full or short release ids, and generation names


def cited_releases(pf):
    """every release id cited by a record file (cached by path, mtime and size)"""
    cache_p = f"{pf}/store/.gc_cited.json"
    cache = json.load(open(cache_p)) if os.path.exists(cache_p) else {}
    files = set()
    reg = f"{pf}/registries.txt"
    if os.path.exists(reg):
        for ln in open(reg):
            ln = ln.strip()
            if ln and not ln.startswith("#"):
                files |= set(glob.glob(ln.split()[0], recursive=True))
    for d in glob.glob(f"{pf}/k*/"):
        for root, dirs, fs in os.walk(d):
            dirs[:] = [x for x in dirs if x not in ("glc", "store", "build", ".git", "__pycache__", "backups")]
            files |= {os.path.join(root, f) for f in fs if f.endswith((".json", ".jsonl", ".parquet"))}
    out, new = set(), {}
    for f in sorted(files):
        try:
            st = os.stat(f)
        except OSError:
            continue
        sig = [st.st_mtime, st.st_size]
        c = cache.get(f)
        if c and c[0] == sig:
            ids = c[1]
        elif f.endswith(".parquet"):
            ids = []
            try:
                import pyarrow.parquet as pq
                pf_ = pq.ParquetFile(f)
                cols = [n for n in pf_.schema_arrow.names if n in ("store", "release", "store_release")]
                if cols:
                    t = pq.read_table(f, columns=cols)
                    ids = sorted({v for col in t.columns for v in col.to_pylist() if isinstance(v, str) and G.fullmatch(v.encode())})
            except Exception:                    # unreadable here: cannot prove it cites nothing, so keep everything
                return {"*"}
        else:
            found = set()
            with open(f, "rb") as fh:
                tail = b""
                for b in iter(lambda: fh.read(1 << 22), b""):
                    found |= {m.decode() for m in G.findall(tail + b)}
                    tail = b[-80:]
            ids = sorted(found)
        new[f] = [sig, ids]
        out |= set(ids)
    tmp = cache_p + ".tmp"
    json.dump(new, open(tmp, "w"))
    os.replace(tmp, cache_p)
    return out


store, apply = sys.argv[1], "--apply" in sys.argv
keep_h = float(os.environ.get("K1_GC_KEEP_HOURS", "12"))
now = time.time()
rel = {}
for f in os.listdir(f"{store}/releases"):
    if f.endswith(".json"):
        m = json.load(open(f"{store}/releases/{f}"))
        rel["g:" + f[:-5]] = (os.path.getmtime(f"{store}/releases/{f}"), m)
cur = open(f"{store}/CURRENT").read().strip()
kept = set()
g, n = cur, 0
while g in rel and n < 3:
    kept.add(g)
    g, n = rel[g][1].get("previous"), n + 1
if os.path.exists(f"{store}/PINNED"):
    kept |= {ln.split()[0] for ln in open(f"{store}/PINNED") if ln.strip().startswith("g:")}
first_of_day = {}
for k, (t, m) in rel.items():
    d = time.strftime("%Y-%m-%d", time.gmtime(t))
    if d not in first_of_day or t < rel[first_of_day[d]][0]:
        first_of_day[d] = k
    if now - t < keep_h * 3600:
        kept.add(k)
kept |= set(first_of_day.values())
cited_seen = cited_releases(os.path.dirname(os.path.abspath(store)))
for tok in cited_seen:
    if tok == "*":
        kept.add("*")
    elif tok.startswith("pf-"):
        kept |= {k for k, (t, m) in rel.items() if m.get("generation") == tok}
    else:
        kept |= {k for k in rel if k.startswith(tok)}
if "*" in kept:                                 # a register could not be read: keep every release this time
    kept |= set(rel)
need = {o["sha256"] + ".parquet" for k in kept if k in rel for o in rel[k][1]["objects"]}
drop, freed = [], 0
for f in os.listdir(f"{store}/objects"):
    p = f"{store}/objects/{f}"
    if f.endswith(".parquet") and f not in need and now - os.path.getmtime(p) > 7200:
        drop.append(p)
        freed += os.path.getsize(p)
collected = sorted(k for k in rel if k not in kept)
if apply:
    for p in drop:
        os.remove(p)
    done = set(open(f"{store}/COLLECTED").read().split()) if os.path.exists(f"{store}/COLLECTED") else set()
    with open(f"{store}/COLLECTED", "a") as f:
        for k in collected:
            if k not in done and any(not os.path.exists(f"{store}/objects/{o['sha256']}.parquet") for o in rel[k][1]["objects"]):
                f.write(f"{k} {rel[k][1].get('generation')} {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}\n")
print(json.dumps({"releases": len(rel), "kept": len(kept & set(rel)), "cited": len(cited_seen), "objects_deleted": len(drop),
                  "gb_freed": round(freed / 1e9, 2), "applied": apply}))
