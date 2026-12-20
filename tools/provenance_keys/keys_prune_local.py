"""Key catch-up, local pruning on the build machine (review rule 18 Dec: local working copies and push
caches may be deleted after 12 hours). Candidates: files of build/global-<gen>/ other than its json reports (working
tables of a published generation) and store/objects not referenced by the release in store/CURRENT (copies of objects
the lint store holds). Deleted when older than 12 hours; if the shared disk has less than K1_MIN_FREE_GB (60) free,
the oldest candidates go first until it has, since a full disk stops other work on the machine.
usage: keys_prune_local.py [KEYS_DIR]"""
import json
import os
import shutil
import sys
import time

B = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("GLC_KEYS_DIR", os.path.expanduser("~/keys"))
min_free = float(os.environ.get("K1_MIN_FREE_GB", "60")) * 1e9
now = time.time()
cur = open(f"{B}/store/CURRENT").read().strip()[2:]
keep = {o["sha256"] + ".parquet" for o in json.load(open(f"{B}/store/releases/{cur}.json"))["objects"]}
cand = []
for f in os.listdir(f"{B}/store/objects"):
    if f.endswith(".parquet") and f not in keep:
        p = f"{B}/store/objects/{f}"
        cand.append((os.path.getmtime(p), p))
for d in os.listdir(f"{B}/build"):
    if d.startswith("global-"):
        for f in os.listdir(f"{B}/build/{d}"):
            if not f.endswith(".json"):
                p = f"{B}/build/{d}/{f}"
                cand.append((os.path.getmtime(p), p))
cand.sort()
gone, early = 0, 0
for t, p in cand:
    old = now - t > 12 * 3600
    if not old and shutil.disk_usage(B).free >= min_free:
        continue
    early += not old
    shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    gone += 1
print(json.dumps({"candidates": len(cand), "deleted": gone, "deleted_before_12h_for_disk": early,
                  "free_gb": round(shutil.disk_usage(B).free / 1e9, 1)}))
