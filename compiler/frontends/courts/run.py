"""Build one shard bundle of court decisions.
usage: python -m compiler.frontends.courts.run --court C --out DIR [--limit N | --rows A:B] [--run RUN] [--corpora DIR]
Rows are the court's decisions.csv rows sorted by decision_id; --rows takes a slice, --limit a spaced sample.
Writes manifest.json, tables/, blobs/ and stats.jsonl (one line per attempted row)."""
import argparse, hashlib, json, os, platform, subprocess, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
sys.path.insert(0, ROOT)
from glcv.bundle import Bundle
from glcv.checks import Index, run_all, replay_tree
from compiler.frontends.courts import adapter, inventory, ident, holdings
from compiler.frontends.courts.ident import K
from compiler.frontends.common import acquisition_time


def finish(b):
    ix = Index(b)
    for n in ix.nodes:
        n["content_key"] = K.content_key(ix.own_words(n))
    def sk(n):
        ch = ix.children.get(n["node_key"], [])
        parts = [(c["kind"], sk(c)) for c in sorted(ch, key=lambda c: c["ord"])]
        unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
        n["subtree_key"] = K.subtree_key(n["content_key"], n["kind"], parts, not_read=bool(unread))
        return n["subtree_key"]
    sys.setrecursionlimit(20000)
    for t in b.rows("tree"):
        sk(ix.by_key[t["root_key"]])
    return b


def commit():
    try:
        return subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True, text=True,
                              timeout=20).stdout.strip() or None
    except Exception:
        return None


def file_sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""):
            h.update(ch)
    return h.hexdigest()


def select(rows, limit=None, sl=None):
    rs = sorted(rows, key=lambda r: r.get("decision_id") or "")
    if sl:
        a, b = sl.split(":")
        return rs[int(a or 0):int(b) if b else None]
    if limit:
        return inventory.spaced(rs, limit)
    return rs


DEDUP = {"source": ("source_sha256",), "acquisition": ("acquisition_id",), "text": ("text_sha256", "acquisition")}


def not_emitted(court, rows, stats):
    """B1.3, nothing lost silently: every attempted row that has no tree, listed in the shard manifest with its
    reason, and for a row with no revision the source record it carries and what the corpus root records
    (common/acquisition_time: a corpus.json crawl instant, if any). Counts per reason first."""
    src = {(r.get("decision_id") or "").strip(): (r.get("source") or "").strip()[:200] for r in rows}
    acq = acquisition_time.acquisition(os.path.join(inventory.ROOT, court))
    out = []
    for s in stats:
        if "error" not in s:
            continue
        d = dict(id=s["id"], reason=s["error"])
        if s["error"].startswith("no revision"):
            d.update(source_record=src.get(s["id"], ""), corpus_root_retrieval=acq["retrieved_at"],
                     corpus_root_basis=acq["retrieved_at_basis"] or "no corpus.json crawl instant")
        out.append(d)
    by = {}
    for d in out:
        k = d["reason"].split(":")[0]
        by[k] = by.get(k, 0) + 1
    return dict(rows=len(out), by_reason=dict(sorted(by.items())), list=out)


def tree_verdicts(b):
    """Validator and byte replay verdicts of a one-tree bundle: (failed checks with first example, replay)."""
    res, ix = run_all(b)
    failed = {r["check"]: str(r["examples"][:1])[:200] for r in res if not r["ok"]}
    rep = None
    for tid, t in ix.trees.items():
        root = ix.by_key.get(t.get("root_key"))
        if root is None:
            rep = "no root"; break
        rebuilt, gaps = replay_tree(ix, root)
        nr = [tuple(r["span"]) for r in b.rows("notread") if r.get("span")]
        ok = all((ix.text_bytes(x) or b"").strip() == v.strip() for x, v in rebuilt.items())
        ung = [g for g in gaps if not any(a == g[0] and s <= g[1] and g[2] <= e for a, s, e in nr)]
        rep = "ok" if ok and not ung else ("differs" if not ok else "unclassified interval x%d" % len(ung))
    return len(res), failed, rep


