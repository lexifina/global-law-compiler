"""taxast/1 -> core rows (tables 2, 3 and 30) without parsing any act again.

One upstream tree file gives one tree row (origin imported), one text row (the source
bytes read through the proved alignment) and the node rows. Everything the core fields do
not carry is kept verbatim under ext.tax, so exporter.export gives back the same bytes.
"""
from bisect import bisect_right
import hashlib
import json
import re
from xml.parsers import expat

from . import ids, spans
from .align import Alignment, Unaligned
from .profile import BASE_KEYS, KIND_IN, ROOT_KIND_NATIVE, HEADING_KIND_NATIVE


class IntegrityError(Exception):
    """The upstream file breaks a rule of its own format; it is not imported."""


# payload lengths at which the snapshot cuts texts (FORMAT.md does not state them): 2,000,
# 8,000 and 20,000 characters (264, 40 and 955 nodes at exactly that length, against 18, 0
# and 0 one character shorter). A text of exactly such a length may be cut.
CAPS = frozenset((2000, 8000, 20000))
CAP = 20000  # the largest cap (kept for callers of the earlier single cap)
REPLACEMENT = "\ufffd"
# words after a reference that name another instrument ("Section 15 of Act No. 1 of 2009")
AMENDMENT_NOTE = re.compile(
    r"\[Section\s+[0-9]+\s+Subsection\s+\([0-9]+\)\s+amended\b[^\[\]]*\]", re.I)
ACT_QUALIFIED = re.compile(r"(?i)\s*,?\s*(?:of|in|under)\s+(?!this\b|these\b)(?:the\s+)?(?:[A-Z][\w'\u2019.-]*\s+){0,8}"
                           r"(?:Act|Acts|Law|Code|Ordinance|Decree|Regulations?|Rules|Order|Statute|Cap\.?)\b")
# fault -> counter (FLAG-8): a tree is eligible only when every counter is zero (fail closed)
CATEGORY = {"text_sha1_mismatch": "structural", "address_withheld": "structural",
            "span_fail": "span", "span_U9": "span", "span_A5": "span", "span_A7": "span",
            "span_unaligned": "span", "span_missing": "span", "span_source_gap": "span",
            "span_empty_words": "span",
            "ref_at_wrong": "ref", "ref_dangling": "ref",
            "suspect_decoding": "decoding", "title_suspect_decoding": "decoding",
            "capped_payload": "cap", "span_cut_prefix": "cap", "payload_prefix": "cap",
            "own_overlap": "structural", "embedded_units": "structural"}
COUNTERS = ("structural", "span", "ref", "decoding", "cap", "integrity")


def sha1_rule(text):
    return hashlib.sha1(" ".join((text or "").split()).encode("utf-8")).hexdigest()


def integrity(doc, meta=None):
    """Executable checks run on every import. Returns the list of node-level faults;
    raises IntegrityError when the file cannot be imported faithfully."""
    if not isinstance(doc, dict) or doc.get("format") != "taxast/1":
        raise IntegrityError("not a taxast/1 tree")
    nodes = doc.get("nodes")
    if not isinstance(nodes, list):
        raise IntegrityError("nodes missing")
    seen = set()
    for i, n in enumerate(nodes):
        if list(n)[:len(BASE_KEYS)] != BASE_KEYS:
            raise IntegrityError("node %d: base fields missing or out of order" % i)
        if n["id"] in seen:
            raise IntegrityError("duplicate id %r" % n["id"])
        if n["kind"] not in KIND_IN:
            raise IntegrityError("unknown kind %r" % n["kind"])
        p = n["parent"]
        if p is not None and p not in seen:
            raise IntegrityError("parent %r of %r not before it (missing or cycle)" % (p, n["id"]))
        seen.add(n["id"])
    if meta is not None and meta.get("nodes") is not None and meta["nodes"] != len(nodes):
        raise IntegrityError("node count %d differs from listing %d" % (len(nodes), meta["nodes"]))
    faults = []
    for n in nodes:
        if n["text_sha1"] != sha1_rule(n["text"]):
            faults.append((n["id"], "text_sha1_mismatch"))
    return faults


