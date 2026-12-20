"""Japan (P5) gen1 build: one tree per text file of the held japan-law tip tree, in shards of
at most 2,000 files (path order), each written as sNN/{manifest.json,tables/,blobs/,stats.jsonl}.

  python -m jp_git.run_bundle scope --corpus DIR --out SCOPE      # FILES.tsv.gz, GOLD.tsv.gz, SCOPE.json
  python -m jp_git.run_bundle build --scope SCOPE --shards a-b --workers n
  python -m jp_git.run_bundle history --meta jp-history-meta.tsv.gz --out SCOPE/history

Routes (kept apart from emitted stats): emit, profile (tax act: the tax effort's trees are the
profile, not parsed again), held (README listing = gold, order.txt listing, repository root
files), error. Every file gets one stats line; per-tree replay and validator verdicts are
computed on the file's own bundle; shard checks on the shard bundle.
"""
from __future__ import annotations
import argparse
import gzip
import hashlib
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor

COMP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(COMP, "tests"))
from glcv import keys, checks          # noqa: E402
from glcv.bundle import Bundle         # noqa: E402
from . import adapter                  # noqa: E402
from . import versions as V            # noqa: E402

SHARD = 2000
HELD_PATH = "/data/lint/corpora/japan-law"      # held copy (lint server); files read from a pinned mirror
PIN = {"glcv": "c2e0eeb", "ids": "8a53f00", "store": "2ce28a5", "main": "08fa35c", "scripts": "57860d4",
       "corpus": V.PIN, "history": V.HISTORY_HEAD}
TAX_LAWS = frozenset((   # law IDs whose trees are held elsewhere
    "211AC0000000070", "325AC0000000073", "325AC0000000226", "325CO0000000245", "328AC0000000006",
    "329AC0000000115", "332AC0000000026", "332AC0000000055", "336CO0000000405", "340AC0000000033",
    "340AC0000000034", "342AC0000000035", "346AC0000000073", "359AC0000000072", "363AC0000000108",
    "413CO0000000248", "423AC0000000117", "502CO0000000246"))
TAX_PROFILE = "tax/jp (format taxast/1)"
_URL = re.compile(r"/law/([0-9A-Za-z_]+)")
_ROW = re.compile(r"^\|\s*(?P<label>[^|]*?)\s*\|\s*\[(?P<f>[^\]]+)\]\((?P<href>[^)]+)\)\s*\|")
REPLAY = ("C01_replay_source", "C03_replay")


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def readme(path: str):
    """(law_id, {file relative to the law folder: gold label}) from a law folder's README.md."""
    with open(path, encoding="utf-8") as f:
        return readme_text(f.read())


def readme_text(text: str):
    """readme() on the text of a README.md (the table header row 規定 is not a listing)."""
    ls = text.split("\n")
    m = _URL.search(ls[2]) if len(ls) > 2 else None
    gold = {}
    for l in ls:
        r = _ROW.match(l)
        if r and r.group("label") != "規定":
            gold[r.group("href")] = r.group("label")
    return (m.group(1) if m else None), gold


def stated_of(rel: str, gold):
    """Provisions the source states for one file: 1 for an article file (art-*.md) its act README
    lists (a range file art-N-to-M.md is the publisher's one row for a run of deleted articles);
    None for every other file (supplementary provisions, annexes, title, contents, enacting words,
    main text, preamble, or an unlisted file): the source states no count, it is not zero."""
    return 1 if gold is not None and adapter.file_role(rel) == "art" else None


def stated_basis_of(rel: str, gold):
    if stated_of(rel, gold) is None:
        return None
    return "readme_row_range" if "-to-" in rel.rsplit("/", 1)[-1] else "readme_row"


