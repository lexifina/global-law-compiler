"""K1 phase A: one unit index -> occurrence rows with address and expression key (SPEC 1-3, 6, 7).
Resumable: a unit with a done marker is skipped. Read-only on the index.
usage: k1_unit.py <out_root> <level> <unit> <unit_dir> [label]"""
import hashlib
import json
import os
import sys
import time
from collections import Counter

sys.path.insert(0, os.environ.get("K1_GLC", "/data/lint/work/provenance-fix/glc"))
import duckdb  # noqa: E402
import pyarrow as pa  # noqa: E402
import pyarrow.parquet as pq  # noqa: E402

from compiler.provenance import provkeys as pk  # noqa: E402

COLS = ["prov_id", "act_id", "seq", "path", "text", "text_sha256", "file", "line_start", "line_end"]
TMP_SCHEMA = pa.schema([("prov_id", pa.string()), ("act_id", pa.string()), ("seq", pa.int64()),
                        ("label_path", pa.string()), ("expression_key", pa.string()),
                        ("text_sha256", pa.string()), ("file", pa.string()),
                        ("line_start", pa.int64()), ("line_end", pa.int64()), ("pflags", pa.string())])
OCC_SCHEMA = pa.schema([("level", pa.string()), ("unit", pa.string()), ("jurisdiction", pa.string()),
                        ("country", pa.string()), ("prov_id", pa.string()), ("act_id", pa.string()),
                        ("seq", pa.int64()), ("label_path", pa.string()), ("address", pa.string()),
                        ("expression_key", pa.string()), ("text_sha256", pa.string()), ("file", pa.string()),
                        ("line_start", pa.int64()), ("line_end", pa.int64()), ("flags", pa.string())])
ACT_SCHEMA = pa.schema([("level", pa.string()), ("unit", pa.string()), ("jurisdiction", pa.string()),
                        ("act_id", pa.string()), ("act_ident", pa.string()), ("act_basis", pa.string()),
                        ("flags", pa.string()), ("official_url", pa.string()), ("title", pa.string()),
                        ("provisions", pa.int64())])


def file_sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def index_state(prov_path):
    """The index file a done marker describes: its path below K1_ROOT, SHA-256, size and mtime (k1_global and
    keys_drop refuse a marker without them)."""
    root = os.environ.get("K1_ROOT", "")
    return {"index_file_sha256": file_sha256(prov_path),
            "index_path": prov_path[len(root):] if prov_path.startswith(root) else prov_path,
            "index_bytes": os.path.getsize(prov_path), "index_mtime": int(os.path.getmtime(prov_path))}


DERIVATION = "pf-addr/3"   # SPEC v1.5: t: identity over the sorted text hashes (no order, no title); no text read


def phase1(prov_path, part, lo, hi):
    """Row groups [lo, hi) of one provisions.parquet -> part file. Reads no text, except
    for a row group in which some row has no valid text_sha256 (then it is computed)."""
    lo, hi = int(lo), int(hi)
    pf = pq.ParquetFile(prov_path)
    names = set(pf.schema_arrow.names)
    cols = [c for c in COLS if c in names and c != "text"]
    n = filled = 0
    w = pq.ParquetWriter(part, TMP_SCHEMA, compression="zstd")
    for rg in range(lo, hi):
        t = pf.read_row_group(rg, columns=cols).to_pydict()
        m = len(t["prov_id"])
        get = lambda c: t.get(c) or [None] * m
        ths, paths = get("text_sha256"), get("path")
        texts = None
        if any(not pk.is_sha256(x) for x in ths):
            texts = pf.read_row_group(rg, columns=["text"]).column(0).to_pylist() if "text" in names else [None] * m
        lps, th_out, fl = [], [], []
        for i in range(m):
            p = paths[i]
            lps.append(pk.label_path([x for x in p if x] if p else []))
            th = ths[i]
            f = ""
            if not pk.is_sha256(th):
                tx = texts[i] if type(texts[i]) is str else ""
                th = hashlib.sha256(tx.encode("utf-8", "surrogatepass")).hexdigest()
                filled += 1
                f = "text_sha256_filled"
            th_out.append(th)
            fl.append(f)
        seq = get("seq")
        w.write_table(pa.table({"prov_id": t["prov_id"], "act_id": get("act_id"),
                                "seq": [x if x is not None else 0 for x in seq], "label_path": lps,
                                "expression_key": [None] * m, "text_sha256": th_out, "file": get("file"),
                                "line_start": get("line_start"), "line_end": get("line_end"), "pflags": fl},
                               schema=TMP_SCHEMA))
        n += m
        del t
    w.close()
    with open(part[:-len(".parquet")] + ".json", "w") as f:
        json.dump([n, filled, 0], f)
    return n, filled, 0


