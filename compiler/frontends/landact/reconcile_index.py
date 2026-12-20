"""Index reconciliation for landing-per-act shards: index rows and tree nodes as grounded byte spans.

  python -m compiler.frontends.landact.reconcile_index --gen <gen dir> --shard N [--out file.json]

Uses the common contract frontends.common.index_match (reconcile, Anchor) unchanged. Both sides are reduced to
the same comparison range, whole lines of the ORIGINAL file bytes (half-open):
  index row  lines line_start..line_end (1-based, inclusive; the engine reads open(..., 'utf-8').splitlines()),
  tree node  the lines holding its segment [start, stop) of the as-received text,
each trimmed of blank lines at both ends, then mapped to the original bytes of those lines (line i of the
as-received text is line i of the original: CR LF / CR become LF and NFC never adds or removes a line break).
A file is UNAVAILABLE (reported with its reason, never matched) when either reading of its lines cannot be
grounded: invalid UTF-8, a line break the engine splits on but the tree does not (U+000B, U+000C, U+001C to
U+001E, U+0085, U+2028, U+2029), an index row without line numbers or outside the file, or line counts that
disagree. Nothing is inferred from counts. Kinds: index path ['pre'] preamble, an annex step (adapter.ANNEX)
annex, a 'cont' step unclassified (reported, not compared), else provision; nodes of kind provision, preamble
and annex are compared, other kinds (instrument, division, heading, note, furniture) are not boundaries.
Staged runs: GLC_LANDACT_STAGE prefixes the index path (as in run.py); the sources are the shard's own blobs."""
from __future__ import annotations

import argparse
import bisect
import json
import os
import re
import sys
from collections import Counter, defaultdict

from ..common.index_match import Anchor, reconcile

ANNEX = {"ann", "sch", "app", "anl", "anx", "annex", "schedule", "anhang", "anexo", "bijlage"}  # = adapter.ANNEX
ENGINE_ONLY_BREAKS = re.compile("[\u000b\u000c\u001c\u001d\u001e\u0085\u2028\u2029]")
BREAK = re.compile(rb"\r\n|\r|\n")
NODE_KINDS = ("provision", "preamble", "annex")


def row_kind(path):
    if not path:
        return "provision"
    if path[-1] == "cont":
        return None
    if path[0] == "pre":
        return "preamble"
    if path[0].split(":", 1)[0].lower() in ANNEX:
        return "annex"
    return "provision"


class Lines:
    """Line geometry of one file: original byte spans of each line, and line starts in the as-received text."""

    def __init__(self, data: bytes, text: bytes):
        self.reason = None
        try:
            s = data.decode("utf-8")
        except UnicodeDecodeError:
            self.reason = "invalid utf-8"
            return
        if ENGINE_ONLY_BREAKS.search(s):
            self.reason = "line break read by the index only (U+%04X)" % ord(ENGINE_ONLY_BREAKS.search(s).group())
            return
        self.orig, p = [], 0                      # (start, end) of each line's content, without its break
        for m in BREAK.finditer(data):
            self.orig.append((p, m.start()))
            p = m.end()
        self.orig.append((p, len(data)))
        tl = text.split(b"\n")
        if len(tl) != len(self.orig):
            self.reason = "line counts differ (%d original, %d as received)" % (len(self.orig), len(tl))
            return
        self.blank = [not t.strip() for t in tl]
        self.tstart, q = [], 0
        for t in tl:
            self.tstart.append(q)
            q += len(t) + 1

    def span(self, a: int, b: int):
        """Original bytes of lines [a, b) (0-based) without blank lines at either end; None if all blank."""
        while a < b and self.blank[a]:
            a += 1
        while b > a and self.blank[b - 1]:
            b -= 1
        return (self.orig[a][0], self.orig[b - 1][1]) if a < b else None

    def node_lines(self, s0: int, e0: int):
        return bisect.bisect_right(self.tstart, s0) - 1, bisect.bisect_right(self.tstart, e0 - 1)


def read_jsonl(p):
    with open(p, encoding="utf-8") as f:
        return [json.loads(x) for x in f if x.strip()]


def index_rows(index_dir, files):
    """{file: [row]} for the named files, from <index>/provisions.parquet (columns only)."""
    import pyarrow.parquet as pq
    import pyarrow.compute as pc
    import pyarrow as pa
    t = pq.read_table(os.environ.get("GLC_LANDACT_STAGE", "") + os.path.join(index_dir, "provisions.parquet"),
                      columns=["prov_id", "file", "path", "line_start", "line_end"])
    t = t.filter(pc.is_in(t.column("file"), value_set=pa.array(sorted(files))))
    out = defaultdict(list)
    for r in t.to_pylist():
        out[r["file"]].append(r)
    return out


