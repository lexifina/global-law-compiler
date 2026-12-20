"""Provenance keys for the lint indexes (provenance fix, 17 Dec 2026; SPEC.md v1.1 of
work/provenance-fix). It puts IDENTITY.md into production over the lint index rows:

- the address `leg:<J>/<act_ident>#<label_path>`: no folder path enters it;
- the act identity: an official identifier where one exists (ELI, CELEX, a document-level
  official URL), otherwise a hash of the act's title or, failing that, of its words;
- the provision key `p:` in the registry's written form, minted in address order;
- the expression key (keys.pexpr_key), the quote key, the snapshot key and the span
  record of a quote (UTF-8 bytes, rule A2).

Nothing here reads the clock, the locale or the file system. It lives outside compiler/ids, whose
files are pinned by the adapters (landprov ident.BLOBS, scripts IDS_PIN): it uses the core, never changes it."""
import re
import unicodedata
from collections import Counter, defaultdict
from urllib.parse import parse_qsl, urlsplit

from compiler.ids.canon import IdentityError, digest, is_sha256, norm_text, sha256_hex
from compiler.ids.keys import pexpr_key
from compiler.ids.registry import key_token

PROV_SCHEMA = "glc-prov/1"
SNAPSHOT_FORM = "glc-snapshot/1"
LEVELS = ("national", "nat2", "sub", "local", "intl", "idx-fix", "jud")
ACT_BASES = ("eli", "celex", "url", "h", "t")
MIN_TITLE = 24            # a shorter title ("Anexa", "Regulament") never names an act alone
_ELI = re.compile(r"/eli/([^?#]+)", re.I)
_CELEX = re.compile(r"celex(?::|=|%3a)+([0-9a-z()_.\-]+)", re.I)
_DIGIT = re.compile(r"[0-9]")
_ROLES = ("witness", "context", "definition", "whole")
_ARTEFACTS = ("lean_theorem", "z3_check", "counted_error")
_SCOPES = ("provision", "act", "mirror", "none")


def jurisdiction(level, meta):
    """SPEC 1: national -> cc; nat2 -> parent_cc (else the country prefix of its cc); sub, local,
    intl -> the unit's own cc; jud (courts units jud/index/<cc>-courts) -> its META cc, the country."""
    if level not in LEVELS:
        raise IdentityError("bad_level", str(level))
    cc = meta.get("parent_cc") if level == "nat2" else meta.get("cc")
    if level == "nat2" and not cc:
        # a nat2 unit whose META names no parent: its own code starts with the country ("bn-agc-subsidiary")
        m = re.match(r"([a-z]{2})-", str(meta.get("cc") or "").strip().lower())
        cc = m.group(1) if m else None
    if type(cc) is not str or not cc:
        raise IdentityError("no_jurisdiction", f"{level}: META has no {'parent_cc' if level == 'nat2' else 'cc'}")
    return cc.strip().lower()


def official_ident(url):
    """SPEC 2, steps 1-3: (basis, value) from an official URL, or None. A candidate only:
    the caller checks that no other act of the unit shares it (an annex held in its own
    folder often shares its parent's page)."""
    if type(url) is not str or not url.strip():
        return None
    url = url.strip()
    m = _ELI.search(url)
    if m:
        return "eli", "eli:" + m.group(1).strip("/").lower()
    m = _CELEX.search(url)
    if m:
        return "celex", "celex:" + m.group(1).upper()
    try:
        u = urlsplit(url)
    except ValueError:
        return None
    host = (u.hostname or "").lower()
    if not host or u.scheme.lower() not in ("http", "https"):
        return None
    if host.startswith("www."):
        host = host[4:]
    path = u.path.rstrip("/")
    query = sorted(parse_qsl(u.query, keep_blank_values=True))
    segs = [s for s in path.split("/") if s]
    has_id = any(_DIGIT.search(s) for s in segs) or any(_DIGIT.search(v) for _, v in query)
    if not has_id:
        return None   # a landing page names a collection, not an act
    q = "&".join(k + "=" + v for k, v in query)
    return "url", "url:" + host + path + ("?" + q if q else "")


def head_ident(j, title):
    """SPEC 2, step 4: hash of the normalised title (None when it is too short)."""
    t = norm_text(title) if type(title) is str else ""
    if len(t) < MIN_TITLE:
        return None
    return "h:" + digest("act-head", [j, t])[:24]