def acts_meta(d):
    """act_id -> {act_id, title, official_url} from the unit's acts.parquet."""
    out = {}
    if os.path.exists(f"{d}/acts.parquet"):
        at = pq.read_table(f"{d}/acts.parquet")
        an = set(at.column_names)
        at = at.select([c for c in ("act_id", "title", "official_url") if c in an]).to_pydict()
        m = len(at["act_id"])
        for i, aid in enumerate(at["act_id"]):
            out[aid] = {"act_id": aid, "title": (at.get("title") or [None] * m)[i],
                        "official_url": (at.get("official_url") or [None] * m)[i]}
    return out


def phase2(out, level, unit, d, label, bucket, nb):
    """Acts with hash(act_id) % nb == bucket: identities, addresses, occurrence rows. The
    identity plan counts every act row of the unit, so a bucket gives the same rows as the
    whole unit would. Gives act_id -> [ident, basis, flags, provisions]."""
    bucket, nb = int(bucket), int(nb)
    meta = json.load(open(f"{d}/META.json"))
    j = pk.jurisdiction(level, meta)
    country = (meta.get("parent_cc") or meta.get("cc") or unit).lower()
    tmp = f"{out}/tmp/{level}/{label}/*.parquet"
    meta_by = acts_meta(d)
    plan = pk.plan_act_idents(j, list(meta_by.values()))
    con = duckdb.connect()
    con.execute(f"SET memory_limit='{os.environ.get('K1_MEM', '1500MB')}'; SET threads=1; "
                f"SET temp_directory='{out}/duck/{level}__{label}__{bucket}'; SET preserve_insertion_order=false")
    final = {}
    name = f"{label}.parquet" if nb == 1 else f"{label}.b{bucket:03d}.parquet"
    ow = pq.ParquetWriter(f"{out}/occ/{level}/{name}", OCC_SCHEMA, compression="zstd")
    where = "" if nb == 1 else f"where hash(coalesce(act_id, '')) % {nb} = {bucket}"
    cur = con.execute(f"select act_id, seq, prov_id, label_path, expression_key, text_sha256, file, line_start, "
                      f"line_end, pflags from read_parquet('{tmp}') {where} order by act_id, seq, prov_id")
    buf = {k: [] for k in OCC_SCHEMA.names}
    group = []

    def flush_group(g):
        aid = g[0][0]
        ident, basis, aflags = plan.get(aid, (None, "t", ("no_act_row",)))
        if ident is None:
            ident = pk.text_ident(j, [r[5] for r in g])
        final[aid] = [ident, basis, list(aflags), len(g)]
        for r, (suf, fl) in zip(g, pk.disambiguate((r[3], r[5]) for r in g)):
            buf["level"].append(level); buf["unit"].append(unit); buf["jurisdiction"].append(j)
            buf["country"].append(country); buf["prov_id"].append(r[2]); buf["act_id"].append(aid)
            buf["seq"].append(r[1]); buf["label_path"].append(r[3])
            buf["address"].append(pk.address(j, ident, r[3], suf)); buf["expression_key"].append(r[4])
            buf["text_sha256"].append(r[5]); buf["file"].append(r[6]); buf["line_start"].append(r[7])
            buf["line_end"].append(r[8]); buf["flags"].append(",".join([x for x in [r[9]] + list(fl) if x]))

    while True:
        rows = cur.fetchmany(100000)
        if not rows:
            break
        for r in rows:
            if group and r[0] != group[0][0]:
                flush_group(group)
                group = []
            group.append(r)
        if len(buf["prov_id"]) >= 200000:
            ow.write_table(pa.table(buf, schema=OCC_SCHEMA))
            buf = {k: [] for k in OCC_SCHEMA.names}
    if group:
        flush_group(group)
    if buf["prov_id"]:
        ow.write_table(pa.table(buf, schema=OCC_SCHEMA))
    ow.close()
    con.close()
    if nb > 1:
        with open(f"{out}/acts/{level}/{label}.b{bucket:03d}.json", "w") as f:
            json.dump(final, f)
    return final


def write_acts(out, level, unit, label, j, d, final):
    """The unit's acts table; dup_in_unit: one identity given to two acts of the unit (an act held twice)."""
    meta_by = acts_meta(d)
    same = Counter(v[0] for v in final.values())
    acts_out = {k: [] for k in ACT_SCHEMA.names}
    for aid in sorted(final, key=str):
        ident, basis, fl, cnt = final[aid]
        if same[ident] > 1:
            fl = fl + ["dup_in_unit"]
        m = meta_by.get(aid) or {}
        for k, v in (("level", level), ("unit", unit), ("jurisdiction", j), ("act_id", aid), ("act_ident", ident),
                     ("act_basis", basis), ("flags", ",".join(fl)), ("official_url", m.get("official_url")),
                     ("title", m.get("title")), ("provisions", cnt)):
            acts_out[k].append(v)
    pq.write_table(pa.table(acts_out, schema=ACT_SCHEMA), f"{out}/acts/{level}/{label}.parquet", compression="zstd")


