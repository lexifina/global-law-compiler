"""Keys and labels of Belgian article-per-file collections (code/, constitution/, grondwet/,
verfassung/, loi/, wetboek/) from the act folder README.

README rows: "| Art. 1 | [art-001.md](art-0001-0499/art-001.md) | 2 | 2023-01-01 |". The
first cell is the publisher label (label_source publisher_markup); the link is the file
relative to the act folder. Key "art:" + labels.norm_label(number); a file the README does not
list keeps "file:" + its stem (file_name provenance); a key reached twice in one act gets "~N" in
README row order (counted suffix)."""
from __future__ import annotations

import re
from collections import defaultdict

from .labels import norm_label

ROW = re.compile(r"^\|\s*(?P<lab>[^|]*?)\s*\|\s*\[[^\]]*\]\((?P<file>[^)\s]+\.md)\)")
WORD = re.compile(r"^(?:Art(?:\.|icle|ikel)s?)\s*", re.I)


def readme_rows(text: str) -> dict:
    """file (relative to the act folder) -> (label, row order); first row wins."""
    out = {}
    for i, line in enumerate(text.splitlines()):
        m = ROW.match(line)
        if m and m["lab"] and m["lab"] != "Provision":
            out.setdefault(m["file"], (m["lab"], i))
    return out


def key_of(label: str) -> str:
    num = WORD.sub("", label).strip()
    return "art:" + norm_label(num) if num else "lab:" + norm_label(label)


def act_keys(act: str, files: list[str], readme: str = "") -> list[dict]:
    """files: paths relative to the act folder. Rows {file, key, label, source, from}."""
    rows = readme_rows(readme)
    out = []
    for f in files:
        if f in rows:
            lab = rows[f][0]
            out.append({"file": f, "key": key_of(lab), "label": lab, "source": "readme",
                        "from": "readme", "order": rows[f][1]})
        else:
            out.append({"file": f, "key": "file:" + f.rsplit("/", 1)[-1][:-3], "label": None,
                        "source": None, "from": "file_name", "order": 10 ** 9})
    groups = defaultdict(list)
    for r in out:
        groups[r["key"]].append(r)
    used = set(groups)                     # literal keys are reserved before any suffix
    for k in sorted(groups):
        g = groups[k]
        if len(g) > 1:
            g.sort(key=lambda r: (r["order"], r["file"]))
            i = 2
            for r in g[1:]:
                while "%s~%d" % (k, i) in used:
                    i += 1
                r["key"] = "%s~%d" % (k, i)
                used.add(r["key"])
    for r in out:
        r.pop("order")
    return out
