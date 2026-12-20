"""Build a Belgian or Swiss bundle at the corpus PIN: one tree per provision file.

Reads the held repository (corpus.JUR[jur]["holding"]; override with the env variable named by
history_env) with git ls-tree / cat-file --batch, computes the provision key and label of each
article file from its act folder README (CH: ch_labels, BE: be_art; BE whole-act texts are
segmented in adapter.emit), emits rows with adapter.emit, adds content and subtree keys and
returns the bundle (glcv.bundle.Bundle). A self-test with the harness is optional (--check);
it is not the acceptance verdict."""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
sys.path.insert(0, os.path.join(ROOT, "compiler", "frontends"))
try:                                       # identity core contract at its pin (idkeys.py)
    from multilang import idkeys as keys
except Exception:                          # core package absent: reference key functions
    from glcv import keys
from glcv.bundle import Bundle
from glcv.checks import Index
from multilang import adapter
from multilang import corpus as C
from multilang import ch_labels as CL
from multilang import be_art as BA

DATA = "/data/lint"


def _commit():
    try:
        return subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True,
                              text=True, timeout=30).stdout.strip() or None
    except Exception:
        return None


def history(jur):
    return C.history(jur, os.path.join(DATA, C.JUR[jur]["holding"]))


def finish(b):
    ix = Index(b)
    for n in ix.nodes:
        n["content_key"] = keys.content_key(ix.own_words(n))

    def sk(n):
        ch = ix.children.get(n["node_key"], [])
        parts = [(c["kind"], c["ord"], sk(c)) for c in ch]
        unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
        if getattr(keys, "CORE", False):
            n["subtree_key"] = keys.subtree_key(n["content_key"], unread, parts, n["kind"])
        else:
            n["subtree_key"] = keys.subtree_key(n["content_key"], unread, parts)
        return n["subtree_key"]
    for t in b.rows("tree"):
        sk(ix.by_key[t["root_key"]])
    return b


def cat(hist, specs):
    """Bytes of each object spec (blob sha or "rev:path"), None when missing."""
    if not specs:
        return []
    inp = "".join(s + "\n" for s in specs).encode()
    raw = subprocess.run(["git", "-C", hist, "cat-file", "--batch"], input=inp,
                         capture_output=True, check=True, timeout=3600).stdout
    i, out = 0, []
    for s in specs:
        nl = raw.index(b"\n", i)
        head = raw[i:nl].split()
        if head[-1] == b"missing":
            out.append(None)
            i = nl + 1
            continue
        n = int(head[2])
        out.append(raw[nl + 1:nl + 1 + n])
        i = nl + 1 + n + 1
    return out


def pin_listing(jur, hist=None, pin=None):
    """(provision files [(blob sha, path)] in path order, {dir: README blob sha})."""
    hist, pin = hist or history(jur), pin or C.JUR[jur]["pin"]
    ls = subprocess.run(["git", "-C", hist, "ls-tree", "-r", pin], capture_output=True,
                        check=True, timeout=1800).stdout.decode("utf-8")
    files, readmes, real = [], {}, []
    for line in ls.splitlines():
        meta, path = line.split("\t", 1)
        m = meta.split()
        if m[1] != "blob":
            continue
        rp, path = path, C.logical_path(jur, path)
        real.append((path, rp))
        if path.endswith("/README.md"):
            readmes[path[:-len("/README.md")]] = m[2]
        elif C.is_provision(jur, path):
            files.append((m[2], path))
    files.sort(key=lambda r: r[1])
    lg = [p for p, _ in real]
    assert len(lg) == len(set(lg)), "two repository paths share one layout-free path"
    C.bind_real(jur, real)
    return files, readmes


def _ch_readme(act, texts):
    """One README text for a Swiss act: the act folder's table plus each language folder's
    table, its links prefixed by the language folder (paths relative to the act folder)."""
    parts = [texts.get(act) or ""]
    for lg in sorted(C.CH_LANG_DIRS):
        t = texts.get(act + "/" + lg)
        if t:
            parts.append(_prefix(t, lg))
    return "\n".join(parts)


def _prefix(text, lg):
    out = []
    for line in text.splitlines():
        m = CL.ROW.match(line)
        if m:
            s, e = m.span("file")
            line = line[:s] + lg + "/" + line[e - len(m["file"]):]
        out.append(line)
    return "\n".join(out)


def labels_for(jur, acts, by_act, readmes_txt, first_lines):
    """{path: label dict for adapter.emit} for the article files of the given acts.
    by_act: {act: [paths of its article files at the PIN]}."""
    lab = {}
    for act in sorted(acts):
        paths = by_act.get(act, [])
        rel = [p[len(act) + 1:] for p in paths]
        if jur == "CH":
            fl = {r: first_lines.get(p, "") for r, p in zip(rel, paths)}
            for r in CL.act_keys(act, rel, _ch_readme(act, readmes_txt), fl):
                d = {"key": r["key"], "label": r["label"], "source": r["label_source"],
                     "from": r["label_source"] or "file_name"}
                for f in ("ambiguous", "identity_pending"):
                    if r.get(f):
                        d[f] = r[f]
                lab[act + "/" + r["file"]] = d
        else:
            for r in BA.act_keys(act, rel, readmes_txt.get(act) or ""):
                lab[act + "/" + r["file"]] = {"key": r["key"], "label": r["label"],
                                              "source": r["source"], "from": r["from"]}
    return lab


