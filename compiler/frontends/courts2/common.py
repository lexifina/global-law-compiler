"""Unit splitting, section assembly and table emission for one decision.

A unit is a run of non-blank lines (mode "block") or one non-blank line (mode "line"), held as a
byte span of the text with outer ASCII white space trimmed. A court's classify() gives each unit a
section (header, facts, reasoning, operative_part, opinion or body) and a leaf kind (heading,
note, party, signature or paragraph). Consecutive units of one section form one container; the
decision root spans the whole text. Containers hold no words of their own."""
import fcntl, hashlib, json, os, re, sys, unicodedata

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
from compiler.ids import keys as K, registry  # noqa: E402  identity contract, pinned in CORE_PIN

PARSER = "glc-courts2-0.8"
IMPL = "compiler/frontends/courts2"
SECTIONS = ("header", "facts", "reasoning", "operative_part", "opinion", "body")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def text_of(src):
    """The as_received text: NFC of the UTF-8 source with CRLF/CR turned into LF."""
    return unicodedata.normalize("NFC", src.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")).encode()


def units(data, mode="block"):
    """[(start, end, str)] of non-blank units, trimmed of outer ASCII white space."""
    if mode == "tst":
        from .rules_br_tst import layout
        return layout(data)
    out, cur = [], None
    pos = 0
    for line in data.split(b"\n"):
        s, e = pos, pos + len(line)
        pos = e + 1
        blank = not line.strip()
        if mode == "line" or blank:
            if cur:
                out.append(cur); cur = None
            if blank:
                continue
        lead = len(line) - len(line.lstrip())
        trail = len(line.rstrip())
        if cur is None:
            cur = [s + lead, s + trail]
        else:
            cur[1] = s + trail
    if cur:
        out.append(cur)
    return [(s, e, data[s:e].decode("utf-8")) for s, e in out]


def sp(words):
    """Regex for a heading that may be letter-spaced: 'r i j e š i o j e' or 'riješio je'."""
    parts = []
    for w in words.split():
        parts.append(r"\s*".join(re.escape(c) for c in w))
    return r"\s+".join(parts) if len(parts) > 1 else parts[0]


def caps_line(t, limit=100):
    letters = [c for c in t if c.isalpha()]
    return len(t) <= limit and len(letters) >= 2 and all(c.isupper() for c in letters)


def assemble(n_units, labels, breaks=()):
    """labels: [(section, kind)] per unit -> [(section, [unit indexes])] in file order. A section
    run that repeats a section already closed stays a separate container; a unit in breaks starts
    a new container even inside a run of the same section (one container per separate opinion)."""
    runs = []
    for i, (sec, _) in enumerate(labels):
        if runs and runs[-1][0] == sec and i not in breaks:
            runs[-1][1].append(i)
        else:
            runs.append((sec, [i]))
    return runs


def sections_from_starts(n, starts):
    """starts: [(unit index, section)] -> section per unit; units before the first start are body.
    Later starts at or before an earlier one are ignored, so sections keep file order."""
    out, cur, last = ["body"] * n, None, -1
    marks = {}
    for i, sec in sorted((i, sec) for i, sec in starts if i is not None):
        if i > last and i < n:
            marks[i] = sec; last = i
    for i in range(n):
        cur = marks.get(i, cur)
        if cur:
            out[i] = cur
    return out


def first(us, pat, lo=0, hi=None, flags=0):
    r = re.compile(pat, flags)
    for i in range(lo, len(us) if hi is None else min(hi, len(us))):
        if r.search(us[i][2]):
            return i
    return None


def last(us, pat, lo=0, flags=0):
    r = re.compile(pat, flags)
    for i in range(len(us) - 1, lo - 1, -1):
        if r.search(us[i][2]):
            return i
    return None


LEAVES_IN_HEADER = {"heading", "note", "party", "signature"}
LEAF_KINDS = ("heading", "note", "party", "signature", "paragraph")
CORE_PIN = "df3ed7e4a37828e0045a32c4a9cb211f12043578"
KEY_SPEC = "identity/1@" + CORE_PIN
RECIPE = "courts2@0.5"
GENERATION = "courts2-gen2"
# The four build-specification digests (table 30) are SHA-256 of these preimages; the rules
# digest is SHA-256 of the court's rules module as held at the build commit.
SCHEMA_ID = "glc-ast-schema/31-tables"


# (court, scheme, value) -> number of decisions of the court printing it (premint.py, idcount.json).
# An identifier is an official id of a decision only when exactly one decision carries it.
ID_COUNTS = None
UNCHECKED = "citation target uncertain: no holdings lookup or target disambiguation in this build"
REPORTER = re.compile(r"^(?:BGE|ATF|DTF|BVerfGE|BGHZ|BGHSt|BAGE|BFHE|NJW|Sb\.|Sb\.n\.u\.|RTJ|RSTJ|Rec\.|Lebon|AJDA|AB\b|NJ\b|JB\b|RvdW)")
_ECLI_MAX = re.compile(rb"(?<![A-Za-z0-9.:])ECLI:[A-Z]{2}:[A-Z0-9.]{1,7}:[0-9]{4}:[A-Za-z0-9.]+")


def load_id_counts(path):
    global ID_COUNTS
    with open(path, encoding="utf-8") as f:
        ID_COUNTS = json.load(f)["counts"]
    return ID_COUNTS


def id_key(court, scheme, value):
    return "%s|%s|%s" % (court, scheme, value)


def ecli_spans(data):
    """Byte spans of every printed ECLI (a terminal full stop outside)."""
    out = []
    for m in _ECLI_MAX.finditer(data):
        a, z = m.start(), m.end()
        while z > a and data[z - 1:z] == b".":
            z -= 1
        out.append((a, z))
    return out


def ecli_whole(spans, s, e):
    """Every printed ECLI that meets [s, e) lies wholly inside it."""
    return all(not (a < e and s < z) or (s <= a and z <= e) for a, z in spans)


def bind_hash(prev, row):
    body = {k: row[k] for k in ("decision", "work", "expression", "generation", "seq")}
    return sha((prev + "\n" + json.dumps(body, sort_keys=True, separators=(",", ":"))).encode())


GENESIS = "0" * 64


def adapter_digest():
    from compiler.frontends.common import boundaries, furniture
    from compiler.frontends.courts2 import printed
    files = [__file__, printed.__file__, boundaries.__file__, furniture.__file__, boundaries.absorb.__file__]
    hashes = [PARSER]
    for path in files:
        with open(path, "rb") as f:
            hashes.append(sha(f.read()))
    return sha("\n".join(hashes).encode())


ADAPTER = adapter_digest()


def spec_digests(rules):
    with open(rules.__file__, "rb") as f:
        rb = f.read()
    return {"schema": sha(SCHEMA_ID.encode()), "adapter": ADAPTER, "rules": sha(rb),
            "labels": sha(json.dumps([list(SECTIONS), list(LEAF_KINDS)]).encode())}


class Minter:
    """Work and expression keys come only from the registry: one work and one expression per
    decision, minted on first sight in call order (callers sort their input first).
    Bindings decision -> (work, expression) are kept in an append-only file beside the registry
    (<registry>.bind.jsonl) and read back on start, so a restart, a second court or a new shard
    reuses the same pair. Without a path, one process-wide in-memory namespace is shared by every
    caller (tests and dev runs); publication runs require a path (see run.py)."""
    _shared = None

    def __new__(cls, path=None, generation=GENERATION, frozen=False):
        if path is None:
            if cls._shared is None or cls._shared.gen != generation:
                cls._shared = super().__new__(cls)
                cls._shared._init(None, generation, False)
            return cls._shared
        self = super().__new__(cls)
        self._init(path, generation, frozen)
        return self

    def __init__(self, path=None, generation=GENERATION, frozen=False):
        pass

    def _init(self, path, generation, frozen):
        self.reg, self.gen, self.seen, self.path = registry.Registry(path), generation, {}, path
        self.frozen, self.order = frozen, []
        self.bind = None if path is None else path + ".bind.jsonl"
        self.headf = None if path is None else path + ".bind.head"
        self.prev = GENESIS
        if not self.bind:
            return
        # The registry's work and expression mints, in mint order: bind line i must name mint
        # pair i (work then expression), so no permutation of the bind lines or of their fields
        # survives a restart.
        mints = [(r["key"], r["kind"]) for r in (json.loads(x) for x in self.reg._rows)
                 if r.get("op") == "mint" and r.get("kind") in ("work", "expression")]
        if os.path.exists(self.bind):
            with open(self.bind, encoding="utf-8") as f:
                for i, line in enumerate(f, 1):
                    b = json.loads(line)
                    if b.get("seq") != i or b.get("prev") != self.prev or b.get("hash") != bind_hash(self.prev, b):
                        raise ValueError("binding_chain line %d: sequence or hash differs" % i)
                    w, x = b["work"], b["expression"]
                    if 2 * i > len(mints) or mints[2 * i - 2] != (w, "work") or mints[2 * i - 1] != (x, "expression"):
                        raise ValueError("binding_order line %d: not the registry's mint pair %d" % (i, i))
                    if b["decision"] in self.seen:
                        raise ValueError("binding_conflict line %d: %s" % (i, b["decision"]))
                    self.seen[b["decision"]] = (w, x); self.order.append(b["decision"])
                    self.prev = b["hash"]
            if not os.path.exists(self.headf):
                raise ValueError("binding_head_missing: %s" % self.headf)
            with open(self.headf, encoding="utf-8") as f:
                h = json.load(f)
            if h.get("seq") != len(self.order) or h.get("hash") != self.prev:
                raise ValueError("binding_head: the bind file does not end at the recorded head")
        elif self.reg.rows:
            raise ValueError("binding_store_missing: registry %s has rows but no %s" % (path, self.bind))
        if len(mints) != 2 * len(self.order):
            raise ValueError("binding_incomplete: %d minted keys, %d bound" % (len(mints), 2 * len(self.order)))

    def head(self):
        return {"seq": len(self.order), "hash": self.prev}

    def _write_head(self):
        tmp = self.headf + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(dict(self.head(), registry=self.reg.head()), f, sort_keys=True)
            f.flush(); os.fsync(f.fileno())
        os.replace(tmp, self.headf)

    def work_expr(self, did):
        if did not in self.seen:
            if self.frozen:
                raise ValueError("binding_frozen: %s was not preminted" % did)
            pair = (self.reg.mint("work", "first_seen", self.gen),
                    self.reg.mint("expression", "first_seen", self.gen))
            if self.bind:
                row = dict(decision=did, work=pair[0], expression=pair[1], generation=self.gen,
                           seq=len(self.order) + 1, prev=self.prev)
                row["hash"] = bind_hash(self.prev, row)
                with open(self.bind, "a", encoding="utf-8") as f:
                    fcntl.flock(f.fileno(), fcntl.LOCK_EX)
                    f.write(json.dumps(row, sort_keys=True) + "\n")
                    f.flush(); os.fsync(f.fileno())
                self.prev = row["hash"]
                self.order.append(did)
                self.seen[did] = pair
                self._write_head()
            self.seen[did] = pair
        return self.seen[did]


def build_nodes(tid, text_h, data, us, labels, breaks=(), court=None):
    """Node rows for one decision. us = units, labels = [(section, kind)] per unit. Occurrence
    keys are K.node_key(tree, path) with the root at the empty path and ords from 1 below it;
    the root row keeps ord=1. Returns (nodes, root_key, unit -> node row)."""
    from compiler.frontends.courts2.printed import printed, numbered_kind
    nodes, by_unit = [], {}
    root = K.node_key(tid, [])
    nodes.append(dict(tree_id=tid, node_key=root, parent_key=None, ord=1, ord_source="file_order",
                      kind="decision", segments=[[text_h, 0, len(data), None]], basis="rule",
                      state_printed="text", quality="ok"))

    def leaf(i, parent, path, o, kind):
        s, e = us[i][0], us[i][1]
        segs = [[text_h, a, b, None] for a, b in us[i][3]] if len(us[i]) > 3 else [[text_h, s, e, None]]
        n = dict(tree_id=tid, node_key=K.node_key(tid, path), parent_key=parent, ord=o,
                 ord_source="file_order", kind=kind, segments=segs, basis="rule",
                 state_printed="text", quality="ok")
        raw = marks.get(i)
        n['kind'] = numbered_kind(court, sec, kind, us[i][2], raw)
        if raw:
            n.update(label_raw=raw, label_source='text')
        elif kind == 'paragraph':
            n.update(label_source='counted')
        nodes.append(n); by_unit[i] = n
    top = 0
    for sec, idx in assemble(len(us), labels, breaks):
        marks = printed(us, labels, idx, court, sec)
        if sec == "body":
            for i in idx:
                top += 1
                k = labels[i][1]
                leaf(i, root, [top], top, "paragraph" if k == "party" else k)
            continue
        top += 1
        path = [top]
        ck = K.node_key(tid, path)
        nodes.append(dict(tree_id=tid, node_key=ck, parent_key=root, ord=top, ord_source="file_order",
                          kind=sec, segments=[[text_h, us[idx[0]][0], max(us[i][1] for i in idx), None]], basis="rule",
                          state_printed="text", quality="ok"))
        for o, i in enumerate(idx, 1):
            k = labels[i][1]
            if sec == "header" and k not in LEAVES_IN_HEADER:
                k = "note"
            if sec != "header" and k == "party":
                k = "paragraph"
            leaf(i, ck, path + [o], o, k)
    return nodes, root, by_unit


def references(out, court, tid, th, data, us, by_unit):
    """Citation rows: the court's patterns (citepat) inside one leaf unit each. Targets are not
    looked up in this build: every row is ambiguous with the UNCHECKED note. A case citation is
    dropped when a printed ECLI crosses its span. Returns (kept, dropped)."""
    from . import citepat
    if court not in citepat.PATTERNS:
        return 0, 0
    spans, nref, drop, seen = ecli_spans(data), 0, 0, set()
    for i, n in sorted(by_unit.items()):
        s0, u = us[i][0], us[i][2]
        for typ, cs, ce in citepat.find(court, u):
            bs = s0 + len(u[:cs].encode()); be = s0 + len(u[:ce].encode())
            if len(us[i]) > 3 and not any(a <= bs and be <= b for a, b in us[i][3]):
                continue  # in the page furniture between the pieces: that note's own citation
            if typ == "case" and not ecli_whole(spans, bs, be):
                drop += 1; continue
            rid = "ref:" + sha(("%s|%d|%d" % (tid, bs, be)).encode())[:20]
            if rid in seen:
                continue
            seen.add(rid)
            r = dict(ref_id=rid, from_key=n["node_key"], span=[th, bs, be], role="citation",
                     temporal_mode="unstated", resolution="ambiguous", basis="rule", explanation=UNCHECKED,
                     ext={"type": typ, "holdings_checked": False})
            if typ == "case":
                raw = u[cs:ce]
                r["cited_as"] = "ecli" if raw.startswith("ECLI:") else "reporter" if REPORTER.match(raw) \
                    else "docket" if re.search(r"\d", raw) else "name_only"
            out.setdefault("reference", []).append(r); nref += 1
    return nref, drop


def revision(rec):
    """(kind, value) of how the bytes reached us: commit, release or retrieval time (UTC)."""
    for f in ("commit", "release", "retrieved_at"):
        if rec.get(f):
            return f, rec[f]
    raise K.IdentityError("bad_revision", "no commit, release or retrieval time for " + rec["key"])


def segment(data, rules, rec):
    """Native sections, then shared interior cuts before keying."""
    us = units(data, rules.mode(data) if hasattr(rules, "mode") else rules.MODE)
    res = rules.classify(us, data, rec)
    from compiler.frontends.common.boundaries import partition, split_points
    new, labels, remap = [], [], {}
    parties = {row[0] for row in res.get("parties", ())}
    last = max((i for i, (sec, k) in enumerate(res["labels"]) if k == "paragraph"), default=-1)
    for i, (s, e, t) in enumerate(us):
        sec, k = res["labels"][i]
        remap[i] = len(new)
        pts = ()
        if sec != "header" and k == "paragraph" and i not in parties and data[s:e] == t.encode():
            pts = split_points(t, country=rec["court_id"].split("-")[0],
                               last=i == last and sec == "operative_part", host="judgment")
            if not pts and sec == "operative_part" and hasattr(rules, "order_points"):
                pts = rules.order_points(us, i)
        if not pts:
            new.append(us[i]); labels.append((sec,k))
            continue
        for u, v, role in partition(t, pts, k):
            new.append((s+u, s+v, data[s+u:s+v].decode()))
            labels.append((sec, "paragraph" if role == "provision" else role))
    remap[len(us)] = len(new)
    breaks = {remap[i] for i in res.get("breaks", ())}
    if getattr(rules, "JOIN_CUTS", False):   # courts2's own courts; courts_repo rules keep their units
        new, labels, back = join_cuts(data, new, labels, rules, breaks)
    else:
        back = {i: i for i in range(len(new) + 1)}
    res["parties"] = [(back[remap[i]], *tail) for i, *tail in res.get("parties", ())]
    res["breaks"] = [back[i] for i in sorted(breaks)]
    res["labels"] = labels
    return new, res


# FX10 (V13 BR, V14 TR-1, HR-1..3): a sentence the held text breaks (a hard wrap, a blank line, an italic run on its
# own line, the TST verification footer or the running case number at a page break, an operative verb printed in
# capitals on its own line, a party named in capitals inside the case caption, a quotation opening its own line) stays
# one node. Two body units of one section and kind join when the first does not end
# a sentence and the second opens in lower case and is not a list item; page furniture between them stays its own
# note after the joined unit, which then holds one segment per piece.
_JOIN_END = re.compile(r"[.;:!?\u00bb\"\u201d')\]\u2026]\s*$")
_JOIN_ITEM = re.compile(r"(?:[a-z\u00e0-\u017e]|[ivx]{2,4})[).]\s|[-\u2013\u2014\u2022*]\s|\d{1,3}[.)]\s|\([a-z0-9]{1,4}\)\s")
_JOIN_OPEN = ",;)]"   # a unit opening with these continues the sentence before it (TR "Kanun" / "'un ...")
_JOIN_KINDS = ("paragraph", "note", "signature")
_PUNCT = re.compile(r"[\s.,;:\"\u201c\u201d\u201e'()\u00ab\u00bb\u2013-]{1,6}")


_LIST_ITEM = re.compile(r"(?:[a-z\u00e0-\u017e]|[ivx]{2,4}|\d{1,3})\)\s|[-\u2013\u2014\u2022*]\s|\([a-z0-9]{1,4}\)\s")
_JOIN_CAPTION = re.compile(r"(?:\S[ \t]){3,}\S?[ \t]*:?[ \t]*$|[A-ZÀ-ÖØ-Þ\u0100-\u017f][^\n]{0,39}:[ \t]*$")


def _joins(prev, nxt, opens=""):
    """TRIAGE1 (8c05f5de) overjoins: a caption line ("r i j e s i o je:", "Odluka:") and a unit after a list item
    are never continuations; a quotation mark continues a sentence only where the court's rules say so (BR, TR)."""
    a, b = prev.rstrip(), nxt.lstrip()
    if not (a and b) or _JOIN_CAPTION.match(b.split("\n", 1)[0]) and "\n" not in b.strip():
        return False
    return (not _JOIN_END.search(a)
            and (b[:1].islower() or b[:1] in _JOIN_OPEN + opens or b[:1] == "(" and b[1:2].islower())
            and not _JOIN_ITEM.match(b))


def _ementa_joins(prev, nxt):
    """V13: the line before the break is a capitals run of the ementa that does not end a phrase and the unit after it
    opens with the run's next capitals word (its first line may go on into the body sentence)."""
    a = prev.rstrip().rsplit("\n", 1)[-1].strip()
    b = nxt.lstrip().split("\n", 1)[0].strip()
    if not (a and b) or a[-1] in ".:;!?,":
        return False
    tail = []
    for w in reversed(a.split()):
        if not any(c.isalpha() for c in w) or w != w.upper():
            break
        tail.append(w)
    if sum(c.isalpha() for w in tail for c in w) < 2:
        return False
    if re.match(r"(?:[IVXL]{1,6}|\d{1,3}|[A-Z])[.)\s-]", b):
        return False
    w = re.match(r"[^\W\d_]{2,}", b)
    return bool(w) and w[0].isupper()


_QUOTES = (("\u201c", "\u201d"), ('"', None))
_QTAIL = re.compile(r"\s*[,;]?\s*(\w)")
_QOPEN = re.compile(r'(?:^|[\s(:,;])"(?=[^\s"])[^"]*$')   # the last straight quote of the line opens a quotation


def join_quotes(data, us, labels, breaks=(), reach=40):
    """FX10c (R-TR TR-quote-cuts-framing-sentence): a quotation printed over several lines inside one sentence ('... 5.
    maddesinde, "(1) ..." / "... (2) ...)" hükmü yer almaktadır.') is one unit from the line that opens it to the line
    that closes it, when the text after the closing mark goes on in lower case (the framing sentence goes on); a
    section change, a separate opinion or a header line ends the search. -> (units, labels, old index -> new index)."""
    out, lab, back = [], [], {}
    i, n = 0, len(us)
    while i < n:
        back[i] = len(out)
        sec, k = labels[i]
        end = None
        if sec != "header" and k in ("paragraph", "note") and len(us[i]) == 3:
            for o, c in _QUOTES:
                x = us[i][2]
                bal = x.count(o) - x.count(c) if c else x.count(o) % 2
                if bal <= 0 or not c and not _QOPEN.search(x):
                    continue
                for j in range(i + 1, min(n, i + 1 + reach)):
                    if j in breaks or labels[j][0] != sec or labels[j][1] not in _JOIN_KINDS + ("heading",) or len(us[j]) != 3:
                        break
                    y = us[j][2]
                    bal = bal + y.count(o) - y.count(c) if c else (bal + y.count(o)) % 2
                    if bal <= 0:
                        rest = y[y.rfind(c or o) + 1:]
                        q = _QTAIL.match(rest)
                        if bal == 0 and q and q.group(1).islower():
                            end = j
                        elif (bal == 0 and re.fullmatch(r"\s*[,;]?\s*", rest) and j + 1 < n and labels[j + 1][0] == sec
                              and us[j + 1][2].lstrip()[:1].islower()):
                            end = j     # the sentence goes on on the next line ('... bulunması",' / 'sebeplerinden ...')
                        break
                if end is not None:
                    break
        if end is None:
            out.append(us[i]); lab.append(labels[i]); i += 1
            continue
        out.append((us[i][0], us[end][1], data[us[i][0]:us[end][1]].decode("utf-8")))
        lab.append((sec, k))
        for x in range(i + 1, end + 1):
            back[x] = back[i]
        i = end + 1
    back[n] = len(out)
    return out, lab, back


def join_cuts(data, us, labels, rules, breaks=()):
    """-> (units, labels, old index -> new index). A joined unit is (start, end, text of the whole span[, pieces])."""
    bq = None
    if getattr(rules, "JOIN_QUOTE", False):     # FX10c TR: a quotation over several lines stays in its sentence
        us, labels, bq = join_quotes(data, us, labels, breaks)
        breaks = {bq[b] for b in breaks}
    furn = getattr(rules, "page_furniture", None)
    hang = getattr(rules, "JOIN_HANG", None)    # words a sentence cannot end on ("do", "da", "pelo", "que", "–")
    opens = getattr(rules, "JOIN_OPEN", "")      # quotation marks that continue a sentence (BR, TR)
    cont = getattr(rules, "JOIN_CONT", None)     # a next line that continues whatever the line before ends on (HR dates)
    liststop = getattr(rules, "JOIN_LIST_STOP", False)   # HR blocks: the text after a list item is the sentence after the list

    def J(a, b, blank=False):
        b2 = b.lstrip()
        if _JOIN_CAPTION.match(b2.split("\n", 1)[0]) and "\n" not in b2.strip():
            return False
        if (blank and liststop and _LIST_ITEM.match(a.rsplit("\n\n", 1)[-1].lstrip())
                and not (hang is not None and hang.search(a.rstrip())) and not (cont is not None and cont(a.rstrip(), b2))):
            # after a blank line, the text after a list item is the sentence after the list (TRIAGE1), unless the item
            # ends on a word no sentence ends on or the next unit continues it ("... dionica i" / "KI iz [adresa] ...",
            # "... sindikat" / "HEP-a kojeg ...", FX10c HR)
            return False
        return (_joins(a, b, opens) or (hang is not None and hang.search(a.rstrip()) is not None and b2[:1].isalnum()
                                        and not _JOIN_ITEM.match(b2))
                or (cont is not None and cont(a.rstrip(), b2)))
    out, lab, back = [], [], {}
    i, n = 0, len(us)
    while i < n:
        sec, k = labels[i]
        back[i] = len(out)
        role = getattr(rules, "PARTY_ROLE", None)
        if (role is not None and sec == "header" and k in ("heading", "note") and i + 1 < n and i + 1 not in breaks
                and labels[i + 1][0] == sec and labels[i + 1][1] in ("heading", "note", "party") and len(us[i]) == 3
                and len(us[i + 1]) == 3 and caps_line(us[i][2].strip(), 80) and us[i][2].strip()[-1:].isalpha()
                and role.match(us[i + 1][2].lstrip()) and not data[us[i][1]:us[i + 1][0]].strip()):
            # a party's role label printed over two lines ("KARAR DÜZELTME İSTEMİNDE" / "BULUNAN (DAVACI) : ...",
            # ACC5 TR): one unit of the second line's kind
            kind2 = "note" if labels[i + 1][1] == "heading" else labels[i + 1][1]
            out.append((us[i][0], us[i + 1][1], data[us[i][0]:us[i + 1][1]].decode("utf-8")))
            lab.append((sec, kind2)); back[i + 1] = back[i]; i += 2
            continue
        pcont = getattr(rules, "PARTY_CONT", None)
        if (pcont is not None and sec == "header" and i + 1 < n and labels[i + 1][0] == sec and len(us[i]) == 3
                and len(us[i + 1]) == 3 and pcont(us[i][2], us[i + 1][2]) and not data[us[i][1]:us[i + 1][0]].strip()):
            # TRIAGE1 TR: a party's name continued on the next header line ("... Vergi Dairesi Başkanlığı" /
            # "(... Vergi Dairesi Müdürlüğü)"): one unit of the party line's kind
            kind2 = "note" if k == "heading" else k
            j = i + 2    # FX10b: a name or counsel list over three or more lines ("VEKİLLERİ : Av. X" / "Av. Y" / "Av. Z")
            while (j < n and j - 1 not in breaks and j not in breaks and labels[j][0] == sec and len(us[j]) == 3
                   and pcont(us[i][2], us[j][2]) and not data[us[j - 1][1]:us[j][0]].strip() and j - i < 8):
                j += 1
            out.append((us[i][0], us[j - 1][1], data[us[i][0]:us[j - 1][1]].decode("utf-8")))
            lab.append((sec, kind2))
            for x in range(i + 1, j):
                back[x] = back[i]
            i = j
            continue
        pany = getattr(rules, "PARTY_ANY", None)
        if pany is not None and sec == "header" and k == "heading" and pany.search(us[i][2]):
            out.append(us[i]); lab.append((sec, "note")); i += 1    # a party line is never a heading (TRIAGE1 TR)
            continue
        if k not in _JOIN_KINDS or sec == "header" and k != "note":
            out.append(us[i]); lab.append(labels[i]); i += 1
            continue
        s, e = us[i][0], us[i][1]
        pieces = list(us[i][3]) if len(us[i]) > 3 else [(s, e)]
        tail = data[pieces[-1][0]:pieces[-1][1]].decode("utf-8", "replace")
        held = []          # furniture units met between the pieces, emitted after the joined unit
        kind = k
        j = i + 1
        while j < n and j not in breaks:
            if (labels[j][0] == sec and labels[j][1] in _JOIN_KINDS and len(us[j]) == 3 and _PUNCT.fullmatch(us[j][2])
                    and not data[pieces[-1][1]:us[j][0]].strip()):
                # a quotation mark or stop the held text set on its own line belongs to the sentence before it
                pieces[-1] = (pieces[-1][0], us[j][1]); e = us[j][1]; back[j] = None; j += 1
                mark = us[j - 1][2].strip().strip('"\u201c\u201d\u201e')
                if mark:
                    tail = mark     # a stop ends the sentence; a comma or a dash continues it
                continue
            if (sec == "header" and k == "note" and labels[j] == (sec, k) and len(us[j]) == 3 and _ementa_joins(tail, us[j][2])
                    and not data[pieces[-1][1]:us[j][0]].strip()):
                # V13: the ementa's capitals caption run broken at a line ("... TABELA DE REPERCUSSÃO" / "GERAL DO ...")
                pieces[-1] = (pieces[-1][0], us[j][1]); tail = us[j][2]; e = us[j][1]; back[j] = None; j += 1
                continue
            if ((labels[j] == (sec, k) or k == "signature" and labels[j][0] == sec and labels[j][1] in _JOIN_KINDS)
                    and J(tail, us[j][2], data[pieces[-1][1]:us[j][0]].count(b"\n") >= 2) and len(us[j]) == 3):
                if data[pieces[-1][1]:us[j][0]].strip():
                    break
                pieces[-1] = (pieces[-1][0], us[j][1]); tail = us[j][2]; e = us[j][1]; back[j] = None; j += 1
                continue
            f = j     # one or more furniture lines in a row (a page number, then the case number)
            while furn and f < n and f not in breaks and labels[f][0] == sec and furn(us[f][2]) and f - j < 3:
                f += 1
            if (f > j and f < n and f not in breaks and labels[f] == (sec, k) and J(tail, us[f][2])
                    and len(us[f]) == 3):
                held.extend(range(j, f)); pieces.append((us[f][0], us[f][1])); tail = us[f][2]
                e = us[f][1]; back[f] = None; j = f + 1
                continue
            if (k in ("paragraph", "note") and j + 1 < n and j + 1 not in breaks
                    and (labels[j] == (sec, "heading") and sec != "facts" and caps_line(us[j][2], 60)
                         or labels[j] == (sec, k) and caps_line(us[j][2], 160)) and labels[j + 1] == (sec, k)
                    and _joins(tail, "x") and us[j + 1][2][:1].islower() and len(us[j + 1]) == 3
                    and not data[pieces[-1][1]:us[j + 1][0]].replace(us[j][2].encode(), b"", 1).strip()):
                pieces[-1] = (pieces[-1][0], us[j + 1][1]); tail = us[j + 1][2]; e = us[j + 1][1]
                back[j] = back[j + 1] = None; j += 2
                continue
            break
        text = data[s:e].decode("utf-8")
        out.append((s, e, text) if len(pieces) == 1 else (s, e, text, pieces))
        lab.append((sec, kind))
        for f in held:
            back[f] = len(out); out.append(us[f]); lab.append(labels[f])
        i = j
    back[n] = len(out)
    owner = None
    for x in range(n + 1):        # a unit folded into another maps to the unit that holds it
        if back.get(x) is None:
            back[x] = owner
        else:
            owner = back[x]
    if bq is not None:
        back = {x: back[bq[x]] for x in bq}
    return out, lab, back


def emit(out, minter, run, rec, src, rules):
    """Add the rows of one decision to out (table -> rows; out['_blobs']). rec: court_id, key,
    path, holding, licence, authority, retrieved_from, commit|release|retrieved_at, media_type,
    decision_type, date, sha256 (expected source hash or None). Returns (tree_id, stats)."""
    blobs = out.setdefault("_blobs", {})
    add = lambda t, r: out.setdefault(t, []).append(r)
    data = text_of(src)
    sh, th = K.source_key(src), K.text_key(data)
    rk, rv = revision(rec)
    aid = K.acquisition_key(sh, rec["holding"], rec["path"], rk, rv)
    blobs[sh] = src; blobs[th] = data
    add("source", dict(source_sha256=sh, bytes=len(src)))
    acq = dict(acquisition_id=aid, source_sha256=sh, media_type=rec.get("media_type", "text/plain"),
               holding=rec["holding"], path=rec["path"], robots_state=rec.get("robots_state", "not_recorded"),
               licence=rec["licence"], authority=rec["authority"], revision_kind=rk)
    for f in ("retrieved_from", "commit", "release", "retrieved_at", "terms_ref", "rights", "retrieval_basis"):
        if rec.get(f):
            acq[f] = rec[f]
    add("acquisition", acq)
    add("text", dict(text_sha256=th, acquisition=aid, source_sha256=sh, extractor=PARSER,
                     offset_unit="utf8-bytes", method="as_received"))
    us, res = segment(data, rules, rec)
    labels = res["labels"]
    did = rec["court_id"] + "/" + rec["key"]
    work, expr = minter.work_expr(did)
    rend = K.rendition_key(expr, "plain_text", [(th, RECIPE)])
    add("rendition", dict(rendition_id=rend, work=work, expression=expr, format="plain_text",
                          text=th, components=[[th, RECIPE]], recipe=RECIPE, acquisition=aid))
    digests = spec_digests(rules)
    tid = K.tree_key(work, expr, rend, digests)
    nodes, root, by_unit = build_nodes(tid, th, data, us, labels, set(res.get("breaks", ())), rec["court_id"])
    add("tree", dict(tree_id=tid, rendition=rend, work=work, root_key=root, origin="built", first_run=run,
                     build_spec=dict(digests, expression=expr)))
    out.setdefault("node", []).extend(nodes)
    drow = dict(decision_id=did, court_id=rec["court_id"], decision_type=rec["decision_type"],
                held_form="full_text", tree_id=tid, work=work, expression=expr,
                official_ids=[])
    cands = []
    for sch, v in res.get("official_ids", []):
        n = None if ID_COUNTS is None else ID_COUNTS.get(id_key(rec["court_id"], sch, v), 0)
        if n == 1:
            drow["official_ids"].append([sch, v])
        else:  # not proved one-to-one in this court (or no count held): a candidate, never an id
            cands.append([sch, v])
    if cands:
        drow["ext"] = {"id_candidates": cands, "id_counts_held": ID_COUNTS is not None}
    if rec.get("date"):
        drow["decision_date"] = rec["date"]
    add("decision", drow)
    nparty = 0
    for i, ns, ne, role, rs, re_ in res.get("parties", []):
        n = by_unit.get(i)
        if n is None or n["kind"] != "party":
            continue
        row = dict(node=n["node_key"], name_span=[th, ns, ne], name_raw=data[ns:ne].decode("utf-8"), role=role)
        if rs is not None:
            row["role_raw"] = [th, rs, re_]
        add("party", row); nparty += 1
    ops = [n for n in nodes if n["kind"] == "opinion"]
    types = res.get("opinion_types") or []
    for j, n in enumerate(ops):
        t = types[j] if len(types) == len(ops) else res.get("opinion_type", "unspecified")
        add("opinion", dict(node=n["node_key"], opinion_type=t))
    kinds = {}
    for n in nodes:
        kinds[n["kind"]] = kinds.get(n["kind"], 0) + 1
    nref, drop = references(out, rec["court_id"], tid, th, data, us, by_unit)
    replay_ok = K.text_key(text_of(src)) == th and K.source_key(src) == sh
    st = dict(nodes=len(nodes), provisions=0, judgment_units=kinds.get("paragraph", 0),
              unit_kinds={k: v for k, v in sorted(kinds.items())}, stated=None,
              sha_ok=bool(replay_ok and (not rec.get("sha256") or rec["sha256"] == sh)),
              acquisition_sha_state=("unknown" if not rec.get("sha256") else "match" if rec["sha256"] == sh else "differs"),
              acquisition_sha256=rec.get("sha256") or None, reconstruction_sha256=sh, replay_ok=replay_ok,
              unparsed=kinds.get("unparsed", 0), references=nref, references_dropped=drop, tree_id=tid,
              operative=kinds.get("operative_part", 0), reasoning=kinds.get("reasoning", 0),
              facts=kinds.get("facts", 0), opinions=len(ops), parties=nparty,
              body_only=not any(kinds.get(k) for k in ("facts", "reasoning", "operative_part")))
    return tid, st
