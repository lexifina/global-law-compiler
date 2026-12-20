"""The resolver (pf-resolver/1): a glc-prov/1 record, a place, or one key -> exactly one place,
or an explicit AMBIGUOUS / MISSING / STALE / INVALID with the candidates.

`src` (store.py on the lint server; tests/provenance/fixture.py in tests) answers:
  release                         the g: key of the key-store release in force
  occurrences(provision_key)      occurrence rows: provision_key, address, expression_key, text_sha256,
                                  level, unit, prov_id, act_id, file, line_start, line_end, official_url
  text(level, unit, prov_id)      the node text held at that level/unit now (None if not held)
  snapshot_info(snapshot)         {level, unit, current: bool} for a registered s: key, else None
  aliases(scheme, value)          alias rows {provision_key, status, candidates}
  quote_places(quote_key)         places of registered records that carry this k: key
Nothing is guessed (SPEC 5, IDENTITY.md): a text hash alone never names a provision, an alias that
names several keys is AMBIGUOUS, and a key held in two holdings needs the level/unit to be one place."""
from compiler.ids.canon import IdentityError
from compiler.ids.spans import chars_to_bytes

from .model import (AMBIGUOUS, COPIES, INVALID, MISSING, RESOLVED, STALE, expression_key, form_errors, kind_of, quote_key,
                    record_errors, reference_of, result, sha256_hex, worst)
from .urls import url_class

NODE_FIELDS = ("provision_key", "address", "level", "unit", "prov_id", "act_id", "file", "line_start", "line_end",
               "text_sha256", "expression_key")
SHOW = 200
SPAN_BASES = ("recorded", "reader_position")   # how a span inside a repeated quote was fixed at the time of the work


_TEXTS = {}


def _text_keys(text):
    """(bytes, sha256, expression key) of a held text, computed once per text (a node cited by 700 places is hashed once)."""
    k = _TEXTS.get(text)
    if k is None:
        if len(_TEXTS) > 50000:
            _TEXTS.clear()
        tb = text.encode("utf-8")
        k = _TEXTS[text] = (tb, sha256_hex(tb), expression_key(text))
    return k


def node_of(occ, level=None):
    n = {k: occ.get(k) for k in NODE_FIELDS if occ.get(k) is not None}
    if level:
        n["level"] = level
    return n


def _clip(s):
    return s if len(s) <= SHOW else s[:SHOW - 1] + "…"


def _official(occ):
    u = occ.get("official_url")
    return {"official_url": u, "url_class": url_class(u)}


