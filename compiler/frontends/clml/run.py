"""Build bundles from the held UK publisher files.
usage: python -m compiler.frontends.clml.run --ids FILE --out DIR [--shard N] [--run RUN]
Reads the corpus manifest, parses each listed file, writes one bundle per shard of ids and a stats file."""
import argparse, csv, gzip, json, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
sys.path.insert(0, ROOT)
try:
    from compiler.ids import keys          # identity core, pinned in compiler/ids/PINNED (tools/fetch_core_id.sh)
    from compiler.ids import CONTRACT_VERSION
except ImportError as e:                   # not merged yet: fetch the pinned copy first
    raise SystemExit("compiler/ids missing: run tools/fetch_core_id.sh (%s)" % e)
from glcv.bundle import Bundle
from glcv.checks import Index
from compiler.frontends.clml import adapter
from compiler.frontends.clml.scan import ScanError

# a read-only copy elsewhere may be named by GLC_UK_CORPUS / GLC_UK_INDEX (same files, same output)
CORPUS = os.environ.get("GLC_UK_CORPUS", "/data/lint/nat2/corpora/united-kingdom-uk-publisher-originals-law")
INDEX = os.environ.get("GLC_UK_INDEX", "/data/lint/nat2/index/gb-uk-publisher-originals")
HOLDING = "https://huggingface.co/datasets/othertales/uklegislation/tree/ccc935303d0b971aa7a52cb1e96142cc792725ab"
# The commit of the holding that holds the files (corpus.json "carrier"): table 31, acquisition.commit
COMMIT = HOLDING.rsplit("/", 1)[1]
# When the held copy was taken (observed_on of version rows): the modification time of the frozen manifest
# (sha256 449098c1... in FROZEN.json). A constant, so a staged copy with another mtime builds the same rows.
OBSERVED = "2026-12-14T17:28:53Z"


def _pin():
    try:
        with open(os.path.join(ROOT, "compiler", "ids", "PINNED")) as f:
            return f.read().split()[0]
    except OSError:
        return "unpinned"


KEY_SPEC = CONTRACT_VERSION + "@" + _pin()


def manifest(path=CORPUS + "/data/manifest.tsv"):
    with open(path, encoding="utf-8", newline="") as f:
        return {r["id"]: r for r in csv.DictReader(f, delimiter="\t")}


NUMBERED = {"art", "reg", "par", "sec", "rule"}
UNIT_NAME = {"pre": "preamble", "text": "whole text", "ann": "annex", "sch": "schedule"}


def index_acts():
    """Per act of the legacy index: its stated unit count (levels.parquet) and a crosswalk read from its
    unit rows (provisions.parquet): numbered units (art/reg/par/sec/rule; a repeat '~N' of the same unit
    is a continuation piece, counted once) against the other units (preamble, whole text, annex, schedule)."""
    import pyarrow.parquet as pq
    def act(a):
        return a[len("history/"):] if a.startswith("history/") else a
    out = {}
    for r in pq.read_table(INDEX + "/levels.parquet", columns=["act_id", "provisions"]).to_pylist():
        out[act(r["act_id"])] = {"legacy": r["provisions"], "numbered": set(), "other": {}, "repeats": 0}
    t = pq.read_table(INDEX + "/provisions.parquet", columns=["act_id", "path"])
    for a_, p in zip(t["act_id"].to_pylist(), t["path"].to_pylist()):
        d = out.setdefault(act(a_), {"legacy": None, "numbered": set(), "other": {}, "repeats": 0})
        step = p[-1] if p else ""
        w = step.split(":")[0]
        if w in NUMBERED:
            base = step.split("~")[0]
            if base in d["numbered"]:
                d["repeats"] += 1
            d["numbered"].add(base)
        else:
            d["other"][w] = d["other"].get(w, 0) + 1
    return out


