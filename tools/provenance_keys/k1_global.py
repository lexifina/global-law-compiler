"""K1 phase B: mint p: keys (SPEC 4), join occurrences, build the alias table (SPEC 5),
duplicates, snapshots and acts; publish a content-addressed release (SPEC 9).
usage: k1_global.py <build_root> <store_root> <workers>"""
import glob
import hashlib
import json
import os
import shutil
import sys
import time
from multiprocessing import Pool

sys.path.insert(0, os.environ.get("K1_GLC", "/data/lint/work/provenance-fix/glc"))
import duckdb  # noqa: E402
import pyarrow as pa  # noqa: E402
import pyarrow.parquet as pq  # noqa: E402

from compiler.provenance import provkeys as pk  # noqa: E402
from compiler.ids.canon import canonical_json, digest, HASH_ENCODING, UNICODE_VERSION  # noqa: E402

ROOT = os.environ.get("K1_ROOT", "")
LEDGER = ROOT + "/data/lint/work/detect/ledger/all.parquet"
IDENTITY = ROOT + "/data/lint/work/detect/ledger/identity.parquet"
LAYOUT = ROOT + "/data/lint/work/layout-migration/tables/*.provs.parquet"
# review ruling 18 Dec (ENG1): ledger findings on retired provision ids keep their old key
RETIRED = ROOT + "/data/lint/work/ast-integration/tables/*.retired.parquet"
CHUNK = 2_000_000
# private corrected copies of a national unit (SPEC 7; compiler.provenance.model.COPIES), mirrored by the catch-up
COPY_LEVELS = ("idx-fix", "idx-fix2")
COPY_DIR = ROOT + "/data/lint/work/accuracy/structure/{level}"
ALIAS_TABLES = ("alias_prov", "alias_bare", "alias_file", "alias_ledger", "alias_layout")


def keys_chunk(a):
    out, lo, hi = a
    keys = [pk.provision_key(i) for i in range(lo, hi)]
    pq.write_table(pa.table({"seq": pa.array(range(lo, hi), pa.int64()), "provision_key": keys}),
                   out, compression="zstd")
    return out


def carry_over(con, prev_prov, stats):
    """SPEC 2 rule 6 and IDENTITY.md 'across a rebuild', for generations after the first.
    (a) An act whose identity is new but whose texts (the multiset of text hashes) equal those of
        exactly one earlier act of the same jurisdiction that no current act carries, keeps the
        earlier identity (a re-index that adds a title, a URL that became shared). Its addresses
        are rewritten to the earlier act identity.
    (b) A provision whose address is still new, inside an act known to the earlier release, keeps
        the key of the one earlier provision of that act with the same text hash whose key has no
        current occurrence (a relabelled provision), when the match is one to one.
    Nothing ambiguous is carried: it is minted, and the earlier key stays resolvable.
    (c) K15 (18 Dec 2026): an address the earlier release held keeps the key it had there (SPEC 4 rule 1 read against the
        release, not only the registry's first sightings): a key carried under (a)/(b) sits on an address the registry never
        minted, and was minted again one generation later (pf-5 -> pf-6: 75,239 of 75,239 carried keys lost)."""
    con.execute(f"CREATE OR REPLACE TABLE pp AS SELECT provision_key, address, text_sha256, level, unit, act_id, jurisdiction, "
                f"regexp_extract(address, '^leg:([^#]*)#', 1) AS ak FROM read_parquet({prev_prov!r}, union_by_name=true)")
    con.execute("""CREATE OR REPLACE TABLE kept AS SELECT DISTINCT address, provision_key FROM pp
        WHERE address NOT IN (SELECT address FROM prev)""")
    kd = con.execute("SELECT count(*), count(DISTINCT address), count(DISTINCT provision_key) FROM kept").fetchone()
    assert kd[0] == kd[1] == kd[2], f"earlier release: carried addresses and keys are not one to one {kd}"
    stats["carry_kept"] = kd[0]
    con.execute("""CREATE OR REPLACE TABLE ca AS SELECT jurisdiction, level, unit, act_id,
        any_value(regexp_extract(address, '^leg:([^#]*)#', 1)) AS ak,
        md5(string_agg(text_sha256, ',' ORDER BY text_sha256)) AS fp FROM occ GROUP BY ALL""")
    con.execute("""CREATE OR REPLACE TABLE pa AS SELECT jurisdiction, ak, md5(string_agg(text_sha256, ',' ORDER BY text_sha256)) AS fp
        FROM (SELECT DISTINCT jurisdiction, ak, address, text_sha256 FROM pp) GROUP BY ALL""")
    con.execute("""CREATE OR REPLACE TABLE refound AS
        WITH newa AS (SELECT * FROM ca WHERE ak NOT IN (SELECT ak FROM pa)),
             orph AS (SELECT * FROM pa WHERE ak NOT IN (SELECT ak FROM ca)),
             m AS (SELECT n.level, n.unit, n.act_id, n.ak AS cur_ak, o.ak AS prev_ak FROM newa n
                   JOIN orph o ON o.jurisdiction = n.jurisdiction AND o.fp = n.fp)
        SELECT * FROM m WHERE (level, unit, act_id) IN (SELECT level, unit, act_id FROM m GROUP BY ALL HAVING count(*) = 1)
          AND prev_ak IN (SELECT prev_ak FROM m GROUP BY 1 HAVING count(*) = 1)""")
    stats["carry_acts_refound"] = con.execute("SELECT count(*) FROM refound").fetchone()[0]
    con.execute("""CREATE OR REPLACE TABLE occ AS SELECT o.* REPLACE (CASE WHEN r.prev_ak IS NULL THEN o.address
          ELSE 'leg:' || r.prev_ak || '#' || substr(o.address, strpos(o.address, '#') + 1) END AS address)
        FROM occ o LEFT JOIN refound r ON r.level = o.level AND r.unit = o.unit AND r.act_id IS NOT DISTINCT FROM o.act_id""")
    con.execute("""INSERT INTO carry
        WITH cur AS (SELECT DISTINCT address, text_sha256, regexp_extract(address, '^leg:([^#]*)#', 1) AS ak FROM occ),
             newp AS (SELECT * FROM cur WHERE address NOT IN (SELECT address FROM prev) AND address NOT IN (SELECT address FROM kept)),
             live AS (SELECT DISTINCT address FROM cur),
             orphan AS (SELECT DISTINCT provision_key, address, ak, text_sha256 FROM pp
                        WHERE address NOT IN (SELECT address FROM live)
                          AND provision_key NOT IN (SELECT provision_key FROM pp WHERE address IN (SELECT address FROM live))
                          AND provision_key NOT IN (SELECT provision_key FROM kept WHERE address IN (SELECT address FROM live))),
             m AS (SELECT n.address, o.provision_key, o.address AS old_address FROM newp n
                   JOIN orphan o ON o.ak = n.ak AND o.text_sha256 = n.text_sha256)
        SELECT address, provision_key, min(old_address), 'relabelled' FROM m
        WHERE address IN (SELECT address FROM m GROUP BY 1 HAVING count(DISTINCT provision_key) = 1)
          AND provision_key IN (SELECT provision_key FROM m GROUP BY 1 HAVING count(DISTINCT address) = 1)
        GROUP BY address, provision_key""")   # K15: a key with two earlier addresses (one kept, one first seen) is one carry row
    stats["carry_relabelled"] = con.execute("SELECT count(*) FROM carry").fetchone()[0]
    stats["carry_refound_rows"] = con.execute("""SELECT count(*) FROM occ o JOIN refound r ON r.level = o.level
        AND r.unit = o.unit AND r.act_id IS NOT DISTINCT FROM o.act_id""").fetchone()[0]
    log("carry-over", stats["carry_acts_refound"], "acts re-found,", stats["carry_relabelled"], "provisions relabelled,",
        stats["carry_kept"], "earlier carries kept")