def resolve_place(p, src):
    """One place of a record -> resolution."""
    bad = form_errors(p)
    if bad:
        return result(INVALID, reasons=bad)
    pk, level, unit = p["provision_key"], p["level"], p["unit"]
    occs = src.occurrences(pk)
    if not occs:
        return result(MISSING, reasons=["provision_key not in key-store release " + str(src.release)])
    addrs = {o.get("address") for o in occs}
    # an address the key had in an earlier generation is fine (the registry is asked only then); a foreign one is not
    if p["address"] not in addrs and p["address"] not in set(src.addresses(pk) if hasattr(src, "addresses") else ()):
        return result(INVALID, reasons=["address %s was never the address of %s (now %s)" % (p["address"], pk, ", ".join(sorted(map(str, addrs))))])
    here = [o for o in occs if o.get("level") == level and o.get("unit") == unit]
    if not here and level in COPIES:          # a corrected private copy keeps the national prov_id of its unit
        here = [dict(o, level=level) for o in occs if o.get("level") == "national" and o.get("unit") == unit]
    if not here:
        return result(MISSING, reasons=["%s is not held at %s/%s" % (pk, level, unit)], candidates=[node_of(o) for o in occs])
    also = []
    if len({o.get("prov_id") for o in here}) > 1:
        # one provision held twice in one unit (consolidated + as enacted): the words decide; identical words
        # are one place held twice (listed in also_held), different words that both fit are AMBIGUOUS
        fit = [o for o in here if o.get("text_sha256") == p["text_sha256"]]
        if not fit:
            if len({o.get("text_sha256") for o in here}) > 1:
                return result(AMBIGUOUS, reasons=["%s has %d rows at %s/%s with different words, none the place's"
                                                  % (pk, len(here), level, unit)], candidates=[node_of(o) for o in here])
            fit = here
        fit = sorted(fit, key=lambda o: o.get("prov_id") or "")
        here, also = fit[:1], [node_of(o) for o in fit[1:]]
    occ = here[0]
    snap = src.snapshot_info(p["snapshot"])
    if snap is None:
        return result(MISSING, reasons=["snapshot %s is not registered in the key store" % p["snapshot"]], candidates=[node_of(occ)])
    if (snap.get("level"), snap.get("unit")) != (level, unit):
        return result(INVALID, reasons=["snapshot %s is of %s/%s, not of %s/%s (a proof over one tree cannot cite another)"
                                        % (p["snapshot"], snap.get("level"), snap.get("unit"), level, unit)])
    text = src.text(level, unit, occ["prov_id"])
    if text is None:
        return result(MISSING, reasons=["node %s is not in the held %s/%s index" % (occ["prov_id"], level, unit)],
                      candidates=[node_of(occ)])
    tb, now_sha, ekey = _text_keys(text)
    if level not in COPIES and occ.get("text_sha256") not in (None, now_sha):
        return result(INVALID, reasons=["the held node no longer matches the key store (store %s, held %s): rebuild the store"
                                        % (occ.get("text_sha256", "")[:12], now_sha[:12])])
    node = node_of(occ, level)
    node["text_sha256"] = now_sha
    if p["text_sha256"] != now_sha:
        return result(STALE, reasons=["the words changed since the snapshot (place %s, now %s): re-check the work"
                                      % (p["text_sha256"][:12], now_sha[:12])], node=node, provision_key=pk,
                      snapshot=p["snapshot"], **_official(occ))
    if p["expression_key"] != ekey:
        return result(INVALID, reasons=["expression_key does not match the node text"])
    s, e = p["span"]["start"], p["span"]["end"]
    ok = lambda i: i == len(tb) or (0 <= i < len(tb) and (tb[i] & 0xC0) != 0x80)
    if not (e <= len(tb) and ok(s) and ok(e)):
        return result(INVALID, reasons=["span (%d,%d) out of range or inside a UTF-8 sequence (%d bytes)" % (s, e, len(tb))])
    q = tb[s:e]
    if sha256_hex(q) != p["quote_sha256"]:
        return result(INVALID, reasons=["the bytes at the span do not give quote_sha256 (SPEC 6: invalid)"])
    qs = q.decode("utf-8")
    if quote_key(qs) != p["quote_key"]:
        return result(INVALID, reasons=["quote_key is not k: of the span's words"])
    if isinstance(p.get("quote"), str) and p["quote"] not in (qs, _clip(qs)) and quote_key(p["quote"]) != p["quote_key"]:
        return result(INVALID, reasons=["the quote field is not the span's words"])
    if q and tb.count(q) > 1 and p.get("span_basis") not in SPAN_BASES:
        # the audits' "quote repeats in node" class: a span picked by searching (first occurrence) is a guess
        spans, i = [], tb.find(q)
        while i >= 0:
            spans.append((i, i + len(q)))
            i = tb.find(q, i + 1)
        return result(AMBIGUOUS, reasons=["the quote occurs %d times in the node; span_basis must say the span was recorded "
                                          "when the work was done (%s), not found by a search" % (len(spans), " | ".join(SPAN_BASES))],
                      candidates=[dict(node_of(occ, level), span={"text_sha256": now_sha, "start": a, "end": b}) for a, b in spans])
    reasons = [] if snap.get("current") else ["snapshot is not the unit's current one, but these words are unchanged"]
    return result(RESOLVED, reasons=reasons, provision_key=pk, node=node, snapshot=p["snapshot"],
                  span={"text_sha256": now_sha, "start": s, "end": e}, quote=_clip(qs), quote_sha256=p["quote_sha256"],
                  quote_key=p["quote_key"], also_held=also or None, **_official(occ))


