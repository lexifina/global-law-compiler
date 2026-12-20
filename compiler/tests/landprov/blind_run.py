"""blind_run.py <out_dir> <part:unit:root> ... [--sample N]: path-blind counts for F2A units.
Per unit: every index file is read without its path; its first designation is compared with the index label of its
first row (classes exact/norm/other/none/nonprov), and the designations of the file's own level inside it are
counted against its index rows (coarse-file reconciliation; tree provisions are added once trees exist).
Writes <out_dir>/<unit>.blind.json (totals) and <unit>.coarse.jsonl.gz (files with more than one designation or
more than one row). Reads only the index parquet and the listed files; one process."""
import sys, os, json, gzip, collections, hashlib, re
import pyarrow.parquet as pq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blind

def run_unit(out, part, unit, root, sample=None):
    t = pq.read_table("/data/lint/%s/index/%s/provisions.parquet" % (part, unit), columns=["file", "path"]).to_pylist()
    byf = collections.OrderedDict()
    for r in t:
        byf.setdefault(r["file"], []).append(r["path"][-1] if r["path"] else "")
    files = list(byf)
    if sample:
        files = sorted(files, key=lambda f: hashlib.sha1(f.encode()).hexdigest())[:sample]
    c, rc, ck = collections.Counter(), collections.Counter(), collections.Counter()
    ex = {}
    with gzip.open(os.path.join(out, unit + ".coarse.jsonl.gz.tmp"), "wt") as g:
        for f in files:
            try:
                data = open(os.path.join(root, f), "rb").read()
            except OSError:
                c["missing"] += 1; continue
            labs = byf[f]
            cls = blind.compare(labs[0], blind.first_label(data))
            c[cls] += 1; c["files"] += 1; c["rows"] += len(labs)
            ex.setdefault(cls, [f, labs[0], blind.first_label(data)])
            r = blind.reconcile_file(len(labs), data, len(labs))
            rc[r["cls"]] += 1; c["inner"] += r["inner"]
            if r["cls"] == "coarse":
                inner = blind.inner_labels(data)
                k = blind.coarse_kind(labs[0], inner)
                ck[k] += 1; c["coarse_" + k + "_marks"] += len(inner) - len(labs)
                ex.setdefault("coarse_" + k, [f, labs[0], inner[:6]])
                r = dict(r, kind=k)
            if r["inner"] > 1 or len(labs) > 1:
                g.write(json.dumps(dict(file=f, labels=labs[:5], **r), ensure_ascii=False) + "\n")
    os.replace(os.path.join(out, unit + ".coarse.jsonl.gz.tmp"), os.path.join(out, unit + ".coarse.jsonl.gz"))
    prov = c["files"] - c["nonprov"]
    res = dict(unit=unit, part=part, root=root, sample=sample, counts=dict(c), reconcile=dict(rc), coarse_kind=dict(ck),
               agree=round((c["exact"] + c["norm"]) / prov, 4) if prov else None, examples=ex)
    tmp = os.path.join(out, unit + ".blind.json.tmp")
    json.dump(res, open(tmp, "w"), ensure_ascii=False, indent=1)
    os.replace(tmp, os.path.join(out, unit + ".blind.json"))
    return res

if __name__ == "__main__":
    a = sys.argv[1:]
    sample = None
    if "--sample" in a:
        i = a.index("--sample"); sample = int(a[i + 1]); del a[i:i + 2]
    out = a[0]; os.makedirs(out, exist_ok=True)
    for spec in a[1:]:
        part, unit, root = spec.split(":", 2)
        r = run_unit(out, part, unit, root, sample)
        print(unit, r["agree"], r["reconcile"], r["coarse_kind"])
