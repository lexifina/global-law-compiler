"""Coverage matrix of the non-Latin units: which layout lane parses each one and which grammar
(hook.grammar_for) it should call. Read only: the census, the layout lanes' frozen manifests and
the claims files. Writes one TSV sorted by unit.

  python -m scripts.coverage <out.tsv>      (PYTHONPATH=compiler/frontends)"""
from __future__ import annotations

import json
import os
import subprocess
import sys

from . import hook

CENSUS = "/data/lint/work/ast/leg/out/census_units.jsonl"
GLC = "/data/lint/work/glc"
STORE = "/data/lint/ast-store"
REPO = "/data/lint/glc.git"
SEALED_PARTS = ("coe-ecthr",)
# non-Latin languages with no grammar here: counted, grammar "none" (shallow tree per the plan)
NO_GRAMMAR = {"be": "Cyrl", "ta": "Taml", "si": "Sinh", "ur": "Arab",
              "ps": "Arab", "ku": "Arab", "ti": "Ethi", "pa": "Guru", "gu": "Gujr", "te": "Telu",
              "ml": "Mlym", "kn": "Knda", "bo": "Tibt", "dz": "Tibt", "yi": "Hebr", "ug": "Arab"}
PILOTS = {"n:jp": "glc-p5-jp"}


def lang_base(g):
    g = (g or "").strip().strip("[]'\"")
    return g.split("-")[0].lower() if g else ""


def script_of_lang(langs, unit):
    """(languages, script subtag, grammar id or 'none') for a non-Latin unit, else None."""
    bs = [lang_base(x) for l in langs for x in l.replace("/", ",").split(",")]
    hit = [b for b in bs if b in hook.LANG or b in NO_GRAMMAR or b == "zh"]
    if not hit:
        return None
    if len(set(bs)) > 1:
        gid = "per-file"          # several languages: grammar_for decides per file from its text
    else:
        gid = hook.grammar_for([bs[0]], unit) or "none"
    b = hit[0]
    sc = gid.split("/")[0].split("-", 1)[1] if gid not in ("none", "per-file") else \
        (hook.LANG[b][0].split("/")[0].split("-", 1)[1] if b in hook.LANG else NO_GRAMMAR.get(b, ""))
    return ",".join(sorted(set(bs))), sc, gid


def _git_show(ref_path):
    return subprocess.run(["git", "--git-dir", REPO, "show", ref_path], capture_output=True,
                          text=True, check=True).stdout


def owners(glc=GLC, store=STORE, repo_prov=True):
    """unit -> (lane, evidence). Explicit claims first, then frozen manifests (fail closed: none -> UNCLAIMED)."""
    own = {}
    for name in sorted(os.listdir(glc)):
        if name.startswith("claims-") and name.endswith(".tsv"):
            for l in open(os.path.join(glc, name), encoding="utf-8"):
                q = l.rstrip("\n").split("\t")
                if len(q) >= 2:
                    own.setdefault(q[0], (q[1], name))
    for lane in sorted(os.listdir(store)):           # every lane that froze a gen1 unit manifest
        p = os.path.join(store, lane, "gen1", "UNITS.json")
        if os.path.exists(p):
            d = json.load(open(p))
            for u in (d["units"] if isinstance(d, dict) else d):
                if not u.get("excluded"):
                    own.setdefault(u["unit"], (lane, lane + "/gen1/UNITS.json"))
    for l in (_git_show("glc-f-repo-prov:docs/families/repo-prov-units.tsv").splitlines()[1:] if repo_prov else []):
        own.setdefault(l.split("\t")[0], ("glc-f-repo-prov", "repo-prov-units.tsv"))
    for u, lane in PILOTS.items():
        own.setdefault(u, (lane, "pilot"))
    return own


HEAD = ("unit", "languages", "script", "grammar", "family", "layout", "owner", "evidence", "acts",
        "provisions", "root")


def matrix(census=CENSUS, own=None):
    own = owners() if own is None else own
    rows = []
    for l in open(census, encoding="utf-8"):
        d = json.loads(l)
        u, root = d["u"], d.get("root") or ""
        if any(p in u or p in root for p in SEALED_PARTS):
            continue                                  # sealed: never listed
        s = script_of_lang(d.get("langs") or [], u)
        if not s:
            continue
        lane, ev = own.get(u, ("UNCLAIMED", "-"))
        rows.append((u, s[0], s[1], s[2], d.get("famkey") or "-", d.get("lay") or "-", lane, ev,
                     int(d.get("acts") or 0), int(d.get("provs") or 0), root))
    rows.sort()
    return rows


def write(path, rows):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write("\t".join(HEAD) + "\n")
        for r in rows:
            f.write("\t".join(str(x) for x in r) + "\n")
    os.replace(tmp, path)


if __name__ == "__main__":
    rows = matrix()
    write(sys.argv[1], rows)
    print(len(rows), "units", sum(r[9] for r in rows), "provisions")