MAX_REF_DEPTH = 8


def resolve_record(rec, src, _chain=()):
    bad = record_errors(rec)
    ref = reference_of(rec)
    if ref is not None:
        return _resolve_reference(rec, ref, bad, src, _chain)
    if bad and not (isinstance(rec, dict) and isinstance(rec.get("places"), list)):
        return result(INVALID, reasons=bad)
    rs = [resolve_place(p, src) for p in rec["places"]]
    st = INVALID if bad else worst([r["status"] for r in rs])
    keys = {}
    for p, r in zip(rec["places"], rs):     # one record must not list one place twice
        if r["status"] == RESOLVED:
            k = (r["provision_key"], r["node"]["level"], r["node"]["unit"], r["span"]["start"], r["span"]["end"])
            keys[k] = keys.get(k, 0) + 1
    dup = sum(n - 1 for n in keys.values())
    if dup:
        bad.append("%d places listed twice" % dup)
        st = INVALID
    counts = {}
    for r in rs:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    return result(st, reasons=bad + ["%d places: %s" % (len(rs), ", ".join("%s %d" % kv for kv in sorted(counts.items())))],
                  places=rs, artefact=(rec.get("artefact") or {}).get("id"))


def _resolve_reference(rec, ref, bad, src, chain):
    """places_by_reference: the record passes only if every registered record of the target passes (transitively)."""
    me = (rec.get("artefact") or {}).get("id")
    if bad:
        return result(INVALID, reasons=bad, reference=ref, artefact=me)
    if ref in chain or len(chain) >= MAX_REF_DEPTH:
        return result(INVALID, reasons=["reference cycle or chain too long: " + " -> ".join(list(chain) + [ref])],
                      reference=ref, artefact=me)
    memo = getattr(src, "_ref_memo", None)
    if memo is not None and ref in memo:
        st, why = memo[ref]
    else:
        targets = src.records_by_id(ref) if hasattr(src, "records_by_id") else []
        if not targets:
            st, why = MISSING, ["the referenced record %s is not registered" % ref]
        else:
            rs = [resolve_record(t, src, tuple(chain) + ((me or "?"),)) for t in targets]
            st = worst([r["status"] for r in rs])
            why = ["%d record(s) of %s: %s" % (len(rs), ref, ", ".join(sorted({r["status"] for r in rs})))]
            if st != RESOLVED:
                why += [x for r in rs for x in r.get("reasons", [])][:4]
        if memo is not None:
            memo[ref] = (st, why)
    return result(st, reasons=["places by reference to " + ref] + why, reference=ref, places=[], artefact=me)


def char_span(text, start, end):
    """Characters -> UTF-8 bytes through the compiler's checked conversion (SPEC 6)."""
    try:
        return chars_to_bytes(text.encode("utf-8"), start, end)
    except IdentityError as e:
        raise ValueError(e.code)


# ---- one key ---------------------------------------------------------------------------------------------

LEGACY_SCHEMES = ("lint-prov", "lint-prov-bare", "lint-file", "layout-new", "ledger-key")


def legacy_candidates(key, cc=None, level=None, unit=None):
    """(scheme, value) pairs a legacy id can mean, most specific first (SPEC 5)."""
    k = key.strip()
    if k.startswith("r:") or (len(k) == 28 and all(c in "0123456789abcdef" for c in k)):
        return [("ledger-key", k)]
    if "|" in k:
        left, right = k.split("|", 1)
        if "/" in left:
            return [("lint-prov", k), ("lint-file", k), ("layout-new", k)]
        return [("lint-prov-bare", k)]
    if level and unit:
        return [("lint-prov", "%s/%s|%s" % (level, unit, k)), ("layout-new", "%s/%s|%s" % (level, unit, k)),
                ("lint-file", "%s/%s|%s" % (level, unit, k))]
    if cc:
        return [("lint-prov-bare", "%s|%s" % (cc, k))]
    return []