def copy_occurrences(con, g, prev_prov, stats):
    """K15 (18 Dec 2026): occurrence rows for the private corrected copies (idx-fix, idx-fix2: read-only per-act overlays
    of one national unit that re-number nodes without changing characters; proofs over them cite the copy, SPEC 7/8).
    Nothing is minted: a copy node is a holding of the national provision it restates (SPEC 4: one provision, several
    holdings, one key; the row takes that provision's address and key, its own level, unit, prov_id, label path and text
    hash). A node is matched, in order, by (0) the earlier release's row for the same copy id, while its key is held in the
    national unit; (1) the same prov_id in the national unit; (2) the same act, with words (text_sha256) that occur exactly
    once in that act in both trees; (3) the layout migration's table (old id -> new id) with the same words. Every match is
    one to one within a copy unit; a national row is taken once. Anything else gets no row (stays unkeyed): never a guess."""
    files = sorted(glob.glob(COPY_DIR.format(level="*") + "/*/provisions.parquet"))
    files = [f for f in files if f.split("/")[-3] in COPY_LEVELS]
    stats["copies"] = {f.split("/")[-3] + "/" + f.split("/")[-2]: sha(f) for f in files}
    if not files:
        return []
    con.execute(f"""CREATE OR REPLACE TABLE cp AS SELECT split_part(filename, '/', -3) AS level, split_part(filename, '/', -2) AS unit,
        prov_id, act_id, seq, array_to_string(list_filter(path, lambda x: x IS NOT NULL AND x <> ''), '/') AS label_path,
        text_sha256, file, line_start, line_end FROM read_parquet({files!r}, union_by_name=true, filename=true)""")
    con.execute("""CREATE OR REPLACE TABLE nat AS SELECT unit, prov_id, act_id, text_sha256, provision_key, address, jurisdiction, country
        FROM prov WHERE level = 'national' AND unit IN (SELECT DISTINCT unit FROM cp)""")
    con.execute("CREATE OR REPLACE TABLE cm (level VARCHAR, unit VARCHAR, prov_id VARCHAR, nat_prov VARCHAR, rule VARCHAR)")
    left = "(level, unit, prov_id) NOT IN (SELECT level, unit, prov_id FROM cm)"
    free_nat = "(c.level, c.unit, n.prov_id) NOT IN (SELECT level, unit, nat_prov FROM cm)"
    if prev_prov:
        # ENG2 18 Dec: one to one on the national side too (pf-13 refused: 22 national provisions kept by two copy rows)
        con.execute(f"""INSERT INTO cm WITH k AS (SELECT c.level, c.unit, c.prov_id, any_value(n.prov_id) AS nat_prov FROM cp c
            JOIN (SELECT level, unit, prov_id, provision_key FROM read_parquet({list(prev_prov)!r}, union_by_name=true)
                  WHERE level IN {COPY_LEVELS!r}) e ON e.level = c.level AND e.unit = c.unit AND e.prov_id = c.prov_id
            JOIN nat n ON n.unit = c.unit AND n.provision_key = e.provision_key
            GROUP BY c.level, c.unit, c.prov_id HAVING count(*) = 1)
            SELECT level, unit, prov_id, nat_prov, 'copy:kept' FROM k
            WHERE (level, unit, nat_prov) IN (SELECT level, unit, nat_prov FROM k GROUP BY ALL HAVING count(*) = 1)""")
    con.execute(f"""INSERT INTO cm SELECT c.level, c.unit, c.prov_id, n.prov_id, 'copy:id' FROM cp c
        JOIN nat n ON n.unit = c.unit AND n.prov_id = c.prov_id WHERE {left.replace('(level, unit, prov_id)', '(c.level, c.unit, c.prov_id)')} AND {free_nat}""")
    con.execute(f"""INSERT INTO cm WITH c1 AS (SELECT * FROM cp WHERE {left}),
          cu AS (SELECT level, unit, act_id, text_sha256 FROM cp GROUP BY ALL HAVING count(*) = 1),
          nu AS (SELECT unit, act_id, text_sha256 FROM nat GROUP BY ALL HAVING count(*) = 1)
        SELECT c.level, c.unit, c.prov_id, n.prov_id, 'copy:act+words' FROM c1 c
        JOIN cu ON cu.level = c.level AND cu.unit = c.unit AND cu.act_id = c.act_id AND cu.text_sha256 = c.text_sha256
        JOIN nu ON nu.unit = c.unit AND nu.act_id = c.act_id AND nu.text_sha256 = c.text_sha256
        JOIN nat n ON n.unit = c.unit AND n.act_id = c.act_id AND n.text_sha256 = c.text_sha256 WHERE {free_nat}""")
    if glob.glob(LAYOUT):
        con.execute(f"""INSERT INTO cm WITH t AS (SELECT cc, old_prov, any_value(new_prov) AS new_prov FROM read_parquet('{LAYOUT}')
                WHERE old_prov IS NOT NULL AND new_prov IS NOT NULL GROUP BY ALL HAVING count(DISTINCT new_prov) = 1),
              m AS (SELECT c.level, c.unit, c.prov_id, n.prov_id AS nat_prov FROM cp c JOIN t ON t.cc = c.unit AND t.old_prov = c.prov_id
                JOIN nat n ON n.unit = c.unit AND n.prov_id = t.new_prov AND n.text_sha256 = c.text_sha256
                WHERE {left.replace('(level, unit, prov_id)', '(c.level, c.unit, c.prov_id)')} AND {free_nat})
            SELECT level, unit, prov_id, nat_prov, 'copy:layout' FROM m
            WHERE (level, unit, nat_prov) IN (SELECT level, unit, nat_prov FROM m GROUP BY ALL HAVING count(*) = 1)""")
    d = con.execute("SELECT count(*) - count(DISTINCT (level, unit, prov_id)), count(*) - count(DISTINCT (level, unit, nat_prov)) FROM cm").fetchone()
    assert d == (0, 0), f"copy matches are not one to one {d}"
    out = []
    for lv in COPY_LEVELS:
        if not con.execute(f"SELECT count(*) FROM cm WHERE level = '{lv}'").fetchone()[0]:
            continue
        con.execute(f"""COPY (SELECT n.provision_key, n.address, CAST(NULL AS VARCHAR) AS expression_key, c.text_sha256, c.level, c.unit,
                n.jurisdiction, n.country, c.prov_id, c.act_id, c.seq, c.label_path, c.file, c.line_start, c.line_end,
                concat_ws(',', m.rule, CASE WHEN n.text_sha256 IS DISTINCT FROM c.text_sha256 THEN 'versions_differ' END) AS flags
            FROM cm m JOIN cp c USING (level, unit, prov_id) JOIN nat n ON n.unit = m.unit AND n.prov_id = m.nat_prov
            WHERE m.level = '{lv}' ORDER BY n.provision_key) TO '{g}/provisions-{lv}.parquet' (FORMAT parquet, COMPRESSION zstd,
            ROW_GROUP_SIZE 500000)""")
        out.append(lv)
    stats["copy_rows"] = {f"{lv}/{u}": dict(rows=n, keyed=k) for lv, u, n, k in con.execute("""SELECT c.level, c.unit, count(*),
        count(m.rule) FROM cp c LEFT JOIN cm m USING (level, unit, prov_id) GROUP BY ALL ORDER BY 1, 2""").fetchall()}
    stats["copy_rules"] = dict(con.execute("SELECT rule, count(*) FROM cm GROUP BY 1 ORDER BY 1").fetchall())
    log("copies", stats["copy_rules"], "of", con.execute("SELECT count(*) FROM cp").fetchone()[0], "copy rows")
    free(con, "cp", "nat", "cm")
    return out


