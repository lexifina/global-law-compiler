"""Index corpus paths that the corpus renamed after indexing: an objective, per-file resolution."""
from __future__ import annotations
import os
import re


_NUM = re.compile(r'^number:\s*"?([^"\n]*?)"?\s*$', re.M)


def held_path(root, cp, opener=None):
    """Index corpus path -> (corpus path held, basis). The index path itself when it exists. Otherwise,
    for a missing '<dir>/<stem>.md', the one file '<dir>/<anything>-<stem>.md' whose front matter
    'number:' equals <stem> (the corpus renamed the file after indexing; same instrument, same id).
    No such file, or more than one: (cp, None) and the row stays a coverage gap."""
    loc = opener or (lambda p: p)
    if os.path.exists(loc(os.path.join(root, cp))) or not cp.endswith(".md"):
        return cp, None
    d, b = os.path.split(cp)
    stem = b[:-3]
    try:
        cand = sorted(n for n in os.listdir(loc(os.path.join(root, d))) if n.endswith("-" + stem + ".md"))
    except OSError:
        return cp, None
    hit = []
    for n in cand:
        try:
            with open(loc(os.path.join(root, d, n)), encoding="utf-8", errors="replace") as f:
                head = f.read(4096)
        except OSError:
            continue
        m = _NUM.search(head) if head.startswith("---") else None
        if m and m.group(1).strip() == stem:
            hit.append(n)
    if len(hit) != 1:
        return cp, None
    return os.path.join(d, hit[0]), "renamed in the corpus: front matter number %s equals the index file stem" % stem
