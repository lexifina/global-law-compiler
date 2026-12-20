"""K1 phase A driver: every unit of national, sub, local, nat2 and intl, largest first, in a
process pool. usage: k1_run.py <out_root> <workers> [national|sub|local|nat2|intl|all] [index_root_override]"""
import glob
import os
import sys
import time
import traceback
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import k1_unit  # noqa: E402
import k1_unit_sql  # noqa: E402  (default builder: same rows, per-provision work in DuckDB)

ROOT = os.environ.get("K1_ROOT", "")      # a mirror of /data/lint elsewhere
LEVELS = {"national": ROOT + "/data/lint/index/*/provisions.parquet",
          "sub": ROOT + "/data/lint/sub/index/*/provisions.parquet",
          "local": ROOT + "/data/lint/local/index/*/provisions.parquet",
          "nat2": ROOT + "/data/lint/nat2/index/*/provisions.parquet",
          "intl": ROOT + "/data/lint/intl/index/*/provisions.parquet",
          "jud": ROOT + "/data/lint/jud/index/*/provisions.parquet"}     # courts units (CJ1, 18 Dec 2026)


def job(a):
    out, level, unit, d = a
    try:
        (k1_unit.main if os.environ.get("K1_BUILDER") == "py" else k1_unit_sql.main)(out, level, unit, d)
        return None
    except Exception:
        return f"{level}/{unit}: {traceback.format_exc()[-600:]}"


if __name__ == "__main__":
    out, workers = sys.argv[1], int(sys.argv[2])
    which = sys.argv[3] if len(sys.argv) > 3 else "all"
    os.makedirs(out, exist_ok=True)
    tasks = []
    skip = set(filter(None, os.environ.get("K1_SKIP", "").split(",")))
    for level, pat in LEVELS.items():
        if which not in ("all", level):
            continue
        for f in glob.glob(pat):
            d = os.path.dirname(f)
            if os.path.exists(f"{d}/META.json") and f"{level}/{os.path.basename(d)}" not in skip:
                tasks.append((os.path.getsize(f), out, level, os.path.basename(d), d))
    tasks.sort(reverse=True)
    part = os.environ.get("K1_PART")          # "i/n": every n-th task from i, for several drivers on one level
    if part:
        i, k = map(int, part.split("/"))
        tasks = tasks[i::k]
    t0 = time.time()
    errs = open(f"{out}/errors.log", "a")
    with Pool(workers, maxtasksperchild=300) as p:
        for i, e in enumerate(p.imap_unordered(job, [t[1:] for t in tasks], chunksize=1), 1):
            if e:
                errs.write(e + "\n---\n")
                errs.flush()
            if i % 500 == 0 or i == len(tasks):
                print(f"{time.strftime('%H:%M:%S')} {i}/{len(tasks)} {round(time.time() - t0)}s", flush=True)