def index_row(act, d, prov, art=0, desig=None):
    """index_act row: provisions = the numbered units; the basis difference is explained only when the
    tree holds at least that many provisions, so a real shortfall stays unexplained and is reported."""
    if d is None:
        return dict(act=act, instrument_id=adapter.work_of(act), provisions=None,
                    explanation="act not in the legacy index")
    n = len(d["numbered"])
    row = dict(act=act, instrument_id=adapter.work_of(act), provisions=n, legacy_units=d["legacy"],
               crosswalk={"numbered": n, "repeats": d["repeats"], **{UNIT_NAME.get(k, k): v for k, v in d["other"].items()}})
    if art:
        row["crosswalk"]["article_cross_headings"] = art
    diff = (d["legacy"] or 0) - n
    # a treaty or protocol scheduled to the instrument keeps its own "Article N" numbering as cross-headings
    # (Pblock); the legacy index numbers them as articles, the publisher's count holds only P1 provisions
    if (diff or prov < n) and prov + art >= n:
        parts = ["%d %s" % (v, UNIT_NAME.get(k, k)) for k, v in sorted(d["other"].items())]
        if d["repeats"]:
            parts.append("%d repeated pieces of a numbered unit" % d["repeats"])
        row["explanation"] = ("legacy index counts %s units: %d numbered and %s, which the tree holds as "
                              "preamble, annex or provision text, not as provisions" % (d["legacy"], n, ", ".join(parts)))
        if prov < n:
            row["explanation"] += ("; %d of the numbered units are articles of a scheduled treaty or protocol, which "
                                   "the file marks as %d \"Article N\" cross-headings (divisions), not as P1 "
                                   "provisions" % (n - prov, art))
    elif prov < n and desig is not None:
        # each numbered unit beyond the P1 provisions is named by the file construct whose text begins with
        # that designation (a schedule's "Article 11" reference note, a quoted article, a list entry); a unit
        # the file shows nowhere leaves the shortfall unexplained
        basis = adapter.unit_basis(d["numbered"], desig)
        other = {u: c for u, c in basis.items() if c != "P1"}
        row["crosswalk"]["unit_basis"] = other
        if all(other.values()) and sum(1 for c in basis.values() if c == "P1") <= prov:
            row["explanation"] = ("legacy index counts %d numbered units; %d are P1 provisions of the file and %d "
                                  "are designations in other constructs, not provisions: %s" % (
                                      n, n - len(other), len(other),
                                      "; ".join("%s = %s" % (u, c) for u, c in sorted(other.items()))[:1500]))
    return row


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


def built_at():
    """The full commit of this checkout when the adapter sources are clean there, else "uncommitted"
    (a store built from changed sources names no commit)."""
    import subprocess
    try:
        head = subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True, text=True,
                              check=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", ROOT, "status", "--porcelain", "--", "compiler/frontends/clml",
                                "schema"], capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "uncommitted"
    return "uncommitted" if dirty else head


def build(ids, man, idx, run):
    out, stats = {}, []
    held = set(man)
    for i in ids:
        r = man[i]
        p = os.path.join(CORPUS, r["xml"])
        with gzip.open(p, "rb") as f:
            data = f.read()
        rec = dict(id=i, version=r["version"], original_url=r["original_url"], holding=HOLDING,
                   path=r["xml"], retrieved_at=None, commit=COMMIT, observed_on=OBSERVED)
        t0 = time.time()
        try:
            tid, st = adapter.emit(out, rec, data, held, keys, run)
        except (ScanError, RecursionError) as e:
            stats.append(dict(id=i, error=str(e)[:200])); continue
        st.update(id=i, tree_id=tid, sha_ok=(adapter.sha(data) == r["sha256"]), ms=int(1000 * (time.time() - t0)))
        desig = st.pop("_designations", None)
        stats.append(st)
        out.setdefault("index_act", []).append(index_row(i, idx.get(i), st["provisions"], st.get("article_divisions", 0),
                                                         desig))
    blobs = out.pop("_blobs", {})
    b = Bundle(manifest={"key_spec": KEY_SPEC, "releasable": False, "run": run, "parser": adapter.PARSER, "implementation": adapter.IMPL,
                         "commit": built_at(),
                         "inventory": [s["source_sha256"] for s in out.get("source", [])]}, tables=out, blobs=blobs)
    finish(b)
    # FLAG-70135: each table verifiable on its own: sha256 of its rows in canonical form, sorted
    b.manifest["table_sha256"] = table_digests(b.tables)
    return b, stats


def table_digests(tables):
    import hashlib
    from glcv.bundle import canon
    return {t: hashlib.sha256("".join(l + "\n" for l in sorted(canon(r) for r in rows)).encode()).hexdigest()
            for t, rows in tables.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--run", default="run-p1-uk-dev")
    a = ap.parse_args()
    ids = [l.strip() for l in open(a.ids) if l.strip()]
    man, idx = manifest(), index_acts()
    b, stats = build(ids, man, idx, a.run)
    b.save(a.out)
    with open(os.path.join(a.out, "stats.jsonl"), "w") as f:
        for s in stats:
            f.write(json.dumps(s, sort_keys=True) + "\n")
    print(len(ids), "files", sum(1 for s in stats if "error" in s), "errors")


if __name__ == "__main__":
    main()
