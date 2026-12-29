"""Build bundles from the held UN treaty PDFs.
usage: python -m compiler.frontends.un_pdf.run --ids FILE --out DIR [--run RUN] [--workers N]
       python -m compiler.frontends.un_pdf.run --freeze FROZEN.json      (write the frozen input list)
Input: the metadata rows of the UN treaty corpus whose corpus_path is a PDF, frozen by the metadata hash.
Writes one bundle (manifest.json, tables/, blobs/) and stats.jsonl (one line per id) to DIR."""
from types import MappingProxyType
import argparse, hashlib, json, os, re, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
sys.path.insert(0, ROOT)
from glcv import keys                      # reference key functions (profile glc-s1-ref-v1) until compiler/ids lands
from glcv.bundle import Bundle
from glcv.checks import Index
from compiler.frontends.un_pdf import adapter
from compiler.frontends.un_pdf import extract as X

META = os.path.join(adapter.READ_ROOT, "metadata.jsonl")


class _Inventory(dict):
    """Rows with a separate witness for each original row. Not a publisher release."""
    __slots__ = ('file', 'size', 'digest', 'originals')

    def __init__(self, path, raw, records, originals):
        super().__init__(records)
        object.__setattr__(self, 'file', os.path.basename(path))
        object.__setattr__(self, 'size', len(raw))
        object.__setattr__(self, 'digest', hashlib.sha256(raw).hexdigest())
        object.__setattr__(self, 'originals', MappingProxyType(dict(originals)))

    def __setattr__(self, key, value):
        raise AttributeError('read-only inventory evidence')

    def __delattr__(self, key):
        raise AttributeError('read-only inventory evidence')


def inventory_object(pairs):
    """Reject ambiguous fields, including those in nested source locators."""
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError('duplicate key in inventory object')
    return obj


def receipt(man, i, data):
    """Check membership before either build path emits rows (even for unreadable files).

    A plain collection of rows has no backing evidence. For a held inventory,
    a missing row, changed locator, changed member or substituted file is a
    build error. This does not establish a release or a retrieval instant.
    """
    if not isinstance(man, _Inventory):
        return None
    row = man.get(i)
    h = adapter.sha(data)
    if not row or i not in man.originals or row.get('id') != i or row.get('sha256') != h:
        raise ValueError(f'inventory member or digest mismatch: {i}')
    original = json.loads(man.originals[i])
    if row != dict(original, path=original['corpus_path']):
        raise ValueError(f'inventory row mismatch: {i}')
    return dict(file=man.file, bytes=man.size, sha256=man.digest, id=i,
                path=original['corpus_path'], source_sha256=h)


def rows(meta=META):
    """id -> metadata row, for the rows whose corpus_path is a PDF; plus the metadata file's sha256."""
    raw = open(meta, "rb").read()
    records, originals = {}, {}
    paths = set()
    for ln in raw.splitlines():
        if not ln.strip():
            continue
        r = json.loads(ln, object_pairs_hook=inventory_object)
        p = r.get("corpus_path") or ""
        if p.endswith(".pdf"):
            if not r.get('id') or r['id'] in records:
                raise ValueError('missing or duplicate PDF id in inventory')
            if p in paths or any(part in ('', '.', '..') for part in p.split('/')):
                raise ValueError('duplicate or invalid PDF path in inventory')
            if not re.fullmatch(r'[0-9a-f]{64}', r.get('sha256') or ''):
                raise ValueError('missing or invalid PDF digest in inventory')
            paths.add(p)
            originals[r['id']] = ln
            r["path"] = p
            records[r["id"]] = r
    out = _Inventory(meta, raw, records, originals)
    return out, out.digest


def check_inventory(fz, man):
    """The complete sorted membership must match the independently read PDF rows."""
    if not isinstance(man, _Inventory):
        return
    expected = [[i, man[i]['path'], man[i]['sha256']] for i in sorted(man)]
    if (fz.get('metadata_sha256') != man.digest or fz.get('rows') != len(man)
            or fz.get('ids') != expected):
        raise ValueError('frozen list and inventory differ')


def finish(b):
    ix = Index(b)
    for n in ix.nodes:
        n["content_key"] = keys.content_key(ix.own_words(n))
    def sk(n):
        ch = ix.children.get(n["node_key"], [])
        parts = [(c["kind"], c["ord"], sk(c)) for c in ch]
        unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
        n["subtree_key"] = keys.subtree_key(n["content_key"], unread, parts)
        return n["subtree_key"]
    sys.setrecursionlimit(20000)
    for t in b.rows("tree"):
        sk(ix.by_key[t["root_key"]])
    return b


def _extract(args):
    i, path = args
    t0 = time.time()
    try:
        return i, X.extract(os.path.join(adapter.READ_ROOT, path)), None, time.time() - t0
    except X.ExtractError as e:
        return i, None, str(e)[:200], time.time() - t0


