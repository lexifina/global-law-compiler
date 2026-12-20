"""The span rule: zero-based, half-open UTF-8 byte offsets into ONE registered extracted
text (table 2). Never into a PDF, a scan or a word-processor file, never characters.
A PDF or a scan is cited through a derived text artefact: the text layer or the page
reading, registered with its extractor name and version, the digest of the extractor's
configuration, the digest of the parent bytes and a page map."""
from .canon import IdentityError, is_key, is_sha256, ordered, sha256_hex
from .keys import text_key

OFFSET_UNIT = "utf8-bytes"
METHODS = ("as_received", "markup_stripped", "text_layer", "page_reading")
PAGINATED = ("text_layer", "page_reading")
PAIR_FIELDS = ("old_text", "new_text", "old_start", "old_end", "new_start", "new_end", "method")


def _boundary(data, i):
    """True when offset i does not fall inside a UTF-8 sequence."""
    return i == len(data) or (data[i] & 0xC0) != 0x80


def _int(v):
    return type(v) is int


def _frozen_map(page_map):
    """The page map read exactly once into tuples of tuples (None: no map)."""
    if page_map is None:
        return ()
    what = "a page map is a list of (page, start, end)"
    return tuple(ordered(row, "bad_page_map", what) for row in ordered(page_map, "bad_page_map", what))


def text_record(text_bytes, source_bytes, extractor, config, method, page_map=None, acquisition=None):
    """Register one extracted text. A derived text (PDF text layer, page reading, stripped
    markup) carries the extractor name and version, its configuration digest, the parent
    digest and, when paginated, a page map covering the text exactly once."""
    if method not in METHODS:
        raise IdentityError("bad_method", str(method))
    name, _, version = extractor.partition("@") if type(extractor) is str else ("", "", "")
    if not name or not version:
        raise IdentityError("extractor_version", "extractor is name@version")
    if not is_sha256(config):
        raise IdentityError("extractor_config", "configuration digest required")
    if acquisition is not None and not is_key(acquisition, "acquisition"):
        raise IdentityError("bad_acquisition", "an acquisition key or nothing")
    text_bytes, source_bytes = bytes(text_bytes), bytes(source_bytes)
    th = text_key(text_bytes)
    sh = sha256_hex(source_bytes)
    if method == "as_received":
        if name != "identity" or th != sh:
            raise IdentityError("identity_text", "as received: identity extractor and text hash equal to source hash")
    pages = _frozen_map(page_map)
    if method in PAGINATED:
        _check_pages(text_bytes, pages)
    elif pages:
        raise IdentityError("bad_page_map", "page map only on paginated methods")
    return {"text_sha256": th, "source_sha256": sh, "acquisition": acquisition, "extractor": extractor,
            "extractor_config": config, "method": method, "offset_unit": OFFSET_UNIT, "bytes": len(text_bytes),
            "page_map": [list(p) for p in pages]}


def _check_pages(data, pages):
    if not pages:
        raise IdentityError("bad_page_map", "a paginated text needs a page map")
    pos, last_page = 0, 0
    for row in pages:
        if len(row) != 3 or not all(_int(v) for v in row):
            raise IdentityError("bad_page_map", "each row is three integers: page, start, end")
        page, start, end = row
        if page <= last_page or start != pos or end < start or end > len(data) or not _boundary(data, end):
            raise IdentityError("bad_page_map", f"page {page}: ({start},{end}) after offset {pos}")
        pos, last_page = end, page
    if pos != len(data):
        raise IdentityError("bad_page_map", f"covers {pos} of {len(data)} bytes")


def check_page_map(text_bytes, page_map):
    """Check a page map against its text; the map is read once. Returns it as lists."""
    pages = _frozen_map(page_map)
    _check_pages(bytes(text_bytes), pages)
    return [list(p) for p in pages]


def check_span(span, texts, unit=OFFSET_UNIT):
    """span = (text_sha256, start, end); texts = {text_sha256: bytes}. Zero width is allowed."""
    if unit != OFFSET_UNIT:
        raise IdentityError("span_unit", f"offsets are {OFFSET_UNIT}, got {unit}")
    try:
        th, start, end = span
    except (TypeError, ValueError):
        raise IdentityError("span_form", "a span is (text hash, start, end)")
    if not is_sha256(th) or th not in texts:
        raise IdentityError("span_unregistered_text", str(th)[:12])
    data = texts[th]
    if not (_int(start) and _int(end)):
        raise IdentityError("span_not_integer")
    if not 0 <= start <= end <= len(data):
        raise IdentityError("span_out_of_range", f"({start},{end}) in {len(data)} bytes")
    if not (_boundary(data, start) and _boundary(data, end)):
        raise IdentityError("span_utf8_boundary", f"({start},{end})")
    return bytes(data[start:end])