def apply_retired(con, pattern):
    """alias_ledger rows 'missing' whose ledger key is listed in a retired table -> 'retired' with the old key and the reason.
    One row per key (a key listed twice with different old keys stays 'missing': never guessed). Returns rows changed."""
    if not glob.glob(pattern):
        return 0
    con.execute(f"""CREATE OR REPLACE TEMP TABLE ret_k AS SELECT key, any_value(old_p) old_p, any_value(reason) reason
        FROM read_parquet('{pattern}', union_by_name = true) WHERE old_p IS NOT NULL GROUP BY key HAVING count(DISTINCT old_p) = 1""")
    n = con.execute("""SELECT count(*) FROM alias_ledger a JOIN ret_k r ON a.value = r.key WHERE a.status = 'missing'""").fetchone()[0]
    con.execute("""UPDATE alias_ledger SET status = 'retired', provision_key = r.old_p, basis = 'retired: ' || r.reason
        FROM ret_k r WHERE alias_ledger.value = r.key AND alias_ledger.status = 'missing'""")
    con.execute("DROP TABLE ret_k")
    return n


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def free(con, *tables):
    """Drop work tables after their last use and checkpoint, so the database file reuses their blocks (the
    working database held every table at once: ~45 GB at 77 M rows, more than a shared disk can spare)."""
    for t in tables:
        con.execute(f"DROP TABLE IF EXISTS {t}")
    con.execute("CHECKPOINT")


# index tree of each level, as k1_run.LEVELS (relative to K1_ROOT)
INDEX_DIRS = {"national": "/data/lint/index", "sub": "/data/lint/sub/index", "local": "/data/lint/local/index",
              "nat2": "/data/lint/nat2/index", "intl": "/data/lint/intl/index", "jud": "/data/lint/jud/index"}
# the courts level is keyed once the index tree holds it (the integrator's courts move; CJ1, 18 Dec 2026)
DEFAULT_LEVELS = "national,nat2,sub,local,intl" + (",jud" if os.path.isdir(ROOT + INDEX_DIRS["jud"]) else "")


def verify_inputs(dones, levels, g, workers):
    """Refuse to mint over inputs that are not the bytes the units were built from (K6/K9 pre-release check 1).
    Every done marker: ROOT + index_path must exist and its sha256 must equal index_file_sha256.
    Every unit of the index tree (a non-hidden folder with META.json and provisions.parquet) must have a marker.
    Writes <g>/input_verify.json; any finding stops the run before anything is minted. No override."""
    from concurrent.futures import ThreadPoolExecutor

    def one(d):
        p = ROOT + d["index_path"] if not d["index_path"].startswith(ROOT or "\0") else d["index_path"]
        if not os.path.exists(p):
            return d["level"], d["unit"], "no_index"
        return d["level"], d["unit"], None if sha(p) == d["index_file_sha256"] else "hash_differs"

    t0 = time.time()
    with ThreadPoolExecutor(max(1, min(int(workers), 16))) as ex:
        bad = [r for r in ex.map(one, dones, chunksize=64) if r[2]]
    marked = {(d["level"], d["unit"]) for d in dones}
    for lv in levels:
        ix = ROOT + INDEX_DIRS[lv]
        for u in sorted(os.listdir(ix)) if os.path.isdir(ix) else ():
            if not u.startswith(".") and (lv, u) not in marked and os.path.isfile(f"{ix}/{u}/META.json") \
                    and os.path.isfile(f"{ix}/{u}/provisions.parquet"):
                bad.append((lv, u, "no_marker"))
    kinds = {}
    for _, _, k in bad:
        kinds[k] = kinds.get(k, 0) + 1
    rep = {"checked_markers": len(dones), "levels": levels, "seconds": round(time.time() - t0),
           "findings": kinds, "units": [list(b) for b in sorted(bad)]}
    with open(f"{g}/input_verify.json", "w") as f:
        json.dump(rep, f, indent=0)
    log("input verify", len(dones), "markers", kinds or "all equal", f"{rep['seconds']}s")
    if bad:
        raise SystemExit(f"REFUSED: {len(bad)} units whose index bytes are not the ones they were built from "
                         f"or that have no build ({kinds}); see {g}/input_verify.json. Rebuild them, then run again.")


