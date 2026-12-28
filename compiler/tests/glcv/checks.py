"""Integrity checks. Each check returns a Result: check name, ok, numerator (items passing),
denominator (items checked), examples (first failures). A check with ok=False is a hard failure
unless the acceptance profile gives it a share threshold (accept.py)."""
import hashlib, re
from collections import defaultdict
from . import spec, keys

class Result(dict):
    def __init__(self, check, num, den, examples, ok=None):
        fails = den - num
        super().__init__(check=check, ok=(fails == 0) if ok is None else ok,
                         num=max(num, 0), den=den, examples=examples[:5])

def segs(n):
    out = []
    for s in n.get("segments") or []:
        if isinstance(s, dict):
            out.append((s.get("text"), s.get("start"), s.get("end"), s.get("role")))
        else:
            s = list(s) + [None] * (4 - len(s))
            out.append((s[0], s[1], s[2], s[3]))
    return out

class Index:
    """Per-bundle lookups built once."""
    def __init__(self, b):
        self.b = b
        self.nodes = b.rows("node")
        self.by_key = {}
        self.dup_keys = []
        for n in self.nodes:
            k = n.get("node_key")
            if k in self.by_key:
                self.dup_keys.append(k)
            self.by_key[k] = n
        self.children = defaultdict(list)
        for n in self.nodes:
            if n.get("parent_key"):
                self.children[n["parent_key"]].append(n)
        for v in self.children.values():
            v.sort(key=lambda x: (x.get("ord") is None, x.get("ord") or 0))
        self.trees = {t.get("tree_id"): t for t in b.rows("tree")}
        self.tree_nodes = defaultdict(list)
        for n in self.nodes:
            self.tree_nodes[n.get("tree_id")].append(n)
        self.texts = {t.get("text_sha256"): t for t in b.rows("text")}
        self.derived_from = {bare(t.get("source_sha256")) for t in b.rows("text")
                             if isinstance(t.get("source_sha256"), str)}
        self.sources = {s.get("source_sha256"): s for s in b.rows("source")}
        self.acq = {a.get("acquisition_id"): a for a in b.rows("acquisition")}
        self._own = {}

    def text_bytes(self, h):
        return self.b.blobs.get(h)

    def extent(self, n, _depth=0):
        """Where the node lies. Plain segments are its extent. When its segments are role-marked
        own-word pieces (lead_in, between, closing), the extent in each text is their hull, which
        must hold the children."""
        sg = segs(n)
        if not any(r for *_, r in sg):
            return [(t, s, e) for t, s, e, _ in sg]
        hull = {}
        for t, s, e, _ in sg:
            if not isinstance(s, int) or not isinstance(e, int):
                return [(t, s, e) for t, s, e, _ in sg]
            a, b = hull.get(t, (s, e))
            hull[t] = (min(a, s), max(b, e))
        if _depth < 200:  # a node with only a lead_in (or closing) still holds its children
            for c in self.children.get(n.get("node_key"), []):
                for t, s, e in self.extent(c, _depth + 1):
                    if isinstance(s, int) and isinstance(e, int) and t in hull:
                        a, b = hull[t]
                        hull[t] = (min(a, s), max(b, e))
        return [(t, a, b) for t, (a, b) in hull.items()]

    def own_pieces(self, n):
        """Byte ranges of the node's extent with the children's extents taken out."""
        k = n.get("node_key")
        if k in self._own:
            return self._own[k]
        cut = defaultdict(list)
        for c in self.children.get(k, []):
            for t, s, e in self.extent(c):
                cut[t].append((s, e))
        out = []
        rsegs = [(t, s, e) for t, s, e, r in segs(n) if r is not None]
        # a node with role-marked segments owns exactly those segments; bytes of its extent in
        # neither a role segment nor a child are owned by no node (an unclassified interval)
        for t, s, e in (rsegs or self.extent(n)):
            if not isinstance(s, int) or not isinstance(e, int):
                continue
            pos = s
            for cs, ce in sorted(x for x in cut[t] if isinstance(x[0], int)):
                if ce <= pos or cs >= e:
                    continue
                if cs > pos:
                    out.append((t, pos, cs))
                pos = max(pos, ce)
            if pos < e:
                out.append((t, pos, e))
        self._own[k] = out
        return out

    def own_words(self, n):
        parts = []
        for t, s, e in self.own_pieces(n):
            data = self.text_bytes(t)
            if data is not None:
                parts.append(data[s:e].decode("utf-8", "replace"))
        return " ".join(parts)

    def work_of(self, tree):
        if tree.get("work"):
            return tree["work"]
        rmap = self.__dict__.get("_rendition_work")
        if rmap is None:                 # first rendition row per id wins, as the scan did
            rmap = {}
            for r in self.b.rows("rendition"):
                rmap.setdefault(r.get("rendition_id"), r.get("work"))
            self._rendition_work = rmap
        return rmap.get(tree.get("rendition"))

    def ord_path(self, n, limit=10000):
        path = []
        cur = n
        while cur is not None and limit:
            path.append(cur.get("ord"))
            cur = self.by_key.get(cur.get("parent_key")) if cur.get("parent_key") else None
            limit -= 1
        return list(reversed(path)) if limit else None

def sha(b):
    return hashlib.sha256(b).hexdigest()

def bare(h):
    return h.split(":", 1)[1] if isinstance(h, str) and ":" in h else h

def _empty(v):
    return v is None or v == "" or v == [] or v == {}

def _blank(v):
    """Empty, or a string of white space only."""
    return _empty(v) or (isinstance(v, str) and not v.strip())

# ---- check 1: inventory and provenance -------------------------------------------------
def c01_source_hash(ix):
    bad, rows = [], ix.b.rows("source")
    for s in rows:
        h, w = s.get("source_sha256"), s.get("withdrawn")
        if isinstance(w, dict) and w.get("text_retained") is False:
            if (not isinstance(h, str) or not re.fullmatch(r"(?:sha256:)?[0-9a-f]{64}", h)
                    or type(s.get("bytes")) is not int or s["bytes"] < 0 or _tombstone(ix, s, w)):
                bad.append(h)
            continue
        data = ix.b.blobs.get(bare(h))
        if data is None or sha(data) != bare(s.get("source_sha256")) or len(data) != s.get("bytes"):
            bad.append(s.get("source_sha256"))
    return Result("C01_source_hash", len(rows) - len(bad), len(rows), bad)

def c01_text_hash(ix):
    bad, rows = [], ix.b.rows("text")
    for t in rows:
        data = ix.b.blobs.get(bare(t.get("text_sha256")))
        why = None
        if data is None:
            why = "no bytes"
        elif sha(data) != bare(t.get("text_sha256")):
            why = "hash"
        else:
            try:
                s = data.decode("utf-8")
                import unicodedata
                if b"\r" in data or unicodedata.normalize("NFC", s) != s:
                    why = "not NFC/LF"
            except UnicodeDecodeError:
                why = "not utf-8"
        if t.get("source_sha256") not in ix.sources:
            why = why or "source not registered"
        a = ix.acq.get(t.get("acquisition"))
        if a is None or a.get("source_sha256") != t.get("source_sha256"):
            why = why or "acquisition not of this source"
        if why:
            bad.append((t.get("text_sha256"), why))
    return Result("C01_text_hash", len(rows) - len(bad), len(rows), bad)

def c01_replay_source(ix):
    """as_received / markup-free texts: the text must replay from the source bytes."""
    import unicodedata
    bad, n = [], 0
    for t in ix.b.rows("text"):
        if t.get("method") != "as_received":
            continue
        n += 1
        src = ix.b.blobs.get(bare(t.get("source_sha256")))
        txt = ix.b.blobs.get(bare(t.get("text_sha256")))
        try:
            rep = unicodedata.normalize("NFC", src.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")).encode()
        except Exception:
            rep = None
        if rep is None or txt is None or rep != txt:
            bad.append(t.get("text_sha256"))
    return Result("C01_replay_source", n - len(bad), n, bad)

_UTC = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d{1,9})?Z")