def text_ident(j, text_hashes):
    """SPEC 2, step 5 (v1.5): hash of the multiset of the act's text hashes (text_sha256), sorted.
    Neither the order of the files (which a folder move or a rename can change) nor a title
    (which a re-index may add) enters it: only the exact bytes of the provisions."""
    hs = sorted(text_hashes)
    if not all(is_sha256(h) for h in hs):
        raise IdentityError("bad_text_hash", "an act's text identity is made of text hashes")
    return "t:" + digest("act-text", [j] + hs)[:24]


def plan_act_idents(j, acts):
    """SPEC 2, steps 1-4 for one unit. acts: every act row of the unit (act_id, title,
    official_url). Gives act_id -> (act_ident or None, basis, flags); None with basis `t`
    means step 5: the identity is text_ident() over the act's expression keys.
    Uniqueness is counted over all the act rows given, so their order never matters."""
    acts = sorted(acts, key=lambda a: a["act_id"])
    off = {a["act_id"]: official_ident(a.get("official_url")) for a in acts}
    off_count = Counter(v[1] for v in off.values() if v)
    heads = {a["act_id"]: head_ident(j, a.get("title")) for a in acts}
    head_count = Counter(h for h in heads.values() if h)
    out = {}
    for a in acts:
        aid, o, flags = a["act_id"], off[a["act_id"]], []
        if o and off_count[o[1]] == 1:
            out[aid] = (o[1], o[0], ())
            continue
        if o:
            flags.append(o[0] + "_shared")
        h = heads[aid]
        if h and head_count[h] == 1:
            out[aid] = (h, "h", tuple(flags))
            continue
        if h:
            flags.append("title_shared")
        out[aid] = (None, "t", tuple(flags))
    return out


def assign_act_idents(j, acts):
    """SPEC 2 for one unit. acts: dicts with act_id, title, official_url and text_hashes
    (text_sha256 of the provisions in seq order). Gives act_id -> (act_ident, basis, flags); flags carry
    `dup_in_unit` where two acts of the unit end with one identity (an act held twice)."""
    acts = list(acts)
    plan = plan_act_idents(j, acts)
    out = {}
    for a in acts:
        ident, basis, flags = plan[a["act_id"]]
        if ident is None:
            ident = text_ident(j, a.get("text_hashes") or ())
        out[a["act_id"]] = [ident, basis, list(flags)]
    same = Counter(v[0] for v in out.values())
    for v in out.values():
        if same[v[0]] > 1:
            v[2].append("dup_in_unit")
    return {k: (v[0], v[1], tuple(v[2])) for k, v in out.items()}


def label_path(path):
    """SPEC 3: the index `path` list joined by '/'."""
    if type(path) is str:
        return path
    parts = list(path or ())
    if not all(type(p) is str and p for p in parts):
        raise IdentityError("bad_label_path", repr(parts)[:80])
    return "/".join(parts)


def disambiguate(rows):
    """SPEC 3 for one act. rows: (label_path, text_sha256) in seq order. Gives, per row,
    (suffix, flags). A label path unique in the act takes no suffix; a repeated one takes
    `~b<12 hex>` of its text hash; equal texts too take `~<k>` by order among the equal ones."""
    rows = list(rows)
    by_label = Counter(lp for lp, _ in rows)
    seen = Counter()
    by_words = Counter((lp, e) for lp, e in rows if by_label[lp] > 1)
    out = []
    for lp, e in rows:
        if by_label[lp] == 1:
            out.append(("", ()))
            continue
        suf = "~b" + e.split(":", 1)[-1][:12]
        if by_words[(lp, e)] > 1:
            seen[(lp, e)] += 1
            out.append((suf + "~" + str(seen[(lp, e)]), ("repeated_label", "positional")))
        else:
            out.append((suf, ("repeated_label",)))
    return out


def address(j, act_ident, lpath, suffix=""):
    if not (j and act_ident and type(lpath) is str):
        raise IdentityError("bad_address", "jurisdiction, act identity and label path are required")
    return "leg:" + j + "/" + act_ident + "#" + lpath + suffix


_SEPARATORS = re.compile("[\u001c-\u001f]")


