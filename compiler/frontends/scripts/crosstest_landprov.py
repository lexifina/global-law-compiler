"""Cross-test: this family's CJK designations against the land-prov lane's line_label, on the
same printed lines. Read only: loads labels.py of the given land-prov ref from the bare repository.

  python -m scripts.crosstest_landprov <ref>      (PYTHONPATH=compiler/frontends)"""
from __future__ import annotations

import subprocess
import sys
import types

from . import hook

REPO = "/data/lint/glc.git"
LINES = [  # (printed line, correct key or None) correct by the numeral rules in CROSSTEST_P5.md
    ("第一条 为了规范", "art:1"), ("第十条", "art:10"), ("第二十三条", "art:23"),
    ("第一百零二条", "art:102"), ("第一百一十条", "art:110"), ("第三条之一", "art:3-1"),
    ("第十八条之二十", "art:18-20"), ("第１８２条", "art:182"), ("第182条", "art:182"),
    ("第一〇二条", "art:102"), ("第一千零一条", "art:1001"), ("第两百条", "art:200"),
    ("第一万零五条", "art:10005"), ("第一万二千条", "art:12000"),
    ("第十十条", None), ("第十百条", None), ("第百百条", None), ("第二十十条", None),
    ("第一章 总则", "chap:1"), ("第三节 监督", "div:3"), ("第二编 分则", "part:2"),
    ("第五條 本法", "art:5"), ("第十二章　附则", "chap:12"), ("第条", None),
]
STEP = {"art": "art", "chp": "chap", "sec": "div", "div": "div", "prt": "part", "pt": "part", "part": "part",
        "chap": "chap"}


def load_landprov(ref):
    src = subprocess.run(["git", "--git-dir", REPO, "show", ref + ":compiler/frontends/landprov/labels.py"],
                         capture_output=True, text=True, check=True).stdout
    m = types.ModuleType("landprov_labels")
    exec(compile(src, "landprov/labels.py@" + ref, "exec"), m.__dict__)
    return m


def ours(line, gid="zh-Hans/1"):
    lab = hook.designation(gid, line)
    if lab is None:
        return None
    return "%s:%s" % (STEP.get(lab.step, lab.step), lab.label.replace("_", "-"))


def run(ref):
    lp = load_landprov(ref)
    out = []
    for line, want in LINES:
        r = lp.line_label(line)
        theirs = r[0] if r else None
        out.append((line, ours(line), theirs, want))
    return out


if __name__ == "__main__":
    ref = sys.argv[1] if len(sys.argv) > 1 else "glc-f-land-prov"
    rows = run(ref)
    for r in rows:
        print("\t".join(str(x) for x in r))
    print("agree", sum(a == b for _, a, b, _ in rows), "of", len(rows),
          "| ours right", sum(a == w for _, a, _, w in rows), "| land-prov right", sum(b == w for _, _, b, w in rows))