def utc_instant(v):
    """YYYY-MM-DDTHH:MM:SS[.f]Z in ASCII digits, a real calendar day and clock time (no leap-second
    or era forms)."""
    import datetime
    if not isinstance(v, str) or not v.isascii() or not _UTC.fullmatch(v):
        return False
    try:
        datetime.datetime.strptime(v[:19], "%Y-%m-%dT%H:%M:%S")
        return True
    except ValueError:
        return False

def calendar_day(v):
    """YYYY-MM-DD in ASCII digits, a real calendar day."""
    import datetime
    if not isinstance(v, str) or not v.isascii() or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
        return False
    try:
        datetime.date.fromisoformat(v)
        return True
    except ValueError:
        return False

def day_retrieval(a):
    """The row states its retrieval as a calendar day, with that precision, in a holding of the closed
    list spec.DAY_PRECISION_HOLDINGS, and claims no time."""
    return (a.get("holding") in spec.DAY_PRECISION_HOLDINGS and a.get("retrieved_precision") == "day"
            and calendar_day(a.get("retrieved_on")) and a.get("retrieved_at") is None)

def c01_acquisition(ix):
    bad, rows = [], ix.b.rows("source")
    by_src = defaultdict(list)
    for a in ix.b.rows("acquisition"):
        by_src[a.get("source_sha256")].append(a)
    closed = False
    for s in rows:
        acqs = by_src.get(s.get("source_sha256"))
        if not acqs:
            bad.append((s.get("source_sha256"), "no acquisition"))
            continue
        for a in acqs:
            lic = a.get("licence")
            if not isinstance(lic, str) or lic.strip().lower() in spec.UNKNOWN_LICENCE:
                closed = True
            if _blank(a.get("retrieved_from")) and _blank(a.get("commit")) and _blank(a.get("release")):
                bad.append((a.get("acquisition_id"), "no retrieval detail"))
            # table 31: the row key is built from the commit, the release or the retrieval time,
            # so a file held from neither a commit nor a release states when it was fetched
            # (a holding of the closed day list may state the day it was fetched, marked as a day)
            if _blank(a.get("commit")) and _blank(a.get("release")) and _blank(a.get("retrieved_at")) \
                    and not day_retrieval(a):
                bad.append((a.get("acquisition_id"), "no commit, release or retrieval time (UTC)"))
            for f in ("retrieved_at", "observed_on"):
                if f in a and a[f] is not None and not utc_instant(a[f]):
                    bad.append((a.get("acquisition_id"), f + " not a UTC instant"))
            if ("retrieved_on" in a or "retrieved_precision" in a) and not day_retrieval(a):
                bad.append((a.get("acquisition_id"), "retrieved_on is not a day of a day-precision holding"))
    for a in ix.b.rows("acquisition"):
        if a.get("source_sha256") not in ix.sources:
            bad.append((a.get("acquisition_id"), "acquisition of unregistered bytes"))
    if closed and ix.b.manifest.get("releasable"):
        bad.append(("manifest", "releasable with unknown licence"))
    den = len(rows) + len(ix.b.rows("acquisition"))
    return Result("C01_acquisition", den - len(bad), den, bad)

def c01_replacement(ix):
    bad, rows = [], ix.b.rows("source")
    for s in rows:
        r, k = s.get("replaces"), s.get("replacement_kind")
        if (r is None) != (k is None) or (r is not None and r not in ix.sources) or r == s.get("source_sha256"):
            bad.append(s.get("source_sha256"))
        w = s.get("withdrawn")
        if w is not None:
            why = _tombstone(ix, s, w)
            if why:
                bad.append((s.get("source_sha256"), why))
    return Result("C01_replacement", len(rows) - len(bad), len(rows), bad)

TOMB_BASIS = {"publisher", "first_seen_absent"}
TOMB_REASON = {"anonymisation", "publisher_removed", "court_order", "duplicate", "licence", "unknown"}

def _tombstone(ix, s, w):
    """Table 13 withdrawal record: observed_at a UTC instant; date_basis in the closed list;
    document named; reason in the closed list; text_retained a real boolean; on a calendar date
    (required when the publisher dated it); a legacy date key, when present, is a calendar date.
    text_retained false means the withdrawn bytes are no longer held."""
    if not isinstance(w, dict):
        return "withdrawal is not a record"
    errs = []
    if not utc_instant(w.get("observed_at")):
        errs.append("observed_at not a UTC instant")
    if not isinstance(w.get("date_basis"), str) or w.get("date_basis") not in TOMB_BASIS:
        errs.append("date_basis not in the list")
    if not isinstance(w.get("document"), str) or _blank(w.get("document")):
        errs.append("no document")
    if not isinstance(w.get("reason"), str) or w.get("reason") not in TOMB_REASON:
        errs.append("reason not in the list")
    if not isinstance(w.get("text_retained"), bool):
        errs.append("text_retained not a boolean")
    if "on" in w and w["on"] is not None and not _calendar(w["on"]):
        errs.append("on not a calendar date")
    if w.get("date_basis") == "publisher" and _empty(w.get("on")):
        errs.append("publisher basis without on")
    if "date" in w and not _calendar(w["date"]):
        errs.append("date not a calendar date")
    if "reason_raw" in w and w["reason_raw"] is not None and not isinstance(w["reason_raw"], str):
        errs.append("reason_raw not text")
    if w.get("text_retained") is False:
        h = bare(s.get("source_sha256"))
        if h in ix.b.blobs or f"sha256:{h}" in ix.b.blobs:
            errs.append("text_retained false but the bytes are still held")
        if h in ix.derived_from:
            errs.append("text_retained false but derived text is registered")
    return "; ".join(errs)

def c01_inventory(ix):
    """Every source in the inventory (manifest.inventory, else all sources) has a text, and every
    text is turned into a tree or registered as not read: no unregistered streams."""
    inv = ix.b.manifest.get("inventory") or [s.get("source_sha256") for s in ix.b.rows("source")]
    text_of = defaultdict(list)
    for t in ix.b.rows("text"):
        text_of[t.get("source_sha256")].append(t.get("text_sha256"))
    used = set()
    for n in ix.nodes:
        for t, _, _ in ix.extent(n):
            used.add(t)
    nr = {r.get("document") for r in ix.b.rows("notread")}
    withdrawn = {s.get("source_sha256") for s in ix.b.rows("source") if s.get("withdrawn")}
    replaced = {s.get("replaces") for s in ix.b.rows("source") if s.get("replaces")}
    bad = []
    for h in inv:
        if h not in ix.sources:
            bad.append((h, "not registered")); continue
        if h in withdrawn or h in replaced:
            continue
        ts = text_of.get(h)
        if not ts and h not in nr:
            bad.append((h, "no text and not registered as not read")); continue
        for t in ts or []:
            form_of = ix.texts.get(t, {}).get("form_of")
            if t not in used and t not in nr and h not in nr and form_of not in used:
                bad.append((t, "text without tree or not-read row"))
    return Result("C01_inventory", len(inv) - len(bad), len(inv), bad)

# ---- check 2: schema and closed kinds -----------------------------------------------------
def c02_required(ix):
    bad, den = [], 0
    for t, fields in spec.REQUIRED.items():
        for r in ix.b.rows(t):
            den += 1
            miss = [f for f in fields if _empty(r.get(f)) and not (f == "ord" and r.get(f) == 0)]
            if miss:
                bad.append((t, miss, r.get(fields[0])))
    return Result("C02_required", den - len(bad), den, bad)