def build(court, rows, run, minter=None, ambiguous=None, table=None):
    minter = minter or ident.Minter()
    ambiguous = inventory.ambiguous_ids(rows) if ambiguous is None else ambiguous
    tables, blobs, stats = {}, {}, []
    have = {t: set() for t in DEDUP}
    held = dict(attempted=0, resolved=0, unresolved=0, read_error=0, parse_error=0, no_revision=0, emitted=0)
    ids = set()
    for row in rows:
        held["attempted"] += 1
        did = (row.get("decision_id") or "").strip()
        if did in ids:                     # R3: one decision row per decision id, never counted twice
            held["repeated_id"] = held.get("repeated_id", 0) + 1   # key present only when a repeat occurs
            stats.append(dict(id=did, error="repeated decision_id in the court table")); continue
        ids.add(did)
        p = inventory.resolve(court, row)
        if p is None:
            held["unresolved"] += 1
            stats.append(dict(id=did, error="no held file for row")); continue
        held["resolved"] += 1
        rel = os.path.relpath(p, inventory.ROOT)
        try:
            with open(p, "rb") as f:
                data = f.read()
        except OSError as e:
            held["read_error"] += 1
            stats.append(dict(id=did, error="read: " + str(e)[:150])); continue
        t0 = time.time()
        out = {}
        try:
            tid, st = adapter.emit(out, court, row, rel, data, minter, run, ambiguous=ambiguous)
        except K.IdentityError as e:
            if getattr(e, "code", None) == "bad_revision":
                held["no_revision"] += 1
                stats.append(dict(id=did, error="no revision: " + adapter.GAP)); continue
            held["parse_error"] += 1
            stats.append(dict(id=did, error="IdentityError: " + str(e)[:150])); continue
        except (UnicodeDecodeError, ValueError, RecursionError, KeyError, IndexError) as e:
            held["parse_error"] += 1
            stats.append(dict(id=did, error=type(e).__name__ + ": " + str(e)[:150])); continue
        ms = int(1000 * (time.time() - t0))
        bl = out.pop("_blobs", {}); out.pop("_seen", None)
        one = finish(Bundle(manifest={"key_spec": ident.KEY_SPEC}, tables=out, blobs=bl))
        nchk, failed, rep = tree_verdicts(one)
        held["emitted"] += 1
        gap = any(a.get("retrieval_gap") for a in out.get("acquisition", []))
        st.update(id=did, tree_id=tid, ms=ms, retrieval_gap=gap, source_sha256=adapter.sha(data), checks=nchk,
                  checks_failed=failed, failed_checks=sorted(failed), validator_ok=not failed, replay=rep, sha_ok=(rep == "ok"))
        stats.append(st)
        for t, rs in out.items():
            k = DEDUP.get(t)
            for r in rs:
                if k:
                    kv = tuple(r[f] for f in k)
                    if kv in have[t]:
                        continue
                    have[t].add(kv)
                tables.setdefault(t, []).append(r)
        blobs.update(bl)
    # FLAG-60113: decision citations checked against the held decisions (this shard proves; the court table names)
    hc = holdings.apply(court, tables, blobs, holdings.table_ids(rows, ambiguous) if table is None else table)
    ne = not_emitted(court, rows, stats)
    b = Bundle(manifest={"key_spec": ident.KEY_SPEC, "core_pin": ident.CORE_PIN, "holdings": hc, "releasable": False, "run": run, "parser": adapter.PARSER,
                         "implementation": adapter.IMPL, "court": court, "not_emitted": ne,
                         "inventory": [s["source_sha256"] for s in tables.get("source", [])]}, tables=tables, blobs=blobs)
    return b, stats, held


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--court", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--corpora")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--rows")
    ap.add_argument("--run", default="run-f-courts-dev")
    ap.add_argument("--shard")
    ap.add_argument("--registry", help="registry file of minted work/expression keys (publication needs it)")
    ap.add_argument("--held-only", action="store_true", help="dev samples: keep only rows whose file is staged")
    a = ap.parse_args()
    if a.corpora:
        inventory.ROOT = a.corpora
    if inventory.excluded(a.court):
        sys.exit("court %s is excluded (sealed)" % a.court)
    csvp = os.path.join(inventory.ROOT, a.court, "decisions.csv")
    _, rows = inventory.table(a.court)
    if a.held_only:
        rows = [r for r in rows if inventory.resolve(a.court, r)]
    sel = select(rows, a.limit, a.rows)
    sel_name = a.rows or ("spaced:%d" % a.limit if a.limit else "all")
    m = write_shard(a.court, len(rows), sel, a.out, a.run, a.shard, file_sha(csvp), sel_name,
                    ident.Minter(a.registry) if a.registry else None, inventory.ambiguous_ids(rows),
                    holdings.table_ids(rows, inventory.ambiguous_ids(rows)))
    print(a.court, json.dumps(m["held"]), json.dumps(m["trees"]), "bundle_ok", m["bundle_ok"],
          "failed:", [k for k, v in m["verdicts"].items() if not v["ok"]])