def chars_to_bytes(text_bytes, char_start, char_end):
    """The only way from character offsets to a span: a checked alignment on the text."""
    data = bytes(text_bytes)
    if not (_int(char_start) and _int(char_end)):
        raise IdentityError("span_not_integer", "character offsets")
    try:
        s = data.decode("utf-8")
    except UnicodeDecodeError:
        raise IdentityError("not_utf8", "character offsets need a UTF-8 text")
    if not 0 <= char_start <= char_end <= len(s):
        raise IdentityError("span_out_of_range", "character offsets")
    a = len(s[:char_start].encode("utf-8"))
    b = a + len(s[char_start:char_end].encode("utf-8"))
    if data[a:b].decode("utf-8") != s[char_start:char_end]:
        raise IdentityError("alignment_failed")
    return a, b


def _pair(row):
    """One interval pair as four exact integers, read once."""
    quad = ordered(row, "alignment_failed", "a pair is (old start, old end, new start, new end)")
    if len(quad) != 4 or not all(_int(v) for v in quad):
        raise IdentityError("alignment_failed", "a pair is four integers")
    return quad


def interval_pairs(old, new, pairs, method):
    """Changed extraction: verified old and new interval pairs. Every pair is non-empty,
    lies inside both texts on UTF-8 boundaries and holds the same bytes on both sides;
    an unverified pair is rejected, never stored. `pairs` is read exactly once."""
    old, new = bytes(old), bytes(new)
    if type(method) is not str or not method:
        raise IdentityError("alignment_failed", "method is a non-empty string")
    frozen = tuple(_pair(row) for row in ordered(pairs, "alignment_failed", "pairs is a list of pairs"))
    oh, nh = sha256_hex(old), sha256_hex(new)
    out = []
    for oa, ob, na, nb in frozen:
        ok = (0 <= oa < ob <= len(old) and 0 <= na < nb <= len(new) and ob - oa == nb - na
              and _boundary(old, oa) and _boundary(old, ob) and _boundary(new, na) and _boundary(new, nb)
              and old[oa:ob] == new[na:nb])
        if not ok:
            raise IdentityError("alignment_failed", f"({oa},{ob}) against ({na},{nb})")
        out.append({"old_text": oh, "new_text": nh, "old_start": oa, "old_end": ob,
                    "new_start": na, "new_end": nb, "method": method})
    return out


def _pair_row(p):
    """A stored pair row, checked for form; returns it as a tuple in PAIR_FIELDS order."""
    if type(p) is not dict or set(p) != set(PAIR_FIELDS):
        raise IdentityError("alignment_failed", "a pair row has exactly the pair fields")
    row = tuple(p[f] for f in PAIR_FIELDS)
    oh, nh, oa, ob, na, nb, method = row
    if not (is_sha256(oh) and is_sha256(nh) and all(_int(v) for v in (oa, ob, na, nb))
            and type(method) is str and method and 0 <= oa < ob and 0 <= na < nb and ob - oa == nb - na):
        raise IdentityError("alignment_failed", "malformed pair row")
    return row


def migrate_span(span, pairs, texts=None):
    """Move a span to the new text only when exactly one verified pair holds it whole.
    With `texts` ({text hash: bytes}) the pair is verified again on the bytes."""
    try:
        th, a, b = span
    except (TypeError, ValueError):
        raise IdentityError("span_form", "a span is (text hash, start, end)")
    if not is_sha256(th):
        raise IdentityError("span_unregistered_text", str(th)[:12])
    if not (_int(a) and _int(b)):
        raise IdentityError("span_not_integer")
    if not 0 <= a <= b:
        raise IdentityError("span_out_of_range", f"({a},{b})")
    rows = tuple(_pair_row(p) for p in ordered(pairs, "alignment_failed", "pairs is a list of pair rows"))
    hits = [r for r in rows if r[0] == th and r[2] <= a and b <= r[3]]
    if len(hits) != 1:
        raise IdentityError("unresolved_alignment", "not migrated: %d pairs hold the span" % len(hits))
    oh, nh, oa, ob, na, nb, _ = hits[0]
    out = (nh, na + a - oa, na + b - oa)
    if texts is not None:
        if oh not in texts or nh not in texts or bytes(texts[oh])[oa:ob] != bytes(texts[nh])[na:nb]:
            raise IdentityError("alignment_failed", "the pair does not hold on the registered texts")
        if check_span((oh, a, b), texts) != check_span(out, texts):
            raise IdentityError("alignment_failed", "the migrated span reads differently")
    return out
