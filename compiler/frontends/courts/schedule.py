"""Run the family's bulk jobs within the server limits: at most 12 workers at night and 4 from 06:00 to 22:00 UTC,
a new worker only while the 1-minute load is under 40, and one worker per court at a time
(the shards of a court share one key registry and one binding file, which take a single writer). Jobs are (court, shard range) chunks, largest court first.

    python -m compiler.frontends.courts.schedule --courts fr-ce,br-stj,... --chunk 5 --log DIR"""
import argparse, os, subprocess, sys, time
from compiler.frontends.courts import bulk, inventory


def limit(cap=None):
    h = time.gmtime().tm_hour
    n = 4 if 6 <= h < 22 else 12
    return n if cap is None else cap


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--courts", required=True)
    ap.add_argument("--chunk", type=int, default=5)
    ap.add_argument("--log", required=True)
    ap.add_argument("--store", default=bulk.STORE)
    ap.add_argument("--max-load", type=float, default=40.0)
    ap.add_argument("--run", default="run-f-courts-gen1")
    ap.add_argument("--workers", type=int, default=None,
                    help="fixed worker cap for a machine with its own limit (default: 4 by day, 12 at night)")
    a = ap.parse_args()
    os.makedirs(a.log, exist_ok=True)
    jobs = []
    for c in a.courts.split(","):
        if inventory.excluded(c):
            continue
        _, rows = inventory.table(c)
        n = (len(rows) + bulk.SIZE - 1) // bulk.SIZE
        jobs += [(c, k, min(n, k + a.chunk)) for k in range(0, n, a.chunk)]
    print("jobs", len(jobs), flush=True)
    running = []
    while jobs or running:
        running = [(p, j) for p, j in running if p.poll() is None or print("end", j, p.returncode, flush=True)]
        busy = {j[0] for _, j in running}   # one job per court: its shards share one registry and binding
        free = [i for i, j in enumerate(jobs) if j[0] not in busy]
        if free and len(running) < limit(a.workers) and os.getloadavg()[0] < a.max_load:
            c, x, y = jobs.pop(free[0])
            with open(os.path.join(a.log, "%s-%03d.log" % (c, x)), "w") as lf:   # the worker keeps its own handle
                p = subprocess.Popen([sys.executable, "-m", "compiler.frontends.courts.bulk", "--court", c, "--shards",
                                      "%d:%d" % (x, y), "--store", a.store, "--run", a.run], stdout=lf,
                                     stderr=subprocess.STDOUT)
            running.append((p, (c, x, y)))
            print("start", c, x, y, "load %.1f" % os.getloadavg()[0], "workers", len(running), flush=True)
            time.sleep(20)
        else:
            time.sleep(15)
    print("all done", flush=True)


if __name__ == "__main__":
    main()
