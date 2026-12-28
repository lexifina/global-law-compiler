"""Score the detector against publisher language gold; print one JSON line per (cc, lang)."""
from __future__ import annotations

import json
import sys

from . import gold as G
from . import lang as L


def run(n=200, show=0):
    res = []
    for (cc, lg) in G.GOLD_DIRS:
        fs = G.sample(cc, lg, n)
        ok, und, wrong = 0, 0, []
        exp = {}
        for p in fs:
            # Effective label: node detector if confident, else the expression's label
            # (detector over all files of the same folder; the folder name is not used).
            a = G.act_dir(p)
            if a not in exp:                 # reads every file of the act: once per act
                exp[a] = G.expression_lang(p, G.LANGS[cc])
            d = L.effective(G.body(p), exp[a], G.LANGS[cc])
            if d == lg:
                ok += 1
            elif d == "und":
                und += 1
                wrong.append((p.rsplit("/", 2)[-2:], d))
            else:
                wrong.append((p.rsplit("/", 2)[-2:], d))
        res.append(dict(cc=cc, lang=lg, n=len(fs), correct=ok, und=und, wrong=len(fs) - ok - und,
                        examples=wrong[:show]))
    return res


if __name__ == "__main__":
    for r in run(show=int(sys.argv[1]) if len(sys.argv) > 1 else 3):
        print(json.dumps(r, ensure_ascii=False))
