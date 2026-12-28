"""The glc-prov/1 record (SPEC.md v1, section 8) and the keys it carries (sections 0, 6, 7).

Every Lean theorem, Z3 check and counted error carries one record; each of its places names the
source by provision_key (p:, minted), address (leg:), expression_key (e:), text_sha256, snapshot (s:),
level + unit, a UTF-8 byte span, quote_sha256 (exact bytes) and quote_key (k:, normalised).

A resolution is exactly one of:
  RESOLVED   one node, one byte span, the bytes give quote_sha256 and quote_key, the words are current
  STALE      the place was right for its snapshot, but the provision's words have changed since
  AMBIGUOUS  more than one place fits; `candidates` lists every one
  MISSING    no place fits; `candidates` lists what is near (other holdings, other levels)
  INVALID    the record is malformed or contradicts itself or the store
Key derivations are compiler/ids (canon.digest, norm_text, keys.pexpr_key); nothing here reads files."""
import hashlib
import re

from compiler.ids.canon import canonical_json, digest, is_minted, is_sha256, norm_text
from compiler.ids.keys import pexpr_key

SCHEMA = "glc-prov/1"
RESOLVED, STALE, AMBIGUOUS, MISSING, INVALID = "RESOLVED", "STALE", "AMBIGUOUS", "MISSING", "INVALID"
ORDER = (INVALID, MISSING, AMBIGUOUS, STALE, RESOLVED)          # worst first
LEVELS = ("national", "nat2", "sub", "local", "intl", "idx-fix", "idx-fix2", "jud")
COPIES = ("idx-fix", "idx-fix2")       # private corrected copies of a national unit: own snapshot, national prov_ids
KINDS = ("lean_theorem", "z3_check", "counted_error")
ROLES = ("witness", "context", "definition", "whole")
PLACE_REQUIRED = ("provision_key", "address", "expression_key", "text_sha256", "snapshot", "level", "unit", "span",
                  "quote_sha256", "quote_key")
_HEXKEY = lambda p: re.compile(re.escape(p) + ":[0-9a-f]{64}")
_FORMS = {"e": _HEXKEY("e"), "s": _HEXKEY("s"), "k": _HEXKEY("k"), "g": _HEXKEY("g")}


def sha256_hex(b):
    return hashlib.sha256(b).hexdigest()


def quote_key(quote):
    """SPEC 6: k: + digest("quote", [norm_text(quote)])."""
    return "k:" + digest("quote", [norm_text(quote)])


def expression_key(text):
    return pexpr_key(text)


def snapshot_key(level, unit, rows):
    """SPEC 7: rows = iterable of (label_path, text_sha256) of every row of one unit."""
    items = sorted(lp + "\x1f" + th for lp, th in rows)
    return "s:" + digest("snapshot", ["glc-snapshot/1", level, unit, len(items)] + items)


def record_digest(rec):
    """sha256 of the canonical JSON of a record: the value of a Lean `-- glc-prov: sha256:<digest>` mark."""
    return sha256_hex(canonical_json(rec))


def kind_of(key):
    """'provision' | 'expression' | 'snapshot' | 'quote' | 'store' | 'sha256' | 'legacy' | None."""
    if not isinstance(key, str) or not key.strip():
        return None
    key = key.strip()
    if is_minted(key, "provision"):
        return "provision"
    for p, name in (("e", "expression"), ("s", "snapshot"), ("k", "quote"), ("g", "store")):
        if _FORMS[p].fullmatch(key):
            return name
    if is_sha256(key):
        return "sha256"
    return "legacy"