def file_anchors(src: bytes, text: bytes, rows, nodes, source: str):
    """(index anchors, node anchors, notes) for one file, or raise ValueError(reason) when unavailable."""
    L = Lines(src, text)
    if L.reason:
        raise ValueError(L.reason)
    n_lines = len(L.orig)
    ia, na, notes = [], [], Counter()
    for r in rows:
        k = row_kind(r["path"])
        if k is None:
            notes["index_cont_rows_not_compared"] += 1
            continue
        a, b = r["line_start"], r["line_end"]
        if not isinstance(a, int) or not isinstance(b, int) or not 1 <= a <= b <= n_lines:
            raise ValueError("index row %s has no grounded line range (%r, %r)" % (r["prov_id"], a, b))
        sp = L.span(a - 1, b)
        if sp is None:
            notes["index_rows_blank"] += 1
            continue
        ia.append(Anchor(r["prov_id"], source, sp[0], sp[1], k))
    for n in nodes:
        if n["kind"] not in NODE_KINDS:
            continue
        segs = [g for g in (n.get("segments") or []) if g[1] < g[2]]
        if not segs or len({g[0] for g in segs}) != 1:
            # no grounded range, or pieces in more than one blob: no single original-byte range to compare
            notes["nodes_without_one_span"] += 1
            continue
        # a provision printed with its caption carries several pieces (lead_in, closing) in one blob:
        # compare the hull of its pieces, which is the provision's own range
        a, b = L.node_lines(min(g[1] for g in segs), max(g[2] for g in segs))
        sp = L.span(a, b)
        if sp is None:
            notes["nodes_blank"] += 1
            continue
        if ((n.get("ext") or {}).get("path") or [""])[0] == "expl":
            # explanatory commentary under the explanatory division: not a boundary kind of the contract, and the
            # index holds no body rows for it; counted, never compared
            notes["explanation_nodes_not_compared"] += 1
            continue
        na.append(Anchor(n["node_key"], source, sp[0], sp[1], n["kind"]))
    return ia, na, notes


def boundary_pairs(c):
    """Diagnostic only, never a match: (class, missing row, extra node) for unmatched pairs of one kind that
    share one boundary, i.e. the same provision cut at a different stop or start."""
    ms = {(a.start, a.kind): a for a in c.missing}
    me = {(a.stop, a.kind): a for a in c.missing}
    out = []
    for x in c.extra:
        if (x.start, x.kind) in ms:
            m = ms[(x.start, x.kind)]
            out.append(("diag_same_start_stop_" + ("later" if x.stop > m.stop else "earlier"), m, x))
        elif (x.stop, x.kind) in me:
            m = me[(x.stop, x.kind)]
            out.append(("diag_same_stop_start_" + ("earlier" if x.start < m.start else "later"), m, x))
    return out


def shard(gen, num, max_examples=12):
    d = os.path.join(gen, "s%02d" % num)
    man = json.load(open(os.path.join(d, "manifest.json")))
    units = {u["unit"]: u for u in json.load(open(os.path.join(gen, "UNITS.json")))["units"]}
    tb = lambda n: read_jsonl(os.path.join(d, "tables", n + ".jsonl"))
    acq = {a["acquisition_id"]: a for a in tb("acquisition")}
    nodes = defaultdict(list)
    for n in tb("node"):
        nodes[n["tree_id"]].append(n)
    trees = tb("tree")
    by_unit = defaultdict(list)
    for t in trees:
        inst = next(n for n in nodes[t["tree_id"]] if n["kind"] == "instrument")
        by_unit[inst["ext"]["unit"]].append((t, inst["ext"]["file"]))
    tot, per_unit, ex, unavailable = Counter(), {}, defaultdict(list), Counter()
    for unit, items in sorted(by_unit.items()):
        u = units[unit]
        if not u.get("index"):
            tot["files_no_index"] += len(items)
            continue
        rows = index_rows(u["index"], {f for _, f in items})
        uc = Counter()
        for t, f in items:
            src = open(os.path.join(d, "blobs", acq[t["acquisition"]]["source_sha256"]), "rb").read()
            text = open(os.path.join(d, "blobs", t["build_spec"]["digests"]["text"]), "rb").read()
            source = "%s/%s@%s" % (unit, f, acq[t["acquisition"]]["source_sha256"][:16])
            uc["files"] += 1
            try:
                ia, na, notes = file_anchors(src, text, rows.get(f, []), nodes[t["tree_id"]], source)
            except ValueError as x:
                uc["files_unavailable"] += 1
                unavailable[str(x).split(" (")[0][:60]] += 1
                if len(ex["unavailable"]) < max_examples:
                    ex["unavailable"].append([source, str(x)])
                continue
            uc.update(notes)
            if not rows.get(f):
                uc["files_without_index_rows"] += 1
            c = reconcile(ia, na, source)
            uc["raw_rows"] += c.raw_rows
            uc["provision_nodes"] += c.provisions
            for name in ("matched", "nonbody", "missing", "extra", "ambiguous"):
                uc[name] += len(getattr(c, name))
            for name in ("missing", "extra"):
                for a in getattr(c, name):
                    uc["%s_%s" % (name, a.kind)] += 1
                    if len(ex[name]) < max_examples:
                        ex[name].append([a.source, a.label, a.start, a.stop, a.kind])
            for nm, m, x in boundary_pairs(c):
                uc[nm] += 1
                if len(ex[nm]) < max_examples:
                    ex[nm].append([x.source, m.label, [m.start, m.stop], x.label, [x.start, x.stop], x.kind])
            for g in c.ambiguous:
                if len(ex["ambiguous"]) < max_examples:
                    ex["ambiguous"].append([[a.label for a in g[0]], [a.label for a in g[1]]])
        per_unit[unit] = dict(uc)
        tot.update(uc)
    return dict(shard=num, commit=man["build"]["commit"], manifest_pins=man["build"]["pins"],
                contract="frontends/common/index_match.py (reused from e058321, blob 093f0413)",
                totals=dict(tot), unavailable_reasons=dict(unavailable), units=per_unit, examples=dict(ex))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gen", required=True)
    ap.add_argument("--shard", type=int, nargs="+", required=True)
    ap.add_argument("--out")
    a = ap.parse_args()
    res = [shard(a.gen, n) for n in a.shard]
    s = json.dumps(res if len(res) > 1 else res[0], indent=1, sort_keys=True, ensure_ascii=False)
    if a.out:
        with open(a.out + ".tmp", "w") as f:
            f.write(s + "\n")
        os.replace(a.out + ".tmp", a.out)
    else:
        print(s)


if __name__ == "__main__":
    main()