def c02_enums(ix):
    bad, den = [], 0
    for (t, f), key in spec.ENUM_FIELDS.items():
        allowed = spec.ENUMS[key]
        for r in ix.b.rows(t):
            if f in r and r[f] is not None:
                den += 1
                if not isinstance(r[f], str) or r[f] not in allowed:
                    bad.append((key, r[f]))
    for n in ix.nodes:
        den += 1
        if n.get("kind") not in spec.KINDS:
            bad.append(("node.kind", n.get("kind")))
        for _, _, _, role in segs(n):
            if role not in spec.ENUMS["segment.role"]:
                bad.append(("segment.role", role))
    return Result("C02_enums", den - len(bad), den, bad)

def c02_conditional(ix):
    """Conditional fields: label_raw empty only when counted; label_source set when label_raw set;
    parent_key empty only on the root; import_ref when imported; confidence for page_reading;
    page_map for paged methods; unparsed carries a reason; static_date for static references."""
    bad, den = [], 0
    for n in ix.nodes:
        den += 1
        ls, lr = n.get("label_source"), n.get("label_raw")
        if _empty(lr) and ls not in ("counted", None):
            bad.append((n.get("node_key"), "label_raw empty with label_source " + str(ls)))
        if not _empty(lr) and ls in (None, "counted"):
            bad.append((n.get("node_key"), "label_raw without a reading source"))
        if n.get("kind") == "unparsed" and _empty((n.get("ext") or {}).get("reason")) and _empty(n.get("reason")):
            bad.append((n.get("node_key"), "unparsed without reason"))
    for t in ix.b.rows("tree"):
        den += 1
        if t.get("origin") == "imported" and _empty(t.get("import_ref")):
            bad.append((t.get("tree_id"), "imported without import_ref"))
        if t.get("origin") == "built" and not _empty(t.get("import_ref")):
            bad.append((t.get("tree_id"), "built with import_ref"))
    for t in ix.b.rows("text"):
        den += 1
        if t.get("method") == "page_reading" and t.get("confidence") is None:
            bad.append((t.get("text_sha256"), "page_reading without confidence"))
        if t.get("method") in ("text_layer", "page_reading") and _empty(t.get("page_map")):
            bad.append((t.get("text_sha256"), "paged text without page_map"))
        elif t.get("page_map") is not None:
            why = _page_map(ix, t)
            if why:
                bad.append((t.get("text_sha256"), "page_map: " + why))
    for r in ix.b.rows("reference"):
        den += 1
        if r.get("temporal_mode") == "static" and _empty(r.get("static_date")):
            bad.append((r.get("from_key"), "static without static_date"))
    return Result("C02_conditional", den - len(bad), den, bad)

def _page_map(ix, t):
    """Table 2 page_map: a list of [page, start, end] triples of integers (never booleans), page at
    least 1 and strictly increasing, intervals contiguous from 0 to the text's length, every cut on
    a UTF-8 boundary of the text bytes."""
    pm = t.get("page_map")
    data = ix.b.blobs.get(t.get("text_sha256"))
    if data is None:
        data = ix.b.blobs.get(bare(t.get("text_sha256")))
    if not isinstance(pm, list) or not pm:
        return "not a nonempty list"
    pos, last = 0, 0
    for e in pm:
        if not isinstance(e, list) or len(e) != 3 or any(type(x) is not int for x in e):
            return "entry not three integers"
        pg, a, z = e
        if pg < 1 or pg <= last:
            return "pages not at least 1 and strictly increasing"
        if a != pos or z <= a:
            return "intervals not contiguous"
        if data is not None and (z > len(data) or (z < len(data) and (data[z] & 0xC0) == 0x80)):
            return "cut outside the text or inside a UTF-8 sequence"
        pos, last = z, pg
    if data is not None and pos != len(data):
        return "intervals do not end at the text length"
    return ""

def c02_content_model(ix):
    """Five content models: opaque and leaf have no children; containers have no own words
    (white space only); table has only row children, row only cell children."""
    bad = []
    for n in ix.nodes:
        k, ch = n.get("kind"), ix.children.get(n.get("node_key"), [])
        if (k in spec.OPAQUE or k in spec.LEAF) and ch:
            bad.append((n.get("node_key"), k, "has children"))
        if k in spec.CONTAINER and ch and ix.own_words(n).strip():
            # a container holds words only through child nodes (heading, note, ...)
            bad.append((n.get("node_key"), k, "container has own words"))
        if k == "table" and any(c.get("kind") not in ("row", "note", "heading") for c in ch):
            bad.append((n.get("node_key"), k, "table child not row"))
        if k == "row" and any(c.get("kind") != "cell" for c in ch):
            bad.append((n.get("node_key"), k, "row child not cell"))
        if k in spec.DECISION_KINDS and k != "decision":
            root = _root(ix, n)
            if root is not None and root.get("kind") != "decision":
                bad.append((n.get("node_key"), k, "decision kind in legislation tree"))
    return Result("C02_content_model", len(ix.nodes) - len(bad), len(ix.nodes), bad)

def _root(ix, n, limit=10000):
    cur = n
    while cur is not None and cur.get("parent_key") and limit:
        cur = ix.by_key.get(cur.get("parent_key")); limit -= 1
    return cur

def _own_words(ix, n):
    """True when the node's bytes outside its children hold a letter or digit beyond its printed
    label (the designation is not a lead-in)."""
    parts = []
    for t, s, e in ix.own_pieces(n):
        data = ix.text_bytes(t)
        if data is not None and isinstance(s, int) and isinstance(e, int):
            parts.append(data[s:e])
    own = b" ".join(parts).decode("utf-8", "replace").strip()
    lab = n.get("label_raw")
    lab = lab.strip() if isinstance(lab, str) else ""
    if lab and own.startswith(lab):
        own = own[len(lab):]
    return any(c.isalnum() for c in own)

def c02_roles(ix):
    """Segment roles: only on nodes with children and own words; a node with own words around
    children marks each own piece lead_in / between / closing in the right place."""
    bad, den = [], 0
    for n in ix.nodes:
        rs = [r for *_, r in segs(n) if r is not None]
        ch = ix.children.get(n.get("node_key"), [])
        holds = bool(ch) and n.get("kind") in spec.CONTAINER_WORDS
        if not rs and not holds:
            continue
        den += 1
        if not holds:
            bad.append((n.get("node_key"), "role on a node without children or words"))
            continue
        if not rs:   # table 2, segments: own words around children say which they are
            if _own_words(ix, n):
                bad.append((n.get("node_key"), "own words around children without role marks"))
            continue
        first_child = min((s for c in ch for _, s, _ in ix.extent(c) if isinstance(s, int)), default=None)
        last_child = max((e for c in ch for _, _, e in ix.extent(c) if isinstance(e, int)), default=None)
        for t, s, e, r in segs(n):
            if r == "lead_in" and first_child is not None and e > first_child:
                bad.append((n.get("node_key"), "lead_in after first child"))
            if r == "closing" and last_child is not None and s < last_child:
                bad.append((n.get("node_key"), "closing before last child"))
            if r == "between" and (first_child is None or s < first_child or e > last_child):
                bad.append((n.get("node_key"), "between outside the children"))
            if r is not None and any(ct == t and isinstance(cs, int) and cs < e and s < ce
                                     for c in ch for ct, cs, ce in ix.extent(c)):
                bad.append((n.get("node_key"), "own-word segment overlaps a child"))
    return Result("C02_roles", den - len(bad), den, bad)

# ---- check 3: byte replay and structural counts -----------------------------------------
def _boundary(data, i):
    return i == len(data) or (0 <= i < len(data) and (data[i] & 0xC0) != 0x80)