def build(ids, man, run, workers=1):
    out, stats = {}, []
    todo = [(i, man[i]["path"]) for i in ids
            if os.path.getsize(os.path.join(adapter.READ_ROOT, man[i]["path"])) <= adapter.TOO_LARGE]
    if workers > 1:
        from multiprocessing import Pool
        with Pool(workers) as p:
            got = {i: (ex, err, dt) for i, ex, err, dt in p.imap_unordered(_extract, todo, chunksize=1)}
    else:
        got = {i: (ex, err, dt) for i, ex, err, dt in map(_extract, todo)}
    for i in ids:
        r = man[i]
        with open(os.path.join(adapter.READ_ROOT, r["path"]), "rb") as f:
            data = f.read()
        receipt(man, i, data)
        ex, err, dt = got.get(i, (None, None, 0.0))
        t0 = time.time()
        try:
            tid, st = adapter.emit(out, r, data, keys, run, ex=ex, err=err)
        except RecursionError as e:
            stats.append(dict(id=i, error=str(e)[:200])); continue
        st.update(id=i, tree_id=tid, sha_ok=(adapter.sha(data) == r.get("sha256")),
                  ms=int(1000 * (time.time() - t0 + dt)))
        if r.get("text_sha256"):
            st["stream_ok"] = st.get("stream_sha256") == r["text_sha256"]
        stats.append(st)
    blobs = out.pop("_blobs", {})
    b = Bundle(manifest={"key_spec": keys.REF_SPEC, "releasable": False, "run": run, "parser": adapter.PARSER,
                         "implementation": adapter.IMPL, "extractor": X.EXTRACTOR,
                         "inventory": [s["source_sha256"] for s in out.get("source", [])]}, tables=out, blobs=blobs)
    return finish(b), stats


REPLAY = ("C03_replay", "C01_replay_source")


def verdicts(b):
    """(validator, replay) verdicts of the bundle checks, counted apart: name lists of failed checks kept."""
    from glcv import checks
    res, _ = checks.run_all(b)
    v = {"pass": 0, "fail": 0, "failed": []}
    r = {"pass": 0, "fail": 0, "failed": []}
    for x in res:
        d = r if x["check"] in REPLAY else v
        d["pass" if x["ok"] else "fail"] += 1
        if not x["ok"]:
            d["failed"].append(x["check"])
    return v, r


def full_commit(given, head):
    """the parser's full 40-hex commit: an explicit full GLC_COMMIT, else the checkout HEAD when it
    extends an abbreviated GLC_COMMIT (or none was given); never an abbreviation."""
    full = lambda c: bool(c) and len(c) == 40 and not set(c.lower()) - set("0123456789abcdef")
    if full(given):
        return given.lower()
    if full(head) and (not given or head.lower().startswith(given.lower())):
        return head.lower()
    return None


def run_record(code, elapsed, threads, errors, n):
    """exit code, elapsed seconds, host, threads, commit and pins of this run."""
    import platform, subprocess
    try:
        commit = subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True,
                                timeout=20).stdout.decode().strip() or None
        dirty = bool(subprocess.run(["git", "-C", ROOT, "status", "--porcelain", "--", "compiler"],
                                    capture_output=True, timeout=20, check=True).stdout.strip())
    except Exception:
        commit, dirty = None, None
    given = os.environ.get("GLC_COMMIT")
    return {"exit_code": code, "elapsed_s": round(elapsed, 2), "host": platform.node(), "threads": threads,
            "commit": full_commit(given, commit), "worktree_dirty": dirty, "files": n,
            "errors": errors, "pins": {"python": platform.python_version(), "pdftotext": X.EXTRACTOR,
                                       "parser": adapter.PARSER, "implementation": adapter.IMPL,
                                       "key_spec": keys.REF_SPEC}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids")
    ap.add_argument("--out")
    ap.add_argument("--run", default="run-p8-un-dev")
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--freeze")
    a = ap.parse_args()
    man, msha = rows()
    if a.freeze:
        ids = sorted(man)
        json.dump({"metadata": META, "metadata_sha256": msha, "rows": len(ids),
                   "ids": [[i, man[i]["path"], man[i].get("sha256")] for i in ids]},
                  open(a.freeze, "w"), indent=0)
        print(len(ids), "rows frozen; metadata", msha[:16]); return
    ids = [l.strip() for l in open(a.ids) if l.strip()]
    t0 = time.time()
    b, stats = build(ids, man, a.run, a.workers)
    b.manifest["metadata_sha256"] = msha
    errors = sum(1 for s in stats if "error" in s)
    val, rep = verdicts(b)
    code = 0 if (errors == 0 and val["fail"] == 0 and rep["fail"] == 0) else 1
    b.manifest["validator_verdict"] = val    # every bundle check except the hash replay
    b.manifest["replay_verdict"] = rep       # C03_replay and C01_replay_source: spans re-read from the blobs
    b.manifest["run_record"] = run_record(code, time.time() - t0, a.workers, errors, len(ids))
    b.save(a.out)
    with open(os.path.join(a.out, "stats.jsonl"), "w") as f:
        for s in stats:
            f.write(json.dumps(s, sort_keys=True) + "\n")
    print(len(ids), "files", errors, "errors; validator", val["pass"], "/", val["pass"] + val["fail"],
          "replay", rep["pass"], "/", rep["pass"] + rep["fail"], "exit", code)
    sys.exit(code)


if __name__ == "__main__":
    main()
