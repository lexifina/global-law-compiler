"""Stated-count census of an emitted JP generation (diagnostic, read only).

For every stats.jsonl row with an emitted tree it compares the provisions emitted with the
count the source states under the current rule (run_bundle.stated_of: 1 for a listed article
file, None for every other role) and with the count recorded in the row when it was built.
Article files and printed ranges (art-N-to-M.md, one README row for a run of articles) are
tallied apart, so a range is never folded into the article totals and no offset is applied.
Usage: python -m compiler.frontends.jp_git.stated_census <generation dir> [<generation dir>]"""
import collections
import glob
import json
import os
import sys

from . import adapter
from . import run_bundle as R


def group_of(rel: str) -> str:
    role = adapter.file_role(rel)
    if role == "art":
        return "art_range" if "-to-" in rel.rsplit("/", 1)[-1] else "art"
    return role


def cls(stated, emitted) -> str:
    if stated is None:
        return "no_stated_count"
    if emitted == stated:
        return "equal"
    return "under" if emitted < stated else "over"


def census(rows):
    """rows: stats.jsonl dicts. Returns {group: {"recorded": {class: n}, "current": {class: n}}}."""
    out = collections.defaultdict(lambda: {"recorded": collections.Counter(), "current": collections.Counter()})
    for r in rows:
        pv = r.get("provisions")
        if pv is None:          # not emitted here (held or profile route)
            continue
        g = group_of(r["id"])
        out[g]["recorded"][cls(r.get("stated"), pv)] += 1
        out[g]["current"][cls(R.stated_of(r["id"], r.get("readme_label", r.get("gold"))), pv)] += 1
    return {g: {k: dict(sorted(v.items())) for k, v in d.items()} for g, d in sorted(out.items())}


def rows_of(gen_dir):
    for f in sorted(glob.glob(os.path.join(gen_dir, "s*", "stats.jsonl"))):
        with open(f, encoding="utf-8") as h:
            for line in h:
                yield json.loads(line)


def main(*dirs):
    for d in dirs:
        print(json.dumps({"generation": d, "census": census(rows_of(d))}, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
