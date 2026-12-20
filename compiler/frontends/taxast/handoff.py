"""The listing the tax effort reads: ast_trees.jsonl, one line per tax-act tree.

Fields (fixed order): act_address, lang, date, tree_key, origin, store_place.
origin is "imported" for a tree read from the tax effort's own files and "built" for a
tree we parsed from a held collection; when both exist for one act both lines are listed,
the imported one first. The live hand-off folder is never written by tests or runs here.
"""
import json
import os

from .profile import HANDOFF_LIVE, LISTING_FIELDS


class ListingError(Exception):
    pass


def line(act_address, lang, date, tree_key, origin, store_place):
    if origin not in ("imported", "built"):
        raise ListingError("origin must be imported or built")
    if not tree_key or not store_place:
        raise ListingError("tree_key and store_place are required")
    vals = [act_address, lang, date, tree_key, origin, store_place]
    return dict(zip(LISTING_FIELDS, vals))


def order(lines):
    """Per act, imported before built; acts in first-seen order."""
    seen, groups = [], {}
    for l in lines:
        if l["act_address"] not in groups:
            seen.append(l["act_address"]); groups[l["act_address"]] = []
        groups[l["act_address"]].append(l)
    out = []
    for a in seen:
        out += sorted(groups[a], key=lambda l: l["origin"] != "imported")
    return out


def write(path, lines):
    real = os.path.realpath(path)
    if real.startswith(os.path.realpath(HANDOFF_LIVE) + os.sep):
        raise ListingError("refusing to write the live hand-off folder")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        for l in order(lines):
            if list(l) != LISTING_FIELDS:
                raise ListingError("fields out of order")
            f.write(json.dumps(l, ensure_ascii=False) + "\n")
    os.replace(tmp, path)


def read(path):
    out = []
    for x in open(path, encoding="utf-8"):
        l = json.loads(x)
        if list(l) != LISTING_FIELDS:
            raise ListingError("fields out of order in %s" % path)
        out.append(l)
    return out
