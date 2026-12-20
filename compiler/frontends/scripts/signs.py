"""Read-only F checks for the scripts family: label rate, sibling-shared-label rate and the four
warning signs, measured on the national index (provisions.parquet) and on emitted shards.

  python -m scripts.signs index <idx dir> <nat.tsv> <out.json>     (idx dir/<cc>/provisions.parquet)
  python -m scripts.signs trees <shard dir> <coverage.tsv> <idx dir> <out.json>

Label rate, index side: baseline = provisions with label_raw set; hook = hook.designation reads
the designation from label_raw (or from the first line of the text when label_raw is empty) AND
its number equals the number of the last path step. Sibling-shared-label rate: nodes whose label
equals the label of another node with the same parent (index: same act, context and path prefix;
trees: same parent_key), over labelled nodes. Equal labels under different parents never count
(FLAG-10175)."""
from __future__ import annotations

import collections
import json
import os
import re
import sys

from . import hook

SIGN_A, SIGN_B, SIGN_C, SIGN_D = 0.20, 0.80, 0.20, 0.50


def norm_num(s):
    """Number part of a label for comparison: lower case, separators '-', '.', '_' unified."""
    if s is None:
        return None
    s = str(s).strip().lower()
    s = re.sub(r"[-._]+", "_", s)
    # index keys may be zero-padded ('015'); compare numeric segments without leading zeros
    s = "_".join(re.sub(r"^0+(?=\d)", "", x) for x in s.split("_"))
    return s or None


def num_agree(step, idx_num, hook_num):
    """Index number vs hook number. Supplementary blocks keyed 'date-number' in an index
    agree when the hook reads the trailing number."""
    if idx_num is None or hook_num is None:
        return False
    if idx_num == hook_num:
        return True
    return step in ("suppl", "buchik") and idx_num.rsplit("_", 1)[-1] == hook_num


def step_num(step):
    """'art:1-2' -> ('art', '1_2'); 'text' -> ('text', None)."""
    w, _, n = str(step).partition(":")
    return w, norm_num(n) if n else None


def first_line(s, cap=200):
    s = (s or "").lstrip()[:cap]
    return s.split("\n", 1)[0]


def index_row(gid, path, label_raw, text):
    """(baseline, hook_read, hook_agree, hook_label) for one index provision."""
    base = bool(label_raw and str(label_raw).strip())
    line = first_line(label_raw) if base else first_line(text)
    lab = hook.designation(gid, line) if gid else None
    if lab is None:
        return base, False, False, None
    w, n = step_num(path[-1]) if path else (None, None)
    return base, True, num_agree(w, n, norm_num(lab.label)), (lab.step, norm_num(lab.label))


def shared_rate(groups):
    """groups: {parent: [label or None, ...]} -> (shared, labelled). A label shared by k >= 2
    siblings counts k times; None labels are not counted."""
    shared = labelled = 0
    for labs in groups.values():
        c = collections.Counter(x for x in labs if x is not None)
        labelled += sum(c.values())
        shared += sum(v for v in c.values() if v > 1)
    return shared, labelled


def signs(files, files_no_prov, index_labels, found_labels, text_len, prov_len, shared, labelled):
    """The four warning signs of one unit -> dict of rate and tripped flag (None when no denominator)."""
    def r(a, b):
        return None if not b else a / b
    a = r(files_no_prov, files)
    b = r(found_labels, index_labels)
    c = r(shared, labelled)
    d = r(prov_len, text_len)
    return {"a": a, "a_trip": None if a is None else a > SIGN_A,
            "b": b, "b_trip": None if b is None else b < SIGN_B,
            "c": c, "c_trip": None if c is None else c > SIGN_C,
            "d": d, "d_trip": None if d is None else d < SIGN_D}


