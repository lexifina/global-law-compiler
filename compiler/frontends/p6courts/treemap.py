"""Old -> new tree map between two generations of this run's build store (FLAG-70276).

python -m compiler.frontends.p6courts.treemap <store>/<job> <old gen> <new gen> [repo]
writes <store>/<job>/maps/<old>-<new>.jsonl.gz (one row per (court, id): old and new tree_id and shard, status,
changed stats counts, changed build_spec digests) and <old>-<new>.summary.json (pins, totals, reasons).
Status: same_tree | rekeyed_same_shape | rekeyed_shape_changed | old_only | new_only. A tree_id is
keys.tree_id(work, expression, rendition, build_spec digests), so a rekey with the same expression and rendition
comes from the parser digests; old_only / new_only rows carry the other generation's attempt status (held, ...)."""
import collections, gzip, hashlib, io, json, os, subprocess, sys

COUNTS = ("nodes", "provisions", "references", "operative", "reasoning", "facts", "opinions", "judgment_units",
          "official_ids", "refs_legislation", "refs_decision", "stated", "unparsed")


def _shards(gdir):
    return sorted(x for x in os.listdir(gdir) if x.startswith("s") and os.path.isdir(os.path.join(gdir, x)))


def _jsonl(p):
    if not os.path.exists(p):
        return
    with open(p, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                yield json.loads(line)


def load(gdir):
    """(court, id) -> dict(shard, stats, spec); attempts (court, id) -> status/failed; commits."""
    trees, attempts, commits = {}, {}, set()
    for s in _shards(gdir):
        commits.add(json.load(open(os.path.join(gdir, s, "manifest.json")))["commit"])
        spec = {}
        for r in _jsonl(os.path.join(gdir, s, "tables", "tree.jsonl")):
            bs = r.get("build_spec") or {}
            spec[r["tree_id"]] = (json.dumps(bs.get("expression"), sort_keys=True),
                                  json.dumps(r.get("rendition"), sort_keys=True), bs.get("digests") or {})
        for r in _jsonl(os.path.join(gdir, s, "stats.jsonl")):
            trees[(r["court"], r["id"])] = dict(shard=s, stats=r, spec=spec.get(r["tree_id"]))
        for r in _jsonl(os.path.join(gdir, s, "attempts.jsonl")):
            attempts[(r.get("court"), r.get("id"))] = dict(shard=s, status=r.get("status"), failed=r.get("failed"))
    return trees, attempts, commits


def compare(a, b):
    """One map row for a (court, id) present in a and/or b (each a load() tree entry or None)."""
    row = {"old": a and dict(shard=a["shard"], tree_id=a["stats"]["tree_id"]),
           "new": b and dict(shard=b["shard"], tree_id=b["stats"]["tree_id"])}
    if a and b:
        row["changed_counts"] = [k for k in COUNTS if a["stats"].get(k) != b["stats"].get(k)]
        sa, sb = a["spec"], b["spec"]
        if sa and sb:
            row["expression_same"], row["rendition_same"] = sa[0] == sb[0], sa[1] == sb[1]
            row["changed_digests"] = sorted(k for k in set(sa[2]) | set(sb[2]) if sa[2].get(k) != sb[2].get(k))
        if a["stats"]["tree_id"] == b["stats"]["tree_id"]:
            row["status"] = "same_tree"
        else:
            row["status"] = "rekeyed_shape_changed" if row["changed_counts"] else "rekeyed_same_shape"
    else:
        row["status"] = "old_only" if a else "new_only"
    return row


def parser_changes(repo, ca, cb, path="compiler/frontends/p6courts"):
    """Commits that touched the parser between the two pins (the reason for rekeys), from the repository."""
    if not (repo and len(ca) == 1 and len(cb) == 1):
        return None
    r = subprocess.run(["git", "-C", repo, "log", "--format=%h %s", f"{min(ca)}..{min(cb)}", "--", path],
                       capture_output=True, text=True)
    return [x[:240] for x in r.stdout.splitlines()] if r.returncode == 0 else None


def build(job_dir, old, new, repo=None):
    ta, aa, ca = load(os.path.join(job_dir, old))
    tb, ab, cb = load(os.path.join(job_dir, new))
    out = os.path.join(job_dir, "maps"); os.makedirs(out, exist_ok=True)
    name = f"{old}-{new}"
    tot, per, cnt, why, other = (collections.Counter(), collections.defaultdict(collections.Counter),
                                 collections.Counter(), collections.Counter(), collections.Counter())
    tmp = os.path.join(out, name + ".jsonl.gz.tmp")
    # Deterministic gzip (no name, mtime 0): a rerun on the same inputs gives the same bytes.
    with open(tmp, "wb") as raw, gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz, \
            io.TextIOWrapper(gz, encoding="utf-8") as f:
        for k in sorted(set(ta) | set(tb)):
            row = dict(court=k[0], id=k[1], **compare(ta.get(k), tb.get(k)))
            if row["status"] in ("old_only", "new_only"):
                att = (ab if row["status"] == "old_only" else aa).get(k)
                row["other_attempt"] = att
                other[f'{row["status"]}:{att and att["status"]}:{",".join((att or {}).get("failed") or [])}'] += 1
            tot[row["status"]] += 1; per[k[0]][row["status"]] += 1
            for c in row.get("changed_counts", ()):
                cnt[f"{k[0]}:{c}"] += 1
            if "changed_digests" in row:
                why[f'expr_same={row["expression_same"]},rend_same={row["rendition_same"]},digests={"+".join(row["changed_digests"])}'] += 1
            f.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
    path = os.path.join(out, name + ".jsonl.gz"); os.replace(tmp, path)
    summ = dict(map=name + ".jsonl.gz", sha256=hashlib.sha256(open(path, "rb").read()).hexdigest(),
                old=dict(gen=old, commits=sorted(ca)), new=dict(gen=new, commits=sorted(cb)),
                totals=dict(tot), per_court={c: dict(v) for c, v in sorted(per.items())},
                count_changes=dict(sorted(cnt.items())), rekey_reasons=dict(why), one_side=dict(other),
                parser_changes=parser_changes(repo, ca, cb))
    sp = os.path.join(out, name + ".summary.json")
    json.dump(summ, open(sp + ".tmp", "w"), indent=1, sort_keys=True); os.replace(sp + ".tmp", sp)
    return summ


if __name__ == "__main__":
    print(json.dumps(build(*sys.argv[1:5]), sort_keys=True)[:4000])
