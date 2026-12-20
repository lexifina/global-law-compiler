"""Writing glc-prov/1 records (for producers and the backfill, K3/K4): every field is computed from the
held node text of the key store's occurrence, never copied from an older record."""
from compiler.ids.canon import canonical_json

from .model import COPIES, SCHEMA, expression_key, quote_key, record_digest, sha256_hex
from .resolver import char_span
from .urls import url_class

SCOPE = {"publisher": "act", "mirror": "mirror", "archive": "mirror", "none": "none"}


def place_for(src, provision_key, level, unit, start=None, end=None, chars=None, role="witness", snapshot=None,
              official_url=None, official_scope=None, legacy=None, span_basis=None):
    """The place of bytes [start, end) (or characters `chars`=(s, e)) of a provision's node at level/unit.
    Without a span the whole provision is cited (role 'whole'). Raises ValueError if the key is not held
    there exactly once, or if the span is out of range or inside a UTF-8 sequence."""
    lv = (level, "national") if level in COPIES else (level,)
    occs = [o for o in src.occurrences(provision_key) if o.get("unit") == unit and o.get("level") in lv]
    if len({o.get("prov_id") for o in occs}) != 1:
        raise ValueError("%s: %d occurrences at %s/%s" % (provision_key, len(occs), level, unit))
    occ = occs[0]
    text = src.text(level, unit, occ["prov_id"])
    if text is None:
        raise ValueError("node not held: %s/%s %s" % (level, unit, occ["prov_id"]))
    tb = text.encode("utf-8")
    if chars is not None:
        start, end = char_span(text, *chars)
    if start is None:
        start, end, role = 0, len(tb), "whole"
    if not (0 <= start <= end <= len(tb)) or any(i < len(tb) and (tb[i] & 0xC0) == 0x80 for i in (start, end)):
        raise ValueError("span (%d, %d) out of range or inside a UTF-8 sequence" % (start, end))
    q = tb[start:end]
    qs = q.decode("utf-8")
    th = sha256_hex(tb)
    u = official_url if official_url is not None else occ.get("official_url")
    p = {"provision_key": provision_key, "address": occ["address"], "expression_key": expression_key(text), "text_sha256": th,
         "snapshot": snapshot or src.current_snapshot(level, unit), "level": level, "unit": unit,
         "span": {"text_sha256": th, "start": start, "end": end}, "quote": qs if len(qs) <= 200 else qs[:199] + "…",
         "quote_sha256": sha256_hex(q), "quote_key": quote_key(qs), "role": role}
    if u:
        p["official_url"] = u
        p["official_scope"] = official_scope or SCOPE[url_class(u)]
    else:
        p["official_scope"] = "none"
    if legacy:
        p["legacy"] = dict(legacy)
    if span_basis:                 # recorded | reader_position: required when the quote occurs more than once in the node
        p["span_basis"] = span_basis
    return p


def record(kind, artefact_id, file, file_sha256, store, places):
    """A glc-prov/1 record; its digest is what a Lean mark `-- glc-prov: sha256:<digest>` names."""
    return {"schema": SCHEMA, "artefact": {"kind": kind, "id": artefact_id, "file": file, "file_sha256": file_sha256},
            "store": store, "places": list(places)}


def lean_mark(rec):
    return "-- glc-prov: sha256:" + record_digest(rec)


def smt_mark(rec):
    return "; glc-prov: " + canonical_json(rec).decode("utf-8")