def snapshot(level, unit, n, cur):
    """The snapshot key (SPEC 7) of a cursor over label path + unit separator + text hash, streamed in byte order."""
    def items():
        while True:
            rows = cur.fetchmany(200000)
            if not rows:
                return
            for (it,) in rows:
                yield it.encode("utf-8", "surrogatepass")
    return pk.snapshot_key_sorted(level, unit, n, items())


def main(out, level, unit, d, label=None):
    label = label or unit
    done = f"{out}/done/{level}/{label}.json"
    if os.path.exists(done):
        try:
            if json.load(open(done)).get("derivation") == DERIVATION:
                return
        except ValueError:
            pass
    for sub in ("occ", "acts", "tmp", "done"):
        os.makedirs(f"{out}/{sub}/{level}", exist_ok=True)
    t0 = time.time()
    meta = json.load(open(f"{d}/META.json"))
    j = pk.jurisdiction(level, meta)
    country = (meta.get("parent_cc") or meta.get("cc") or unit).lower()
    prov_path = f"{d}/provisions.parquet"
    tmpdir = f"{out}/tmp/{level}/{label}"
    os.makedirs(tmpdir, exist_ok=True)
    for f in os.listdir(tmpdir):
        os.remove(f"{tmpdir}/{f}")
    nrg = pq.ParquetFile(prov_path).num_row_groups
    split = max(1, min(int(os.environ.get("K1_SPLIT", "1")), nrg)) if pq.ParquetFile(prov_path).metadata.num_rows > 200000 else 1
    if split == 1:
        n, filled, mism = phase1(prov_path, f"{tmpdir}/000.parquet", 0, nrg)
    else:
        import subprocess
        step = -(-nrg // split)
        procs = [subprocess.Popen([sys.executable, os.path.abspath(__file__), "--phase1", prov_path,
                                   f"{tmpdir}/{i:03d}.parquet", str(lo), str(min(lo + step, nrg))])
                 for i, lo in enumerate(range(0, nrg, step))]
        if any([pr.wait() != 0 for pr in procs]):
            raise RuntimeError(f"phase1 split failed for {level}/{unit}")
        n = filled = mism = 0
        for f in sorted(os.listdir(tmpdir)):
            if f.endswith(".json"):
                c = json.load(open(f"{tmpdir}/{f}"))
                n, filled, mism = n + c[0], filled + c[1], mism + c[2]
    tmp = f"{tmpdir}/*.parquet"
    t1 = time.time()
    nb = max(1, int(os.environ.get("K1_BUCKETS", "1"))) if n > 200000 else 1
    if nb == 1:
        final = phase2(out, level, unit, d, label, 0, 1)
    else:
        import subprocess
        procs = [subprocess.Popen([sys.executable, os.path.abspath(__file__), "--phase2", out, level, unit, d, label,
                                   str(b), str(nb)]) for b in range(nb)]
        if any([pr.wait() != 0 for pr in procs]):
            raise RuntimeError(f"phase2 buckets failed for {level}/{unit}")
        final = {}
        for b in range(nb):
            final.update(json.load(open(f"{out}/acts/{level}/{label}.b{b:03d}.json")))
            os.remove(f"{out}/acts/{level}/{label}.b{b:03d}.json")
    write_acts(out, level, unit, label, j, d, final)
    con = duckdb.connect()
    con.execute(f"SET memory_limit='{os.environ.get('K1_MEM', '1500MB')}'; SET threads={min(nb, 4)}; "
                f"SET temp_directory='{out}/duck/{level}__{label}'; SET preserve_insertion_order=false")
    # snapshot (SPEC 7), streamed in byte order
    cur = con.execute(f"select label_path || chr(31) || text_sha256 as it from read_parquet('{tmp}') order by it")
    snap = snapshot(level, unit, n, cur)
    con.close()
    import shutil
    shutil.rmtree(tmpdir, ignore_errors=True)
    summary = {"derivation": DERIVATION, "level": level, "unit": unit, "label": label, "jurisdiction": j, "country": country, "rows": n,
               "acts": len(final), "snapshot": snap, **index_state(prov_path), "corpus_repo": meta.get("corpus_repo"),
               "corpus_commit": meta.get("corpus_commit"), "built_at": meta.get("built_at"),
               "text_sha256_filled": filled, "text_sha256_mismatch": mism,
               "bases": dict(Counter(v[1] for v in final.values())),
               "seconds": [round(t1 - t0, 1), round(time.time() - t1, 1)]}
    with open(done + ".tmp", "w") as f:
        json.dump(summary, f)
    os.replace(done + ".tmp", done)


if __name__ == "__main__":
    if sys.argv[1] == "--phase1":
        phase1(*sys.argv[2:6])
    elif sys.argv[1] == "--phase2":
        phase2(*sys.argv[2:9])
    else:
        main(*sys.argv[1:])