def clear_attempt(g):
    """A mint attempt starts from its own inputs: the working database, temp folders, key shards and every working
    parquet that an earlier (failed) attempt of this generation left in g go first (ENG3 18 Dec: pf-13 retries reused a
    stale reg_addr.parquet; write_parts would publish a stale provisions-idx-fix/-jud.parquet that this attempt does not
    write). input_verify.json, written by this run's input check just before, stays."""
    for name in os.listdir(g):
        p = f"{g}/{name}"
        if os.path.isdir(p) and name in ("duck", "keys", "obj", "obj.duck"):
            shutil.rmtree(p)
        elif os.path.isfile(p) and (name.endswith(".parquet") or name in ("k1.duckdb", "k1.duckdb.wal", "stats.json",
                                                                          "inputs.json")):
            os.remove(p)


def key_occurrences(con, g, gen, base, newsrc, workers, stats, occ="occ"):
    """Mint steps 1-3: rank the new addresses (newsrc), write their keys, build the registry (prev + this
    generation) and the table prov: every row of occ with its key from exactly one source (registry, carry, kept)."""
    # 1. new addresses in UTF-8 byte order -> serials from base + 1 (SPEC 4), always from this attempt's inputs.
    # ENG3 18 Dec: a reg_addr.parquet that a failed attempt of the same generation left (fewer units) was reused, so
    # every address first seen after it had no key (pf-13 refused 13:00-14:30Z, 315,519 addresses in 1,207 units)
    con.execute(f"COPY (SELECT address, {base} + row_number() OVER (ORDER BY address) AS seq "
                f"FROM {newsrc}) TO '{g}/reg_addr.parquet' (FORMAT parquet, COMPRESSION zstd)")
    log("addresses ranked")
    c = con.execute(f"SELECT count(*), coalesce(min(seq), {base} + 1), coalesce(max(seq), {base}) "
                    f"FROM read_parquet('{g}/reg_addr.parquet')").fetchone()
    assert c[0] == c[2] - base and c[1] == base + 1, c
    n = c[2]
    stats["addresses_new"] = c[0]
    stats["addresses"] = n
    # 2. written keys per serial (registry.key_token), in parallel ranges; only this attempt's shards are read (a shard
    # an earlier attempt left can cover another range)
    shutil.rmtree(f"{g}/keys", ignore_errors=True)
    os.makedirs(f"{g}/keys")
    jobs = [(f"{g}/keys/{lo:012d}.parquet", lo, min(lo + CHUNK, n + 1)) for lo in range(base + 1, n + 1, CHUNK)]
    with Pool(workers) as p:
        for _ in p.imap_unordered(keys_chunk, jobs):
            pass
    log("keys written")
    keysrc = (f"read_parquet({[j[0] for j in jobs]!r})" if jobs
              else "(SELECT 0::BIGINT AS seq, ''::VARCHAR AS provision_key LIMIT 0)")
    con.execute(f"CREATE OR REPLACE TABLE registry AS SELECT seq, provision_key, kind, reason, generation, address FROM prev "
                f"UNION ALL SELECT r.seq, k.provision_key, 'provision', 'first_sighting', '{gen}', r.address FROM "
                f"read_parquet('{g}/reg_addr.parquet') r JOIN {keysrc} k USING (seq)")
    assert con.execute("SELECT count(*), count(DISTINCT provision_key), count(DISTINCT address), max(seq) FROM registry"
                       ).fetchone() == (n, n, n, n)
    con.execute(f"COPY (SELECT * FROM registry ORDER BY seq) TO '{g}/registry.parquet' "
                f"(FORMAT parquet, COMPRESSION zstd, ROW_GROUP_SIZE 1000000)")
    log("registry")
    # 3. provisions: every occurrence with its key (each address takes its key from exactly one source)
    dup = con.execute("SELECT count(*) FROM (SELECT address FROM (SELECT address FROM registry UNION ALL SELECT address FROM carry "
                      "UNION ALL SELECT address FROM kept) GROUP BY 1 HAVING count(*) > 1)").fetchone()[0]
    assert dup == 0, f"{dup} addresses take a key from two sources (registry, carry, kept)"
    con.execute(f"CREATE OR REPLACE TABLE prov AS SELECT o.*, r.provision_key FROM {occ} o JOIN "
                f"(SELECT address, provision_key FROM registry UNION ALL SELECT address, provision_key FROM carry "
                f"UNION ALL SELECT address, provision_key FROM kept) r USING (address)")
    assert con.execute(f"SELECT (SELECT count(*) FROM prov) = (SELECT count(*) FROM {occ})").fetchone()[0], "an occurrence has no key"