def measure_index(cc, gid, ppath, batch=50000):
    """One national index -> counts for label rate, siblings and signs (b), and index-side (a), (d)."""
    import pyarrow.parquet as pq
    k = collections.Counter()
    sib_base, sib_hook, sib_path = {}, {}, {}
    acts_any, acts_found = set(), set()
    pf = pq.ParquetFile(ppath)
    for b in pf.iter_batches(batch_size=batch, columns=["act_id", "path", "label_raw", "text", "context"]):
        for r in b.to_pylist():
            path = list(r["path"] or [])
            ctx = tuple(r["context"] or [])
            text = r["text"] or ""
            k["prov"] += 1
            k["text_len"] += len(text)
            acts_any.add(r["act_id"])
            base, read, agree, hl = index_row(gid, path, r["label_raw"], text)
            k["base"] += base
            k["hook_read"] += read
            k["hook_agree"] += agree
            _, pn = step_num(path[-1]) if path else (None, None)
            k["numbered"] += pn is not None
            k["numbered_found"] += agree
            if read:
                acts_found.add(r["act_id"])
                k["read_len"] += len(text)
            key = (r["act_id"], ctx, tuple(path[:-1]))
            sib_path.setdefault(key, []).append(path[-1] if pn is not None else None)
            sib_base.setdefault(key, []).append(clean_raw(r["label_raw"]) if base else None)
            sib_hook.setdefault(key, []).append(hl)
    for name, g in (("path", sib_path), ("base", sib_base), ("hook", sib_hook)):
        s, n = shared_rate(g)
        k["sib_%s_shared" % name], k["sib_%s_labelled" % name] = s, n
    k["acts"] = len(acts_any)
    k["acts_no_prov"] = len(acts_any - acts_found)
    out = dict(k)
    out["cc"], out["grammar"] = cc, gid
    out["signs"] = signs(k["acts"], k["acts_no_prov"], k["numbered"], k["numbered_found"],
                         k["text_len"], k["read_len"], k["sib_hook_shared"], k["sib_hook_labelled"])
    return out


def clean_raw(s):
    return re.sub(r"[\s.:\-\u2013)]+$", "", re.sub(r"\s+", " ", str(s).strip().lower())) or None


def _one(a):
    cc, gid, ppath = a
    return measure_index(cc, gid, ppath)