def is_dec(c):
    """FLAG-20265: c is a plain decimal number that int() reads ("12", Arabic-Indic "\u0662");
    superscript, circled and other non-decimal digits ("1\u00b2", "\u2460") are not, nor are
    numbers of more than 18 digits."""
    return isinstance(c, str) and 0 < len(c) <= 18 and c.isdecimal()


def successor(p, c):
    """c is the number that follows p ("1" -> "2", "a" -> "b"): a sibling-like number."""
    if not isinstance(p, str) or not isinstance(c, str):
        return False
    if is_dec(p) and is_dec(c):
        return int(c) == int(p) + 1
    if len(p) == 1 and len(c) == 1 and p.isalpha() and c.isalpha():
        return ord(c) == ord(p) + 1
    return False


def num_key(c):
    """The ordinal behind a sibling-like number, as successor() reads it: ("d", 3) for "3",
    ("a", 98) for "b"; None for any other number."""
    if not isinstance(c, str):
        return None
    if is_dec(c):
        return ("d", int(c))
    if len(c) == 1 and c.isalpha():
        return ("a", ord(c))
    return None


def sibling_of_ancestor(n, up, kids=None):
    """FLAG-2: an ancestor above the parent, of the same kind and numbered just before n,
    whose span ends where or before n starts: n reads as that ancestor's next sibling (a
    sequence nested as a chain), not as its descendant. Returns that ancestor's id or None.
    When the parent already holds n's predecessor of the same kind (n belongs to its own
    run, e.g. (a),(b) under (i) under (a)) and that predecessor ends where or before n
    starts, n is not a chain member: None."""
    s = n["span"]
    par = up.get(n["parent"])
    if not isinstance(s, dict) or type(s.get("start")) is not int or par is None:
        return None
    if kids is not None:
        # kids: parent -> {(kind, num_key): smallest end among valid spans}; the exemption needs
        # a same-kind predecessor that ends where or before n starts (FLAG-20256)
        pk = num_key(n["num"])
        if pk is not None:
            e = kids.get(n["parent"], {}).get((n["kind"], pk[0], pk[1] - 1))
            if e is not None and e <= s["start"]:
                return None
    q = up.get(par["parent"])
    while q is not None:
        qs = q["span"]
        if (q["kind"] == n["kind"] and successor(q["num"], n["num"]) and isinstance(qs, dict)
                and type(qs.get("end")) is int and s["start"] >= qs["end"]):
            return q["id"]
        q = up.get(q["parent"])
    return None


def id_through_sibling(n, ids_in_file):
    """FLAG-2 (note): the id is built through a sibling ("X/1/2" under parent "X"). The id is
    kept exactly; the core address comes from the path, so this is recorded, not a fault."""
    i, p = n["id"], n["parent"]
    if p is None or "/" not in i:
        return False
    pre = i.rsplit("/", 1)[0]
    return pre != p and pre in ids_in_file and pre.startswith(p + "/")


EMBED_AT = r"(?:^|(?<=\s))%d\.\s+(?=[\[A-Z\u00C0-\u024F\u0400-\u04FF])"
REF_WORD = re.compile(r"(?i)(?:section|sections|article|articles|art|s|ss|§|no|nos|paragraph|para|"
                      r"clause|rule|regulation|item|of|and|or|to|under|in)\s*$")
REPEAL_AT = re.compile(r"[\[(]\s*(?:Section|Article|Regulation|Rule|Clause)s?\s+([0-9]+[A-Za-z]{0,3})\s+"
                       r"(?:Repealed|Omitted|Deleted|Revoked|Spent|Expired)\b", re.I)


def _label_at(text, x, pos):
    """The first place at or after pos where "x. " opens a unit (not "section x. ")."""
    for m in re.finditer(EMBED_AT % x, text[pos:]):
        if not REF_WORD.search(text[max(0, pos + m.start() - 14):pos + m.start()]):
            return pos + m.start(), pos + m.end()
    return None