def main(build, store, workers):
    workers = int(workers)
    gen = os.environ.get("K1_GEN", "pf-1")
    levels = os.environ.get("K1_LEVELS", DEFAULT_LEVELS).split(",")
    g = os.environ.get("K1_VERIFY_DIR") or f"{build}/global-{gen}"
    os.makedirs(g, exist_ok=True)
    # only units with a done marker of this derivation; every occurrence file of each
    dones = [json.load(open(f)) for lv in levels for f in sorted(glob.glob(f"{build}/done/{lv}/*.json"))]
    bad = [d["unit"] for d in dones if d.get("derivation") != "pf-addr/3"]
    assert not bad, f"{len(bad)} units built with another derivation, e.g. {bad[:3]}"
    # a marker must describe the index file that is there now (bytes and mtime of the mirror)
    stale = []
    for d in dones:
        f = ROOT + d["index_path"] if not d["index_path"].startswith(ROOT or "\0") else d["index_path"]
        if not os.path.exists(f) or os.path.getsize(f) != d.get("index_bytes") or int(os.path.getmtime(f)) != d.get("index_mtime"):
            stale.append(f"{d['level']}/{d['unit']}")
    assert not stale, f"{len(stale)} done markers do not match their index file now (rebuild them): {stale[:5]}"
    verify_inputs(dones, levels, g, workers)   # sha256 of every input file + every indexed unit has a marker
    if os.environ.get("K1_VERIFY_ONLY") == "1":
        return
    g = f"{build}/global-{gen}"
    os.makedirs(g, exist_ok=True)
    clear_attempt(g)
    con = duckdb.connect(f"{g}/k1.duckdb")
    con.execute(f"SET memory_limit='{os.environ.get('K1_GMEM', '8GB')}'; SET threads={workers}; "
                f"SET temp_directory='{g}/duck'; SET preserve_insertion_order=false")
    files = []
    import re as _re
    for lv in levels:                       # one directory listing per level (48K units: no glob per unit)
        by = {}
        for f in os.listdir(f"{build}/occ/{lv}") if os.path.isdir(f"{build}/occ/{lv}") else ():
            m = _re.fullmatch(r"(.*?)(\.b[0-9]{3})?\.parquet", f)
            if m:
                by.setdefault(m.group(1), []).append(f"{build}/occ/{lv}/{f}")
        for d in dones:
            if d["level"] == lv:
                fs = by.get(d["label"])
                assert fs, f"no occurrence file for {lv}/{d['label']}"
                files += sorted(fs)
    json.dump({"generation": gen, "levels": levels, "units": len(dones), "files": files}, open(f"{g}/inputs.json", "w"))
    con.execute(f"CREATE OR REPLACE TABLE occ AS SELECT * FROM read_parquet({files!r}, union_by_name=true)")
    occ = "occ"
    stats = {"generation": gen, "levels": levels}
    # previous release: its registry stays; only new addresses are minted (SPEC 4, later generations)
    prev_reg, prev_prov = None, []
    if os.path.exists(f"{store}/CURRENT"):
        rel = json.load(open(f"{store}/releases/{open(f'{store}/CURRENT').read().strip()[2:]}.json"))
        # every registry object (one per generation since pf-3; a single object in pf-1/pf-2)
        prev_reg = [f"{store}/objects/{o['sha256']}.parquet" for o in rel["objects"] if o["role"] == "registry"]
        prev_prov = [f"{store}/objects/{o['sha256']}.parquet" for o in rel["objects"] if o["role"] == "provisions"]
    con.execute("CREATE OR REPLACE TABLE carry (address VARCHAR, provision_key VARCHAR, old_address VARCHAR, outcome VARCHAR)")
    if prev_reg:
        con.execute(f"CREATE OR REPLACE TABLE prev AS SELECT seq, provision_key, kind, reason, generation, address "
                    f"FROM read_parquet({prev_reg!r}, union_by_name=true)")
        base = con.execute("SELECT coalesce(max(seq), 0) FROM prev").fetchone()[0]
        carry_over(con, prev_prov, stats)
        free(con, "pp", "ca", "pa")       # carry-over work tables (refound and carry stay)
        newsrc = (f"(SELECT DISTINCT address FROM {occ}) a WHERE address NOT IN (SELECT address FROM prev) "
                  f"AND address NOT IN (SELECT address FROM carry) AND address NOT IN (SELECT address FROM kept)")
    else:
        con.execute("CREATE OR REPLACE TABLE refound (level VARCHAR, unit VARCHAR, act_id VARCHAR, cur_ak VARCHAR, prev_ak VARCHAR)")
        con.execute("CREATE OR REPLACE TABLE kept (address VARCHAR, provision_key VARCHAR)")
        con.execute("CREATE OR REPLACE TABLE prev (seq BIGINT, provision_key VARCHAR, kind VARCHAR, reason VARCHAR, "
                    "generation VARCHAR, address VARCHAR)")
        base = 0
        newsrc = f"(SELECT DISTINCT address FROM {occ}) a"
    key_occurrences(con, g, gen, base, newsrc, workers, stats)
    free(con, "occ", "registry", "prev")    # all in prov or written (registry.parquet)
    con.execute(f"COPY (SELECT provision_key, old_address, address AS new_address, '{gen}' AS generation, outcome FROM carry "
                f"ORDER BY provision_key) TO '{g}/crosswalk.parquet' (FORMAT parquet, COMPRESSION zstd)")
    stats["occurrences"] = con.execute("SELECT count(*) FROM prov").fetchone()[0]
    for lvl in ("national", "nat2", "sub", "local", "intl") + (("jud",) if "jud" in stats["levels"] else ()):
        con.execute(f"COPY (SELECT provision_key, address, expression_key, text_sha256, level, unit, jurisdiction, "
                    f"country, prov_id, act_id, seq, label_path, file, line_start, line_end, flags FROM prov "
                    f"WHERE level='{lvl}' ORDER BY provision_key) TO '{g}/provisions-{lvl}.parquet' "
                    f"(FORMAT parquet, COMPRESSION zstd, ROW_GROUP_SIZE 500000)")
    log("provisions")
    copy_occurrences(con, g, prev_prov, stats)
    stats["by_level"] = dict(con.execute("SELECT level, count(*) FROM prov GROUP BY 1").fetchall())
    stats["keys_by_level"] = dict(con.execute(
        "SELECT level, count(DISTINCT provision_key) FROM prov GROUP BY 1").fetchall())
    # 4. aliases (SPEC 5)
    con.execute("""CREATE OR REPLACE TABLE alias_prov AS SELECT 'lint-prov' AS scheme,
        level || '/' || unit || '|' || prov_id AS value, provision_key, 'resolved' AS status,
        CAST(NULL AS VARCHAR[]) AS candidates, level, unit, 'index' AS basis FROM prov""")
    dupv = con.execute("SELECT count(*) - count(DISTINCT value) FROM alias_prov").fetchone()[0]
    stats["lint_prov_values_repeated"] = dupv     # one prov_id twice in one unit: must be 0
    con.execute("""CREATE OR REPLACE TABLE alias_bare AS SELECT 'lint-prov-bare' AS scheme, country || '|' || prov_id AS value,
        CASE WHEN count(DISTINCT provision_key) = 1 THEN any_value(provision_key) END AS provision_key,
        CASE WHEN count(DISTINCT provision_key) = 1 THEN 'resolved' ELSE 'ambiguous' END AS status,
        CASE WHEN count(DISTINCT provision_key) > 1 THEN list(DISTINCT provision_key)[1:50] END AS candidates,
        CASE WHEN count(DISTINCT level) = 1 THEN any_value(level) END AS level,
        CASE WHEN count(DISTINCT unit) = 1 THEN any_value(unit) END AS unit, 'index' AS basis
        FROM prov GROUP BY country, prov_id""")
    con.execute("""CREATE OR REPLACE TABLE alias_file AS SELECT 'lint-file' AS scheme,
        level || '/' || unit || '|' || file || ':' || coalesce(CAST(line_start AS VARCHAR), '') AS value,
        CASE WHEN count(DISTINCT provision_key) = 1 THEN any_value(provision_key) END AS provision_key,
        CASE WHEN count(DISTINCT provision_key) = 1 THEN 'resolved' ELSE 'ambiguous' END AS status,
        CASE WHEN count(DISTINCT provision_key) > 1 THEN list(DISTINCT provision_key)[1:50] END AS candidates,
        level, unit, 'index' AS basis FROM prov WHERE file IS NOT NULL GROUP BY level, unit, file, line_start""")
    log("aliases prov/bare/file")
    # ledger keys: (part, unit, prov) -> lint-prov; otherwise the bare form
    con.execute(f"""CREATE OR REPLACE TABLE led AS SELECT key, cc, part, unit, prov FROM read_parquet('{LEDGER}')""")
    con.execute("""CREATE OR REPLACE TABLE alias_ledger AS
        WITH m AS (SELECT l.key, l.part, l.unit, l.cc, l.prov, a.provision_key AS k1 FROM led l LEFT JOIN alias_prov a
                   ON a.value = (CASE WHEN l.part = 'national' THEN 'national/' || l.cc ELSE l.part || '/' || l.unit END) || '|' || l.prov),
        b AS (SELECT m.*, ab.provision_key AS k2, ab.status AS s2, ab.candidates AS c2 FROM m LEFT JOIN alias_bare ab
              ON m.k1 IS NULL AND ab.value = lower(m.cc) || '|' || m.prov)
        SELECT 'ledger-key' AS scheme, key AS value, coalesce(k1, CASE WHEN s2 = 'resolved' THEN k2 END) AS provision_key,
          CASE WHEN k1 IS NOT NULL THEN 'resolved' WHEN s2 = 'resolved' THEN 'resolved' WHEN s2 = 'ambiguous' THEN 'ambiguous'
               WHEN part IN ('national','nat2','sub','local','intl') THEN 'missing'
               WHEN part = 'jud' AND unit IN (SELECT DISTINCT unit FROM alias_prov WHERE level = 'jud') THEN 'missing'
               ELSE 'not_indexed' END AS status,
          CASE WHEN k1 IS NULL AND s2 = 'ambiguous' THEN c2 END AS candidates,
          part AS level, unit, CASE WHEN k1 IS NOT NULL THEN 'ledger:part+unit+prov' WHEN s2 IS NOT NULL THEN 'ledger:cc+prov'
               ELSE 'ledger:' || coalesce(part, 'none') END AS basis
        FROM b""")
    # older ledger keys (identity.parquet source -> key) take the key of their current ledger key
    con.execute(f"""INSERT INTO alias_ledger SELECT 'ledger-key', i.source, a.provision_key, a.status, a.candidates, a.level,
        a.unit, 'ledger:identity->' || i.key FROM read_parquet('{IDENTITY}') i JOIN alias_ledger a ON a.value = i.key
        WHERE i.source <> i.key AND i.source NOT IN (SELECT value FROM alias_ledger)""")
    stats["ledger_retired"] = apply_retired(con, RETIRED)
    stats["ledger"] = dict(con.execute("SELECT status, count(*) FROM alias_ledger GROUP BY 1").fetchall())
    log("ledger aliases", stats["ledger"])
    # layout migration: new-layout prov ids take the key of the old id (checked by the stability test)
    if glob.glob(LAYOUT):
        con.execute(f"""CREATE OR REPLACE TABLE alias_layout AS SELECT 'layout-new' AS scheme,
            'national/' || t.cc || '|' || t.new_prov AS value, a.provision_key,
            CASE WHEN a.provision_key IS NULL THEN 'missing' ELSE 'resolved' END AS status,
            CAST(NULL AS VARCHAR[]) AS candidates, 'national' AS level, t.cc AS unit, 'layout:' || t.status AS basis
            FROM read_parquet('{LAYOUT}') t LEFT JOIN alias_prov a ON a.value = 'national/' || t.cc || '|' || t.old_prov
            WHERE t.new_prov IS NOT NULL AND t.old_prov IS NOT NULL""")
        stats["layout"] = dict(con.execute("SELECT basis || ' ' || status, count(*) FROM alias_layout GROUP BY 1").fetchall())
    else:
        con.execute("CREATE OR REPLACE TABLE alias_layout AS SELECT * FROM alias_bare LIMIT 0")
    for t in ALIAS_TABLES:      # one file per scheme, sorted by value (row-group pruning on lookups)
        con.execute(f"""COPY (SELECT scheme, value, provision_key, status, candidates, level, unit, basis FROM {t}
            ORDER BY value) TO '{g}/{t}.parquet' (FORMAT parquet, COMPRESSION zstd, ROW_GROUP_SIZE 500000)""")
    stats["aliases"] = {r[0] + " " + r[1]: r[2] for r in con.execute(f"""SELECT scheme, status, count(*) FROM
        read_parquet({[f'{g}/{t}.parquet' for t in ALIAS_TABLES]}) GROUP BY 1, 2 ORDER BY 1, 2""").fetchall()}
    log("aliases written")
    free(con, "led", *ALIAS_TABLES)
    # 5. duplicates: several ids for one provision (SPEC 4: one address, several occurrences)
    con.execute(f"""COPY (SELECT provision_key, any_value(address) AS address, count(*) AS ids, count(DISTINCT level || '/' || unit) AS units,
        count(DISTINCT level) AS levels, count(DISTINCT text_sha256) AS expressions,
        CASE WHEN count(DISTINCT level || '/' || unit) = 1 THEN 'same_unit' WHEN count(DISTINCT level) = 1 THEN 'same_level'
             ELSE 'across_levels' END AS class,
        bool_or(flags LIKE '%positional%') AS positional,
        list(level || '/' || unit || '|' || prov_id ORDER BY level, unit, prov_id)[1:20] AS sample_ids
        FROM prov GROUP BY provision_key HAVING count(*) > 1) TO '{g}/duplicates.parquet' (FORMAT parquet, COMPRESSION zstd)""")
    stats["duplicates"] = {r[0]: {"keys": r[1], "ids": r[2], "versions_differ": r[3]} for r in con.execute(f"""
        SELECT class, count(*), sum(ids), sum(CASE WHEN expressions > 1 THEN 1 ELSE 0 END) FROM read_parquet('{g}/duplicates.parquet')
        GROUP BY 1""").fetchall()}
    stats["ids_in_duplicates"] = con.execute(f"SELECT coalesce(sum(ids),0) FROM read_parquet('{g}/duplicates.parquet')").fetchone()[0]
    stats["keys_with_duplicates"] = con.execute(f"SELECT count(*) FROM read_parquet('{g}/duplicates.parquet')").fetchone()[0]
    log("duplicates")
    # 6. acts and snapshots
    actfiles = [f"{build}/acts/{d['level']}/{d['label']}.parquet" for d in dones]
    con.execute(f"""COPY (SELECT a.* REPLACE (CASE WHEN r.prev_ak IS NULL THEN a.act_ident
            ELSE substr(r.prev_ak, strpos(r.prev_ak, '/') + 1) END AS act_ident,
          CASE WHEN r.prev_ak IS NULL THEN a.flags ELSE concat_ws(',', nullif(a.flags, ''), 'refound') END AS flags)
        FROM read_parquet({actfiles!r}, union_by_name=true) a LEFT JOIN refound r
          ON r.level = a.level AND r.unit = a.unit AND r.act_id IS NOT DISTINCT FROM a.act_id ORDER BY a.level, a.unit, a.act_id)
        TO '{g}/acts.parquet' (FORMAT parquet, COMPRESSION zstd)""")
    stats["act_bases"] = dict(con.execute(f"SELECT act_basis, count(*) FROM read_parquet('{g}/acts.parquet') GROUP BY 1").fetchall())
    stats["act_flags"] = dict(con.execute(f"""SELECT f, count(*) FROM (SELECT unnest(string_split(flags, ',')) AS f FROM
        read_parquet('{g}/acts.parquet') WHERE flags <> '') GROUP BY 1""").fetchall())
    stats["prov_flags"] = dict(con.execute("""SELECT f, count(*) FROM (SELECT unnest(string_split(flags, ',')) AS f FROM prov
        WHERE flags <> '') GROUP BY 1""").fetchall())
    snaps = dones
    pq.write_table(pa.table({k: [s.get(k) for s in snaps] for k in
                             ("level", "unit", "jurisdiction", "country", "rows", "acts", "snapshot", "index_file_sha256",
                              "index_path", "corpus_repo", "corpus_commit", "built_at", "text_sha256_filled",
                              "text_sha256_mismatch")}), f"{g}/snapshots.parquet", compression="zstd")
    stats["units"] = len(snaps)
    stats["text_sha256_mismatch"] = sum(s.get("text_sha256_mismatch") or 0 for s in snaps)
    stats["text_sha256_filled"] = sum(s.get("text_sha256_filled") or 0 for s in snaps)
    con.close()
    json.dump(stats, open(f"{g}/stats.json", "w"), indent=1, default=str)
    # the working database is not needed to publish (the working parquet files are): free its ~45 GB first
    for f in (f"{g}/k1.duckdb", f"{g}/k1.duckdb.wal"):
        if os.path.exists(f):
            os.remove(f)
    shutil.rmtree(f"{g}/duck", ignore_errors=True)
    publish(g, store, stats)
    return g


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