def resolve_key(key, src, level=None, unit=None, cc=None):
    kind = kind_of(key)
    if kind == "provision":
        occs = src.occurrences(key)
        if level:
            occs = [o for o in occs if o.get("level") == level]
        if unit:
            occs = [o for o in occs if o.get("unit") == unit]
        if not occs:
            return result(MISSING, reasons=["provision key not in key-store release %s%s" % (src.release, " at the named level/unit" if level or unit else "")])
        if len(occs) > 1:
            return result(AMBIGUOUS, reasons=["held in %d holdings: name --level/--unit" % len(occs)],
                          candidates=[node_of(o) for o in occs])
        o = occs[0]
        text = src.text(o["level"], o["unit"], o["prov_id"])
        if text is None:
            return result(MISSING, reasons=["node not in the held index"], candidates=[node_of(o)])
        tb = text.encode("utf-8")
        st = RESOLVED if sha256_hex(tb) == o.get("text_sha256") else STALE
        return result(st, reasons=[] if st == RESOLVED else ["held text differs from the key store"], provision_key=key,
                      node=node_of(o), snapshot=src.current_snapshot(o["level"], o["unit"]),
                      span={"text_sha256": sha256_hex(tb), "start": 0, "end": len(tb)}, quote=_clip(text), **_official(o))
    if kind == "quote":
        places = src.quote_places(key)
        if not places:
            return result(MISSING, reasons=["no registered record carries this quote key"])
        rs, seen = [], set()
        for p in places:
            r = resolve_place(p, src)
            sig = (p.get("provision_key"), p.get("level"), p.get("unit"), str(p.get("span")))
            if sig not in seen:
                seen.add(sig)
                rs.append(r)
        if len(rs) == 1:
            return rs[0]
        return result(AMBIGUOUS, reasons=["the quote key is registered at %d places" % len(rs)],
                      candidates=[r.get("node") or {"status": r["status"], "reasons": r["reasons"]} for r in rs])
    if kind == "legacy":
        tried = legacy_candidates(key, cc=cc, level=level, unit=unit)
        if not tried:
            return result(INVALID, reasons=["a bare prov_id needs --cc, or --level and --unit"])
        seen = []
        for scheme, value in tried:
            rows = src.aliases(scheme, value)
            if not rows:
                continue
            seen += ["%s %s: %s" % (scheme, value, r.get("status")) for r in rows
                     if r.get("status") not in ("resolved", "ambiguous", "retired")]
            pks = sorted({r["provision_key"] for r in rows if r.get("status") == "resolved" and r.get("provision_key")})
            amb = sorted({c for r in rows if r.get("status") == "ambiguous" for c in (r.get("candidates") or [])})
            retired = [r for r in rows if r.get("status") == "retired"]
            if len(pks) == 1 and not amb:
                r = resolve_key(pks[0], src, level=level, unit=unit)
                r["via_alias"] = {"scheme": scheme, "value": value}
                return r
            if pks or amb:
                return result(AMBIGUOUS, reasons=["%s %s names %d provision keys" % (scheme, value, len(set(pks) | set(amb)))],
                              candidates=sorted(set(pks) | set(amb)))
            if retired:
                return result(MISSING, reasons=["alias retired"], candidates=[r.get("provision_key") for r in retired])
        return result(MISSING, reasons=seen or ["not in the alias table: " + ", ".join("%s %s" % t for t in tried)])
    if kind in ("expression", "snapshot", "sha256", "store"):
        return result(INVALID, reasons=["a %s key names words or a state, not a place: give the provision key" % kind])
    return result(INVALID, reasons=["empty key"])
