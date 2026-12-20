"""Retrieval time of a landing unit as its corpus record states it (table 31 retrieved_at).

Held provenance only: the corpus description file (corpus.json). A unit whose record states no UTC
instant gets no time: it is never taken from file modification times or the index build time."""
from __future__ import annotations

import json
import os

from ..common.label_numbers import utc_instant as utc


def crawl_time(root, here=lambda p: p):
    """The unit's retrieval time as its corpus record states it (corpus.json): crawl.updated (the crawl's
    last request), else crawl.started, else read_utc, else checked_on written as an instant. (None, None)
    when none is a UTC instant: the time is withheld, never taken from file times or the index build."""
    try:
        cj = json.load(open(here(os.path.join(root, "corpus.json")), encoding="utf-8")) if root else {}
    except (OSError, ValueError):
        cj = {}
    cj = cj if isinstance(cj, dict) else {}
    c = cj.get("crawl") if isinstance(cj.get("crawl"), dict) else {}
    for d, k, name in ((c, "updated", "crawl.updated"), (c, "started", "crawl.started"),
                       (cj, "read_utc", "read_utc"), (c, "checked_on", "crawl.checked_on"),
                       (cj, "checked_on", "checked_on")):
        if utc(d.get(k)):
            return d[k], "corpus.json " + name
    return None, None