def span_fault(ix, t, s, e, empty_ok=True):
    """None when (text, start, end) is a place in a held text, else why not. Offsets are ints
    (never bool or float), 0 <= start <= end <= length, both on character boundaries."""
    data = ix.text_bytes(t) if isinstance(t, str) else None
    if data is None:
        return "text not held"
    if type(s) is not int or type(e) is not int:
        return "offsets are not integers"
    if not 0 <= s <= e <= len(data) or (s == e and not empty_ok):
        return "offsets outside the text"
    if not (_boundary(data, s) and _boundary(data, e)):
        return "offset inside a character"
    return None

def read_marks(ix):
    """The not-read rows that carry a span: (good, refused). good[text] = [(start, end, document)]
    for rows with a lawful non-empty span, a document and a reason; refused[text] = [why]."""
    good, refused = defaultdict(list), defaultdict(list)
    for r in ix.b.rows("notread"):
        sp = r.get("span")
        if not sp:
            continue
        if not isinstance(sp, (list, tuple)) or len(sp) != 3 or not isinstance(sp[0], str):
            refused[None].append("span is not [text, start, end]")
            continue
        d, why = r.get("document"), r.get("reason")
        bad = span_fault(ix, sp[0], sp[1], sp[2], empty_ok=False)
        if bad is None and not (isinstance(d, str) and d.strip()):
            bad = "no document"
        if bad is None and not (isinstance(why, str) and why.strip()):
            bad = "no reason"
        if bad:
            refused[sp[0]].append(bad)
        else:
            good[sp[0]].append((sp[1], sp[2], d))
    return good, refused

def gap_marked(marks, g, documents):
    """(credit, notes): a gap (text, start, end) is excused only by a lawful mark on the same text
    that covers it and whose document is one of `documents` (the tree's own sources or its id)."""
    good, refused = marks
    notes = set(refused.get(g[0], ()))
    for s, e, d in good.get(g[0], ()):
        if s <= g[1] and g[2] <= e:
            if d in documents or (d.startswith("sha256:") and d[7:] in documents and re.fullmatch("[0-9a-f]{64}", d[7:])):
                return True, []
            notes.add("document is not a source of this tree")
    return False, sorted(notes)

def c03_spans(ix):
    bad, den = [], 0
    for n in ix.nodes:
        sg = segs(n)
        if not sg:
            bad.append((n.get("node_key"), "no segments")); den += 1; continue
        for t, s, e, _ in sg:
            den += 1
            data = ix.text_bytes(t)
            if t not in ix.texts or data is None:
                bad.append((n.get("node_key"), "unknown text")); continue
            if not (isinstance(s, int) and isinstance(e, int) and 0 <= s <= e <= len(data)):
                bad.append((n.get("node_key"), "outside text", s, e)); continue
            if not (_boundary(data, s) and _boundary(data, e)):
                bad.append((n.get("node_key"), "not on a character boundary", s, e))
    return Result("C03_spans", den - len(bad), den, bad)

def c03_inside_parent(ix):
    bad, den = [], 0
    for n in ix.nodes:
        p = ix.by_key.get(n.get("parent_key")) if n.get("parent_key") else None
        if p is None:
            continue
        pe = ix.extent(p)
        for t, s, e in ix.extent(n):
            den += 1
            if not any(pt == t and isinstance(ps, int) and ps <= s and e <= pe_ for pt, ps, pe_ in pe):
                bad.append((n.get("node_key"), s, e))
    return Result("C03_inside_parent", den - len(bad), den, bad)

def member_space(ix, root, ch):
    """Children of a root that reads member files and repeats a text: node key -> member position, so that each
    copy of a repeated file is its own coordinate space (harness 23627460; H1, 18 Dec 2026). None (one space, as
    under any other parent) unless the root has no parent, lists distinct whole-number positions (ext.members),
    has one plain segment per position (no role) and a text at two or more positions, and every child names one of
    those positions (ext.member) and lies only in that position's text."""
    if root is None or root.get("parent_key") is not None:
        return None
    members, sg = (root.get("ext") or {}).get("members"), segs(root)
    if (not isinstance(members, list) or not members or any(type(m) is not int for m in members)
            or len(set(members)) != len(members) or len(sg) != len(members)
            or any(r or not isinstance(t, str) for t, _, _, r in sg)):
        return None
    texts = [t for t, *_ in sg]
    if len(set(texts)) == len(texts):
        return None
    text_of, out = dict(zip(members, texts)), {}
    for c in ch:
        m = (c.get("ext") or {}).get("member")
        if (type(m) is not int or m not in text_of or any(t != text_of[m] for t, *_ in segs(c))
                or any(t != text_of[m] for t, _, _ in ix.extent(c))):
            return None
        out[c.get("node_key")] = m
    return out

def c03_sibling_overlap(ix):
    """Siblings own disjoint bytes. Under a root that reads a repeated member file the children are compared per
    member position (member_space): equal bytes in two files are two places, overlap inside one copy still fails."""
    bad, den = [], 0
    for pk, ch in ix.children.items():
        space = member_space(ix, getattr(ix, "by_key", {}).get(pk), ch) or {}
        iv = sorted((space.get(c.get("node_key"), 0), t, s, e, c.get("node_key")) for c in ch
                    for t, s, e in ix.extent(c) if isinstance(s, int) and isinstance(e, int))
        den += len(iv)
        for a, b in zip(iv, iv[1:]):
            if a[:2] == b[:2] and b[2] < a[3] and not (a[2] == a[3] or b[2] == b[3]):
                bad.append((a[4], b[4]))
    return Result("C03_sibling_overlap", den - len(bad), den, bad)

def c03_ord(ix):
    """ord dense from 1 and unique among siblings; file_order siblings follow byte order."""
    bad, den = [], 0
    for pk, ch in ix.children.items():
        den += 1
        ords = [c.get("ord") for c in ch]
        if sorted(o for o in ords if isinstance(o, int)) != list(range(1, len(ch) + 1)):
            bad.append((pk, "ord not dense from 1", ords[:10])); continue
        fo = [c for c in ch if c.get("ord_source") == "file_order"]
        starts = [min((s for _, s, _ in ix.extent(c) if isinstance(s, int)), default=-1) for c in fo]
        if starts != sorted(starts):
            bad.append((pk, "file_order against byte order"))
    for t in ix.trees.values():
        r = ix.by_key.get(t.get("root_key"))
        den += 1
        if r is not None and r.get("ord") != 1:
            bad.append((r.get("node_key"), "root ord not 1"))
    return Result("C03_ord", den - len(bad), den, bad)

def replay_tree(ix, root):
    """Rebuild the root's bytes from the tree alone: each node's own pieces and its children's
    rebuilt bytes in position order, with the gaps between pieces taken from the text. Returns
    (rebuilt bytes per text, list of unclassified gap intervals)."""
    pieces = defaultdict(list)
    stack = [root]
    seen = set()
    while stack:
        n = stack.pop()
        if n.get("node_key") in seen:
            continue
        seen.add(n.get("node_key"))
        for t, s, e in ix.own_pieces(n):
            pieces[t].append((s, e))
        stack.extend(ix.children.get(n.get("node_key"), []))
    out, gaps = {}, []
    for t, s0, e0 in ix.extent(root):
        data = ix.text_bytes(t) or b""
        buf, pos = [], s0
        for s, e in sorted(pieces[t]):
            if s > pos:
                g = data[pos:s]
                if g.strip():
                    gaps.append((t, pos, s))
                buf.append(g)
            if e > pos:
                buf.append(data[max(s, pos):e])
                pos = e
        if pos < e0:
            g = data[pos:e0]
            if g.strip():
                gaps.append((t, pos, e0))
            buf.append(g)
        out[t] = b"".join(buf)
    return out, gaps

