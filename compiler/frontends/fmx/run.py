"""Build bundles from the held EU publisher files (Formex 4 zips).
usage: python -m compiler.frontends.fmx.run --out DIR [--meta FILE] [--corpus DIR] [--shard-size N] [--limit N]
Reads the corpus metadata (one JSON row per zip), parses each main XML member of each zip and writes shards
s00, s01, ... of up to --shard-size zips, each a bundle (manifest.json, tables/, blobs/) with stats.jsonl."""
import argparse, ast, json, os, re, socket, subprocess, sys, time, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
sys.path.insert(0, ROOT)
from compiler.ids import keys, CONTRACT_VERSION
from glcv.bundle import Bundle
from glcv.checks import Index, run_all
from compiler.frontends.fmx import adapter
from compiler.frontends.fmx.scan import ScanError

CORPUS = os.environ.get("GLC_EU_CORPUS", "/data/lint/intl/corpora/eu-legislation")

# Source revisions of each component at the merged baseline.
PINS = {"main": "ec74b9d5579d67964abf88bc1ddcb26aea5eecde",
        "glc-verify": "f9daa95a3c6023a430139e9e8b9f4fab9e4c11fa",
        "glc-core-id": "3cc461450a9f9aa1f05f74bb4c2c2304caea2fed",
        "glc-core-store": "9cbbe02804ca43399b90903fc1541a7e58eb71b1"}
KEY_SPEC = CONTRACT_VERSION + "@" + PINS["glc-core-id"]


def _is_fmx(r):
    return r.get("format") == "fmx4.zip" or str(r.get("path", "")).endswith(".fmx4.zip")


def _member_map(v):
    """members_sha256 as a dict: the canonical metadata may hold it as a printed dict (a string)."""
    if isinstance(v, dict):
        return v
    if isinstance(v, str) and v.strip().startswith("{"):
        try:
            d = ast.literal_eval(v)
            return d if isinstance(d, dict) else {}
        except (ValueError, SyntaxError):
            return {}
    return {}


def meta(path):
    """One row per Formex zip. Accepts a flat file (one row per zip) or the canonical corpus metadata
    (one row per instrument, its zips listed under "manifestations"); a nested zip row keeps its own
    fields and gets record_celex = the instrument's celex."""
    with open(path, encoding="utf-8") as f:
        rows = [json.loads(l) for l in f if l.strip()]
    out = []
    for r in rows:
        if _is_fmx(r):
            out.append(r)
        for m in r.get("manifestations") or []:
            if isinstance(m, dict) and _is_fmx(m):
                z = dict(m)
                z.setdefault("record_celex", r.get("celex"))
                out.append(z)
    for z in out:
        if "members_sha256" in z:
            z["members_sha256"] = _member_map(z["members_sha256"])
    return out


def main_members(z):
    """The main XML members of a Formex zip, in archive order: every .xml that is not a document
    description (.doc.xml, .doc.fmx.xml) or a table of contents (.toc.fmx.xml)."""
    out = []
    for m in z.namelist():
        low = m.lower()
        if low.endswith(".xml") and not (low.endswith(".doc.xml") or low.endswith(".doc.fmx.xml")
                                          or low.endswith(".toc.fmx.xml")):
            out.append(m)
    return out


def finish(b):
    ix = Index(b)
    for n in ix.nodes:
        n["content_key"] = keys.content_key(ix.own_words(n))
    def sk(n):
        ch = ix.children.get(n["node_key"], [])
        parts = [(c["kind"], sk(c)) for c in ch]
        unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
        n["subtree_key"] = keys.subtree_key(n["content_key"], n["kind"], parts, not_read=unread)
        return n["subtree_key"]
    sys.setrecursionlimit(20000)
    for t in b.rows("tree"):
        sk(ix.by_key[t["root_key"]])
    return b


def replay(data, text_sha):
    """Byte replay: the text layer built again from the source bytes has the recorded hash."""
    return adapter.sha(adapter.parse(data)[0]) == text_sha