def embedded_units(n, nxt, nums):
    """FLAG-5: units of the node's own numbered sequence printed inside its text with no node
    of their own. (a) "N+1. ", "N+2. " ... in order fill exactly the numbers missing between
    this node (N) and the next numbered node of its kind, and are not part of an inner run
    "1. " ... "N. " (the node's own paragraphs); (b) a printed repeal marker ("[Section 25
    Repealed ...") for a number that has no node of that kind. Returns [(num, at, how)]."""
    text = n["text"] or ""
    out = []
    num = n["num"]
    if is_dec(num) and nxt is not None and nxt > int(num) + 1:
        N, pos, found = int(num), 0, []
        for x in range(N + 1, nxt):
            m = None if str(x) in nums else _label_at(text, x, pos)
            if m is None:
                found = []
                break
            found.append((str(x), m[0], "numbered"))
            pos = m[1]
        if found:
            run = 0
            for k in range(1, N + 1):
                m = _label_at(text, k, run)
                if m is None or m[0] >= found[0][1]:
                    break
                run = m[1]
            else:
                found = []  # "1. " ... "N. " run on: the node's own numbered paragraphs
        out.extend(found)
    for m in REPEAL_AT.finditer(text):
        if m.group(1) not in nums and m.group(1) != num:
            out.append((m.group(1), m.start(), "repeal_marker"))
    return out


class _GiiEvidence:
    """Index only the printed XML metadata slots, not the law's structure.

    FLAG-20289: a GII body span can start *after* the relevant title. No
    substring search, neighbouring norm or repeat in prose can prove it.
    XML byte indexes are on the same aligned buffer as the core segments.
    """
    _base = ('dokumente', 'norm')
    _meta = _base + ('metadaten',)
    _slots = {_meta + ('titel',): 'titel',
              _meta + ('gliederungseinheit', 'gliederungstitel'): 'gliederungstitel'}
    _kinds = {'part': 'gliederungstitel', 'chapter': 'gliederungstitel',
              'section': 'titel', 'note': 'titel', 'schedule': 'titel'}
    _tag = re.compile(rb"""<[^<>"']*(?:(?:"[^"]*"|'[^']*')[^<>"']*)*>""")

    def __init__(self, text):
        self.starts = []
        self.norms = []
        self.text = text
        parser = expat.ParserCreate(encoding='UTF-8')
        path, offsets, slots = [], [], {}

        def start(name, attrs):
            path.append(name)
            offsets.append(parser.CurrentByteIndex)

        def end(name):
            here = tuple(path)
            left, right = offsets.pop(), parser.CurrentByteIndex
            if here in self._slots:
                tag = self._tag.match(text, left, right)
                slots.setdefault(self._slots[here], []).append((tag.end() if tag else right, right))
            elif here == self._base:
                self.starts.append(left)
                self.norms.append((right, slots.copy()))
                slots.clear()
            path.pop()

        def reject(*args):
            raise ValueError('entity declaration')

        parser.StartElementHandler = start
        parser.EndElementHandler = end
        parser.EntityDeclHandler = reject
        parser.SetParamEntityParsing(expat.XML_PARAM_ENTITY_PARSING_NEVER)
        try:
            parser.Parse(text, True)
        except (expat.ExpatError, ValueError, LookupError):
            self.starts.clear()
            self.norms.clear()
        finally:
            parser.StartElementHandler = parser.EndElementHandler = None

    def locate(self, node, a, b):
        i = bisect_right(self.starts, a) - 1
        if i < 0 or b > self.norms[i][0]:
            return None
        matches = self.norms[i][1].get(self._kinds.get(node['kind']), [])
        if len(matches) == 1:
            l, r = matches[0]
            if self.text[l:r] == node['title'].encode():
                return l, r
        return None


# Native fallback fields are retained verbatim. A by-position excerpt can
# locate text, but unlike an explicit caption it does not identify a heading.
_ARTICLE_PREFIX = re.compile(r'^\s*第\s*[0-9一二三四五六七八九十百千零]+\s*条')


