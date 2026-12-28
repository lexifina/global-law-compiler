"""Build Polish bundles at the commit: one tree per provision file.

Reads files of the held repository (git ls-tree / cat-file --batch over
/data/lint/corpora/poland-law, locally or through --remote "ssh lint-server"), routes each file
through the ownership guard, emits rows with adapter.emit, adds content and subtree keys,
saves the bundle and (with --check) runs the harness as a self-test (not the acceptance
verdict). Shards of up to --shard files are written as <out>/sNN."""
from __future__ import annotations

import argparse
import json
import os
import shlex
import shutil
import socket
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
sys.path.insert(0, os.path.join(ROOT, "compiler", "frontends"))
if os.environ.get("GLC_PL_KEYS", "core") == "core":    # identity core contract (pinned, untracked copy)
    from pl_prov import idkeys as keys
else:                                                  # reference profile glc-s1-ref-v1
    from glcv import keys
from glcv.bundle import Bundle
from glcv.checks import Index
from pl_prov import adapter, ownership

REPO = "/data/lint/corpora/poland-law"
EXPRESSION = "x:pl:corpus:" + adapter.PIN[:12]


def finish(b, k=None):
    """Content and subtree keys; k is the key module that emitted the trees (default: the run module)."""
    k = k or keys
    ix = Index(b)
    for n in ix.nodes:
        n["content_key"] = k.content_key(ix.own_words(n))

    def sk(n):
        ch = ix.children.get(n["node_key"], [])
        parts = [(c["kind"], c["ord"], sk(c)) for c in ch]
        unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
        if getattr(k, "CORE", False):
            n["subtree_key"] = k.subtree_key(n["content_key"], unread, parts, n["kind"])
        else:
            n["subtree_key"] = k.subtree_key(n["content_key"], unread, parts)
        return n["subtree_key"]
    for t in b.rows("tree"):
        sk(ix.by_key[t["root_key"]])
    return b


def _git(remote, args, inp=None, timeout=1800):
    cmd = ["git", "-C", REPO] + args
    if remote:
        cmd = shlex.split(remote) + [" ".join(shlex.quote(c) for c in cmd)]
    return subprocess.run(cmd, input=inp, capture_output=True, check=True, timeout=timeout).stdout


def listing(remote=None, pin=adapter.PIN):
    """[(blob, path)] of every provision file and README.md at the commit, path order."""
    raw = _git(remote, ["ls-tree", "-r", "-z", pin], timeout=900)
    rows = []
    for ent in raw.split(b"\0"):
        if not ent:
            continue
        meta, path = ent.decode("utf-8").split("\t", 1)
        m = meta.split()
        if m[1] == "blob" and (adapter.is_provision(path) or path.endswith("/README.md")):
            rows.append((m[2], path))
    rows.sort(key=lambda r: r[1])
    return rows


def cat(blobs, remote=None):
    inp = "".join(s + "\n" for s in blobs).encode()
    raw = _git(remote, ["cat-file", "--batch"], inp=inp)
    i, out = 0, []
    for s in blobs:
        nl = raw.index(b"\n", i)
        hs, typ, n = raw[i:nl].split()
        assert hs.decode() == s and typ == b"blob"
        n = int(n)
        out.append(raw[nl + 1:nl + 1 + n])
        i = nl + 1 + n + 1
    return out


def build(files, run, readmes=None, commit=adapter.PIN, expression=EXPRESSION, guard=None, withhold=()):
    """files: [(path, bytes, blob)]; readmes: act folder -> README.md bytes. guard(path, bytes)
    -> (route, info) runs before parsing; only route "emit" reaches adapter.emit. The other
    files are listed in the manifest (routing: path, sha256, route, info), never parsed."""
    guard = guard or ownership.default_guard
    readmes = readmes or {}
    infos = {}
    out, stats, routed = {}, [], []
    for path, data, blob in files:
        route, ginfo = guard(path, data)
        if route != "emit":
            assert route in ("profile", "quarantine", "held"), route
            routed.append({"path": path, "sha256": adapter.sha(data), "route": route, "info": ginfo})
            continue
        act = adapter.act_of(path)
        if act not in infos:
            infos[act] = adapter.readme_info(readmes.get(act))
        tid, st = adapter.emit(out, path, data, keys, run, expression, info=infos[act], commit=commit,
                               blob=blob)
        if path in withhold:
            for n in out["node"][-st["nodes"]:]:
                if n["kind"] == "provision" and n["tree_id"] == tid:
                    n["ext"]["identity_pending"] = "address_collision"
        stats.append(st)
    out.pop("_seen", None)
    blobs = out.pop("_blobs", {})
    man = {"key_spec": keys.REF_SPEC, "releasable": False, "run": run, "parser": adapter.PARSER,
           "implementation": adapter.IMPL, "pin": commit, "expression": expression,
           "input": {"holding": adapter.HOLDING, "repository": REPO, "commit": commit,
                     "readmes": len(readmes)},
           "inventory": [s["source_sha256"] for s in out.get("source", [])],
           "routing": sorted(routed, key=lambda r: r["path"]),
           "ownership": {"map_sha256": getattr(guard, "map_sha256", None),
                         "signed_off_by": getattr(guard, "signed_off_by", None),
                         "note": "P7 map v3 rows for Poland are unmatched; unmatched is not cleared"}}
    return finish(Bundle(manifest=man, tables=out, blobs=blobs)), stats