def norm_text_fast(s):
    """canon.norm_text, exactly, about twice as fast on long texts: str.split() splits on
    the same Unicode White_Space set (15.0.0) except U+001C..U+001F, which the canonical
    rule keeps; a text holding one of those takes the canonical path."""
    s = unicodedata.normalize("NFC", s)
    if _SEPARATORS.search(s):
        return norm_text(s)
    return " ".join(s.split())


def expression_key(text):
    """SPEC 6: the expression key of a node text as indexed (= keys.pexpr_key(text))."""
    return "e:" + digest("pexpr", [norm_text_fast(text if type(text) is str else "")])


def provision_key(serial):
    """SPEC 4: the written form of the serial-th provision mint (serials from 1)."""
    if type(serial) is not int or serial < 1:
        raise IdentityError("bad_serial", repr(serial))
    return key_token("provision", serial)


def mint_in_order(addresses, start=1):
    """SPEC 4, generation 1: distinct addresses in UTF-8 byte order, keys from `start`.
    Gives (serial, key, address)."""
    seq = sorted(set(addresses), key=lambda a: a.encode("utf-8"))
    for i, a in enumerate(seq, start):
        yield i, provision_key(i), a


def quote_key(quote):
    """SPEC 6: `k:` + digest of the normalised quote (canon.norm_text)."""
    if type(quote) is not str:
        raise IdentityError("bad_quote", "a quote is a string")
    return "k:" + digest("quote", [norm_text(quote)])


def quote_record(node_text, start, end):
    """SPEC 6: a quote as a span of UTF-8 bytes of the node text, with its hashes.
    Refuses a span outside the text or inside a UTF-8 sequence."""
    b = node_text.encode("utf-8")
    if not (type(start) is int and type(end) is int and 0 <= start <= end <= len(b)):
        raise IdentityError("span_range", f"[{start}, {end}) in {len(b)} bytes")
    for i in (start, end):
        if i < len(b) and (b[i] & 0xC0) == 0x80:
            raise IdentityError("span_boundary", f"offset {i} is inside a UTF-8 sequence")
    q = b[start:end]
    quote = q.decode("utf-8")
    return {"span": {"text_sha256": sha256_hex(b), "start": start, "end": end},
            "quote": quote, "quote_sha256": sha256_hex(q), "quote_key": quote_key(quote)}


def find_quote(node_text, quote):
    """The span of an exact quote in a node text, only when it occurs once; else None."""
    i = node_text.find(quote)
    if i < 0 or node_text.find(quote, i + 1) >= 0:
        return None
    s = len(node_text[:i].encode("utf-8"))
    return quote_record(node_text, s, s + len(quote.encode("utf-8")))


def _snapshot_item(lp, th):
    if not is_sha256(th):
        raise IdentityError("bad_text_hash", repr(th)[:80])
    return (label_path(lp) + "\x1f" + th).encode("utf-8")


def snapshot_key(level, unit, rows):
    """SPEC 7: rows are (label_path, text_sha256) of every provision of one unit index.
    Path-free and order-free; any change of a text or a label changes it. Items are hashed
    as UTF-8 bytes in byte order, so a label in any normal form is taken as it is."""
    items = sorted(_snapshot_item(lp, th) for lp, th in rows)
    return "s:" + digest("snapshot", [SNAPSHOT_FORM, level, unit, len(items)] + items)


def snapshot_key_sorted(level, unit, n, items):
    """The same key from `n` items (bytes of label_path + 0x1F + text_sha256) that the
    caller streams in byte order: for indexes too large to hold. Same bytes as digest()."""
    import hashlib
    import struct
    from compiler.ids.canon import HASH_ENCODING, check_runtime
    check_runtime()
    d = b"snapshot"
    h = hashlib.sha256()
    h.update(HASH_ENCODING.encode("ascii") + b"\x00" + struct.pack(">I", len(d)) + d)
    h.update(struct.pack(">I", 4 + n))
    for p in (SNAPSHOT_FORM.encode(), level.encode("utf-8"), unit.encode("utf-8"), str(n).encode("ascii")):
        h.update(struct.pack(">Q", len(p)) + p)
    seen, last = 0, None
    for b in items:
        b = bytes(b)
        if last is not None and b < last:
            raise IdentityError("snapshot_order", "items must come in byte order")
        h.update(struct.pack(">Q", len(b)) + b)
        seen, last = seen + 1, b
    if seen != n:
        raise IdentityError("snapshot_count", f"{seen} items, {n} announced")
    return "s:" + h.hexdigest()