def main_index(idx, natp, outp, procs=8):
    from multiprocessing import Pool
    jobs = []
    for l in open(natp, encoding="utf-8"):
        f = l.rstrip("\n").split("\t")
        if len(f) < 3:
            continue
        cc, gid = f[0], f[2]
        gid = None if gid in ("per-file", "none") else gid
        p = os.path.join(idx, cc, "provisions.parquet")
        if os.path.exists(p):
            jobs.append((cc, gid, p))
    with Pool(procs) as pool:
        res = pool.map(_one, jobs, chunksize=1)
    json.dump(res, open(outp + ".tmp", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    os.replace(outp + ".tmp", outp)
    return res


def _blob_line(blobdir, seg, cache):
    sha, a, b = seg[0], seg[1], seg[2]
    if sha not in cache:
        if len(cache) > 64:
            cache.clear()
        p = os.path.join(blobdir, sha)
        cache[sha] = open(p, "rb").read() if os.path.exists(p) else None
    raw = cache[sha]
    if raw is None:
        return None
    return first_line(raw[a:min(b, a + 400)].decode("utf-8", "replace"))


def lane_num(gid, d):
    """The lane's own number for a node: its path step number, else its printed label read by the
    named grammar (no hook on the text)."""
    p = (d.get("ext") or {}).get("path") if isinstance(d.get("ext"), dict) else None
    if p:
        _, n = step_num(p[-1])
        if n is not None:
            return n
    lr = d.get("label_raw")
    if lr and d.get("label_source") == "text":
        lab = hook.designation(gid, lr) if gid else None
        return norm_num(lab.label) if lab else clean_raw(lr)
    return None


def index_numbers(idx, cc, acts):
    """{act_id: set of numbered last-step numbers} for the given acts of one national index."""
    import pyarrow.parquet as pq
    import pyarrow.compute as pc
    p = os.path.join(idx, cc, "provisions.parquet")
    if not os.path.exists(p) or not acts:
        return {}
    t = pq.read_table(p, columns=["act_id", "path"])
    t = t.filter(pc.is_in(t["act_id"], value_set=__import__("pyarrow").array(sorted(acts))))
    out = {}
    for r in t.to_pylist():
        if r["path"]:
            _, n = step_num(r["path"][-1])
            if n is not None:
                out.setdefault(r["act_id"], set()).add(n)
    return out


def measure_trees(sdir, cov, idx=None):
    """One emitted shard -> per unit (non-Latin units in cov only): lane and hook figures and signs."""
    inst, rows = {}, []
    for l in open(os.path.join(sdir, "tables", "node.jsonl"), encoding="utf-8"):
        d = json.loads(l)
        if d["kind"] == "instrument":
            ext = d.get("ext") or {}
            if ext.get("unit") in cov:
                inst[d["tree_id"]] = d
        elif d["kind"] in ("provision", "division"):
            rows.append(d)
    per = {}
    cache = {}
    bd = os.path.join(sdir, "blobs")
    for d in rows:
        i = inst.get(d["tree_id"])
        if i is None:
            continue
        u = i["ext"]["unit"]
        gid = cov[u]["grammar"]
        gid = hook.grammar_for(cov[u]["languages"].split(","), u) if gid == "per-file" else gid
        gid = None if gid == "none" else gid
        t = per.setdefault(u, {"trees": set(), "files": set(), "files_prov": set(), "files_hook": set(),
                               "sib_lane": {}, "sib_hook": {}, "prov": 0, "lane_text": 0, "hook_read": 0,
                               "prov_len": 0, "hook_len": 0, "lane_nums": {}, "hook_nums": {}, "acts": {}})
        t["trees"].add(d["tree_id"])
        t["acts"][d["tree_id"]] = i["ext"].get("act")
        f = (d.get("ext") or {}).get("file") or d["tree_id"]
        t["files"].add(f)
        if d["kind"] != "provision":
            continue
        segs = d.get("segments") or []
        ln = sum(s[2] - s[1] for s in segs)
        line = _blob_line(bd, segs[0], cache) if segs else None
        lab = hook.designation(gid, line or "") if gid else None
        t["prov"] += 1
        t["prov_len"] += ln
        t["files_prov"].add(f)
        t["lane_text"] += d.get("label_source") == "text"
        ln_n = lane_num(gid, d)
        t["sib_lane"].setdefault(d.get("parent_key"), []).append(ln_n)
        hn = norm_num(lab.label) if lab else None
        t["sib_hook"].setdefault(d.get("parent_key"), []).append((lab.step, hn) if lab else None)
        if lab:
            t["hook_read"] += 1
            t["hook_len"] += ln
            t["files_hook"].add(f)
        t["lane_nums"].setdefault(d["tree_id"], set()).add(ln_n)
        t["hook_nums"].setdefault(d["tree_id"], set()).add(hn)
    for d in inst.values():          # whole-text length per unit, from the instrument segments
        u = d["ext"]["unit"]
        if u in per:
            per[u]["text_len"] = per[u].get("text_len", 0) + sum(s[2] - s[1] for s in d.get("segments") or [])
    return per


def summarise(per, idx=None):
    """Per-unit figures from measure_trees -> rows with lane and hook signs. Sign (b) compares the
    index's numbered provision labels of the same acts with the numbers read (lane, or hook)."""
    out = []
    for u, t in sorted(per.items()):
        cc = u.split(":", 1)[1].split("-", 1)[0] if u.startswith("n:") else None
        inum = index_numbers(idx, cc, set(t["acts"].values())) if (idx and cc) else {}
        ilab = lfound = hfound = 0
        for tid, act in t["acts"].items():
            want = inum.get(act, set())
            ilab += len(want)
            lfound += len(want & t["lane_nums"].get(tid, set()))
            hfound += len(want & t["hook_nums"].get(tid, set()))
        ls, lnn = shared_rate(t["sib_lane"])
        hs, hn = shared_rate(t["sib_hook"])
        nf = len(t["files"])
        row = {"unit": u, "trees": len(t["trees"]), "files": nf, "provisions": t["prov"],
               "lane_text": t["lane_text"], "hook_read": t["hook_read"], "index_labels": ilab,
               "lane_found": lfound, "hook_found": hfound,
               "sib_lane": [ls, lnn], "sib_hook": [hs, hn]}
        row["lane"] = signs(nf, nf - len(t["files_prov"]), ilab, lfound, t.get("text_len", 0),
                            t["prov_len"], ls, lnn)
        row["hook"] = signs(nf, nf - len(t["files_hook"]), ilab, hfound, t.get("text_len", 0),
                            t["hook_len"], hs, hn)
        out.append(row)
    return out


_SUM = ("prov", "base", "hook_read", "hook_agree", "sib_path_shared", "sib_path_labelled",
        "sib_base_shared", "sib_base_labelled", "sib_hook_shared", "sib_hook_labelled")


def script_of_gid(gid):
    return gid.split("/")[0].split("-")[-1] if gid else "none"


def tables(rows):
    """Per-unit index results -> markdown: one table per script, one per unit with the signs."""
    def p(a, b):
        return "%.1f" % (100.0 * a / b) if b else "-"

    def f(v):
        return "-" if v is None else "%.3f" % v
    g = collections.defaultdict(collections.Counter)
    n = collections.Counter()
    for r in rows:
        for key in (script_of_gid(r["grammar"]), "ALL"):
            n[key] += 1
            for k in _SUM:
                g[key][k] += r.get(k, 0)
    out = ["| script | units | provisions | baseline label % | hook read % | hook agrees with index % of read"
           " | siblings shared: index path % | raw label % | hook % |", "|---" * 9 + "|"]
    for sc in sorted(g, key=lambda x: (x == "ALL", -g[x]["prov"])):
        c = g[sc]
        out.append("| %s | %d | %d | %s | %s | %s | %s | %s | %s |" % (
            sc, n[sc], c["prov"], p(c["base"], c["prov"]), p(c["hook_read"], c["prov"]),
            p(c["hook_agree"], c["hook_read"]), p(c["sib_path_shared"], c["sib_path_labelled"]),
            p(c["sib_base_shared"], c["sib_base_labelled"]), p(c["sib_hook_shared"], c["sib_hook_labelled"])))
    out += ["", "| cc | grammar | provisions | (a) acts with no provision read | (b) index numbers found"
            " | (c) siblings sharing a hook label | (d) text in read provisions | tripped |", "|---" * 8 + "|"]
    trip = collections.Counter()
    for r in sorted(rows, key=lambda r: r["cc"]):
        sg = r["signs"]
        t = "".join(x for x in "abcd" if sg.get(x + "_trip"))
        trip.update(t)
        out.append("| %s | %s | %d | %s | %s | %s | %s | %s |" % (
            r["cc"], r["grammar"] or "none", r["prov"], f(sg["a"]), f(sg["b"]), f(sg["c"]), f(sg["d"]), t or "-"))
    out += ["", "Signs tripped over %d units: %s" % (len(rows), ", ".join(
        "%s %d" % (k, trip[k]) for k in "abcd"))]
    return "\n".join(out) + "\n"


def load_cov(covp):
    import csv
    return {r["unit"]: r for r in csv.DictReader(open(covp, encoding="utf-8"), delimiter="\t")}


def main(argv):
    if argv[:1] == ["index"]:
        main_index(argv[1], argv[2], argv[3])
    elif argv[:1] == ["table"]:
        sys.stdout.write(tables(json.load(open(argv[1], encoding="utf-8"))))
    elif argv[:1] == ["trees"]:
        cov = load_cov(argv[2])
        rows = summarise(measure_trees(argv[1], cov, argv[3]), argv[3])
        json.dump(rows, open(argv[4] + ".tmp", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
        os.replace(argv[4] + ".tmp", argv[4])
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
