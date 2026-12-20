"""Pre-publish check 2 (K6/K9 for K1): compare the live lint indexes with the mirror the release was built from,
right before the store push. Three steps, all read-only:
  0. every done marker of the levels still matches its mirrored provisions.parquet (index_bytes, index_mtime);
     a mismatch means the mirror changed after the build, so the comparison below would not describe the release.
  1. rsync --dry-run --itemize-changes --delete per level, pull.sh filters, hidden (.tmp) folders excluded:
     units new on lint, changed (META.json / acts.parquet / provisions.parquet), gone from lint.
  2. files that differ by mtime only get a second dry run with --checksum: equal bytes -> 'mtime_only' (no change).
Writes <out_json> {as_of_start, as_of_end, levels, counts, units:[[level, unit, kind, files]]}.
Exit 0: lint equals the release inputs; 1: units differ (listed; they are the next generation's input);
2: the check could not be made (rsync failed, or step 0 found mirror changes): do not publish.
usage: k1_live_check.py <mirror_root> <build_root> <out_json> [level,...]"""
import json
import os
import subprocess
import sys
import time

MIRROR, BUILD, OUT = sys.argv[1:4]
LEVELS = (sys.argv[4] if len(sys.argv) > 4 else "national,nat2,sub,local,intl"
          + (",jud" if os.path.isdir(f"{MIRROR}/data/lint/jud/index") or os.path.isdir(f"{MIRROR}/jud/index") else "")).split(",")
SRC = {"national": "index", "nat2": "nat2/index", "sub": "sub/index", "local": "local/index", "intl": "intl/index",
       "jud": "jud/index"}
HOST = os.environ.get("K1_LINT", "lint-server")
RS = ["rsync", "-a", "--dry-run", "--itemize-changes", "--rsync-path=ionice -c3 nice -n 19 rsync"]
FILT = ["--exclude=.*/", "--include=*/", "--include=META.json", "--include=acts.parquet",
        "--include=provisions.parquet", "--exclude=*"]
now = lambda: time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())  # noqa: E731
rep = {"as_of_start": now(), "mirror": MIRROR, "levels": LEVELS, "counts": {}, "units": [], "errors": []}

# step 0: the mirror is still the build input
for lv in LEVELS:
    d = f"{BUILD}/done/{lv}"
    for f in os.listdir(d) if os.path.isdir(d) else ():
        if f.endswith(".json"):
            m = json.load(open(f"{d}/{f}"))
            p = f"{MIRROR}/data/lint/{SRC[lv]}/{m['unit']}/provisions.parquet"
            st = os.stat(p) if os.path.exists(p) else None
            if st is None or st.st_size != m.get("index_bytes") or int(st.st_mtime) != m.get("index_mtime"):
                rep["errors"].append(f"mirror changed after build: {lv}/{m['unit']}")

for lv in LEVELS:
    src, dst = f"{HOST}:/data/lint/{SRC[lv]}/", f"{MIRROR}/data/lint/{SRC[lv]}/"
    r = subprocess.run(RS + ["--delete"] + FILT + [src, dst], capture_output=True, text=True)
    if r.returncode not in (0, 24):
        rep["errors"].append(f"rsync {lv} rc={r.returncode}: {r.stderr[-300:]}")
        continue
    units, tonly = {}, []
    for line in r.stdout.splitlines():
        if line.startswith("*deleting"):
            path = line.split(None, 1)[1]
            u = path.split("/", 1)[0]
            if path.rstrip("/") == u:
                units[u] = ["gone", []]
            elif u not in units or units[u][0] != "gone":
                units.setdefault(u, ["changed", []])[1].append(path.split("/", 1)[1] + "(gone)")
        elif line.startswith(">f"):
            flags, path = line.split(" ", 1)
            u, f = path.split("/", 1)
            if flags[2:] == "+++++++++":
                units.setdefault(u, ["new", []])[1].append(f)
            elif flags[2:4] == ".." and flags[4] in "tT":   # same size; only times (and perms) differ
                tonly.append(path)
            else:
                units.setdefault(u, ["changed", []])[1].append(f)
    if tonly:   # same size, other mtime: compare bytes
        lst = f"{OUT}.{lv}.mtime_only.txt"
        open(lst, "w").write("".join(p + "\n" for p in tonly))
        r2 = subprocess.run(RS + ["--checksum", f"--files-from={lst}", src, dst], capture_output=True, text=True)
        if r2.returncode not in (0, 24):
            rep["errors"].append(f"rsync -c {lv} rc={r2.returncode}: {r2.stderr[-300:]}")
        differ = {ln.split(" ", 1)[1] for ln in r2.stdout.splitlines() if ln.startswith(">f")}
        for p in tonly:
            u, f = p.split("/", 1)
            if p in differ:
                units.setdefault(u, ["changed", []])[1].append(f)
            elif u not in units:
                units[u] = ["mtime_only", [f]]
    c = {}
    for u, (k, fs) in sorted(units.items()):
        c[k] = c.get(k, 0) + 1
        rep["units"].append([lv, u, k, fs])
    rep["counts"][lv] = c
rep["as_of_end"] = now()
json.dump(rep, open(OUT, "w"), indent=0)
differ = sum(v for c in rep["counts"].values() for k, v in c.items() if k != "mtime_only")
print(json.dumps({"counts": rep["counts"], "errors": len(rep["errors"]), "differ": differ}))
sys.exit(2 if rep["errors"] else (1 if differ else 0))