# FLAG-70211 / FLAG-70268: the numeric t/n/b rows of this bundle are parser-local drafts. Promotion emits
# core-derived rows or binds every local key to the canonical one in a pinned, complete, reversible sidecar;
# unbound rows are quarantined. Paragraph keys of earlier generations are retired, never released.
KEY_STATUS = {"t": "draft_parser_local", "n": "draft_parser_local", "b": "draft_parser_local",
              "promotion": "core_derived_or_pinned_sidecar", "unbound": "quarantine",
              "earlier_generation_paragraph_keys": "retired_not_addressable"}

def write_shard(court, n_rows, sel, out, run, shard, csv_sha, selection, minter=None, ambiguous=None, table=None):
    """Build the trees of the selected rows and write one shard bundle (manifest, tables, blobs, stats.jsonl)."""
    t0 = time.time()
    b, stats, held = build(court, sel, run, minter, ambiguous, table)
    res, _ = run_all(b)
    verdicts = {r["check"]: dict(ok=r["ok"], num=r["num"], den=r["den"], first=str(r["examples"][:1])[:300]) for r in res}
    em = [s for s in stats if "error" not in s]
    b.manifest.update(
        shard=shard, host=platform.node(), threads=1, commit=commit(), python=platform.python_version(),
        input={"decisions_csv_sha256": csv_sha, "rows_in_table": n_rows, "selection": selection,
               "corpora": "jud/corpora/" + court},
        held=held, verdicts=verdicts, bundle_ok=all(r["ok"] for r in res),
        key_status=KEY_STATUS,
        trees=dict(emitted=len(em), validator_ok=sum(1 for s in em if s["validator_ok"]),
                   replay_ok=sum(1 for s in em if s["replay"] == "ok"), replay_den=len(em),
                   retrieval_gap=sum(1 for s in em if s.get("retrieval_gap")),
                   validator_ok_but_gap=sum(1 for s in em if set(s["checks_failed"]) <= {"C01_acquisition"}
                                            and s.get("retrieval_gap")),
                   provisions=sum(s.get("provisions") or 0 for s in em), nodes=sum(s.get("nodes") or 0 for s in em),
                   held_form={k: sum(1 for s in em if s.get("held_form") == k)
                              for k in ("full_text", "summary", "metadata_only")}),
        elapsed_s=round(time.time() - t0, 1), exit_code=0)
    b.save(out)
    with open(os.path.join(out, "stats.jsonl"), "w") as f:
        for s in stats:
            f.write(json.dumps(s, sort_keys=True, ensure_ascii=False) + "\n")
    return b.manifest

if __name__ == "__main__":
    main()