def _fallback(parser, n, tax, stext, a):
    k, title = n['kind'], n['title']
    if parser == 'p_generic' and k in ('section', 'note'):
        first, nl, rest = stext.partition('\n')
        line = rest.partition('\n')[0] if nl and k == 'section' else ''
        pos = len(first) + len(nl) + len(line) - len(line.lstrip())
        matched = line.strip() == title
    elif parser == 'p_single' and k == 'section':
        line = stext.partition('\n')[0]
        prefix = _ARTICLE_PREFIX.match(line)
        if not prefix:
            return False
        # Only the actual suffix, not a later occurrence in the body.
        stripped = line.rstrip()
        pos = len(stripped) - len(title)
        matched = pos >= prefix.end() and stripped.endswith(title)
    else:
        return False
    tax['title_basis'] = 'fallback_line'
    if matched:
        start = a + len(stext[:pos].encode('utf-8'))
        tax['title_match'] = [start, start + len(title.encode('utf-8'))]
    return True


_NAVIGATION = re.compile(
    r'\bOpen Data Help Click to return on the top page Alert Okay\s*$'
    r'|\bPrevious §\s*[0-9]'
    r'|\bNext §\s*[0-9](?=.*\bScroll Up\s*$)', re.S)


def _review_navigation(n, row, tax):
    # Review signal only. Keep the supplied text, reference positions (character
    # indexes in the native text), evidence and structural counters unchanged.
    menu = _NAVIGATION.search(n['text'] or '')
    if menu is None:
        return
    if row['quality'] == 'ok':
        row['quality'] = 'parse_partial'
    tax['native_review'] = ['navigation']
    suspect = [i for i, ref in enumerate(n['refs'] or [])
               if isinstance(ref.get('at'), int) and ref['at'] >= menu.start()]
    if suspect:
        tax['review_refs'] = suspect
        tax['native_review'].append('navigation_reference')


# a body paragraph of the span: the same words in its prose are no printed title (FLAG-20289)
_BODY_P = re.compile(r"<[Pp](?:\s[^>]*)?>.*?</[Pp]>", re.S)


def title_at(title, stext):
    """Byte offsets (in the span) of the title printed verbatim (spans.find_title) outside the span's body
    paragraphs (<P>...</P>), or None."""
    if not title or stext is None or not title.strip():
        return None
    i = spans.find_title(title, _BODY_P.sub(lambda m: " " * len(m.group()), stext))
    if i < 0:
        return None
    a = len(stext[:i].encode("utf-8"))
    return a, a + len(title.encode("utf-8"))


def complete(text, stext):
    """The span ends with the whole folded payload, so nothing of the span follows the
    payload's last word (FLAG-20124: the whole payload is compared, not its tail)."""
    nt, t = spans.textside(text), spans.norm(text)
    return not proper_prefix(text, stext) and any(ns.endswith(nt) or ns.endswith(t) for ns in (
        spans.norm(stext), spans.markup(stext), spans.markup(stext, inline_join=True)))


def proper_prefix(text, stext):
    """The payload is a proper prefix of the span and the rest holds words (FLAG-20131)."""
    nt = spans.textside(text)
    for ns in (spans.norm(stext), spans.markup(stext), spans.markup(stext, inline_join=True)):
        for t in (spans.norm(text), nt):
            if t and len(ns) > len(t) and ns.startswith(t) and spans.ALNUM.search(ns[len(t):]):
                return True
    return False


def node_faults(n, stext, ids_in_file, tax, leaf=True):
    """Node-level checks beyond the span ladder (FLAG-20102, 20105, 6). Returns fault names;
    notes that are not faults (a cross-file claim kept unverified) go to tax["notes"]."""
    out = []
    text = n["text"] or ""
    for k, r in enumerate(n["refs"] or []):
        raw, at = r.get("raw"), r.get("at")
        if not isinstance(raw, str) or type(at) is not int or at < 0 or text[at:at + len(raw)] != raw:
            # FLAG-20125: an offset is a plain non-negative integer (not a boolean)
            out.append("ref_at_wrong")
            at = None
        tf, cf = r.get("target_file"), r.get("cross_file")
        if tf or cf:
            # the claim is kept as printed; a target in another file is not proof of work,
            # territory or date (FLAG-3)
            note = {"ref": k, "ref_scope": "target_file" if tf else "cross_file",
                    "claim": "unverified"}
            if at and re.fullmatch(r"Section\s+[0-9]+", raw, re.I) and AMENDMENT_NOTE.match(text, at - 1):
                note["annotation"] = "editorial"
            tax.setdefault("notes", []).append(note)
        elif r.get("resolved") is True and not r.get("external"):
            if r.get("to") not in ids_in_file:
                out.append("ref_dangling")
            elif at is not None and ACT_QUALIFIED.match(text, at + len(raw)):
                # FLAG-20130: the words name another act; the in-file target is kept as
                # printed but is a claim nobody has proved
                tax.setdefault("notes", []).append({"ref": k, "ref_scope": "act_qualified",
                                                    "claim": "unverified"})
    if REPLACEMENT in text:
        out.append("suspect_decoding")
    if len(text) in CAPS:
        # FLAG-20124: the whole folded payload is compared, never only its tail
        if stext is None or not complete(text, stext):
            out.append("capped_payload")
    elif leaf and stext is not None and text.strip() and proper_prefix(text, stext):
        out.append("payload_prefix")
    return sorted(set(out), key=out.index)