def route_of(rel: str, laws: dict):
    """(route, reason, law folder) of one corpus file by its path alone."""
    parts = rel.split("/")
    name = parts[-1]
    if len(parts) == 1:
        return "held", "repository_root_file", None
    if name == "README.md":
        return "held", "gold_listing", adapter.law_of(rel)
    if name == "order.txt":
        return "held", "listing", adapter.law_of(rel)
    law = adapter.law_of(rel)
    if law not in laws:
        return "held", "no_law_listing", law
    if laws[law] in TAX_LAWS:
        return "profile", "tax_act", law
    return "emit", None, law


def scope(corpus: str, out: str) -> dict:
    """FILES.tsv.gz (shard, path, bytes, sha256, route, reason, law_id, gold label) in path order."""
    os.makedirs(out, exist_ok=True)
    rels = []
    for root, dirs, fs in os.walk(corpus):
        dirs[:] = sorted(d for d in dirs if d != ".git")
        rels += [os.path.relpath(os.path.join(root, f), corpus) for f in fs]
    rels.sort()
    laws, golds = {}, {}
    for r in rels:
        if r.endswith("/README.md"):
            lid, g = readme(os.path.join(corpus, r))
            folder = r[:-len("/README.md")]
            if lid:
                laws[folder] = lid
            golds[folder] = g
    rows = []
    for i, r in enumerate(rels):
        route, why, law = route_of(r, laws)
        rest = r[len(law) + 1:] if law and r.startswith(law + "/") else None
        gold = golds.get(law, {}).get(rest) if rest else None
        with open(os.path.join(corpus, r), "rb") as f:
            data = f.read()
        rows.append((i // SHARD, r, len(data), sha(data), route, why or "", laws.get(law) or "", gold or ""))
    body = "".join("\t".join(str(x) for x in row) + "\n" for row in rows).encode()
    head = b"shard\tpath\tbytes\tsha256\troute\treason\tlaw_id\tgold\n"
    with open(os.path.join(out, "FILES.tsv.gz.part"), "wb") as f:
        f.write(gzip.compress(head + body, mtime=0))
    os.replace(os.path.join(out, "FILES.tsv.gz.part"), os.path.join(out, "FILES.tsv.gz"))
    routes = {}
    for row in rows:
        routes[row[4]] = routes.get(row[4], 0) + 1
    doc = {"corpus": corpus, "held_copy": HELD_PATH, "pin": V.PIN, "files": len(rows),
           "shards": (len(rows) + SHARD - 1) // SHARD, "routes": routes, "laws": len(laws),
           "files_sha256": sha(head + body), "tax_laws": sorted(TAX_LAWS), "tax_profile": TAX_PROFILE}
    with open(os.path.join(out, "SCOPE.json.part"), "w") as f:
        json.dump(doc, f, indent=1, sort_keys=True)
    os.replace(os.path.join(out, "SCOPE.json.part"), os.path.join(out, "SCOPE.json"))
    return doc


def files_of(scope_dir: str, shard: int):
    with gzip.open(os.path.join(scope_dir, "FILES.tsv.gz"), "rt", encoding="utf-8") as f:
        f.readline()
        for l in f:
            v = l.rstrip("\n").split("\t")
            if int(v[0]) == shard:
                yield dict(path=v[1], bytes=int(v[2]), sha256=v[3], route=v[4], reason=v[5] or None,
                           law_id=v[6] or None, gold=v[7] or None)


def finish(b, K=None):
    """content_key and subtree_key of every node from its own words (glcv Index.own_words); with
    K (compiler.ids.keys) the identity contract's keys: subtree_key(c, kind, [(kind, b)], not_read)."""
    ix = checks.Index(b)
    for n in ix.nodes:
        n["content_key"] = (keys if K is None else K).content_key(ix.own_words(n))

    def sk(n):
        unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
        if K is not None:
            parts = [(c["kind"], sk(c)) for c in ix.children.get(n["node_key"], [])]
            n["subtree_key"] = K.subtree_key(n["content_key"], n["kind"], parts, not_read=unread)
            return n["subtree_key"]
        parts = [(c["kind"], c["ord"], sk(c)) for c in ix.children.get(n["node_key"], [])]
        n["subtree_key"] = keys.subtree_key(n["content_key"], unread, parts)
        return n["subtree_key"]
    for t in b.rows("tree"):
        sk(ix.by_key[t["root_key"]])
    return b


def verify_one(one: dict, run: str) -> dict:
    """Per-tree verdicts on the file's own bundle: byte replay and validator, kept apart.
    Missing is a failure, denominator 0 is unknown, red prevails."""
    b = Bundle(manifest={"key_spec": keys.REF_SPEC, "releasable": False, "run": run},
               tables={k: v for k, v in one.items() if not k.startswith("_")}, blobs=one.get("_blobs", {}))
    finish(b)
    res, _ = checks.run_all(b)
    by = {r["check"]: r for r in res}
    need = ["C01_replay_source", "C03_replay"]
    red = [c for c in REPLAY if c in by and not by[c]["ok"]]
    missing = [c for c in need if c not in by]
    zero = [c for c in need if c in by and by[c]["den"] == 0]
    replay = "fail" if (red or missing) else ("unknown" if zero else "pass")
    other = [r for r in res if r["check"] not in REPLAY]
    vf = [r["check"] for r in other if not r["ok"]]
    validator = "fail" if vf else ("pass" if any(r["den"] > 0 for r in other) else "unknown")
    return dict(replay=replay, validator=validator, failed_checks=red + vf, missing_checks=missing,
                zero_denominator=zero, denominators={r["check"]: [r["num"], r["den"]] for r in res})


def merge(out: dict, one: dict) -> None:
    seen = out.setdefault("_seen", {"source": set(), "text": set(), "acquisition": set()})
    for t, rows in one.items():
        if t.startswith("_"):
            continue
        k = {"source": "source_sha256", "text": "text_sha256", "acquisition": "acquisition_id"}.get(t)
        for r in rows:
            if k and k in r:
                if r[k] in seen[t]:
                    continue
                seen[t].add(r[k])
            out.setdefault(t, []).append(r)
    out.setdefault("_blobs", {}).update(one.get("_blobs", {}))


EXPRESSION = "x:jp:tip:" + V.PIN[:12]   # the consolidated text of the held tip tree
STAT_KEYS = ("role", "label", "origin", "role_label")


def stats_of(root_rows: list) -> dict:
    kinds = {}
    for r in root_rows:
        kinds[r["kind"]] = kinds.get(r["kind"], 0) + 1
    return dict(nodes=len(root_rows), provisions=kinds.get("provision", 0), unparsed=kinds.get("unparsed", 0),
                references=0)


def git_commit() -> str:
    """Commit of the code that runs: GLC_COMMIT when the code runs from a copy of a pushed
    commit (checked by file hash before the run), else the clone's HEAD."""
    if os.environ.get("GLC_COMMIT"):
        return os.environ["GLC_COMMIT"]
    try:
        return subprocess.run(["git", "-C", COMP, "rev-parse", "HEAD"], capture_output=True, text=True,
                              timeout=20).stdout.strip() or "unknown"
    except (OSError, subprocess.SubprocessError):
        return "unknown"


def build_shard(scope_dir: str, shard: int, run: str, threads: int = 1, dest_root: str | None = None):
    dest_root = dest_root or scope_dir
    dest = os.path.join(dest_root, "s%02d" % shard)
    if os.path.exists(os.path.join(dest, "stats.jsonl")):
        return shard, "skipped"
    doc = json.load(open(os.path.join(scope_dir, "SCOPE.json")))
    corpus = doc["corpus"]
    out, stats, t_all = {}, [], time.time()
    pk = {}
    for e in files_of(scope_dir, shard):
        p = e["path"]
        s = dict(id=p, route=e["route"], law_id=e["law_id"], stated=stated_of(p, e["gold"]),
                 stated_basis=stated_basis_of(p, e["gold"]), gold=e["gold"], validator="unknown", replay="unknown", errors=[])
        if e["route"] != "emit":
            s["reason"] = e["reason"]
            if e["route"] == "profile":
                s["profile"] = TAX_PROFILE
            stats.append(s)
            continue
        t0 = time.time()
        try:
            with open(os.path.join(corpus, p), "rb") as f:
                data = f.read()
            if sha(data) != e["sha256"]:
                raise ValueError("file changed since scope")
            one = {"_seen": {"source": set(), "text": set(), "pk": pk}}
            tid, info = adapter.emit(one, p, data, keys, run, EXPRESSION, e["law_id"])
            one.pop("_seen")
            tv = verify_one(one, run)
        except (Exception, RecursionError) as x:   # noqa: BLE001 - every failure is kept in stats
            s.update(route="error", errors=[repr(x)[:200]])
            stats.append(s)
            continue
        with open(os.path.join(corpus, p), "rb") as f:
            again = sha(f.read())
        st = stats_of(one.get("node", []))
        merge(out, one)
        s.update(tree_id=tid, sha_ok=(again == e["sha256"]), ms=int(1000 * (time.time() - t0)),
                 heading_full=info.get("heading_full"), **{k: info.get(k) for k in STAT_KEYS}, **tv, **st)
        stats.append(s)
    blobs = out.pop("_blobs", {})
    out.pop("_seen", None)
    em = [x for x in stats if x["route"] == "emit"]
    b = Bundle(manifest={"key_spec": keys.REF_SPEC, "releasable": False, "run": run, "parser": adapter.PARSER,
                         "implementation": adapter.IMPL, "shard": shard, "expression": EXPRESSION,
                         "licences_recorded": all(a.get("licence") for a in out.get("acquisition", [])),
                         "inventory": [x["source_sha256"] for x in out.get("source", [])]},
               tables=out, blobs=blobs)
    if em:
        finish(b)
    res = checks.run_all(b)[0] if em else []
    reasons = {}
    for x in em:
        for c in x.get("failed_checks", []):
            reasons[c] = reasons.get(c, 0) + 1
    cnt = lambda key, vals: {v: sum(1 for x in em if x.get(key) == v) for v in vals}
    b.manifest.update(
        validator_shard=[dict(check=r["check"], ok=r["ok"], num=r["num"], den=r["den"],
                              examples=[str(z)[:160] for z in (r["examples"] or [])[:3]]) for r in res],
        verdicts={"files": len(stats),
                  "routes": {k: sum(1 for x in stats if x["route"] == k)
                             for k in ("emit", "profile", "quarantine", "held", "error")},
                  "held_reasons": {r: sum(1 for x in stats if x.get("reason") == r and x["route"] == "held")
                                   for r in sorted({x.get("reason") for x in stats if x["route"] == "held"})},
                  "validator_tree": cnt("validator", ("pass", "fail", "unknown")),
                  "replay_tree": cnt("replay", ("pass", "fail", "unknown")),
                  "failure_reasons": reasons,
                  "errors": [x["id"] + ": " + x["errors"][0] for x in stats if x["route"] == "error"][:20],
                  "sha_ok": {str(v).lower(): sum(1 for x in em if x.get("sha_ok") is v) for v in (True, False)},
                  "validator_shard_ok": (all(r["ok"] for r in res) if res else "unknown")},
        exit="unknown_until_process_ends", elapsed_s=round(time.time() - t_all, 1), host=socket.gethostname(),
        threads=threads, commit=git_commit(), pins=PIN,
        input={"files_sha256": doc["files_sha256"], "corpus_pin": V.PIN, "held_copy": HELD_PATH})
    part = dest + ".part"
    if os.path.exists(part):
        shutil.rmtree(part)
    b.save(part)
    bad = [n for n in os.listdir(os.path.join(part, "blobs"))
           if sha(open(os.path.join(part, "blobs", n), "rb").read()) != n]
    if bad:
        for x in em:
            x["sha_ok"] = False
        b.manifest["verdicts"]["sha_ok"] = {"true": 0, "false": len(em)}
        with open(os.path.join(part, "manifest.json"), "w") as f:
            json.dump(b.manifest, f, sort_keys=True, indent=1)
    with open(os.path.join(part, "stats.jsonl"), "w") as f:
        for x in stats:
            f.write(json.dumps(x, sort_keys=True, ensure_ascii=False) + "\n")
    os.replace(part, dest)
    return shard, "%d files %d emitted %.0fs" % (len(stats), len(em), time.time() - t_all)


def stamp_exit(dest_root: str, shard: int, code: int) -> None:
    p = os.path.join(dest_root, "s%02d" % shard, "manifest.json")
    if not os.path.exists(p):
        return
    m = json.load(open(p))
    if m.get("exit") == "unknown_until_process_ends":
        m["exit"] = code
        with open(p + ".part", "w") as f:
            json.dump(m, f, indent=1, sort_keys=True)
        os.replace(p + ".part", p)


def history(meta: str, out: str) -> dict:
    """Version records from the commit history (versions.build) and their reconciliation."""
    os.makedirs(out, exist_ok=True)
    commits = V.read_meta(meta)
    T = V.build(commits)
    rec = V.reconcile(commits, T)
    for t, rows in T.items():
        data = "".join(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n" for r in rows).encode()
        with open(os.path.join(out, t + ".jsonl.gz.part"), "wb") as f:
            f.write(gzip.compress(data, mtime=0))
        os.replace(os.path.join(out, t + ".jsonl.gz.part"), os.path.join(out, t + ".jsonl.gz"))
    with open(meta, "rb") as f:
        rec["meta_sha256"] = sha(f.read())
    rec.update(history_head=V.HISTORY_HEAD, pin=V.PIN, commit=git_commit())
    with open(os.path.join(out, "RECONCILE.json"), "w") as f:
        json.dump(rec, f, indent=1, sort_keys=True)
    return rec


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s1 = sub.add_parser("scope")
    s1.add_argument("--corpus", required=True)
    s1.add_argument("--out", required=True)
    s2 = sub.add_parser("build")
    s2.add_argument("--scope", required=True)
    s2.add_argument("--dest")
    s2.add_argument("--shards", required=True, help="a-b inclusive")
    s2.add_argument("--workers", type=int, default=1)
    s2.add_argument("--run", default="jp-gen1")
    s3 = sub.add_parser("history")
    s3.add_argument("--meta", required=True)
    s3.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "scope":
        d = scope(a.corpus, a.out)
        print(json.dumps({k: d[k] for k in ("files", "shards", "routes", "laws")}))
        return 0
    if a.cmd == "history":
        r = history(a.meta, a.out)
        print(json.dumps({k: r[k] for k in ("commits", "sources", "corrections_separate", "quarantine")}))
        return 0
    dest = a.dest or a.scope
    os.makedirs(dest, exist_ok=True)
    lo, hi = (int(x) for x in a.shards.split("-"))
    t0, rc = time.time(), 0
    log = open(os.path.join(dest, "RUNS.jsonl"), "a")
    with ProcessPoolExecutor(max_workers=a.workers) as ex:
        futs = {sh: ex.submit(build_shard, a.scope, sh, a.run, a.workers, dest) for sh in range(lo, hi + 1)}
        for sh, fu in futs.items():
            try:
                _, msg = fu.result()
                stamp_exit(dest, sh, 0)
            except Exception as x:                  # noqa: BLE001 - the shard stays unwritten (no stats)
                msg, rc = "failed: " + repr(x)[:200], 1
            print("s%02d" % sh, msg, flush=True)
            log.write(json.dumps(dict(shard=sh, msg=msg, host=socket.gethostname(), workers=a.workers,
                                      t=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))) + "\n")
            log.flush()
    log.write(json.dumps(dict(shards="%d-%d" % (lo, hi), exit=rc, elapsed_s=round(time.time() - t0, 1),
                              commit=git_commit(), host=socket.gethostname())) + "\n")
    log.close()
    return rc


if __name__ == "__main__":
    sys.exit(main())