# Release objects (SPEC 9). A part whose rows did not change keeps its object: each part has a content fingerprint
# (row count + two order-independent sums of 64-bit row hashes, recorded as content_fp in the manifest); when the
# previous release holds an object of the same name and fingerprint, that object (same rows) is reused, else the part is
# written in key order in fixed row-group slices by pyarrow (equal rows give equal bytes unless rows tie on the key). Parts: registry by generation (pf-1, pf-2, later), provisions per level, acts, alias_prov and
# alias_file per level. Readers take every object of a role (StoreSource, union_by_name).
REG_PART = "CASE WHEN generation IN ('pf-1', 'pf-2') THEN generation ELSE 'later' END"
OBJECT_PARTS = [  # role, working file, partition expression (None = whole), object name prefix, sort key
    ("registry", "registry", REG_PART, "registry", "seq"),
    ("provisions", "provisions-national", None, "provisions-national", "provision_key, level, unit, prov_id"),
    ("provisions", "provisions-nat2", None, "provisions-nat2", "provision_key, level, unit, prov_id"),
    ("provisions", "provisions-sub", None, "provisions-sub", "provision_key, level, unit, prov_id"),
    ("provisions", "provisions-local", None, "provisions-local", "provision_key, level, unit, prov_id"),
    ("provisions", "provisions-intl", None, "provisions-intl", "provision_key, level, unit, prov_id"),
    ("provisions", "provisions-jud", None, "provisions-jud", "provision_key, level, unit, prov_id"),   # only when keyed
    ("provisions", "provisions-idx-fix", None, "provisions-idx-fix", "provision_key, level, unit, prov_id"),    # K15: copies
    ("provisions", "provisions-idx-fix2", None, "provisions-idx-fix2", "provision_key, level, unit, prov_id"),  # only when held
    ("aliases", "alias_prov", "level", "alias_prov", "value, provision_key"),
    ("aliases", "alias_bare", None, "alias_bare", "value, provision_key"),
    ("aliases", "alias_file", "level", "alias_file", "value, provision_key"),
    ("aliases", "alias_ledger", None, "alias_ledger", "value, provision_key"),
    ("aliases", "alias_layout", None, "alias_layout", "value, provision_key"),
    ("duplicates", "duplicates", None, "duplicates", "provision_key"),
    ("acts", "acts", "level", "acts", "level, unit, act_id"),
    ("snapshots", "snapshots", None, "snapshots", "level, unit"),
    ("crosswalk", "crosswalk", None, "crosswalk", "provision_key"),
]
ROW_GROUP = 500_000