def build(rows, corpus, held, run):
    out, stats = {}, []
    for r in rows:
        p = os.path.join(corpus, os.path.basename(r["path"]))
        t0 = time.time()
        try:
            raw = open(p, "rb").read()
            z = zipfile.ZipFile(p)
        except (OSError, zipfile.BadZipFile) as e:
            stats.append(dict(id=r["celex"], path=r["path"], error="unreadable: " + str(e)[:160])); continue
        zip_ok = adapter.sha(raw) == r.get("sha256")
        ms = main_members(z)
        parts = [m for m in z.namelist() if m not in ms]
        msha = r.get("members_sha256") or {}
        for m in ms:
            data = z.read(m)
            try:
                tid, st = adapter.emit(out, r, data, held, keys, run, m, multi=len(ms) > 1)
            except (ScanError, RecursionError, KeyError, ValueError) as e:
                stats.append(dict(id=r["celex"], member=m, error=repr(e)[:200])); continue
            out["tree"][-1]["ext"]["parts"] = parts
            ok = zip_ok and (m not in msha or msha[m] == adapter.sha(data))
            th = out["text"][-1]["text_sha256"]
            st.update(id=r["celex"], member=m, tree_id=tid, sha_ok=ok, replay_ok=replay(data, th),
                      ms=int(1000 * (time.time() - t0)))
            stats.append(st)
    blobs = out.pop("_blobs", {})
    out.pop("_rend", None)
    b = Bundle(manifest={"key_spec": KEY_SPEC, "releasable": False, "run": run, "parser": adapter.PARSER,
                         "implementation": adapter.IMPL,
                         "inventory": [s["source_sha256"] for s in out.get("source", [])]}, tables=out, blobs=blobs)
    return finish(b), stats


def corpus(works):
    from glcv.accept import Corpus
    c = Corpus()
    c.works.update(works)
    return c


_FULL = re.compile(r"[0-9a-f]{40}")


def commit():
    """The full commit of the code that runs: GLC_COMMIT (an exported tree has no .git), else git HEAD."""
    env = os.environ.get("GLC_COMMIT", "").strip().lower()
    if env:
        if not _FULL.fullmatch(env):
            raise SystemExit("GLC_COMMIT must be a full 40-hex commit, got %r" % env)
        return env
    try:
        out = subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True,
                             text=True, timeout=20).stdout.strip().lower()
    except Exception:
        return None
    return out if _FULL.fullmatch(out) else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--meta", default=os.path.join(CORPUS, "metadata.jsonl"))
    ap.add_argument("--corpus", default=os.path.join(CORPUS, "manifestations"))
    ap.add_argument("--out", required=True)
    ap.add_argument("--run", default="run-p3-eu-dev")
    ap.add_argument("--shard-size", type=int, default=2000)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--only", default="", help="comma-separated celex numbers")
    ap.add_argument("--check", action="store_true", help="run the acceptance checks on each shard")
    a = ap.parse_args()
    rows = meta(a.meta)
    held = {adapter.own_celex(r)[0] for r in rows}
    if a.only:
        want = set(a.only.split(","))
        rows = [r for r in rows if r["celex"] in want]
    rows.sort(key=lambda r: r["path"])
    if a.limit:
        rows = rows[:a.limit]
    cm = commit()
    total = {"zips": 0, "trees": 0, "errors": 0}
    for k in range(0, max(len(rows), 1), a.shard_size):
        part = rows[k:k + a.shard_size]
        if not part:
            break
        t0 = time.time()
        b, stats = build(part, a.corpus, held, a.run)
        d = os.path.join(a.out, "s%02d" % (k // a.shard_size))
        b.manifest.update(branch="glc-p3-eu", commit=cm, pins=PINS, host=socket.gethostname(), threads=1,
                          zips=len(part), trees=sum(1 for s in stats if "error" not in s),
                          errors=sum(1 for s in stats if "error" in s))
        if a.check:
            res, _ = run_all(b, corpus({adapter.work_of(c) for c in held}))
            b.manifest["validator"] = {r["check"]: [r["ok"], r["num"], r["den"]] for r in res}
        b.manifest.update(elapsed_s=round(time.time() - t0, 1), exit_code=0, digest=b.digest())
        b.save(d)
        b.manifest["reload_digest_equal"] = Bundle.load(d).digest() == b.manifest["digest"]
        b.save(d)
        with open(os.path.join(d, "stats.jsonl"), "w", encoding="utf-8") as f:
            for s in stats:
                f.write(json.dumps(s, sort_keys=True) + "\n")
        total["zips"] += len(part)
        total["trees"] += b.manifest["trees"]
        total["errors"] += b.manifest["errors"]
    print(json.dumps(total))


if __name__ == "__main__":
    main()
