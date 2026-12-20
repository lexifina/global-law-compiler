"""Decisions held twice: a file in a country repository that is also a decision of a jud court table.

Lebanon (lebanon-law, folder الأحكام/): the State Council, Constitutional Council, Judicial Council and
Civil Cassation folders overlap the held jud tables lb-shura, lb-constitutional, lb-judicial-council and
lb-cassation (their decisions.csv). A repository file is marked duplicate_of the jud decision id when its
front matter (decided, number) equals the jud row (date, case number before "/") and the pair is unique on
both sides within the court; any other case (no match, or a pair held twice on either side) is not marked.
The tree is still built from the repository bytes; the decision row carries ext.duplicate_of and
ext.duplicate_basis, and stats carry duplicate_of, so coverage counts the decision once.
  overlap.py annotate --in ROWS.jsonl.gz --court COURT --jud DECISIONS.csv --out ROWS2.jsonl.gz"""
import argparse, collections, csv, gzip, hashlib, json

JUD = {"lb-repo-state-council": "lb-shura", "lb-repo-constitutional-council": "lb-constitutional",
       "lb-repo-judicial-council": "lb-judicial-council", "lb-repo-civil-cassation": "lb-cassation"}
BASIS = "front matter (decided, number) = jud decisions.csv (date, case_number before /), unique on both sides"


def repo_key(r):
    return ((r.get("decided") or "").strip(), (r.get("number") or "").strip())


def jud_key(j):
    return ((j.get("date") or "").strip(), (j.get("case_number") or "").split("/")[0].strip())


def annotate(rows, jud_rows, jud_court):
    """Set duplicate_of on rows whose key matches exactly one jud row of jud_court and one row here."""
    jk = collections.defaultdict(list)
    for j in jud_rows:
        if j.get("court_id", jud_court) == jud_court:
            jk[jud_key(j)].append(j["decision_id"])
    rk = collections.Counter(repo_key(r) for r in rows)
    n = dict(rows=len(rows), marked=0, ambiguous=0, unmatched=0)
    for r in rows:
        k = repo_key(r)
        r.pop("duplicate_of", None)
        if not all(k) or k not in jk:
            n["unmatched"] += 1
        elif rk[k] == 1 and len(jk[k]) == 1:
            r["duplicate_of"] = jk[k][0]
            n["marked"] += 1
        else:
            n["ambiguous"] += 1
    return n


def mark(out, before, rec):
    """After emit: put the mark on the decision row this record added (ext); return the jud id or None."""
    dup = rec.get("duplicate_of")
    if not dup:
        return None
    for d in out.get("decision", [])[before.get("decision", 0):]:
        ext = d.setdefault("ext", {})
        ext["duplicate_of"] = dup
        ext["duplicate_basis"] = BASIS
    return dup


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["annotate"])
    ap.add_argument("--in", dest="inp", required=True)
    ap.add_argument("--court", required=True, choices=sorted(JUD))
    ap.add_argument("--jud", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    rows = [json.loads(l) for l in gzip.open(a.inp, "rt", encoding="utf-8")]
    js = list(csv.DictReader(open(a.jud, encoding="utf-8")))
    n = annotate([r for r in rows if r.get("court_id") == a.court], js, JUD[a.court])
    n.update(jud_csv=a.jud, jud_csv_sha256=hashlib.sha256(open(a.jud, "rb").read()).hexdigest(),
             jud_court=JUD[a.court])
    # A fixed gzip time keeps the output bytes the same on a rerun.
    with open(a.out, "wb") as raw, gzip.GzipFile(fileobj=raw, mode="wb", mtime=0) as f:
        for r in rows:
            f.write((json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))
    print(json.dumps(n, ensure_ascii=False))


if __name__ == "__main__":
    main()
