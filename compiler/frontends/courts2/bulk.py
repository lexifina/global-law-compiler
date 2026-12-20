"""Bulk driver for one shard of one court: stage the shard's held files from the lint server (read
only), build the trees with run.py, copy the shard to the build store there, delete the scratch.

    bulk.py --court tr-danistay --shard 7 --csv <pinned copy of decisions.csv> --scratch <dir>

Rows are taken in the pinned csv's row order, 2,000 a shard: shard k is rows [2000k, 2000k+2000).
Rows whose held file is missing are listed in the shard's missing.json and given no tree.

Generation 2 (local): --stage-dir <folder with a staged copy of the held files> reads the files
there (no copy over the network), --registry/--frozen/--idcount come from premint.py, and
--out-root <folder> keeps the shard in <out-root>/<court>/sNN (copied to the store afterwards).
--csv-name names the pinned copy in the manifest."""
import argparse, csv, gzip, hashlib, json, os, shutil, subprocess, sys, time

HOST = os.environ.get("GLC_LINT_HOST", "lint-server")
CORPORA = "/data/lint/jud/corpora"
STORE = "/data/lint/ast-store/glc-f-courts-2/gen1"
SEALED = ("coe-ecthr",)
HERE = os.path.dirname(os.path.abspath(__file__))


def rel_path(court, r):
    i = r["decision_id"]
    if court == "br-tst":
        return "br-tst/%s.txt" % i if i.startswith("br-tst-") else "br-tst/texts/%s.txt" % i
    if court == "tr-danistay":
        return "tr-danistay/%s.txt" % i
    if court == "hr-vsrh":
        return "hr-vsrh/text/%s.txt" % i
    raise SystemExit("unclaimed court " + court)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--court", required=True)
    ap.add_argument("--shard", type=int, required=True)
    ap.add_argument("--csv", required=True)
    ap.add_argument("--scratch", required=True)
    ap.add_argument("--run", default="run-courts2-gen1")
    ap.add_argument("--stage-dir", help="local staged copy of the held files (gen2): no tar, no ssh")
    ap.add_argument("--registry", help="preminted registry (premint.py)")
    ap.add_argument("--frozen", action="store_true")
    ap.add_argument("--idcount")
    ap.add_argument("--out-root", help="keep the shard in <out-root>/<court>/sNN (gen2)")
    ap.add_argument("--csv-name", help="where the pinned csv copy came from, for the manifest")
    ap.add_argument("--local-only", action="store_true",
                    help="build into the scratch folder and keep it there (replays; the store is not touched)")
    a = ap.parse_args()
    assert a.court not in SEALED
    csv.field_size_limit(10 ** 9)
    t0 = time.time()
    lo, hi = a.shard * 2000, a.shard * 2000 + 2000
    with open(a.csv, encoding="utf-8", newline="") as f:
        rows, total = [], 0
        for k, r in enumerate(csv.DictReader(f)):
            total += 1
            if lo <= k < hi:
                rows.append(r)
    if not rows:
        print("empty shard"); return
    sha = hashlib.sha256(open(a.csv, "rb").read()).hexdigest()
    work = os.path.join(a.scratch, "%s-s%02d" % (a.court, a.shard))
    shutil.rmtree(work, ignore_errors=True)
    stage = os.path.join(work, "in"); os.makedirs(stage)
    paths = [rel_path(a.court, r) for r in rows]
    lst = "\n".join(paths) + "\n"
    if a.stage_dir:
        stage, tar = os.path.abspath(a.stage_dir), None
    else:
        tar = subprocess.run("ssh %s 'cd %s && tar cf - --ignore-failed-read -T - 2>/dev/null' | tar xf - -C %s"
                             % (HOST, CORPORA, stage), shell=True, input=lst.encode())
    recs, missing = [], []
    for r, p in zip(rows, paths):
        fp = os.path.join(stage, p)
        if not os.path.isfile(fp):
            missing.append(dict(id=r["decision_id"], path=p)); continue
        recs.append(dict(r, _path=p, _file=fp))
    sample = os.path.join(work, "rows.jsonl.gz")
    with gzip.open(sample, "wt", encoding="utf-8") as f:
        for r in recs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    pin = dict(csv=a.csv_name or "%s:%s/%s/decisions.csv" % (HOST, CORPORA, a.court), csv_copy=os.path.basename(a.csv),
               csv_sha256=sha, csv_rows=total, row_range=[lo, lo + len(rows)], staged=len(recs),
               missing=len(missing), stage_tar_exit=None if tar is None else tar.returncode,
               stage="local copy" if a.stage_dir else "tar over ssh")
    pf = os.path.join(work, "pin.json"); json.dump(pin, open(pf, "w"))
    out = os.path.join(work, "out")
    cmd = [sys.executable, os.path.join(HERE, "run.py"), "--court", a.court, "--sample", sample,
           "--out", out, "--run", a.run, "--first-shard", str(a.shard), "--pin", pf]
    if a.registry:
        cmd += ["--registry", a.registry] + (["--frozen"] if a.frozen else [])
    if a.idcount:
        cmd += ["--idcount", a.idcount]
    p = subprocess.run(cmd, capture_output=True, text=True)
    d = os.path.join(out, "s%02d" % a.shard)
    if p.returncode != 0 or not os.path.isdir(d):
        print("FAIL", a.court, a.shard, p.returncode, p.stderr[-800:]); sys.exit(1)
    m = json.load(open(os.path.join(d, "manifest.json")))
    m["exit_code"] = p.returncode
    m["elapsed_total_s"] = round(time.time() - t0, 1)
    with open(os.path.join(d, "manifest.json.tmp"), "w") as f:
        json.dump(m, f, sort_keys=True, indent=1)
    os.replace(os.path.join(d, "manifest.json.tmp"), os.path.join(d, "manifest.json"))
    json.dump(missing, open(os.path.join(d, "missing.json"), "w"))
    if a.out_root:
        dest = os.path.join(a.out_root, a.court)
        os.makedirs(dest, exist_ok=True)
        fin = os.path.join(dest, "s%02d" % a.shard)
        shutil.rmtree(fin, ignore_errors=True)
        shutil.move(d, fin)
        shutil.rmtree(work)
        print(a.court, "s%02d" % a.shard, "trees", m["per_tree"]["trees"], "valid", m["per_tree"]["validator_pass"],
              "replay", m["per_tree"]["replay_pass"], "missing", len(missing), "s", m["elapsed_total_s"]); return
    if a.local_only:
        print(a.court, "s%02d" % a.shard, "LOCAL", d, "trees", m["per_tree"]["trees"], "valid",
              m["per_tree"]["validator_pass"], "replay", m["per_tree"]["replay_pass"]); return
    dest = "%s/%s/" % (STORE, a.court)
    subprocess.run(["ssh", HOST, "mkdir -p %s" % dest], check=True)
    r = subprocess.run(["rsync", "-a", "--partial-dir=.rsync-partial", d, "%s:%s" % (HOST, dest)])
    if r.returncode != 0:
        print("RSYNC FAIL", a.court, a.shard, r.returncode); sys.exit(2)
    shutil.rmtree(work)
    print(a.court, "s%02d" % a.shard, "trees", m["per_tree"]["trees"], "valid", m["per_tree"]["validator_pass"],
          "replay", m["per_tree"]["replay_pass"], "missing", len(missing), "s", m["elapsed_total_s"])


if __name__ == "__main__":
    main()