def import_tree(raw_file, upstream_file, snapshot, source_bytes, meta=None, instrument=None):
    """raw_file: bytes of the upstream tree file; source_bytes: bytes of source.file or None."""
    doc = json.loads(raw_file)
    faults = integrity(doc, meta)
    bad_sha = {i for i, _ in faults}
    src = doc["source"]
    mode = spans.source_mode(src.get("file"))
    gaps = []
    align = None
    if source_bytes is None:
        gaps.append("source_not_held")
    elif hashlib.sha256(source_bytes).hexdigest() != src["sha256"] or len(source_bytes) != src["bytes"]:
        raise IntegrityError("source bytes differ from source.sha256/bytes")
    else:
        try:
            align = Alignment(source_bytes)
        except Unaligned as e:
            gaps.append("source_unaligned:" + str(e))
    gii = (_GiiEvidence(align.text) if align is not None and src.get("parser") == "p_gii_xml"
           else None)
    fsha = hashlib.sha256(raw_file).hexdigest()
    spec = ids.build_spec(fsha)
    work = ids.work_id(upstream_file, instrument)
    expr = ids.expression_id(snapshot, upstream_file)
    tsha = align.text_sha256 if align is not None else (src.get("sha256") or fsha)
    rend = ids.rendition_id(expr, tsha, mode == "markup")
    tkey = ids.tree_key(work, expr, rend, spec)
    keyed = {"work": work, "expression": expr, "rendition": rend, "digests": spec,
             "rendition_text_sha256": tsha}
    text_row = None
    if align is not None:
        text_row = {"text_sha256": align.text_sha256, "source_sha256": src["sha256"],
                    "extractor": "taxast-align@1", "offset_unit": "utf8-bytes",
                    "method": "as_received", "identity": align.identity, "bytes": len(align.text)}
    top = {k: v for k, v in doc.items() if k != "nodes"}
    root = {"path": (), "kind": "instrument", "kind_native": ROOT_KIND_NATIVE,
            "label_raw": doc.get("act"), "label_source": "file_name", "segments": [],
            "state_printed": "text", "quality": "ok", "basis": "rule",
            "ext": {"tax": {"doc": top, "top_order": list(doc), "file": upstream_file,
                            "snapshot": snapshot}}}
    out = [root]
    ids_in_file = {n["id"] for n in doc["nodes"]}
    has_kids = {n["parent"] for n in doc["nodes"]}
    kid_spans = {}
    for n in doc["nodes"]:
        if isinstance(n["span"], dict):
            kid_spans.setdefault(n["parent"], []).append(n["span"])
    by_id = {}
    nkids = {(): 0}
    checks = {}
    up = {n["id"]: n for n in doc["nodes"]}
    kids_of = {}
    for n in doc["nodes"]:
        ks = n["span"]
        if (isinstance(ks, dict) and type(ks.get("start")) is int and type(ks.get("end")) is int
                and 0 <= ks["start"] <= ks["end"]):
            nk = num_key(n["num"])
            if nk is not None:
                d = kids_of.setdefault(n["parent"], {})
                key = (n["kind"], nk[0], nk[1])
                d[key] = min(d.get(key, ks["end"]), ks["end"])
    nums_by_kind, nxt_num, last = {}, {}, {}
    for n in doc["nodes"]:
        k, v = n["kind"], n["num"]
        nums_by_kind.setdefault(k, set()).add(v)
        if is_dec(v):
            if k in last:
                nxt_num[last[k]] = int(v)
            last[k] = n["id"]
    for seq, n in enumerate(doc["nodes"]):
        ppath = () if n["parent"] is None else by_id[n["parent"]]["path"]
        nkids[ppath] += 1
        path = ppath + (nkids[ppath],)
        nkids[path] = 0
        x = {k: n[k] for k in n if k not in BASE_KEYS}
        tax = {"id": n["id"], "seq": seq, "in_force_from": n["in_force_from"],
               "amended_by": n["amended_by"], "refs": n["refs"]}
        if x:
            tax["x"] = x
        row = {"path": path, "kind": KIND_IN[n["kind"]], "kind_native": n["kind"],
               "label_raw": n["num"] if n["num"] is not None else "",
               "label_source": "text" if n["num"] is not None else "counted",
               "official_id": x.get("legi_id"), "basis": "rule",
               "state_printed": "repealed_marker" if n["repealed"] is True else "text",
               "segments": [], "quality": "ok", "text": n["text"], "ext": {"tax": tax}}
        if n["repealed"] not in (True, False):
            tax["repealed"] = n["repealed"]
        if n["id"] in bad_sha:
            tax["text_sha1"] = n["text_sha1"]
            row["quality"] = "parse_partial"; tax["gap"] = "text_sha1_mismatch"
        sp = n["span"]
        res = None
        stext = None
        if sp is not None and align is not None:
            try:
                if not (0 <= sp["start"] <= sp["end"] <= len(source_bytes)) or set(sp) != {"start", "end"}:
                    raise Unaligned("span out of range")
                a, b = align.map_line_end(sp["start"]), align.map_line_end(sp["end"], end=True)
                if align.unmap(a) != sp["start"] or align.unmap(b) != sp["end"]:
                    # only a span edge between CR and LF gets here: keep the upstream span
                    tax["span"] = sp
                    tax["span_edge"] = "inside_crlf"
                row["segments"] = [(align.text_sha256, a, b, "own")]
                par = by_id.get(n["parent"])
                if par is not None and par["segments"]:
                    (h, pa, pb, prole), = par["segments"]
                    if pa <= a and b <= pb and prole == "own":
                        # FLAG-1: the parent's span holds a child's words: it is an envelope
                        # (evidence of extent), not the parent's own words
                        par["segments"] = [(h, pa, pb, "envelope")]
                    elif a >= pb and par["kind_native"] == n["kind"] and successor(par["label_raw"], n["num"]):
                        # FLAG-2: same kind as the parent and placed after it, like a sibling
                        tax["address_withheld"] = "sibling_like_child"
                stext = align.text[a:b].decode("utf-8")
                res = spans.check(n["text"] or "", stext, mode)
            except (Unaligned, UnicodeDecodeError) as e:
                tax["span"] = sp; res = "unaligned"; tax.setdefault("gap", "span_unaligned:" + str(e))
        elif sp is not None:
            tax["span"] = sp; res = "source_gap"
        elif n["text"]:
            res = "missing"  # FLAG-20102: own words with no place in the source
        else:
            res = "no_span"
        if stext is not None and len(n["text"] or "") in CAPS and not complete(n["text"], stext):
            # a payload cut at a cap: its words up to the last whole token are read again
            # under the exact transforms; never counted as exact (capped_payload stays)
            cut = n["text"].rstrip()
            cut = cut[:max(cut.rfind(" "), 0)]
            if res in spans.EXACT or cut and spans.check(cut, stext, mode) in spans.EXACT:
                res = "cut_prefix"
        if res == "empty" and stext is not None:
            # a node with no words of its own: its span is proved when, outside its
            # children, it shows nothing but the node label and title
            pieces = spans.own_pieces(source_bytes, sp, kid_spans.get(n["id"], []))
            if spans.empty_rest(pieces, [n["num"], n["title"]], mode, n["kind"]):
                res = "empty_words"
            else:
                tax["empty"] = "label_words" if spans.empty_rest(pieces, [], mode) else "no_words"
        checks[n["id"]] = res
        nf = node_faults(n, stext, ids_in_file, tax, leaf=n["id"] not in has_kids)
        if "address_withheld" not in tax:
            h = sibling_of_ancestor(n, up, kids_of)
            if h is not None:
                # FLAG-2: a sequence nested as a chain: n follows an ancestor of its kind
                tax["address_withheld"] = "sibling_of_ancestor"
                tax["sibling_of"] = h
        if id_through_sibling(n, ids_in_file):
            tax.setdefault("notes", []).append({"id_form": "through_sibling"})
        if "address_withheld" in tax:
            nf.append("address_withheld")
        emb = embedded_units(n, nxt_num.get(n["id"]), nums_by_kind.get(n["kind"], set()))
        if emb:
            # FLAG-5: units of this sequence printed inside the node with no node of their own
            tax["embedded_units"] = [{"num": x, "at": at, "how": how} for x, at, how in emb]
            nf.append("embedded_units")
        if res not in spans.EXACT and res not in ("empty", "no_span"):
            nf.insert(0, "span_" + res)
        for why in nf:
            faults.append((n["id"], why))
        if nf:
            tax["faults"] = nf
            if "suspect_decoding" in nf:
                row["quality"] = "ocr_suspect"
            elif row["quality"] == "ok":
                row["quality"] = "parse_partial"
            tax.setdefault("gap", nf[0])
        _review_navigation(n, row, tax)
        if res == "T0" and not nf and n["text"] == align.text[a:b].decode("utf-8"):
            row["_words"] = row.pop("text"); tax["text_from_span"] = True
        else:
            tax["text"] = row.pop("text")
        by_id[n["id"]] = row
        out.append(row)
        if n["title"] is not None:
            # Only emit a heading with a proved byte position. Preserve the
            # literal field on the native row otherwise (including empty titles).
            at = None
            if stext is not None and n["title"].strip() and REPLACEMENT not in n["title"]:
                if _fallback(src.get("parser"), n, tax, stext, a):
                    pass  # location only; keep title_unproved below
                elif gii is not None:
                    at = gii.locate(n, a, b)
                else:
                    rel = title_at(n["title"], stext)
                    if rel is not None:
                        at = a + rel[0], a + rel[1]
            if at is not None:
                nkids[path] += 1
                hp = path + (nkids[path],)
                nkids[hp] = 0
                # title evidence only: not a second ownership claim (FLAG-1, 18:37Z)
                out.append({"path": hp, "kind": "heading", "kind_native": HEADING_KIND_NATIVE,
                            "label_raw": "", "label_source": "counted",
                            "segments": [(align.text_sha256, at[0], at[1], "evidence")],
                            "state_printed": "text", "quality": "ok", "basis": "rule",
                            "ext": {"tax": {"title": n["title"]}}})
            else:
                tax["title"] = n["title"]
                if REPLACEMENT in n["title"]:
                    tax["title_gap"] = "suspect_decoding"
                    faults.append((n["id"], "title_suspect_decoding"))
                    row["quality"] = "ocr_suspect"
                elif not n["title"].strip():
                    tax["title_gap"] = "title_empty"
                else:
                    tax["title_gap"] = "title_unproved"
    sweep_own(out, faults)
    if gaps:
        # a file with an integrity gap proves nothing: its instrument row is withheld too
        root["quality"] = "parse_partial"
        root["ext"]["tax"]["gap"] = gaps[0]
    return finish(out, tkey, doc, upstream_file, fsha, text_row, gaps, checks, faults, keyed)