def form_errors(place):
    """Written-form checks of one place (no store needed)."""
    bad = []
    if not isinstance(place, dict):
        return ["place is not an object"]
    for k in PLACE_REQUIRED:
        if place.get(k) in (None, "", {}):
            bad.append("missing:" + k)
    if bad:
        return bad
    if not is_minted(place["provision_key"], "provision"):
        bad.append("form:provision_key is not a minted p: key")
    if not (isinstance(place["address"], str) and place["address"].startswith("leg:") and "#" in place["address"]):
        bad.append("form:address is not leg:<J>/<act_ident>#<label_path>")
    for k, p in (("expression_key", "e"), ("snapshot", "s"), ("quote_key", "k")):
        if not (isinstance(place[k], str) and _FORMS[p].fullmatch(place[k])):
            bad.append("form:%s is not %s:<64 hex>" % (k, p))
    for k in ("text_sha256", "quote_sha256"):
        if not is_sha256(place[k]):
            bad.append("form:%s is not 64 lower-case hex" % k)
    if place["level"] not in LEVELS:
        bad.append("form:level not in " + "|".join(LEVELS))
    if not isinstance(place["unit"], str):
        bad.append("form:unit")
    sp = place["span"]
    if not (isinstance(sp, dict) and type(sp.get("start")) is int and type(sp.get("end")) is int
            and 0 <= sp["start"] <= sp["end"] and is_sha256(sp.get("text_sha256") or "")):
        bad.append("form:span is {text_sha256, start, end} in UTF-8 bytes")
    elif sp["text_sha256"] != place["text_sha256"]:
        bad.append("span.text_sha256 differs from the place's text_sha256")
    if "span_basis" in place and place["span_basis"] not in ("recorded", "reader_position"):
        bad.append("form:span_basis is recorded | reader_position (a searched span is not a basis)")
    if "role" in place and place["role"] not in ROLES:
        bad.append("form:role not in " + "|".join(ROLES))
    if isinstance(sp, dict) and ("unit" in sp or "offset_unit" in sp):
        u = sp.get("unit", sp.get("offset_unit"))
        if u not in ("utf8-bytes",):
            bad.append("span unit must be utf8-bytes (characters are converted with compiler/ids/spans.chars_to_bytes)")
    return bad


def artefact_of(rec):
    """The record's artefact object; {} when the record or its artefact is not an object (record_errors says so)."""
    a = rec.get("artefact") if isinstance(rec, dict) else None
    return a if isinstance(a, dict) else {}


def artefact_text(rec, field):
    """A text field of the record's artefact (id, file); "" when absent or not a text."""
    v = artefact_of(rec).get(field)
    return v if isinstance(v, str) else ""


def places_of(rec):
    """The places of a record that are objects; [] when the record or its place list is malformed."""
    ps = rec.get("places") if isinstance(rec, dict) else None
    return [p for p in ps if isinstance(p, dict)] if isinstance(ps, list) else []


def reference_of(rec):
    """The artefact id whose record's places this record uses (a helper theorem: a chunk, count or split of a main
    theorem's value list). Top-level `places_by_reference`, or K3's namespaced `k3.places_by_reference`."""
    if not isinstance(rec, dict):
        return None
    r = rec.get("places_by_reference")
    if r is None and isinstance(rec.get("k3"), dict):
        r = rec["k3"].get("places_by_reference")
    return r if isinstance(r, str) and r.strip() else None


def record_errors(rec):
    """Record-level form checks: schema, artefact, store, places; a counted error has one witness."""
    if not isinstance(rec, dict):
        return ["record is not an object"]
    bad = []
    if rec.get("schema") != SCHEMA:
        bad.append("schema must be " + SCHEMA)
    a = rec.get("artefact")
    if not (isinstance(a, dict) and a.get("kind") in KINDS and isinstance(a.get("id"), str) and a["id"].strip()):
        bad.append("artefact {kind: lean_theorem|z3_check|counted_error, id} required")
    if not (isinstance(rec.get("store"), str) and _FORMS["g"].fullmatch(rec["store"])):
        bad.append("store must be the g: release the keys were taken from")
    places = rec.get("places")
    ref = reference_of(rec)
    if ref is not None:
        if places not in (None, []):
            bad.append("a record has either places or places_by_reference, not both")
        if isinstance(a, dict) and a.get("kind") == "counted_error":
            bad.append("a counted error names its own witness place (no places_by_reference)")
        if isinstance(a, dict) and a.get("id") == ref:
            bad.append("places_by_reference names the record itself")
    elif not isinstance(places, list) or not places:
        bad.append("places: a non-empty list (a theorem that stands for several places lists every one)")
    elif isinstance(a, dict) and a.get("kind") == "counted_error":
        w = [p for p in places if isinstance(p, dict) and p.get("role") == "witness"]
        if len(w) != 1:
            bad.append("a counted error has exactly one witness place (has %d)" % len(w))
    return bad


def worst(statuses):
    return min(statuses, key=ORDER.index) if statuses else INVALID


def result(status, **kw):
    r = {"status": status}
    r.update({k: v for k, v in kw.items() if v is not None})
    r.setdefault("reasons", [])
    return r
