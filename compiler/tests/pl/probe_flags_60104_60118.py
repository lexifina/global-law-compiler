"""Probe for FLAG-60104 and FLAG-60118 on a whole pass. Not a test: pytest does not collect it.

  probe_flags_60104_60118.py sum  <pass root with s*/> <summary.jsonl.gz>
  probe_flags_60104_60118.py join <summary.jsonl.gz> <index provisions.parquet> [<60118 rows.jsonl>]

sum: one line per source file of the pass (file, tree kind, state, provision labels, unparsed
reasons) and one per held file (route). join: classes every index provision by what the pass
holds for its file, and every 60118 row (act, label, file) by whether a provision of that file
carries the label, alone or inside a printed range (label_key art:A-B). It compares the pass
with the index and the tester row file, never a pass with itself. Exit 1 when any index row
has no file in the pass or a provision without label or key, or a 60118 row is not carried
(rows whose class is not inside_range_file are listed, not counted). Listed and NOT counted
either: index rows whose file is held (ownership routing, no tree by design) and index rows
whose tree is one whole-file unparsed node (text kept, quality parse_partial). Whether those
count as provisions missing from trees is for the tester to judge; the probe only shows them."""
import collections, glob, gzip, json, re, sys


def summarise(root, out):
    n = 0
    with gzip.open(out, "wt") as o:
        for sd in sorted(glob.glob(root + "/s*")):
            sh = sd.rsplit("/", 1)[1]
            st = {}
            for l in open(sd + "/stats.jsonl"):
                d = json.loads(l); st[d["tree_id"]] = d
            prov, un = {}, {}
            for l in open(sd + "/tables/node.jsonl"):
                d = json.loads(l); e = d.get("ext") or {}
                if d["kind"] == "provision":
                    prov.setdefault(d["tree_id"], []).append(
                        [d.get("label_raw"), e.get("label_key"), d.get("label_end") or e.get("label_end")])
                elif d["kind"] == "unparsed":
                    un.setdefault(d["tree_id"], []).append(e.get("reason"))
            for t, d in st.items():
                o.write(json.dumps({"sh": sh, "file": d["id"], "kind": d["kind"], "state": d["state"],
                                    "prov": prov.get(t, []), "un": un.get(t, [])}, ensure_ascii=False) + "\n"); n += 1
            for r in json.load(open(sd + "/manifest.json"))["routing"]:
                o.write(json.dumps({"sh": sh, "file": r["path"], "held": r["route"]}) + "\n"); n += 1
    print("summary lines", n)


def covers(key, label):
    """True when label_key (art:62-67, art:95ł) carries label (art:64)."""
    if key == label:
        return True
    m = re.fullmatch(r"art:(\d+)[^-]*-(\d+).*", key or ""); q = re.fullmatch(r"art:(\d+).*", label)
    return bool(m and q and int(m.group(1)) <= int(q.group(1)) <= int(m.group(2)))


def join(summary, index, rows60118=None):
    import duckdb
    S = {}
    for l in gzip.open(summary, "rt"):
        d = json.loads(l); S[d["file"]] = d
    print("pass files", len(S), dict(collections.Counter("held" if "held" in d else d["kind"] for d in S.values())))
    rows = duckdb.connect().sql(
        "select prov_id, label_raw, file, path from \"%s\"" % index).fetchall()
    cls = collections.Counter(); ex = collections.defaultdict(list)
    for pid, lab, f, path in rows:
        d = S.get(f)
        if d is None: k = "file_not_in_pass"
        elif "held" in d: k = "held_" + d["held"]
        elif d["kind"] == "unparsed": k = "tree_unparsed"
        elif d["kind"] == "preamble": k = "tree_preamble"
        elif not d["prov"]: k = "tree_no_provision"
        elif not d["prov"][0][0] or not d["prov"][0][1]: k = "tree_prov_no_label"
        else: k = "tree_prov_labelled"
        cls[k] += 1
        if len(ex[k]) < 3: ex[k].append([pid, lab, f, d and d.get("prov"), d and d.get("un")])
    print("index provisions", len(rows))
    for k, v in cls.most_common():
        print(" %7d %s %s" % (v, k, json.dumps(ex[k][:1] if k in ("tree_prov_labelled", "tree_preamble") else ex[k], ensure_ascii=False)))
    bad = cls["file_not_in_pass"] + cls["tree_prov_no_label"] + cls["tree_no_provision"]
    idx = {r[2] for r in rows}
    extra = [f for f in S if f not in idx]
    print("pass files not in the index", len(extra),
          dict(collections.Counter("held" if "held" in S[f] else S[f]["kind"] for f in extra)))
    print("FLAG-60104 blocking rows (no file, no provision, no label or key):", bad)
    bad2 = 0
    if rows60118:
        c2 = collections.Counter(); ex2 = collections.defaultdict(list)
        for l in open(rows60118):
            r = json.loads(l); f = r["act"] + "/" + r["file"] if r.get("file") else None; d = S.get(f)
            if d is None: k = "no_file_in_pass" if f else "row_names_no_file"
            elif "held" in d: k = "held"
            elif any(covers(p[1], r["label"]) and p[0] and (p[2] or p[1] == r["label"]) for p in d["prov"]): k = "carried"
            else: k = "not_carried"
            k = r.get("class_at_corpus_049d739", "?") + ":" + k
            c2[k] += 1
            if len(ex2[k]) < 3: ex2[k].append([r["act"], r["label"], r.get("file"), d and d.get("prov")])
        for k, v in c2.most_common():
            print(" %5d %s %s" % (v, k, json.dumps(ex2[k][:1] if k.endswith(":carried") else ex2[k], ensure_ascii=False)))
        bad2 = sum(v for k, v in c2.items() if k.startswith("inside_range_file:") and not k.endswith(":carried"))
        print("FLAG-60118 range rows not carried:", bad2)
    return 1 if bad or bad2 else 0


if __name__ == "__main__":
    if sys.argv[1] == "sum":
        summarise(sys.argv[2], sys.argv[3])
    else:
        sys.exit(join(*sys.argv[2:5]))
