"""K1 stability test (SPEC: 100% of keys must survive a folder move).
(1) real move: the layout migration's indexes rebuilt from the new folder layout (index-new/<cc>)
    against the held national index, joined by its tables/<cc>.provs.parquet;
(2) synthetic move on a copy: act folders renamed and reordered, rows shuffled.
usage: k1_stability.py <build_root> <out_root> real|synthetic [cc ...]"""
import glob
import hashlib
import json
import os
import random
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import duckdb  # noqa: E402
import pyarrow as pa  # noqa: E402
import pyarrow.parquet as pq  # noqa: E402

import k1_unit_sql as k1_unit  # noqa: E402

ROOT = os.environ.get("K1_ROOT", "")
LM = ROOT + "/data/lint/work/layout-migration"


def occ_files(root, level, label):
    return sorted(glob.glob(f"{root}/occ/{level}/{label}.parquet") +
                  glob.glob(f"{root}/occ/{level}/{label}.b[0-9][0-9][0-9].parquet"))


def real(build, out, ccs):
    res = {}
    for cc in ccs:
        old = occ_files(build, "national", cc)
        if not (os.path.exists(f"{build}/done/national/{cc}.json") and not os.path.exists(f"{out}/skip-{cc}") and os.path.exists(f"{LM}/index-new/{cc}/provisions.parquet")
                and os.path.exists(f"{LM}/tables/{cc}.provs.parquet")):
            continue
        k1_unit.main(out, "national", cc, f"{LM}/index-new/{cc}")
        new = occ_files(out, "national", cc)
        c = duckdb.connect()
        c.execute("SET threads=2; SET memory_limit='2GB'")
        c.execute(f"CREATE TABLE o AS SELECT * FROM read_parquet({old!r})")
        c.execute(f"CREATE TABLE n AS SELECT * FROM read_parquet({new!r})")
        c.execute(f"CREATE TABLE t AS SELECT * FROM read_parquet('{LM}/tables/{cc}.provs.parquet')")
        # acts whose words did not change: same multiset of text hashes under the old and new act
        c.execute("""CREATE TABLE am AS SELECT DISTINCT old_act, new_act FROM t WHERE new_act IS NOT NULL""")
        c.execute("""CREATE TABLE same_act AS SELECT am.old_act FROM am
            JOIN (SELECT act_id, list(text_sha256 ORDER BY text_sha256) h FROM o GROUP BY 1) a ON a.act_id = am.old_act
            JOIN (SELECT act_id, list(text_sha256 ORDER BY text_sha256) h FROM n GROUP BY 1) b ON b.act_id = am.new_act
            WHERE a.h = b.h""")
        q = c.execute("""SELECT count(*),
              sum(CASE WHEN o.address = n.address THEN 1 ELSE 0 END),
              sum(CASE WHEN o.prov_id = n.prov_id THEN 1 ELSE 0 END),
              sum(CASE WHEN s.old_act IS NOT NULL THEN 1 ELSE 0 END),
              sum(CASE WHEN s.old_act IS NOT NULL AND o.address = n.address THEN 1 ELSE 0 END),
              sum(CASE WHEN o.text_sha256 = n.text_sha256 THEN 1 ELSE 0 END),
              sum(CASE WHEN o.text_sha256 = n.text_sha256 AND o.address = n.address THEN 1 ELSE 0 END)
            FROM t JOIN o ON o.prov_id = t.old_prov JOIN n ON n.prov_id = t.new_prov
            LEFT JOIN same_act s ON s.old_act = t.old_prov[:strpos(t.old_prov, '#') - 1]""").fetchone()
        ms = c.execute("""SELECT count(*), sum(CASE WHEN address IN (SELECT address FROM n) THEN 1 ELSE 0 END) FROM o""").fetchone()
        fails = c.execute("""SELECT o.prov_id, n.prov_id, o.address, n.address FROM t JOIN o ON o.prov_id = t.old_prov
            JOIN n ON n.prov_id = t.new_prov JOIN same_act s ON s.old_act = t.old_prov[:strpos(t.old_prov, '#') - 1]
            WHERE o.address <> n.address LIMIT 5""").fetchall()
        res[cc] = {"mapped": q[0], "address_kept": q[1], "prov_id_kept": q[2], "unchanged_act_rows": q[3],
                   "unchanged_act_address_kept": q[4], "same_text_rows": q[5], "same_text_address_kept": q[6],
                   "old_rows": ms[0], "old_address_in_new": ms[1], "fail_sample": fails}
        print(cc, json.dumps(res[cc], ensure_ascii=False)[:400], flush=True)
        c.close()
    return res