_PLACE_REQUIRED = ("provision_key", "address", "expression_key", "text_sha256", "snapshot", "level",
                   "unit", "span", "quote_sha256", "quote_key")


def check_record(rec):
    """SPEC 8: the form of a glc-prov/1 record (not its resolution: that is the resolver's).
    Gives a list of problems; an empty list means the form is right."""
    from compiler.ids.canon import is_key, is_minted
    bad = []
    if type(rec) is not dict or rec.get("schema") != PROV_SCHEMA:
        return ["schema"]
    art = rec.get("artefact")
    if type(art) is not dict or art.get("kind") not in _ARTEFACTS or not art.get("id"):
        bad.append("artefact")
    if not is_key(rec.get("store"), "manifest"):
        bad.append("store")
    places = rec.get("places")
    if type(places) is not list or not places:
        return bad + ["places"]
    if type(art) is dict and art.get("kind") == "counted_error" \
            and sum(1 for p in places if type(p) is dict and p.get("role") == "witness") != 1:
        bad.append("error_needs_one_witness")
    for i, p in enumerate(places):
        if type(p) is not dict:
            bad.append(f"place{i}")
            continue
        for f in _PLACE_REQUIRED:
            if p.get(f) in (None, ""):
                bad.append(f"place{i}.{f}")
        if p.get("provision_key") and not is_minted(p["provision_key"], "provision"):
            bad.append(f"place{i}.provision_key_form")
        if p.get("expression_key") and not is_key(p["expression_key"], "pexpr"):
            bad.append(f"place{i}.expression_key_form")
        if p.get("address") and not str(p["address"]).startswith("leg:"):
            bad.append(f"place{i}.address_form")
        if p.get("level") and p["level"] not in LEVELS:
            bad.append(f"place{i}.level")
        if p.get("snapshot") and not re.fullmatch(r"s:[0-9a-f]{64}", str(p["snapshot"])):
            bad.append(f"place{i}.snapshot_form")
        if p.get("quote_key") and not re.fullmatch(r"k:[0-9a-f]{64}", str(p["quote_key"])):
            bad.append(f"place{i}.quote_key_form")
        sp = p.get("span")
        if sp is not None and not (type(sp) is dict and is_sha256(sp.get("text_sha256"))
                                   and type(sp.get("start")) is int and type(sp.get("end")) is int
                                   and 0 <= sp["start"] <= sp["end"]):
            bad.append(f"place{i}.span_form")
        if p.get("role") is not None and p["role"] not in _ROLES:
            bad.append(f"place{i}.role")
        if p.get("official_scope") is not None and p["official_scope"] not in _SCOPES:
            bad.append(f"place{i}.official_scope")
        if p.get("span_basis") is not None and p["span_basis"] not in ("recorded", "reader_position"):
            bad.append(f"place{i}.span_basis")      # SPEC v1.4: required by the gate for repeated quotes
        if "quote" in p and p.get("quote_sha256") and type(p["quote"]) is str \
                and sha256_hex(p["quote"].encode("utf-8")) != p["quote_sha256"]:
            bad.append(f"place{i}.quote_hash")
    return bad


def unit_addresses(level, meta, acts, provisions):
    """One unit, end to end (SPEC 1-3, 6). acts: dicts (act_id, title, official_url);
    provisions: dicts (prov_id, act_id, seq, path, text) in any order. Gives one dict per
    provision with address, expression key, act identity and flags."""
    j = jurisdiction(level, meta)
    rows = sorted(provisions, key=lambda r: (r["act_id"], r["seq"], r["prov_id"]))
    by_act = defaultdict(list)
    for r in rows:
        r = dict(r)
        r["label_path"] = label_path(r["path"])
        r["expression_key"] = expression_key(r.get("text"))
        r["text_sha256"] = sha256_hex((r.get("text") or "").encode("utf-8"))
        by_act[r["act_id"]].append(r)
    act_rows = {a["act_id"]: a for a in acts}
    for aid in by_act:
        act_rows.setdefault(aid, {"act_id": aid, "title": None, "official_url": None})
    idents = assign_act_idents(j, [dict(a, text_hashes=[r["text_sha256"] for r in by_act.get(aid, ())])
                                   for aid, a in act_rows.items()])
    out = []
    for aid, rs in by_act.items():
        ident, basis, aflags = idents[aid]
        for r, (suf, flags) in zip(rs, disambiguate((r["label_path"], r["text_sha256"]) for r in rs)):
            r.update(jurisdiction=j, act_ident=ident, act_basis=basis,
                     address=address(j, ident, r["label_path"], suf), flags=tuple(aflags) + tuple(flags))
            out.append(r)
    return out