def per_tree_replay(b):
    """tree_id -> (ok, applicable) by checks.replay_tree on the saved bundle."""
    from glcv.checks import Index as Ix, replay_tree, sha as _sha, bare
    ix = Ix(b)
    res = {}
    for tid, t in ix.trees.items():
        root = ix.by_key.get(t.get("root_key"))
        if root is None:
            res[tid] = False
            continue
        rebuilt, gaps = replay_tree(ix, root)
        ok = not gaps
        for txt, b_ in rebuilt.items():
            data = ix.text_bytes(txt) or b""
            ok = ok and data.strip() == b_.strip() and _sha(data) == bare(txt)
        res[tid] = ok
    return res


def head_commit():
    try:
        return subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True,
                              text=True, timeout=30).stdout.strip()
    except Exception:
        return None


def dirty():
    r = subprocess.run(["git", "-C", ROOT, "status", "--porcelain", "--", "compiler"],
                       capture_output=True, text=True, timeout=30).stdout
    return bool(r.strip())


def select(rows, a):
    """Provision files to parse: every --every-th from --offset, or the --paths list; --limit."""
    prov = [r for r in rows if adapter.is_provision(r[1])]
    if a.paths:
        want = {l.strip() for l in open(a.paths, encoding="utf-8") if l.strip()}
        prov = [r for r in prov if r[1] in want]
    prov = prov[a.offset::a.every]
    return prov[:a.limit] if a.limit else prov


def act_chunks(sel, size):
    """Shards of up to size files cut at act boundaries (provision-key collisions are found
    within a shard, so an act is never split unless it alone has more than size files)."""
    chunks, cur, i = [], [], 0
    while i < len(sel):
        act = adapter.act_of(sel[i][1])
        j = i
        while j < len(sel) and adapter.act_of(sel[j][1]) == act:
            j += 1
        grp = sel[i:j]
        if cur and len(cur) + len(grp) > size:
            chunks.append(cur)
            cur = []
        while len(grp) > size:
            chunks.append(grp[:size])
            grp = grp[size:]
        cur += grp
        i = j
    if cur:
        chunks.append(cur)
    return chunks


def by_act(rows):
    """{act: its (blob, path) rows}, in the order of rows."""
    out = {}
    for r in rows:
        out.setdefault(adapter.act_of(r[1]), []).append(r)
    return out