def sweep_own(rows, faults):
    """FLAG-1/FLAG-20122: own segments of one tree must be pairwise disjoint, across all paths.

    1. An ancestor whose own segment shares bytes with a descendant's nonempty own segment
       (contains it, or overlaps it in part, as a table child that starts inside its parent
       and runs past it) holds that descendant's words: it becomes an envelope (evidence of
       extent) and the descendant keeps its own claim.
    2. Any own segments still overlapping are claims nobody has proved (siblings, roots,
       unrelated paths): every one of them becomes role "overlap", the row parse_partial
       with gap own_overlap. The raw span stays in the segment, so the round trip holds.
    """
    by_path = {r["path"]: r for r in rows}

    def own(r):
        return [i for i, s in enumerate(r["segments"]) if s[3] == "own" and s[1] < s[2]]

    for r in rows:
        for i in own(r):
            _, a, b, _ = r["segments"][i]
            for k in range(len(r["path"]) - 1, 0, -1):
                anc = by_path.get(r["path"][:k])
                if anc is None:
                    continue
                for j in own(anc):
                    h, pa, pb, _ = anc["segments"][j]
                    if pa < b and a < pb:
                        anc["segments"][j] = (h, pa, pb, "envelope")
    segs = sorted((r["segments"][i][0], r["segments"][i][1], r["segments"][i][2], n, i)
                  for n, r in enumerate(rows) for i in own(r))
    hit = set()
    maxend, cur = -1, None
    for k, (h, a, b, n, i) in enumerate(segs):
        if h != cur:
            maxend, cur = -1, h
        nxt = segs[k + 1] if k + 1 < len(segs) else None
        if a < maxend or (nxt is not None and nxt[0] == h and nxt[1] < b):
            hit.add((n, i))
        maxend = max(maxend, b)
    for n, i in sorted(hit):
        r = rows[n]
        h, a, b, _ = r["segments"][i]
        r["segments"][i] = (h, a, b, "overlap")
        tax = r["ext"]["tax"]
        if "_words" in r:
            # the words no longer rest on an own claim: keep them in the row
            tax["text"] = r.pop("_words"); tax.pop("text_from_span", None)
        nid = tax.get("id")
        faults.append((nid, "own_overlap"))
        tax.setdefault("faults", []).append("own_overlap")
        tax.setdefault("gap", "own_overlap")
        if r["quality"] == "ok":
            r["quality"] = "parse_partial"