# --- Sub-provision keys (W15 with K1, 18 Dec 2026; SPEC v1.6 draft) ---------------------------------------
# A paragraph, point, letter, indent or heading inside an indexed provision is addressed below the provision:
# sub_key = <article p:> + "/" + steps, address = <article address> + "/" + steps. Nothing is minted; a glc-prov/1
# place keeps provision_key = the article p: and carries sub_key as an optional field (its span inside the sub-node).
SUB_UNITS = ("par", "pt", "let", "rom", "ind", "hd")
_SUB_LEAD = re.compile(r"^[\s§(（\[]+")
_SUB_TAIL = re.compile(r"[\s)）\].:\-–—°º]+$")
_SUB_ORD = re.compile(r"(?<=\d)\.?(?:er|º|°|o)$")


def sub_step(unit, label=None, counted=None):
    """One step below a provision: (step, flags). `label` as printed ('(2)', 'b)', '1°', 'II.-', '§ 1er.', '２');
    `counted` = the 1-based position among its siblings when nothing is printed (indents): step `<unit>:_<k>`,
    flag `positional` (SPEC 3). Normalisation: NFKC; leading brackets and the unit sign and trailing brackets, stops,
    dashes and degree signs dropped; white space removed; '^' -> '-'; an ordinal ending after a digit dropped;
    letters and lower-case roman numerals lower-cased, an all-upper-case label kept."""
    if unit not in SUB_UNITS:
        raise IdentityError("bad_sub_unit", repr(unit)[:40])
    if unit == "hd":
        if label is not None or counted is not None:
            raise IdentityError("bad_sub_step", "a heading step takes no label")
        return "hd", ()
    if counted is not None:
        if label is not None or type(counted) is not int or counted < 1:
            raise IdentityError("bad_sub_step", "counted is a position from 1, without a label")
        return unit + ":_" + str(counted), ("positional",)
    if type(label) is not str:
        raise IdentityError("bad_sub_step", "a label or a counted position is required")
    s = unicodedata.normalize("NFKC", label)
    s = _SUB_TAIL.sub("", _SUB_LEAD.sub("", s))
    s = re.sub(r"\s+", "", s).replace("^", "-")
    s = _SUB_ORD.sub("", s)
    if not s or "/" in s or "#" in s or "~" in s:
        raise IdentityError("bad_sub_step", repr(label)[:40])
    if not s.isupper():
        s = s.lower()
    return unit + ":" + s, ()


def sub_key(provision_key, steps, repeated_sha256=None):
    """`p:…/par:2/let:b`; a step path repeated under one parent takes `~b<first 12 hex of its own bytes>`."""
    if not (type(provision_key) is str and provision_key.startswith("p:") and "/" not in provision_key):
        raise IdentityError("bad_sub_key", "the article's minted p: is required")
    if not steps or not all(type(x) is str and x and "/" not in x for x in steps):
        raise IdentityError("bad_sub_key", "steps are non-empty strings")
    out = provision_key + "/" + "/".join(steps)
    if repeated_sha256 is not None:
        if not re.fullmatch(r"[0-9a-f]{64}", repeated_sha256 or ""):
            raise IdentityError("bad_sub_key", "repeated_sha256 is 64 hex")
        out += "~b" + repeated_sha256[:12]
    return out


def sub_address(provision_address, steps):
    if not (type(provision_address) is str and provision_address.startswith("leg:") and "#" in provision_address):
        raise IdentityError("bad_sub_address", "the article's address is required")
    return provision_address + "/" + "/".join(steps)