def write_parts(g, workers, out=None, prev_objs=(), store=None):
    """-> [(role, name, path or None, reused previous object or None, content_fp)]; files under <g>/obj/ (or out).
    K1_PARTS_ONLY=<working names>: test."""
    out = out or f"{g}/obj"
    only = set(filter(None, os.environ.get("K1_PARTS_ONLY", "").split(",")))
    prev = {o["name"]: o for o in prev_objs if o.get("content_fp")}
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(out)
    con = duckdb.connect()
    con.execute(f"SET memory_limit='{os.environ.get('K1_GMEM', '8GB')}'; SET threads={workers}; "
                f"SET temp_directory='{out}.duck'; SET preserve_insertion_order=true")
    parts = []
    for role, work, pexpr, prefix, key in OBJECT_PARTS:
        if only and work not in only:
            continue
        if work in ("provisions-jud", "provisions-idx-fix", "provisions-idx-fix2") and not os.path.exists(f"{g}/{work}.parquet"):
            continue                       # no courts level / no corrected copies in this release
        src = f"read_parquet('{g}/{work}.parquet')"
        cols = [r[0] for r in con.execute(f"DESCRIBE SELECT * FROM {src}").fetchall()]
        allc = ", ".join(f'"{c}"' for c in cols)
        grp = "NULL" if pexpr is None else f"coalesce(CAST({pexpr} AS VARCHAR), 'none')"
        fps = {r[0]: f"{r[1]}:{r[2]}:{r[3]}" for r in con.execute(
            f"SELECT {grp} AS p, count(*), coalesce(sum(hash({allc})::HUGEINT), 0), "
            f"coalesce(sum(hash({allc}, 'glc-fp')::HUGEINT), 0) FROM {src} GROUP BY 1").fetchall()}
        if pexpr is None and not fps:
            fps = {None: "0:0:0"}
        for v in sorted(fps, key=lambda x: (x is not None, x)):
            name = prefix if v is None else f"{prefix}-{v}"
            fp = fps[v]
            po = prev.get(name)
            if po and po["content_fp"] == fp and store and os.path.exists(f"{store}/objects/{po['sha256']}.parquet"):
                parts.append((role, name, None, po, fp))
                continue
            where = "" if v is None else f" WHERE {grp} = '{v}'"
            path = f"{out}/{name}.parquet"
            reader = con.sql(f"SELECT * FROM {src}{where} ORDER BY {key}").to_arrow_reader(ROW_GROUP)
            w, buf, n = None, [], 0
            for b in reader:
                buf.append(b)
                n += b.num_rows
                while n >= ROW_GROUP:          # exact ROW_GROUP slices whatever the batch sizes
                    t = pa.Table.from_batches(buf).combine_chunks()
                    if w is None:
                        w = pq.ParquetWriter(path, t.schema, compression="zstd")
                    w.write_table(t.slice(0, ROW_GROUP), row_group_size=ROW_GROUP)
                    rest = t.slice(ROW_GROUP)
                    buf, n = rest.to_batches(), rest.num_rows
            t = pa.Table.from_batches(buf, schema=reader.schema).combine_chunks()
            if w is None:
                w = pq.ParquetWriter(path, t.schema, compression="zstd")
            if t.num_rows:
                w.write_table(t, row_group_size=ROW_GROUP)
            w.close()
            parts.append((role, name, path, None, fp))
    con.close()
    shutil.rmtree(f"{out}.duck", ignore_errors=True)
    return parts


