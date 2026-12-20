"""Premint one shared registry of work and expression keys for a generation, before the shards
are built, so that every shard worker loads it frozen (one process mints, in one fixed order).

    premint.py --out <dir> --court br-tst=<pinned csv> --court hr-vsrh=<csv> ... --stage <dir>

Order: courts as given; within a court, shard by shard (shard k = csv rows [2000k, 2000k+2000));
within a shard, by decision_id (the order run.py builds a shard in). A row is minted when its court
matches, its source names a commit or release and its staged file exists (the rows run.py turns
into trees). Writes registry.jsonl, registry.jsonl.bind.jsonl, registry.jsonl.bind.head,
idcount.json ({"counts": {court|scheme|value: decisions carrying it}}) and premint.json (inputs,
row counts and hashes); then reloads the registry frozen to check it."""
import argparse, csv, hashlib, json, os, sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import run as R  # noqa: E402  (sets the paths for compiler.ids and glcv)
from courts2 import common  # noqa: E402
from courts2.bulk import rel_path, SEALED  # noqa: E402
from compiler.ids import registry  # noqa: E402

SHARD = 2000


def fsha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def select(court, csvp, stage):
    """[(shard, row_index, row, staged path)] of the rows that get a tree, in minting order;
    plus counts of the rows left out, by reason."""
    csv.field_size_limit(10 ** 9)
    out, skip, shard = [], {"other_court": 0, "no_revision": 0, "not_staged": 0}, []
    with open(csvp, encoding="utf-8", newline="") as f:
        for k, r in enumerate(csv.DictReader(f)):
            if k and k % SHARD == 0:
                out.extend(sorted(shard, key=lambda t: t[2]["decision_id"])); shard = []
            if r.get("court_id") != court:
                skip["other_court"] += 1; continue
            if not R.revision_of(court, r):
                skip["no_revision"] += 1; continue
            fp = os.path.join(stage, rel_path(court, r))
            if not os.path.isfile(fp):
                skip["not_staged"] += 1; continue
            shard.append((k // SHARD, k, r, fp))
    out.extend(sorted(shard, key=lambda t: t[2]["decision_id"]))
    return out, skip


def ids_of(job):
    court, r, fp = job
    rules = R.COURTS[court]["rules"]
    try:
        with open(fp, "rb") as f:
            data = common.text_of(f.read())
        us = common.units(data, rules.mode(data) if hasattr(rules, "mode") else rules.MODE)
        res = rules.classify(us, data, R.record(court, dict(r, _path=rel_path(court, r))))
        return sorted({(s, v) for s, v in res.get("official_ids", [])}), None
    except Exception as e:  # counted; such a row's tree fails the same way in run.py
        return [], repr(e)[:120]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--stage", required=True, help="folder holding <court>/... staged files")
    ap.add_argument("--court", action="append", required=True, help="court=pinned csv, in minting order")
    ap.add_argument("--procs", type=int, default=8)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    reg, prev, binds, seen = registry.Registry(None), common.GENESIS, [], set()
    counts, info = {}, {"generation": common.GENERATION, "parser": common.PARSER, "core_pin": common.CORE_PIN,
                        "courts": []}
    for spec in a.court:
        court, csvp = spec.split("=", 1)
        assert court not in SEALED and court in R.COURTS, court
        rows, skip = select(court, csvp, a.stage)
        dup = 0
        for _, _, r, _ in rows:
            did = court + "/" + r["decision_id"]
            if did in seen:
                dup += 1; continue
            seen.add(did)
            w = reg.mint("work", "first_seen", common.GENERATION)
            x = reg.mint("expression", "first_seen", common.GENERATION)
            row = dict(decision=did, work=w, expression=x, generation=common.GENERATION, seq=len(binds) + 1, prev=prev)
            row["hash"] = prev = common.bind_hash(prev, row)
            binds.append(row)
        errs, nids = 0, 0
        with Pool(a.procs) as p:
            per = {}
            for (ids, err), (_, _, r, _) in zip(p.imap(ids_of, [(court, r, fp) for _, _, r, fp in rows], chunksize=64), rows):
                errs += err is not None
                per.setdefault(r["decision_id"], set()).update(ids)
        for did, ids in per.items():
            for s, v in ids:
                k = common.id_key(court, s, v); counts[k] = counts.get(k, 0) + 1; nids += 1
        info["courts"].append(dict(court=court, csv=os.path.abspath(csvp), csv_sha256=fsha(csvp), minted=len(rows) - dup,
                                   duplicate_rows=dup, skipped=skip, classify_errors=errs, id_occurrences=nids))
        print(court, "minted", len(rows) - dup, "skip", skip, "dup", dup, "classify_errors", errs, flush=True)
    rp = os.path.join(a.out, "registry.jsonl")
    def put(path, blob):
        with open(path + ".tmp", "wb") as f:
            f.write(blob); f.flush(); os.fsync(f.fileno())
        os.replace(path + ".tmp", path)
    put(rp + ".bind.jsonl", b"".join((json.dumps(b, sort_keys=True) + "\n").encode() for b in binds))
    put(rp, reg.snapshot())
    put(rp + ".bind.head", json.dumps(dict(seq=len(binds), hash=prev, registry=reg.head()), sort_keys=True).encode())
    put(os.path.join(a.out, "idcount.json"), json.dumps({"counts": counts}, sort_keys=True, ensure_ascii=False).encode())
    m = common.Minter(rp, frozen=True)  # reload: chain, order, head and completeness
    assert m.head() == {"seq": len(binds), "hash": prev}
    info.update(bound=len(binds), bind_head=m.head(), registry_head=reg.head(),
                registry_sha256=fsha(rp), bind_sha256=fsha(rp + ".bind.jsonl"),
                idcount_sha256=fsha(os.path.join(a.out, "idcount.json")),
                ids_distinct=len(counts), ids_one_to_one=sum(1 for v in counts.values() if v == 1))
    put(os.path.join(a.out, "premint.json"), json.dumps(info, sort_keys=True, indent=1).encode())
    print("bound", len(binds), "ids", len(counts), "one_to_one", info["ids_one_to_one"], "exit 0")


if __name__ == "__main__":
    main()
