"""K1 phase A, column-store form: the same rows as k1_unit.py (derivation pf-addr/2), with the
per-provision work in DuckDB and only the per-act identities and the snapshot hash in Python.
usage: k1_unit_sql.py <out_root> <level> <unit> <unit_dir> [label]"""
import json
import os
import sys
import time
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import duckdb  # noqa: E402
import pyarrow as pa  # noqa: E402

import k1_unit  # noqa: E402
from k1_unit import ACT_SCHEMA, DERIVATION, acts_meta, file_sha256, pk  # noqa: E402

HEX64 = "^[0-9a-f]{64}$"


def main(out, level, unit, d, label=None):
    label = label or unit
    done = f"{out}/done/{level}/{label}.json"
    if os.path.exists(done):
        try:
            if json.load(open(done)).get("derivation") == DERIVATION:
                return
        except ValueError:
            pass
    for sub in ("occ", "acts", "done", "duck"):
        os.makedirs(f"{out}/{sub}/{level}", exist_ok=True)
    t0 = time.time()
    meta = json.load(open(f"{d}/META.json"))
    j = pk.jurisdiction(level, meta)
    country = (meta.get("parent_cc") or meta.get("cc") or unit).lower()
    prov_path = f"{d}/provisions.parquet"
    con = duckdb.connect()
    con.execute(f"SET memory_limit='{os.environ.get('K1_MEM', '1500MB')}'; SET threads={os.environ.get('K1_THREADS', '2')}; "
                f"SET temp_directory='{out}/duck/{level}/{label}'; SET preserve_insertion_order=false")
    cols = {r[0] for r in con.execute(f"DESCRIBE SELECT * FROM read_parquet('{prov_path}')").fetchall()}
    seq = "coalesce(seq, 0)" if "seq" in cols else "0"
    path = "coalesce(path, [])" if "path" in cols else "[]::VARCHAR[]"
    th = "text_sha256" if "text_sha256" in cols else "NULL::VARCHAR"
    opt = {c: (c if c in cols else f"NULL::{t}") for c, t in (("file", "VARCHAR"), ("line_start", "BIGINT"),
                                                              ("line_end", "BIGINT"))}
    bad = con.execute(f"SELECT count(*) FROM read_parquet('{prov_path}') WHERE {th} IS NULL "
                      f"OR NOT regexp_full_match({th}, '{HEX64[1:-1]}')").fetchone()[0]
    if bad:
        thx = f"CASE WHEN {th} IS NOT NULL AND regexp_full_match({th}, '{HEX64[1:-1]}') THEN {th} " \
              f"ELSE sha256(coalesce(text, '')) END"
        flg = f"CASE WHEN {th} IS NOT NULL AND regexp_full_match({th}, '{HEX64[1:-1]}') THEN '' ELSE 'text_sha256_filled' END"
    else:
        thx, flg = th, "''"
    con.execute(f"""CREATE TEMP TABLE p AS SELECT prov_id, act_id, CAST({seq} AS BIGINT) AS seq,
        array_to_string(list_filter({path}, lambda x: x IS NOT NULL AND x <> ''), '/') AS label_path,
        {thx} AS text_sha256, {opt['file']} AS file, CAST({opt['line_start']} AS BIGINT) AS line_start,
        CAST({opt['line_end']} AS BIGINT) AS line_end, {flg} AS pflags FROM read_parquet('{prov_path}')""")
    n, filled = con.execute("SELECT count(*), count(*) FILTER (WHERE pflags <> '') FROM p").fetchone()
    t1 = time.time()
    # act identities (SPEC 2): plan over every act row, then t: over the text hashes in seq order
    meta_by = acts_meta(d)
    plan = pk.plan_act_idents(j, list(meta_by.values()))
    counts = dict(con.execute("SELECT act_id, count(*) FROM p GROUP BY act_id").fetchall())
    need = [a for a in counts if plan.get(a, (None,))[0] is None]
    final = {}
    for a in counts:
        ident, basis, fl = plan.get(a, (None, "t", ("no_act_row",)))
        final[a] = [ident, basis, list(fl), counts[a]]
    if need:
        con.register("need_t", pa.table({"act_id": pa.array([a for a in need if a is not None], pa.string())}))
        q = ("SELECT act_id, list(text_sha256 ORDER BY seq, prov_id) FROM p WHERE act_id IN (SELECT act_id FROM need_t) "
             "GROUP BY act_id")
        if None in need:
            q += " UNION ALL SELECT NULL, list(text_sha256 ORDER BY seq, prov_id) FROM p WHERE act_id IS NULL"
        cur = con.execute(q)
        while True:
            rows = cur.fetchmany(50000)
            if not rows:
                break
            for a, hs in rows:
                final[a][0] = pk.text_ident(j, hs)
    con.register("idents", pa.table({"act_id": pa.array(list(final), pa.string()),
                                     "act_ident": pa.array([v[0] for v in final.values()], pa.string())}))
    # addresses (SPEC 3): content suffix for repeated labels, counter only among identical texts
    occ_path = f"{out}/occ/{level}/{label}.parquet"
    con.execute(f"""COPY (SELECT '{level}' AS level, '{unit}' AS unit, '{j}' AS jurisdiction, '{country}' AS country,
        p.prov_id, p.act_id, p.seq, p.label_path,
        'leg:' || '{j}' || '/' || i.act_ident || '#' || p.label_path ||
          CASE WHEN count(*) OVER (PARTITION BY p.act_id, p.label_path) = 1 THEN ''
               WHEN count(*) OVER (PARTITION BY p.act_id, p.label_path, p.text_sha256) > 1
                 THEN '~b' || substr(p.text_sha256, 1, 12) || '~' ||
                      CAST(row_number() OVER (PARTITION BY p.act_id, p.label_path, p.text_sha256 ORDER BY p.seq, p.prov_id) AS VARCHAR)
               ELSE '~b' || substr(p.text_sha256, 1, 12) END AS address,
        NULL::VARCHAR AS expression_key, p.text_sha256, p.file, p.line_start, p.line_end,
        concat_ws(',', nullif(p.pflags, ''),
          CASE WHEN count(*) OVER (PARTITION BY p.act_id, p.label_path) = 1 THEN NULL
               WHEN count(*) OVER (PARTITION BY p.act_id, p.label_path, p.text_sha256) > 1 THEN 'repeated_label,positional'
               ELSE 'repeated_label' END) AS flags
        FROM p JOIN idents i ON i.act_id IS NOT DISTINCT FROM p.act_id)
        TO '{occ_path}.tmp' (FORMAT parquet, COMPRESSION zstd)""")
    os.replace(f"{occ_path}.tmp", occ_path)
    # acts table, with dup_in_unit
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
    import pyarrow.parquet as pq
    pq.write_table(pa.table(acts_out, schema=ACT_SCHEMA), f"{out}/acts/{level}/{label}.parquet", compression="zstd")
    # snapshot (SPEC 7), streamed in byte order
    cur = con.execute("SELECT label_path || chr(31) || text_sha256 AS it FROM p ORDER BY it")

    def items():
        while True:
            rows = cur.fetchmany(200000)
            if not rows:
                return
            for (it,) in rows:
                yield it.encode("utf-8", "surrogatepass")
    snap = pk.snapshot_key_sorted(level, unit, n, items())
    con.close()
    import shutil
    shutil.rmtree(f"{out}/duck/{level}/{label}", ignore_errors=True)
    summary = {"derivation": DERIVATION, "builder": "k1_unit_sql", "level": level, "unit": unit, "label": label,
               "jurisdiction": j, "country": country, "rows": n, "acts": len(final), "snapshot": snap,
               "index_file_sha256": file_sha256(prov_path),
               "index_path": prov_path[len(os.environ.get("K1_ROOT", "")):] if prov_path.startswith(os.environ.get("K1_ROOT", "")) else prov_path,
               "index_bytes": os.path.getsize(prov_path), "index_mtime": int(os.path.getmtime(prov_path)),
               "corpus_repo": meta.get("corpus_repo"), "corpus_commit": meta.get("corpus_commit"),
               "built_at": meta.get("built_at"), "text_sha256_filled": filled, "text_sha256_mismatch": 0,
               "bases": dict(Counter(v[1] for v in final.values())),
               "seconds": [round(t1 - t0, 1), round(time.time() - t1, 1)]}
    with open(done + ".tmp", "w") as f:
        json.dump(summary, f)
    os.replace(done + ".tmp", done)


k1_unit.main_sql = main

if __name__ == "__main__":
    main(*sys.argv[1:])
