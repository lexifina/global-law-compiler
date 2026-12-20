"""K6 folder-move stability test (SPEC 1-4, 7) on a COPY of one unit index.
The copy moves every act to a new folder (act_id, prov_id, file, corpus_path rewritten,
rows shuffled), then runs K1's unchanged
bin/k1_unit.py over it and compares with the release build (build/occ/<level>/<unit>):
per row (original prov_id + seq) the address must be equal, so the p: minted for it
(SPEC 4: one key per address; generation 2 re-finds by address) survives.
Read-only on the index and on build/. usage: k6_movetest.py <level> <unit> [<unit> ...]"""
import glob
import json
import os
import shutil
import sys
import time

BASE = os.environ.get("K6_BASE", "/data/lint/work/provenance-fix")   # K1 build root parent (bin/, build/)
sys.path.insert(0, os.environ.get("K6_BIN", f"{BASE}/bin"))
import duckdb  # noqa: E402
import k1_unit  # noqa: E402
import k1_unit_sql  # noqa: E402  (the release builder; K6_BUILDER=py runs the Python one)

IX = os.environ.get("K6_INDEX", "/data/lint")   # index root holding index/, sub/index, ... (slim copies work)
ROOTS = {"national": f"{IX}/index", "sub": f"{IX}/sub/index", "local": f"{IX}/local/index",
         "nat2": f"{IX}/nat2/index", "intl": f"{IX}/intl/index", "jud": f"{IX}/jud/index"}
MT = os.environ.get("K6_MT", f"{BASE}/k6/mt")
MOVE = "'relocated/' || substr(md5({c}), 1, 2) || '/' || md5({c})"


def con_for(tag):
    con = duckdb.connect()
    os.makedirs(f"{MT}/duck/{tag}", exist_ok=True)
    con.execute(f"SET memory_limit='{os.environ.get('K6_MEM', '1GB')}'; SET threads=1; "
                f"SET temp_directory='{MT}/duck/{tag}'; SET preserve_insertion_order=false")
    return con


