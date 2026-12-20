"""Label order per unit: which step follows which in the national index paths.

    python -m scripts.labelorder <idx dir> <nat.tsv> <out.tsv>

For each provision the parent step is path[-2] ('(top)' when the path has one element; the index
context carries act identifiers and heading text, not steps) and the child step is path[-1]; steps are the word before ':' ('art:3' -> 'art'). Output
rows: cc, script, grammar, parent, child, count (count >= 1), sorted by cc then count descending.
Read only."""
import collections
import os
import re
import sys

TOP = "(top)"
OTHER = "(other)"
_STEP = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$")


def step_word(s):
    """'art:3' -> 'art'; a path segment that is not an ASCII step word (act slugs, heading text
    copied into the path) -> '(other)'."""
    if not s:
        return None
    w = str(s).split(":", 1)[0]
    return w if _STEP.match(w) else OTHER


def pair(path, context):
    path = list(path or [])
    if not path:
        return None
    child = step_word(path[-1])
    # the index context holds act identifiers and heading text, not steps: use the path only
    parent = step_word(path[-2]) if len(path) >= 2 else TOP
    return parent, child


def count_unit(ppath, batch=100000):
    import pyarrow.parquet as pq
    c = collections.Counter()
    pf = pq.ParquetFile(ppath)
    for b in pf.iter_batches(batch_size=batch, columns=["path", "context"]):
        d = b.to_pydict()
        for p, x in zip(d["path"], d["context"]):
            pr = pair(p, x)
            if pr:
                c[pr] += 1
    return c


def main(argv):
    idx, natp, outp = argv
    rows = []
    for l in open(natp, encoding="utf-8"):
        f = l.rstrip("\n").split("\t")
        if len(f) < 3:
            continue
        cc, scr, gid = f[0], f[1], f[2]
        p = os.path.join(idx, cc, "provisions.parquet")
        if not os.path.exists(p):
            continue
        for (pa, ch), n in sorted(count_unit(p).items(), key=lambda kv: -kv[1]):
            rows.append((cc, scr, gid or "none", pa, ch, n))
    with open(outp + ".tmp", "w", encoding="utf-8") as o:
        o.write("cc\tscript\tgrammar\tparent\tchild\tcount\n")
        for r in rows:
            o.write("\t".join(map(str, r)) + "\n")
    os.replace(outp + ".tmp", outp)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