def publish(g, store, stats):
    """SPEC 9: objects by content hash, a manifest named g:, CURRENT."""
    os.makedirs(f"{store}/objects", exist_ok=True)
    os.makedirs(f"{store}/releases", exist_ok=True)
    prev_objs = []
    if os.path.exists(f"{store}/CURRENT"):
        prev_objs = json.load(open(f"{store}/releases/{open(f'{store}/CURRENT').read().strip()[2:]}.json"))["objects"]
    parts = write_parts(g, int(os.environ.get("K1_PUBLISH_THREADS", "16")), prev_objs=prev_objs, store=store)
    log("objects", len(parts), "reused", sum(1 for p in parts if p[3]))
    objs = []
    for r, name, src, po, fp in parts:
        if po:
            objs.append({"role": r, "name": name, "sha256": po["sha256"], "rows": po["rows"], "bytes": po["bytes"],
                         "content_fp": fp})
            continue
        h = sha(src)
        dst = f"{store}/objects/{h}.parquet"
        if not os.path.exists(dst):
            try:                                # same disk: a hard link, no second copy of the bytes
                os.link(src, dst + ".tmp")
            except OSError:
                shutil.copyfile(src, dst + ".tmp")
            os.replace(dst + ".tmp", dst)
        objs.append({"role": r, "name": name, "sha256": h, "rows": pq.ParquetFile(dst).metadata.num_rows,
                     "bytes": os.path.getsize(dst), "content_fp": fp})
    prev = open(f"{store}/CURRENT").read().strip() if os.path.exists(f"{store}/CURRENT") else None
    body = {"contract": "identity/1", "resolver": "pf-resolver/1", "hash_encoding": HASH_ENCODING,
            "unicode": UNICODE_VERSION, "spec": "provenance-fix SPEC.md v1.5", "generation": stats["generation"], "levels": stats["levels"],
            "previous": prev, "objects": objs,
            "counts": {"addresses": stats["addresses"], "occurrences": stats["occurrences"], "units": stats["units"]}}
    key = "g:" + digest("manifest", [canonical_json(body).decode("utf-8")])
    body["key"] = key
    with open(f"{store}/releases/{key[2:]}.json", "w") as f:
        json.dump(body, f, indent=1)
    with open(f"{store}/CURRENT.tmp", "w") as f:
        f.write(key + "\n")
    os.replace(f"{store}/CURRENT.tmp", f"{store}/CURRENT")
    log("published", key)


if __name__ == "__main__":
    if sys.argv[1] == "--write-parts":          # test: k1_global.py --write-parts <global dir> <out dir> <threads>
        for r, n, p, po, fp in write_parts(sys.argv[2], int(sys.argv[4]), sys.argv[3]):
            print(r, n, sha(p), pq.ParquetFile(p).metadata.num_rows, fp)
    else:
        main(*sys.argv[1:])