def c03_replay(ix):
    """Exact byte replay: the tree rebuilt from its nodes equals the registered text hash for each
    text it covers (root extent must be the whole text, leading/trailing white space aside), and
    every non-blank interval is covered by a node or a not-read span."""
    bad, den = [], 0
    marks = read_marks(ix)
    src_of = defaultdict(set)
    for x in ix.b.rows("text"):
        if isinstance(x.get("source_sha256"), str) and isinstance(x.get("text_sha256"), str):
            src_of[x["text_sha256"]].add(bare(x["source_sha256"]))
    for tid, t in ix.trees.items():
        den += 1
        root = ix.by_key.get(t.get("root_key"))
        if root is None:
            bad.append((tid, "no root")); continue
        rebuilt, gaps = replay_tree(ix, root)
        for txt, b_ in rebuilt.items():
            data = ix.text_bytes(txt) or b""
            if data.strip() != b_.strip() or sha(data) != bare(txt):
                bad.append((tid, "replay differs", txt))
        for g in gaps:
            docs = src_of[g[0]]
            if isinstance(t.get("source_sha256"), str):
                docs = docs & {bare(t["source_sha256"])}
            elif len(docs) != 1:
                docs = set()  # ambiguous provenance without a mapped or declared source
            docs = docs | {tid}
            ok, notes = gap_marked(marks, g, docs)
            if not ok:
                bad.append((tid, "unclassified interval", g, *notes))
    return Result("C03_replay", den - len(bad), den, bad)

def c03_counts(ix):
    """Structure counts against the file: each stated_count row (from the publisher's contents list,
    markup or numbering, read independently of the parse) must equal the parsed count of that kind."""
    bad, rows = [], ix.b.rows("stated_count")
    cnt = defaultdict(int)
    for n in ix.nodes:
        cnt[(n.get("tree_id"), n.get("kind"))] += 1
    for r in rows:
        got = cnt[(r.get("tree_id"), r.get("kind"))]
        if got != r.get("count"):
            bad.append((r.get("tree_id"), r.get("kind"), r.get("count"), got))
    return Result("C03_counts", len(rows) - len(bad), len(rows), bad)

# ---- check 4: identifiers, tree integrity, determinism ----------------------------------
def c04_unique(ix, corpus=None):
    """node_key unique in the bundle and across the corpus (other bundles' keys passed in as
    corpus: dict key -> (tree_id, ord path)); tree_id unique; a key seen elsewhere must name the
    same tree and path (same build), never another node."""
    bad = [(k, "duplicate node_key") for k in ix.dup_keys]
    seen = defaultdict(int)
    for t in ix.b.rows("tree"):
        seen[t.get("tree_id")] += 1
    bad += [(k, "duplicate tree_id") for k, v in seen.items() if v > 1]
    for kind in ("acquisition", "decision"):
        idf = "acquisition_id" if kind == "acquisition" else "decision_id"
        c = defaultdict(int)
        for r in ix.b.rows(kind):
            c[r.get(idf)] += 1
        bad += [(k, "duplicate " + idf) for k, v in c.items() if v > 1]
    if corpus:
        for n in ix.nodes:
            o = corpus.get(n.get("node_key"))
            if o is not None and o != (n.get("tree_id"), tuple(ix.ord_path(n) or ())):
                bad.append((n.get("node_key"), "collides with another node in the corpus"))
    den = len(ix.nodes) + len(seen)
    return Result("C04_unique", den - len(bad), den, bad)

def c04_tree(ix):
    """One root per tree (tree.root_key, no parent, kind instrument or decision); every node
    reaches it without a cycle; parents exist and are in the same tree."""
    bad = []
    for n in ix.nodes:
        pk = n.get("parent_key")
        if pk:
            p = ix.by_key.get(pk)
            if p is None:
                bad.append((n.get("node_key"), "broken parent link")); continue
            if p.get("tree_id") != n.get("tree_id"):
                bad.append((n.get("node_key"), "parent in another tree"))
        if n.get("tree_id") not in ix.trees:
            bad.append((n.get("node_key"), "tree not registered"))
    for tid, nodes in ix.tree_nodes.items():
        t = ix.trees.get(tid)
        roots = [n for n in nodes if not n.get("parent_key")]
        if len(roots) != 1 or t is None or roots[0].get("node_key") != t.get("root_key"):
            bad.append((tid, "root", len(roots)))
        elif roots[0].get("kind") not in spec.ROOT_KINDS:
            bad.append((tid, "root kind " + str(roots[0].get("kind"))))
        for n in nodes:
            if n.get("parent_key") and n.get("kind") in spec.ROOT_KINDS:
                bad.append((n.get("node_key"), "root kind below the root"))
            if ix.ord_path(n) is None:
                bad.append((n.get("node_key"), "cycle"))
    for tid, t in ix.trees.items():
        if tid not in ix.tree_nodes:
            bad.append((tid, "tree without nodes"))
    den = len(ix.nodes) + len(ix.trees)
    return Result("C04_tree", den - len(bad), den, bad)

def c04_keys_consistent(ix):
    """Encoding-independent: equal normalised own words <=> equal content_key; equal subtree input
    <=> equal subtree_key; node_key is a function of (tree, ord path) and one-to-one;
    tree_id one-to-one with (rendition, build_spec). Exact recompute when key_spec is the
    reference spec. For identity/1 recompute tree, content and subtree keys with the core."""
    bad = []
    profile = ix.b.manifest.get("key_spec")
    exact = profile == keys.REF_SPEC
    core = None
    if isinstance(profile, str) and profile.partition("@")[0] == "identity/1":
        try:
            from compiler.ids import keys as core
        except ImportError:
            return Result("C04_keys", 0, len(ix.nodes) + len(ix.b.rows("tree")),
                          [(profile, "identity core unavailable")], ok=False)
    ck_of, words_of = {}, {}
    st_of, stin_of = {}, {}
    nk_of = {}
    for n in ix.nodes:
        w = keys.norm_words(ix.own_words(n))
        ck = n.get("content_key")
        if words_of.setdefault(ck, w) != w or ck_of.setdefault(w, ck) != ck:
            bad.append((n.get("node_key"), "content_key not a function of own words"))
        unread = n.get("quality") in ("unread", "span_only") or n.get("kind") in ("formula", "figure", "unparsed")
        ch = tuple((c.get("kind"), c.get("ord"), c.get("subtree_key")) for c in ix.children.get(n.get("node_key"), []))
        if core:
            # Index already sorts by ord. Only the order, not the ordinal values,
            # enters the core digest, together with this node's own kind.
            children = tuple((kind, sub) for kind, _, sub in ch)
            sin = (ck, n.get("kind"), unread, children)
        else:
            sin = (ck, unread, ch)
        sk = n.get("subtree_key")
        if stin_of.setdefault(sk, sin) != sin or st_of.setdefault(sin, sk) != sk:
            bad.append((n.get("node_key"), "subtree_key not a function of its inputs"))
        path = ix.ord_path(n)
        pin = (n.get("tree_id"), tuple(path or ()))
        if nk_of.setdefault(pin, n.get("node_key")) != n.get("node_key"):
            bad.append((n.get("node_key"), "two keys for one path"))
        if core:
            try:
                if ck != core.content_key(w):
                    bad.append((n.get("node_key"), "content_key recompute"))
                elif sk != core.subtree_key(ck, n.get("kind"), children, not_read=unread):
                    bad.append((n.get("node_key"), "subtree_key recompute"))
            except core.IdentityError:
                bad.append((n.get("node_key"), "invalid core key inputs"))
            try:   # the occurrence key is the core's for (tree, ord of every step below the root)
                want = core.node_key(n.get("tree_id"), tuple(path[1:])) if path else None
            except (core.IdentityError, TypeError, ValueError):
                want = None
            if want is None or want != n.get("node_key"):
                bad.append((n.get("node_key"), "node_key recompute"))
        if exact:
            if ck != keys.content_key(ix.own_words(n)):
                bad.append((n.get("node_key"), "content_key recompute"))
            if sk != keys.subtree_key(ck, unread, list(ch)):
                bad.append((n.get("node_key"), "subtree_key recompute"))
            if path and n.get("node_key") != keys.node_key(n.get("tree_id"), path):
                bad.append((n.get("node_key"), "node_key recompute"))
    tin = {}
    for t in ix.b.rows("tree"):
        k = (t.get("rendition"), json_canon(t.get("build_spec")))
        if core:
            # The core namespaces an otherwise identical rendition by work.
            k = (json_canon(ix.work_of(t)),) + k
        if tin.setdefault(k, t.get("tree_id")) != t.get("tree_id"):
            bad.append((t.get("tree_id"), "two tree ids for one input"))
        if core:
            # Some producers keep the four digests alongside expression; others
            # put them under digests with extra, non-key parser metadata.
            bs = t.get("build_spec")
            try:
                fields = bs.get("digests", bs) if isinstance(bs, dict) else {}
                spec = {f: fields[f] for f in core.BUILD_SPEC_FIELDS}
                want = core.tree_key(ix.work_of(t), bs["expression"], t.get("rendition"), spec)
            except (KeyError, TypeError, core.IdentityError):
                bad.append((t.get("tree_id"), "invalid core tree inputs"))
            else:
                if want != t.get("tree_id"):
                    bad.append((t.get("tree_id"), "tree_id recompute"))
        if exact:
            bs = t.get("build_spec") or {}
            want = keys.tree_id(ix.work_of(t) or "", bs.get("expression", ""), t.get("rendition") or "",
                                bs.get("digests") or {})
            if want != t.get("tree_id"):
                bad.append((t.get("tree_id"), "tree_id recompute"))
        if any(f in (t.get("build_spec") or {}) for f in ("run", "time", "timestamp", "run_id")):
            bad.append((t.get("tree_id"), "time or run in build_spec"))
    den = len(ix.nodes) + len(ix.b.rows("tree"))
    return Result("C04_keys", den - len(bad), den, bad)