def run_shard(name, chunk, readme_rows, a, whole_acts):
    """whole_acts: by_act() of every selected file, not only this shard's."""
    t0 = time.time()
    here = by_act(chunk)
    acts = sorted(here)
    rb = [(readme_rows[x], x) for x in acts if x in readme_rows]
    data = cat([s for s, _ in chunk] + [s for s, _ in rb], a.remote)
    files = [(p, d, s) for (s, p), d in zip(chunk, data[:len(chunk)])]
    readmes = {x: d for (_, x), d in zip(rb, data[len(chunk):])}
    withhold = set()
    for act in acts:     # an act split over shards: find its key collisions over the whole act
        whole = whole_acts.get(act, [])
        if len(whole) > len(here[act]):
            wb = cat([s for s, _ in whole], a.remote)
            pb, _ = build([(p, d, s) for (s, p), d in zip(whole, wb)], a.run, readmes)
            files_of = {n["tree_id"]: n["ext"]["file"] for n in pb.rows("node") if n["kind"] == "instrument"}
            withhold |= {files_of[n["tree_id"]] for n in pb.rows("node")
                         if n["kind"] == "provision" and n["ext"].get("identity_pending") == "address_collision"}
    b, stats = build(files, a.run, readmes, withhold=withhold)
    dest = os.path.join(a.out, name)
    tmp = dest + ".tmp"
    if os.path.exists(tmp):          # left by a failed shard; Bundle.save never removes files
        shutil.rmtree(tmp)
    b.save(tmp)
    from glcv.checks import run_all
    lb = Bundle.load(tmp)
    res, _ = run_all(lb)
    rp = per_tree_replay(lb)
    man = dict(b.manifest)
    man.update({"shard": name, "files": len(chunk), "trees": len(stats),
                "held": len(b.manifest["routing"]), "withheld_cross_shard": sorted(withhold), "host": socket.gethostname(), "threads": 1,
                "nice": os.nice(0), "commit": head_commit(), "worktree_dirty": dirty(),
                "digest": b.digest(), "reload_digest_equal": lb.digest() == b.digest(),
                "validator": {r["check"]: {"num": r["num"], "den": r["den"], "ok": bool(r["ok"])} for r in res},
                "validator_bad": {r["check"]: [str(x)[:200] for x in (r["examples"] or [])[:3]]
                                  for r in res if not r["ok"]},
                "replay": {"applicable": len(rp), "ok": sum(rp.values())},
                "elapsed_s": round(time.time() - t0, 1)})
    ok = all(r["ok"] for r in res) and man["reload_digest_equal"] and all(rp.values())
    kept = os.path.exists(dest)      # built by an earlier run: never replaced, so it must hold the same rows
    if kept and Bundle.load(dest).digest() != b.digest():
        print("%s holds another build; the new one is left in %s" % (dest, tmp), file=sys.stderr)
        ok = False
    man["exit_code"] = 0 if ok else 1
    with open(os.path.join(tmp, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(man, f, sort_keys=True, indent=1)
    with open(os.path.join(tmp, "stats.jsonl"), "w", encoding="utf-8") as f:
        for s in stats:
            f.write(json.dumps({"id": s["path"], "nodes": s["nodes"], "provisions": s["provisions"],
                                "stated": s["stated"], "sha_ok": s["sha_ok"], "unparsed": s["unparsed"],
                                "references": 0, "effects": s["effects"], "state": s["state"],
                                "kind": s["kind"], "replay_ok": rp.get(s["tree_id"]),
                                "tree_id": s["tree_id"]}, sort_keys=True) + "\n")
    if ok and kept:
        shutil.rmtree(tmp)
    elif ok:
        os.replace(tmp, dest)
    return ok, man, dest if ok else tmp


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, help="local folder; shards written as <out>/sNN")
    ap.add_argument("--run", default="run-p4-pl-dev")
    ap.add_argument("--remote", default=None, help='e.g. "ssh lint-server" to read the corpus there')
    ap.add_argument("--every", type=int, default=1)
    ap.add_argument("--offset", type=int, default=0)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--paths")
    ap.add_argument("--shard", type=int, default=2000)
    ap.add_argument("--first-shard", type=int, default=0)
    ap.add_argument("--shards", type=int, default=0, help="number of shards to build (0: all)")
    ap.add_argument("--publish", default=None, help='e.g. "lint-server:/data/lint/ast-store/glc-p4-pl/gen1"')
    a = ap.parse_args()
    rows = listing(a.remote)
    readme_rows = {adapter.act_of(p): s for s, p in rows if p.endswith("/README.md") and p.count("/") == 3}
    sel = select(rows, a)
    chunks, whole_acts = act_chunks(sel, a.shard), by_act(sel)
    idx = range(a.first_shard, len(chunks) if not a.shards else min(len(chunks), a.first_shard + a.shards))
    allok = True
    for k in idx:
        name = "s%02d" % k
        ok, man, path = run_shard(name, chunks[k], readme_rows, a, whole_acts)
        allok &= ok
        rep = {"shard": name, "ok": ok, "files": man["files"], "trees": man["trees"], "held": man["held"],
               "bad": man["validator_bad"], "replay": man["replay"], "elapsed_s": man["elapsed_s"]}
        print(json.dumps(rep, ensure_ascii=False)[:1500], flush=True)
        if ok and a.publish:
            host, dpath = a.publish.split(":", 1)
            subprocess.run(["ssh", host, "mkdir -p " + shlex.quote(dpath)], check=True, timeout=120)
            subprocess.run(["rsync", "-a", path + "/", "%s:%s/%s.tmp/" % (host, dpath, name)], check=True,
                           timeout=3600)
            subprocess.run(["ssh", host, "test ! -e {d}/{n} && mv {d}/{n}.tmp {d}/{n}".format(
                d=shlex.quote(dpath), n=name)], check=True, timeout=120)
            subprocess.run(["rm", "-rf", path], check=True, timeout=600)
    sys.exit(0 if allok else 1)


if __name__ == "__main__":
    main()