def test(level, unit):
    src = f"{ROOTS[level]}/{unit}"
    ob = f"{BASE}/build"
    if os.environ.get("K6_ORIG") == "k6":   # harness check: original built by k1_unit into k6/mt/orig
        ob = f"{MT}/orig"
        k1_unit.main(ob, level, unit, src)
    orig_done = f"{ob}/done/{level}/{unit}.json"
    whole = f"{ob}/occ/{level}/{unit}.parquet"   # or K1_BUCKETS parts <unit>.bNNN.parquet
    parts = [whole] if os.path.exists(whole) else sorted(glob.glob(f"{ob}/occ/{level}/{glob.escape(unit)}.b[0-9][0-9][0-9].parquet"))
    orig_occ = "[" + ", ".join(repr(p) for p in parts) + "]"
    if not os.path.exists(orig_done) or not parts:
        return {"level": level, "unit": unit, "status": "no_build"}
    t0 = time.time()
    cp = f"{MT}/src/{level}/{unit}"
    out = f"{MT}/moved"
    for p in (cp, f"{out}/done/{level}/{unit}.json"):
        if os.path.isdir(p):
            shutil.rmtree(p)
        elif os.path.exists(p):
            os.remove(p)
    os.makedirs(cp)
    shutil.copy(f"{src}/META.json", f"{cp}/META.json")
    con = con_for(f"{level}__{unit}")
    prov = f"{src}/provisions.parquet"
    cols = [r[0] for r in con.execute(f"describe select * from read_parquet('{prov}')").fetchall()]
    na = MOVE.format(c="act_id")
    # prov_id = act_id + '#' + path...; a prov_id that does not start with its act_id moves whole
    rep = {"act_id": f"{na} as act_id",
           "prov_id": f"case when starts_with(prov_id, act_id) then {na} || substr(prov_id, length(act_id) + 1) "
                      f"else 'relocated-p/' || md5(prov_id) end as prov_id",
           "file": f"case when file is null then null else 'relocated/' || md5(file) || '.md' end as file"}
    # the builders read text only where text_sha256 is missing or malformed: keep it there, NULL elsewhere
    ok = "text_sha256 is not null and regexp_full_match(text_sha256, '[0-9a-f]{64}')"
    bad = con.execute(f"select count(*) from read_parquet('{prov}') where not ({ok})").fetchone()[0]         if "text_sha256" in cols else 1
    if "text" in cols:
        rep["text"] = (f"case when {ok} then null else text end as text" if bad else "NULL::VARCHAR as text")
    if "seq" in cols and os.environ.get("K6_SEQ", "1") == "1":
        # a re-index may number an act's provisions in another file order: seq permuted within each act
        rep["seq"] = ("row_number() over (partition by act_id order by md5(coalesce(prov_id, '') || "
                      "coalesce(seq::varchar, ''))) as seq")
    sel = ", ".join(rep.get(c, f'"{c}"') for c in cols)
    con.execute(f"copy (select {sel} from read_parquet('{prov}') order by md5(coalesce(prov_id, '') || coalesce(seq::varchar, ''))) "
                f"to '{cp}/provisions.parquet' (format parquet, compression zstd, row_group_size 20000)")
    if os.path.exists(f"{src}/acts.parquet"):
        acols = [r[0] for r in con.execute(f"describe select * from read_parquet('{src}/acts.parquet')").fetchall()]
        arep = {"act_id": f"{na} as act_id",
                "corpus_path": "case when corpus_path is null then null else 'relocated/' || md5(corpus_path) "
                               "|| '.md' end as corpus_path"}
        if os.environ.get("K6_NEG"):   # negative control: every title changed, so h: identities must change
            arep["title"] = "case when title is null then null else title || ' NEGCTRL' end as title"
        asel = ", ".join(arep.get(c, f'"{c}"') for c in acols)
        con.execute(f"copy (select {asel} from read_parquet('{src}/acts.parquet') order by act_id) "
                    f"to '{cp}/acts.parquet' (format parquet, compression zstd)")
    t1 = time.time()
    (k1_unit.main if os.environ.get("K6_BUILDER") == "py" else k1_unit_sql.main)(out, level, unit, cp)
    t2 = time.time()
    mv_occ = f"{out}/occ/{level}/{unit}.parquet"
    # back-map moved prov_id -> original prov_id through the act move table
    con.execute(f"create temp table amap as select distinct act_id, {na} as new_act from read_parquet({orig_occ})")
    con.execute(f"create temp view mo as select coalesce(a.act_id || substr(m.prov_id, length(a.new_act) + 1), "
                f"m.prov_id) as prov_id, m.seq, m.address, m.act_id as new_act from read_parquet('{mv_occ}') m "
                f"left join amap a on a.new_act = m.act_id")
    # matched by content within the original act (prov_id ~N suffixes and seq follow row order, which
    # the move changes): every (act, label path, text hash) must come back with the same address
    q = (f"with o as (select act_id, label_path, text_sha256, address, count(*) n from read_parquet({orig_occ}) "
         f"group by all), m as (select a.act_id, m.label_path, m.text_sha256, m.address, count(*) n "
         f"from read_parquet('{mv_occ}') m left join amap a on a.new_act = m.act_id group by all) "
         f"select coalesce(sum(o.n), 0), coalesce(sum(m.n), 0), "
         f"coalesce(sum(least(coalesce(o.n, 0), coalesce(m.n, 0))), 0) "
         f"from o full outer join m on o.act_id is not distinct from m.act_id and o.label_path = m.label_path "
         f"and o.text_sha256 = m.text_sha256 and o.address = m.address")
    n_o, n_m, same = con.execute(q).fetchone()
    a_o = con.execute(f"select count(distinct address) from read_parquet({orig_occ})").fetchone()[0]
    a_same = con.execute(f"select count(*) from (select distinct address from read_parquet({orig_occ})) o "
                         f"semi join (select distinct address from read_parquet('{mv_occ}')) m using (address)"
                         ).fetchone()[0]
    acts_diff = con.execute(
        f"select count(*) from read_parquet('{ob}/acts/{level}/{unit}.parquet') o join amap a using (act_id) "
        f"left join read_parquet('{out}/acts/{level}/{unit}.parquet') m on m.act_id = a.new_act "
        f"where m.act_ident is distinct from o.act_ident").fetchone()[0]
    con.close()
    so = json.load(open(orig_done))
    sm = json.load(open(f"{out}/done/{level}/{unit}.json"))
    r = {"level": level, "unit": unit, "rows": n_o, "rows_moved": n_m, "rows_same_key": same,
         "addresses": a_o, "addresses_same": a_same, "acts_ident_changed": acts_diff,
         "snapshot_same": so["snapshot"] == sm["snapshot"],
         "pass": n_o == n_m == same and a_o == a_same and acts_diff == 0 and so["snapshot"] == sm["snapshot"],
         "seconds": [round(t1 - t0, 1), round(t2 - t1, 1), round(time.time() - t2, 1)]}
    shutil.rmtree(cp)
    for p in (mv_occ, f"{out}/acts/{level}/{unit}.parquet"):
        os.remove(p)
    shutil.rmtree(f"{MT}/duck/{level}__{unit}", ignore_errors=True)
    return r


if __name__ == "__main__":
    level = sys.argv[1]
    os.makedirs(MT, exist_ok=True)
    with open(f"{MT}/results_v13.jsonl", "a") as f:
        for u in sys.argv[2:]:
            try:
                r = test(level, u)
            except Exception as e:  # noqa: BLE001
                r = {"level": level, "unit": u, "status": "error", "error": repr(e)[:400]}
            f.write(json.dumps(r) + "\n")
            f.flush()
            print(json.dumps(r), flush=True)
