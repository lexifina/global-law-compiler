"""Score the label reader against the publisher's contents list.

Gold: each act's README.md at the pinned snapshot lists its provisions as
"| [§ 38¹](para-039.md) | title | ... |". The printed label in that index is
read from the contents list, not from the provision file, so it is scored
against what the reader takes from the file's heading (blind) or from the
heading with the file name as fallback (with paths). Tax acts are reported
apart and kept out of the non-tax score.
"""
import json, re, sys, collections
from . import versions as V, labels as L

ROW = re.compile(r"^\|\s*\[(?P<lab>[^\]]+)\]\((?P<file>[^)]+\.md)\)\s*\|")


def gold(history: str, pin: str = V.PIN) -> tuple[list[dict], list[str], list[str]]:
    """Rows (act, path, printed, key) from every README in scope; acts with
    provision files but no README; README rows whose label does not canonise."""
    names = V.git(history, "ls-tree", "-r", "--name-only", pin).split("\n")
    acts = collections.defaultdict(set)
    for n in names:
        if V.is_provision(n) and V.map_path(n, {}) is not None:
            acts[n.rsplit("/", 1)[0]].add(n)
    readmes = [d for d in acts if f"{d}/README.md" in set(names)]
    no_readme = sorted(d for d in acts if d not in readmes)
    specs = [f"{pin}:{d}/README.md" for d in sorted(readmes)]
    txt = _cat(history, specs)
    rows, bad = [], []
    for spec in specs:
        d = spec.split(":", 1)[1].rsplit("/", 1)[0]
        for line in (txt[spec] or "").split("\n"):
            m = ROW.match(line)
            if not m:
                continue
            p = f"{d}/{m.group('file')}"
            k = L.canon(m.group("lab"))
            if k is None:
                bad.append(f"{p}\t{m.group('lab')}")
            rows.append({"act": V.act_of(p), "dir": d, "path": p, "printed": m.group("lab"),
                         "key": k, "held": p in acts[d], "tax": V.act_of(p) in V.TAX})
    return rows, no_readme, bad


def _cat(history, specs):
    import os, subprocess
    env = dict(os.environ, GIT_NO_LAZY_FETCH="1")
    p = subprocess.run(["git", "-C", history, "-c", "gc.auto=0", "cat-file", "--batch"],
                       input="\n".join(specs).encode() + b"\n", env=env,
                       capture_output=True, check=True, timeout=1800)
    data, pos, res = p.stdout, 0, {}
    for spec in specs:
        nl = data.index(b"\n", pos)
        head = data[pos:nl].split()
        pos = nl + 1
        if len(head) < 3 or head[1] != b"blob":
            res[spec] = None
            continue
        size = int(head[2])
        res[spec] = data[pos:pos + size].decode("utf-8")
        pos += size + 1
    return res


def score(history: str, pin: str = V.PIN) -> dict:
    rows, no_readme, bad = gold(history, pin)
    held = [r for r in rows if r["held"] and r["key"] is not None]
    txt = _cat(history, [f"{pin}:{r['path']}" for r in held])
    out = {"pin": pin, "readme_rows": len(rows), "not_held": sum(not r["held"] for r in rows),
           "gold_uncanonical": bad, "acts_without_readme": no_readme, "groups": {}}
    misses = []
    for r in held:
        first = (txt[f"{pin}:{r['path']}"] or "").split("\n", 1)[0]
        name = r["path"].rsplit("/", 1)[1]
        h = L.parse_heading(first)
        r["exact"] = h["label"] == r["printed"] if h["key"] is not None else None
        for mode, up in (("with_paths", True), ("blind", False)):
            k, how = L.label(first, name, up)
            r[mode] = "ok" if k == r["key"] else ("unknown" if k is None else "wrong")
            if r[mode] != "ok":
                misses.append({"mode": mode, "path": r["path"], "gold": r["printed"],
                               "gold_key": r["key"], "got": k, "first_line": first[:120]})
    for grp, sel in (("non_tax", lambda r: not r["tax"]), ("tax", lambda r: r["tax"]),
                     ("all", lambda r: True)):
        g = [r for r in held if sel(r)]
        d = {"n": len(g)}
        for mode in ("with_paths", "blind"):
            c = collections.Counter(r[mode] for r in g)
            d[mode] = {"ok": c["ok"], "wrong": c["wrong"], "unknown": c["unknown"],
                       "rate": round(c["ok"] / len(g), 6) if g else None}
        e = [r["exact"] for r in g if r["exact"] is not None]
        d["exact_label"] = {"compared": len(e), "equal": sum(e)}
        out["groups"][grp] = d
    out["misses"] = misses
    return out


if __name__ == "__main__":
    res = score(sys.argv[1] if len(sys.argv) > 1 else "/data/lint/ast-inputs/estonia-law.git")
    json.dump(res, sys.stdout, ensure_ascii=False, indent=1)