def build(jur, paths=None, run="run-p9-dev", hist=None, pin=None, listing=None, parser=None,
          guard=None):
    """Bundle of the trees of `paths` (all provision files at the PIN when None). Labels are
    computed over every article file of each touched act, so a sample gets the same keys as
    the full pass. Returns (bundle, stats)."""
    J = C.JUR[jur]
    hist, pin = hist or history(jur), pin or J["pin"]
    parser = parser or adapter.PARSER
    guard = guard or C.default_guard
    files, readmes = listing or pin_listing(jur, hist, pin)
    sha_of = {p: s for s, p in files}
    paths = sorted(sha_of) if paths is None else sorted(paths)
    rdirs = frozenset(readmes)
    act = {p: C.act_of(jur, p, rdirs) for p in sha_of}
    C.bind_listing(jur, sha_of)
    by_act = {}
    for p in sorted(sha_of):
        if C.kind(jur, p) == "art":
            by_act.setdefault(act[p], []).append(p)
    acts = sorted({act[p] for p in paths if C.kind(jur, p) == "art"})
    rd = []
    for a in acts:
        rd.append(a)
        if jur == "CH":
            rd += [a + "/" + lg for lg in sorted(C.CH_LANG_DIRS)]
    rd = [d for d in rd if d in readmes]
    texts = dict(zip(rd, (b.decode("utf-8") if b is not None else "" for b in cat(hist, [readmes[d] for d in rd]))))
    need = set(paths)
    if jur == "CH":
        for a in acts:
            need.update(by_act.get(a, []))
    need = sorted(need)
    data = dict(zip(need, cat(hist, [sha_of[p] for p in need])))
    first = {}
    if jur == "CH":
        for p in need:
            b = data[p]
            first[p] = b.split(b"\n", 1)[0].decode("utf-8", "replace")
    lab = labels_for(jur, acts, by_act, texts, first)
    out, stats, routed = {}, [], []
    for p in paths:
        route, info = guard(p, data[p])
        if route != "emit":
            routed.append({"path": p, "sha256": adapter.sha(data[p]), "route": route, "info": info})
            continue
        tid, st = adapter.emit(out, jur, p, data[p], keys, run, act[p], label=lab.get(p),
                               commit=pin, parser=parser)
        st["tree_id"] = tid
        stats.append(st)
    out.pop("_seen", None)
    blobs = out.pop("_blobs", {})
    langs = sorted({s["expression"] for s in stats})
    man = {"key_spec": keys.REF_SPEC, "commit": _commit(), "releasable": False, "run": run, "parser": parser,
           "implementation": adapter.IMPL, "unit": jur.lower(), "pin": pin,
           "origin": J["origin"], "holding": J["holding"], "observed_on": J["observed_on"],
           "licence": J["licence"], "expressions": langs,
           "inventory": [s["source_sha256"] for s in out.get("source", [])],
           "routing": sorted(routed, key=lambda r: r["path"]),
           "tax_acts": "not routed to the tax profile in this pilot: no held mapping of %s tax acts "
                       "to the tax effort's trees" % jur}
    return finish(Bundle(manifest=man, tables=out, blobs=blobs)), stats


def summary(b, stats, t0):
    rep = {"trees": len(stats), "rows": {t: len(r) for t, r in sorted(b.tables.items())},
           "blobs": len(b.blobs), "digest": b.digest(), "seconds": round(time.time() - t0, 1)}
    for f in ("state", "lang"):
        d = {}
        for s in stats:
            d[s[f]] = d.get(s[f], 0) + 1
        rep[f] = d
    rep["provisions"] = sum(s["provisions"] for s in stats)
    rep["counted"] = sum(s["counted"] for s in stats)
    rep["suffixes"] = sum(s["suffixes"] for s in stats)
    rep["routed"] = len(b.manifest["routing"])
    return rep


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("jur", choices=sorted(C.JUR))
    ap.add_argument("--out", required=True)
    ap.add_argument("--run", default="run-p9-dev")
    ap.add_argument("--paths", help="file with one repository path per line (default: all)")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    t0 = time.time()
    paths = [l.strip() for l in open(a.paths, encoding="utf-8") if l.strip()] if a.paths else None
    b, stats = build(a.jur, paths, a.run)
    b.save(a.out)
    rep = summary(b, stats, t0)
    if a.check:
        from glcv.checks import run_all
        res = run_all(Bundle.load(a.out))
        res = res[0] if isinstance(res, tuple) else res
        rep["self_test"] = {r["check"]: [r["num"], r["den"], bool(r["ok"])] for r in res}
        rep["self_test_bad"] = {r["check"]: [str(x)[:160] for x in (r["examples"] or [])[:3]]
                                for r in res if not r["ok"]}
        rep["reload_digest_equal"] = Bundle.load(a.out).digest() == rep["digest"]
    print(json.dumps(rep, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