def json_canon(v):
    import json
    return json.dumps(v, sort_keys=True, ensure_ascii=False)

def c04_determinism(b1, b2):
    """Two clean runs give identical logical rows (run ids and run-local fields excluded)."""
    from .bundle import canon
    drop = {"run", "first_run", "run_id", "retrieved_at_run"}
    bad, den = [], 0
    for t in sorted(set(b1.tables) | set(b2.tables)):
        if t == "run":
            continue
        a = sorted(canon({k: v for k, v in r.items() if k not in drop}) for r in b1.rows(t))
        b = sorted(canon({k: v for k, v in r.items() if k not in drop}) for r in b2.rows(t))
        den += 1
        if a != b:
            bad.append((t, len(a), len(b), len(set(a) ^ set(b))))
    den += 1
    if {k: sha(v) for k, v in b1.blobs.items()} != {k: sha(v) for k, v in b2.blobs.items()}:
        bad.append(("blobs",))
    return Result("C04_determinism", den - len(bad), den, bad)

# ---- check 5: references resolved or explained -------------------------------------------
def _calendar(v):
    import datetime
    if not isinstance(v, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
        return False
    try:
        datetime.date.fromisoformat(v)
        return True
    except ValueError:
        return False

def _span3(ix, sp, within=None):
    """A span is exactly the triple (text, start, end) of ints, nonempty, cut on UTF-8 boundaries,
    decoding to non-blank text, and (when within is given) inside one of those extents."""
    if not isinstance(sp, (list, tuple)) or len(sp) != 3:
        return "span not a (text, start, end) triple"
    t, s, e = sp
    if not (isinstance(s, int) and isinstance(e, int)) or isinstance(s, bool) or isinstance(e, bool):
        return "span offsets not integers"
    if within is not None and not any(t == a and s0 <= s <= e <= e0 for a, s0, e0 in within):
        return "span outside the citing node"
    raw = ix.text_bytes(t)
    if raw is None or not (0 <= s < e <= len(raw)) or not _boundary(raw, s) or not _boundary(raw, e):
        return "span empty or not a whole UTF-8 run"
    try:
        if not raw[s:e].decode("utf-8", "strict").strip():
            return "span empty or not a whole UTF-8 run"
    except UnicodeDecodeError:
        return "span empty or not a whole UTF-8 run"
    return None

def _meaningful(v):
    return isinstance(v, str) and bool(re.search(r"\w{2,}", v))

def held_works(ix):
    w = {ix.work_of(t) for t in ix.trees.values()} | {r.get("instrument_id") for r in ix.b.rows("index_act")}
    w |= set(getattr(ix, "corpus_works", ()) or ())
    w.discard(None)
    return w

_ADDR = re.compile(r"#[a-z][a-z0-9_]*:[^/#;@\s]+(/[a-z][a-z0-9_]*:[^/#;@\s]+)*")

def withdrawn_works(ix):
    """Works with a withdrawal record (tombstone) on a source of one of their renditions, here or
    in the held corpus. Absence is never inferred from an incomplete shard: only held records count."""
    tomb = {s.get("source_sha256") for s in ix.b.rows("source") if isinstance(s.get("withdrawn"), dict)}
    src_of = {t.get("text_sha256"): t.get("source_sha256") for t in ix.b.rows("text")}
    out = set(getattr(ix, "corpus_withdrawn", ()) or ())
    for r in ix.b.rows("rendition"):
        if src_of.get(r.get("text")) in tomb or r.get("text") in tomb:
            out.add(r.get("work"))
    out.discard(None)
    return out

_LBL_STRIP = re.compile(r"[\s\u00a7()\[\].,]+")

def _norm_label(v):
    return _LBL_STRIP.sub("", str(v)).lower()

def address_trees(ix, work, static_date):
    """Trees of a held work at the expression a reference points to: the latest expression on or
    before the static date, or the latest expression for an ambulatory reference."""
    ex = lambda t: (t.get("build_spec") or {}).get("expression")
    dated = sorted((str(ex(t)), i, t) for i, t in enumerate(ix.trees.values())
                   if ix.work_of(t) == work and ex(t))
    if static_date:
        dated = [x for x in dated if x[0] <= str(static_date)]
    if not dated:
        return []
    return [t for e, _, t in dated if e == dated[-1][0]]

# Prove a typed step from the expression, not from the reference itself.
# Broad kinds such as provision cannot on their own distinguish art/sec/par.
_NATIVE_STEP = {('annex', 'schedule'): 'sch', ('provision', 'section'): 'sec',
                ('provision', 'article'): 'art'}
_KIND_STEPS = {'paragraph': ('para', 'sub'), 'point': ('pt', 'point'),
               'subparagraph': ('sub',), 'annex': ('ann',)}


def _step_matches(node, step, want):
    kind = node.get('kind')
    native = str(node.get('kind_native') or '').strip().casefold()
    raw = str(node['label_raw']).strip()
    specific = _NATIVE_STEP.get((kind, native))
    if specific:
        if raw.casefold().startswith(native + ' '):
            raw = raw[len(native):].strip()
        return specific == step and _norm_label(raw) == want
    if kind == 'provision':
        return step == 'par' and raw.startswith('§') and _norm_label(raw) == want
    return step in _KIND_STEPS.get(kind, ()) and _norm_label(raw) == want


def path_exists(ix, tree, path):
    """Each step's kind and value of #k:v/k:v... equals the printed label of a labelled node below the
    previous step; unlabelled levels and headings are transparent."""
    cur = [ix.by_key.get(tree.get("root_key"))]
    for seg in path.lstrip("#").split("/"):
        step, value = seg.split(":", 1)
        want, nxt = _norm_label(value), []
        if not want:
            return False
        for c0 in cur:
            stack = list(ix.children.get(c0.get("node_key"), [])) if c0 else []
            while stack:
                c = stack.pop()
                if _empty(c.get("label_raw")) or c.get("kind") == "heading":
                    stack.extend(ix.children.get(c.get("node_key"), []))
                elif _step_matches(c, step, want):
                    nxt.append(c)
        if not nxt:
            return False
        cur = nxt
    return True

def c05_references(ix):
    """References: ref_id unique; the span is exactly a nonempty whole UTF-8 triple inside the
    citing node, and so is pinpoint_raw; static_date only for static and then a calendar date; a
    target_instrument is a held work (never a node or occurrence key); a target_decision is a held
    decision cited by a typed decision form, and empty on not_held; ambiguous and out_of_scope carry
    no target; not_found and ambiguous carry a real explanation or real candidates; self names the
    citing node's own work; a coverage gap is never a fault.
    Quotation context (table 11): the quote nodes of the citing tree whose extent covers the citation
    span must be exactly the quote ancestors of from_key (itself included), so a citation printed
    inside quoted words is owned inside that quotation and one printed outside is not. A quote with
    several segments covers a span when any one segment does."""
    bad, rows = [], ix.b.rows("reference")
    quotes = defaultdict(list)
    if rows:
        for q in ix.nodes:
            if q.get("kind") == "quote" and isinstance(q.get("tree_id"), str):
                for text, lo, hi in ix.extent(q):
                    # malformed coordinates are C03's finding; here they are skipped, never raised on
                    if (isinstance(text, str) and type(lo) is int and type(hi) is int):
                        quotes[q["tree_id"], text].append((lo, hi, q.get("node_key")))
    works, decs = held_works(ix), {d.get("decision_id") for d in ix.b.rows("decision")}
    local = {d.get("decision_id"): d for d in ix.b.rows("decision")}
    for k, rec in (getattr(ix, "corpus_decisions", {}) or {}).items():
        if k in local and local[k] != rec[0]:
            decs.discard(k)  # held here and elsewhere with a different row: not one decision
        else:
            decs.add(k)
    seen = defaultdict(int)
    for r in rows:
        if isinstance(r.get("ref_id"), str) and r["ref_id"]:
            seen[r["ref_id"]] += 1
    for r in rows:
        n = ix.by_key.get(r.get("from_key"))
        why = "from_key not a node" if n is None else _span3(ix, r.get("span"), ix.extent(n))
        if not why and quotes:
            # The citation and its owner must share the entire quotation context,
            # including nested quotations with identical byte extents.
            text, start, end = r["span"]
            tid = n.get("tree_id")
            covering = {key for lo, hi, key in (quotes.get((tid, text), ()) if isinstance(tid, str) else ())
                        if lo <= start and end <= hi}
            ancestors, visited = set(), set()
            cur = n
            while cur is not None and cur.get("node_key") not in visited:
                visited.add(cur.get("node_key"))
                if cur.get("kind") == "quote":
                    ancestors.add(cur.get("node_key"))
                pk = cur.get("parent_key")
                cur = ix.by_key.get(pk) if isinstance(pk, str) else None
            if covering != ancestors:
                why = "citation and from_key have different quotation contexts"
        if r.get("ref_id") is not None and not isinstance(r["ref_id"], str):
            why = why or "ref_id not a string"
        elif r.get("ref_id") and seen[r["ref_id"]] > 1:
            why = why or "ref_id not unique"
        if not _empty(r.get("pinpoint_raw")):
            pw = _span3(ix, r.get("pinpoint_raw"), ix.extent(n) if n is not None else None)
            why = why or (pw and "pinpoint_raw: " + pw)
        if r.get("signal_raw") is not None:
            sw = _span3(ix, r.get("signal_raw"), ix.extent(n) if n is not None else [])
            why = why or (sw and "signal_raw: " + sw)
        # Table 7 permits evidence in the repealing text, not only the citation.
        proof = r.get("successor_raw")
        if proof is not None:
            if not (isinstance(proof, (list, tuple)) and len(proof) == 3
                    and isinstance(proof[0], str) and proof[0] in ix.texts):
                why = why or "successor_raw: missing text or malformed span"
            else:
                sw = _span3(ix, proof)
                why = why or (sw and "successor_raw: " + sw)
        tm, sd = r.get("temporal_mode"), r.get("static_date")
        if tm == "static" and not _calendar(sd):
            why = why or "static reference without a calendar date"
        if tm != "static" and not _empty(sd):
            why = why or "static_date on a reference that is not static"
        res, ti, td = r.get("resolution"), r.get("target_instrument"), r.get("target_decision")
        if res in ("resolved", "self") and _empty(ti) and _empty(td):
            why = why or "resolved without target"
        if not _empty(ti) and (ti in ix.by_key or not isinstance(ti, str) or ti.startswith(("n:", "o:", "e:"))):
            why = why or "target_instrument is a node or occurrence key, not a work"
        if res == "resolved" and not _empty(ti) and ti not in works:
            why = why or "resolved target_instrument not a held work"
        if not _empty(td):
            if td not in decs:
                why = why or "target_decision not a held decision"
            if r.get("cited_as") is None:
                why = why or "target_decision without a decision citation form (cited_as)"
            if res == "not_held":
                why = why or "not_held names a held target_decision"
        if res in ("ambiguous", "out_of_scope") and not (_empty(ti) and _empty(td)):
            why = why or res + " with a specific target"
        if res in ("not_found", "ambiguous"):
            cands = r.get("candidates")
            real = isinstance(cands, list) and all(isinstance(c, str) and c.strip() for c in cands) and len(
                {c.strip() for c in cands}) >= (2 if res == "ambiguous" else 1)  # distinct keys, not rows
            if not (_meaningful(r.get("explanation")) or real):
                why = why or "unexplained " + str(res)
        if res == "self" and n is not None:
            own = ix.work_of(ix.trees.get(n.get("tree_id")) or {})
            if ti != own:
                why = why or "self names another work"
        if res == "not_held" and not _empty(ti) and ti in works:
            why = why or "not_held names a held target_instrument"
        if res == "not_found" and not _empty(ti) and ti not in works:
            why = why or "not_found in a work that is not held (a coverage gap is not_held)"
        if res == "withdrawn":
            tombs = withdrawn_works(ix)
            if _empty(ti) and _empty(td):
                why = why or "withdrawn without target"
            if not _empty(ti) and ti not in tombs:
                why = why or "withdrawn names a work without a tombstone"
            if not _empty(td) and td in decs:
                remote = getattr(ix, "corpus_decisions", {}).get(td)
                work = (ix.work_of(ix.trees.get(local[td].get("tree_id")) or {})
                        if td in local else remote[1])
                if work not in tombs or (remote and remote[1] != work):
                    why = why or "withdrawn decision lacks a consistent work with a tombstone"
        for f in ("target_path", "range_end"):
            v = r.get(f)
            if not _empty(v) and (not isinstance(v, str) or not _ADDR.fullmatch(v)):
                why = why or f + " not a canonical address path"
        ends = [r.get(f) for f in ("target_path", "range_end")
                if isinstance(r.get(f), str) and _ADDR.fullmatch(r.get(f))]
        if res in ("self", "resolved") and ti in works and ends:
            ts = address_trees(ix, ti, sd if tm == "static" else None)
            if not ts:
                why = why or "no expression of the target in force at the reference date"
            elif not all(any(path_exists(ix, t, e) for t in ts) for e in ends):
                why = why or "target address not among the labelled parts of the target expression"
        if not _empty(r.get("range_end")) and _empty(r.get("target_path")):
            why = why or "range_end without target_path"
        if res == "not_held" and r.get("fault"):
            why = why or "coverage gap marked as fault"
        if res not in spec.ENUMS["reference.resolution"]:
            why = why or "resolution not in list"
        if why:
            bad.append((r.get("ref_id") or r.get("from_key"), why))
    return Result("C05_references", len(rows) - len(bad), len(rows), bad)

# ---- check 6: inferred parts and gaps marked -----------------------------------------------
def c06_marked(ix):
    bad = []
    ov = defaultdict(set)
    for o in ix.b.rows("overlay"):
        ov[o.get("target")].add(o.get("status"))
    nr_docs = {r.get("document") for r in ix.b.rows("notread")}
    for n in ix.nodes:
        k = n.get("node_key")
        b_ = n.get("basis")
        if b_ in ("reader_made", "reader_confirmed") and not (ov[k] & {"confirmed_by_second", "accepted_by_person"}):
            bad.append((k, b_ + " without a confirmed overlay"))
        meth = {ix.texts.get(t, {}).get("method") for t, _, _ in ix.extent(n)}
        if meth & {"text_layer", "page_reading"} and n.get("quality") == "ok":
            bad.append((k, "print-derived words marked ok"))
        if "page_reading" in meth and n.get("quality") not in ("ocr_suspect", "print_derived", "unread",
                                                               "parse_partial", "span_only", "incomplete_source"):
            bad.append((k, "page reading not marked"))
        if n.get("kind") == "unparsed" and k not in nr_docs and n.get("tree_id") not in nr_docs \
                and n.get("quality") not in ("unread", "parse_partial", "span_only"):
            bad.append((k, "unparsed not registered"))
        if n.get("label_source") == "counted" and not _empty(n.get("label_raw")):
            bad.append((k, "counted label carries printed text"))
    for s in ix.b.rows("source"):
        for part in s.get("parts_not_held") or []:
            if not any(r.get("reason") == "content_not_held" and (r.get("part") == part or r.get("at"))
                       for r in ix.b.rows("notread")):
                bad.append((s.get("source_sha256"), "part not held without not-read row", part))
    return Result("C06_marked", len(ix.nodes) - len(bad), len(ix.nodes), bad)

def c06_labels(ix):
    """label_raw is read, never invented: from text it appears in the node's own bytes; from a
    file name it appears in the acquisition path of the file."""
    bad, den = [], 0
    paths = defaultdict(list)
    for t in ix.b.rows("text"):
        a = ix.acq.get(t.get("acquisition"))
        if a:
            paths[t.get("text_sha256")].append(a.get("path") or "")
    for n in ix.nodes:
        lr, ls = n.get("label_raw"), n.get("label_source")
        if _empty(lr):
            continue
        den += 1
        ext = ix.extent(n)
        if ls == "text":
            hit = False
            for t, s, e in ext:
                d = ix.text_bytes(t) or b""
                if lr.encode("utf-8") in d[s:e]:
                    hit = True
            if not hit:
                bad.append((n.get("node_key"), "label not in text", lr))
        elif ls == "file_name":
            if not any(lr in p for t, _, _ in ext for p in paths[t]):
                bad.append((n.get("node_key"), "label not in file name", lr))
    return Result("C06_labels", den - len(bad), den, bad)

# ---- check 8: act-level index reconciliation ------------------------------------------------
def c08_index(ix):
    """Every act of the legacy index (table index_act: act, instrument_id?, provisions?) maps to a
    held instrument tree or carries an explanation; no unexplained loss of provisions."""
    rows = ix.b.rows("index_act")
    insts = {}
    for t in ix.b.rows("tree"):
        w = ix.work_of(t)
        if w:
            insts[w] = t.get("tree_id")
    prov = defaultdict(int)
    for n in ix.nodes:
        if n.get("kind") == "provision":
            prov[n.get("tree_id")] += 1
    bad = []
    for r in rows:
        tid = insts.get(r.get("instrument_id"))
        if tid is None:
            if _empty(r.get("explanation")):
                bad.append((r.get("act"), "act lost"))
            continue
        want = r.get("provisions")
        if isinstance(want, int) and prov[tid] < want and _empty(r.get("explanation")):
            bad.append((r.get("act"), "provisions lost", want, prov[tid]))
    return Result("C08_index", len(rows) - len(bad), len(rows), bad)

# ---- coverage of bytes ---------------------------------------------------------------------
def _nonblank_union(data, iv):
    """Non-blank bytes of data inside the union of intervals iv (each byte counted once)."""
    n, end = 0, -1
    for s, e in sorted(iv):
        s = max(s, end, 0); e = min(e, len(data))
        if e > s:
            n += sum(1 for c in data[s:e] if c not in b" \t\n")
            end = e
        end = max(end, e)
    return n

def coverage(ix):
    """Share of non-blank text bytes covered by structured nodes (not unparsed / opaque) and the
    share of print-derived bytes carrying a print mark. Reported against thresholds in accept.py.
    Each byte counts once (the union over nodes and trees on a text), and only texts in the
    denominator count, so a text read by two trees never exceeds 100 %."""
    tot = struct = pd = pd_marked = 0
    keep = {}
    for t in ix.b.rows("text"):
        if t.get("form_of"):   # a second form of a text that is itself parsed
            continue
        keep[t.get("text_sha256")] = t
    s_iv, m_iv = {}, {}
    for n in ix.nodes:
        for t, s, e in ix.own_pieces(n):
            if t not in keep or not isinstance(s, int) or not isinstance(e, int):
                continue
            if n.get("kind") not in ("unparsed",) and n.get("quality") not in ("unread",):
                s_iv.setdefault(t, []).append((s, e))
            if keep[t].get("method") in ("text_layer", "page_reading") and n.get("quality") != "ok":
                m_iv.setdefault(t, []).append((s, e))
    for h, t in keep.items():
        data = ix.text_bytes(h) or b""
        nb = sum(1 for c in data if c not in b" \t\n")
        tot += nb
        struct += _nonblank_union(data, s_iv.get(h, ()))
        if t.get("method") in ("text_layer", "page_reading"):
            pd += nb
            pd_marked += _nonblank_union(data, m_iv.get(h, ()))
    return {"structured": (struct, tot), "print_marked": (pd_marked, pd)}

ALL = [c01_source_hash, c01_text_hash, c01_replay_source, c01_acquisition, c01_replacement,
       c01_inventory, c02_required, c02_enums, c02_conditional, c02_content_model, c02_roles,
       c03_spans, c03_inside_parent, c03_sibling_overlap, c03_ord, c03_replay, c03_counts,
       c04_unique, c04_tree, c04_keys_consistent, c05_references, c06_marked, c06_labels, c08_index]

def run_all(b, corpus=None):
    from . import court
    ix = Index(b)
    ix.corpus_works = getattr(corpus, "works", ())
    ix.corpus_decisions = getattr(corpus, "decisions", {})
    ix.corpus_withdrawn = getattr(corpus, "withdrawn", ())
    out = []
    for f in ALL + court.COURT_CHECKS:
        try:
            r = f(ix, corpus) if f is c04_unique else f(ix)
        except Exception as e:  # a check that cannot run is a failure, never a pass
            nm = {"c04_keys_consistent": "C04_keys", "k01_decision_rows": "K01_decision"}.get(
                f.__name__, f.__name__[:3].upper() + f.__name__[3:])
            r = Result(nm, 0, 1, ["check raised: " + repr(e)[:200]], ok=False)
        out.append(r)
    return out, ix
