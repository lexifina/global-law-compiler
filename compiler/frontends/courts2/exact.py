"""Exact root replay for court trees (court-side check C03_replay_exact).

The shared C03_replay compares the rebuilt bytes with the text after stripping white space at both
ends, so a root whose extent drops a white-space-only head or tail (for example a final LF) still
passes it. Court roots span the whole registered text: here the root extent in the rendition text must
be exactly [0, len(text)] as one segment, and the bytes rebuilt from the tree must equal the text
byte for byte, edge white space included."""
from glcv.checks import Index, Result, replay_tree

CHECK = "C03_replay_exact"


def c03_replay_exact(b):
    ix = Index(b)
    rend = {r["rendition_id"]: r for r in b.rows("rendition")}
    bad, den = [], 0
    for tid, t in ix.trees.items():
        den += 1
        root = ix.by_key.get(t.get("root_key"))
        r = rend.get(t.get("rendition"))
        if root is None or r is None:
            bad.append((tid, "no root or rendition")); continue
        h = r.get("text")
        data = ix.text_bytes(h)
        if data is None:
            bad.append((tid, "text not held")); continue
        ext = ix.extent(root)
        if ext != [(h, 0, len(data))]:
            bad.append((tid, "root extent is not the whole text", ext[:2], len(data))); continue
        rebuilt, _ = replay_tree(ix, root)
        if rebuilt.get(h) != data:
            bad.append((tid, "rebuilt bytes differ from the text"))
    return Result(CHECK, den - len(bad), den, bad)


def court_checks(b):
    """Court-side checks run beside glcv run_all; a check that raises is a failure."""
    try:
        return [c03_replay_exact(b)]
    except Exception as e:
        return [Result(CHECK, 0, 1, ["check raised: " + repr(e)[:200]], ok=False)]
