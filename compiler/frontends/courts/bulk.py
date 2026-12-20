"""Bulk driver: build every shard of one court straight from the held corpus (read only) into the build store.

    python -m compiler.frontends.courts.bulk --court fr-ce [--shards 0:10] [--store DIR]

The court's decisions.csv is read once and pinned by sha256; rows are sorted by decision_id and shard k is
rows [2000k, 2000k+2000). Each shard is written to <store>/<court>/sNN.tmp and renamed to sNN when complete, so
a shard folder that exists is whole. Rows without a held file get no tree and are listed in missing.json.
A shard already present with a manifest at the same csv pin and commit is skipped (resume)."""
import argparse, json, os, shutil, sys, time
from compiler.frontends.courts import holdings, ident, inventory, run

STORE = "/data/lint/ast-store/glc-f-courts/gen1"
SIZE = 2000


def shard_rows(rows):
    rs = run.select(rows)
    return [rs[i:i + SIZE] for i in range(0, len(rs), SIZE)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--court", required=True)
    ap.add_argument("--shards", help="a:b range of shard numbers (default all)")
    ap.add_argument("--store", default=STORE)
    ap.add_argument("--run", default="run-f-courts-gen1")
    ap.add_argument("--registry", help="registry of minted keys, one per court, shared by its shards (default <store>/<court>/registry.jsonl)")
    a = ap.parse_args()
    if inventory.excluded(a.court):
        sys.exit("court %s is excluded (sealed)" % a.court)
    csvp = os.path.join(inventory.ROOT, a.court, "decisions.csv")
    sha = run.file_sha(csvp)
    _, rows = inventory.table(a.court)
    shards = shard_rows(rows)
    amb = inventory.ambiguous_ids(rows)
    tab = holdings.table_ids(rows, amb)   # FLAG-60113: identifiers of the whole court table
    lo, hi = 0, len(shards)
    if a.shards:
        x, y = a.shards.split(":")
        lo, hi = int(x or 0), min(hi, int(y) if y else hi)
    head = run.commit()
    cdir = os.path.join(a.store, a.court)
    os.makedirs(cdir, exist_ok=True)
    minter = ident.Minter(a.registry or os.path.join(cdir, "registry.jsonl"))
    for k in range(len(shards)):   # every pinned head of a finished shard must still hold
        mp = os.path.join(cdir, "s%02d" % k, "manifest.json")
        if os.path.exists(mp):
            minter.verify_against(json.load(open(mp)).get("binding_head"))
    minter.recover()   # trailing unbound mints are retired only after every pin held
    for k in range(lo, hi):
        d = os.path.join(cdir, "s%02d" % k)
        mp = os.path.join(d, "manifest.json")
        if os.path.exists(mp):
            m = json.load(open(mp))
            if m.get("input", {}).get("decisions_csv_sha256") == sha and m.get("commit") == head:
                print(a.court, "s%02d" % k, "present, skipped", flush=True); continue
            shutil.rmtree(d)
        tmp = d + ".tmp"
        shutil.rmtree(tmp, ignore_errors=True)
        t0 = time.time()
        sel = shards[k]
        start = SIZE * k
        m = run.write_shard(a.court, len(rows), sel, tmp, a.run, "s%02d" % k, sha, "%d:%d" % (start, start + len(sel)), minter, amb, tab)
        missing = [dict(id=r.get("decision_id")) for r in sel if inventory.resolve(a.court, r) is None]
        with open(os.path.join(tmp, "missing.json"), "w") as f:
            json.dump(missing, f)
        m["elapsed_total_s"] = round(time.time() - t0, 1)
        m["binding_head"] = minter.head()
        with open(os.path.join(tmp, "manifest.json.tmp"), "w") as f:
            json.dump(m, f, sort_keys=True, indent=1)
        os.replace(os.path.join(tmp, "manifest.json.tmp"), os.path.join(tmp, "manifest.json"))
        os.rename(tmp, d)
        t = m["trees"]
        print(a.court, "s%02d" % k, "rows", len(sel), "trees", t["emitted"], "valid", t["validator_ok"], "gap",
              t["retrieval_gap"], "replay", t["replay_ok"], "prov", t["provisions"], "missing", len(missing),
              "bundle_ok", m["bundle_ok"], "s", m["elapsed_total_s"], flush=True)


if __name__ == "__main__":
    main()