def synthetic(build, out, units):
    """units: level/unit. The copy renames every act folder (reversed, prefixed, hashed bucket),
    rewrites prov_id, file and corpus_path, and shuffles rows and acts."""
    res = {}
    rnd = random.Random(20261217)
    for lu in units:
        level, unit = lu.split("/")
        src = {"national": f"{ROOT}/data/lint/index/{unit}"}.get(level, f"{ROOT}/data/lint/{level}/index/{unit}")
        dst = f"{out}/copies/{level}/{unit}"
        os.makedirs(dst, exist_ok=True)
        shutil.copyfile(f"{src}/META.json", f"{dst}/META.json")

        def mv(a):
            if a is None:
                return None
            segs = a.split("/")
            return "moved/" + hashlib.md5(a.encode()).hexdigest()[:2] + "/" + "/".join(reversed(segs)) + "-x"
        at = pq.read_table(f"{src}/acts.parquet").to_pylist()
        for r in at:
            r["act_id"] = mv(r["act_id"])
            if "corpus_path" in r:
                r["corpus_path"] = mv(r.get("corpus_path"))
        rnd.shuffle(at)
        pq.write_table(pa.Table.from_pylist(at, schema=pq.read_schema(f"{src}/acts.parquet")), f"{dst}/acts.parquet")
        pt = pq.read_table(f"{src}/provisions.parquet")
        d = pt.to_pydict()
        orig = list(d["prov_id"])
        for i in range(len(orig)):
            a = d["act_id"][i]
            d["act_id"][i] = mv(a)
            d["prov_id"][i] = mv(a) + orig[i][len(a):] if a and orig[i].startswith(a) else "moved/" + orig[i]
            if d.get("file") and d["file"][i]:
                d["file"][i] = "moved/" + "/".join(reversed(d["file"][i].split("/")))
        idx = list(range(len(orig)))
        rnd.shuffle(idx)
        t2 = pa.table({k: [v[i] for i in idx] for k, v in d.items()}, schema=pt.schema)
        pq.write_table(t2, f"{dst}/provisions.parquet")
        mapping = dict(zip([d["prov_id"][i] for i in range(len(orig))], orig))
        lab = f"{unit}"
        k1_unit.main(f"{out}/syn", level, unit, dst, lab)
        old = {r["prov_id"]: r["address"] for f in occ_files(build, level, unit)
               for r in pq.read_table(f, columns=["prov_id", "address"]).to_pylist()}
        new = {mapping[r["prov_id"]]: r["address"] for f in occ_files(f"{out}/syn", level, lab)
               for r in pq.read_table(f, columns=["prov_id", "address"]).to_pylist()}
        kept = sum(1 for k, v in old.items() if new.get(k) == v)
        idkept = sum(1 for k in old if k in mapping)  # old ids still present after the move
        s_old = json.load(open(f"{build}/done/{level}/{unit}.json"))["snapshot"]
        s_new = json.load(open(f"{out}/syn/done/{level}/{lab}.json"))["snapshot"]
        res[lu] = {"rows": len(old), "address_kept": kept, "prov_id_kept": idkept, "snapshot_kept": s_old == s_new}
        print(lu, res[lu], flush=True)
        shutil.rmtree(dst)
    return res


if __name__ == "__main__":
    build, out, mode = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    if mode == "real":
        ccs = sys.argv[4:] or sorted(os.path.basename(p) for p in glob.glob(f"{LM}/index-new/*"))
        r = real(build, out, ccs)
    else:
        r = synthetic(build, out, sys.argv[4:])
    prev = {}
    fn = f"{out}/stability-{mode}.json"
    if os.path.exists(fn):
        prev = json.load(open(fn))
    prev.update(r)
    json.dump(prev, open(fn, "w"), indent=1, ensure_ascii=False, default=str)