def counters(faults, gaps):
    """FLAG-8: one counter per category; eligible only when all are zero (fail closed)."""
    c = {k: 0 for k in COUNTERS}
    for _, why in faults:
        c[CATEGORY.get(why, "integrity")] += 1
    c["integrity"] += len(gaps)
    c["eligible"] = not any(c[k] for k in COUNTERS)
    return c


def finish(rows, tkey, doc, upstream_file, fsha, text_row, gaps, checks, faults, keyed):
    """Keys, parent links and the tree row."""
    by_path = {}
    for r in rows:
        r["node_key"] = ids.node_key(tkey, r["path"])
        r["ord"] = r["path"][-1] if r["path"] else 1
        r["ord_source"] = "file_order"
        r["parent_key"] = by_path[r["path"][:-1]]["node_key"] if r["path"] else None
        if r["kind"] == "heading":
            words = r["ext"]["tax"]["title"]
        elif "_words" in r:
            words = r.pop("_words")
        else:
            words = r["ext"].get("tax", {}).get("text") or ""
        r["content_key"] = ids.content_key(words or "")
        by_path[r["path"]] = r
    kids = {}
    for r in rows:
        if r["path"]:
            kids.setdefault(r["path"][:-1], []).append(r)
    for r in sorted(rows, key=lambda r: -len(r["path"])):
        ch = [(c["kind"], c["ord"], c["subtree_key"]) for c in kids.get(r["path"], [])]
        r["subtree_key"] = ids.subtree_key(r["content_key"], r["kind"], ch, r["quality"] != "ok")
    src = doc["source"]
    tree = {"tree_id": tkey, "rendition": keyed["rendition"], "work": keyed["work"],
            "expression": keyed["expression"],
            "rendition_text_sha256": keyed["rendition_text_sha256"],
            "build_spec": {"profile": "taxast/1", "importer": ids.IMPORTER_VERSION,
                           "hash_encoding": ids.HASH_ENCODING, "digests": keyed["digests"]},
            "root_key": rows[0]["node_key"], "origin": "imported",
            "import_ref": {"file": upstream_file, "sha256": fsha, "format": "taxast/1",
                           "nodes": len(doc["nodes"])},
            "gaps": gaps, "text": text_row, "counters": counters(faults, gaps)}
    return {"tree": tree, "nodes": rows, "checks": checks, "faults": faults}
