"""Polish adapter: one tree per provision file of the held repository at the commit.

Each provision file (<type>/<year>/<number>/art-*.md, par-*.md, preambula.md) is one
source (bytes identified by sha256) with one acquisition per repository path. The text is
the NFC form of the bytes (method as_received; the held files are UTF-8 without CR).

Tree shape (one tree per provision file):
  instrument (root, whole text)
    heading           one leaf per "## ..." line printed before the provision heading
                      (chapter and title lines carried into the file; ext.division_line)
    provision         from the "# Art. N." / "# § N." line to the end without trailing newlines
      heading         the "# ..." line
Heading-free files require role checks before falling back to preamble -> recital.
Amendment wording in a provision body gives effect rows (table 9) by effects.extract:
recorded only, never applied. Spans are [text_sha256, start, end] in UTF-8 bytes.
Keys use the reference functions (profile glc-s1-ref-v1) until compiler/ids lands.
"""
from __future__ import annotations

import hashlib
import os
import re
import unicodedata

from . import effects as E

PARSER = "pl_prov-1"
HOLDING = "corpora/poland-law"
MEDIA = "text/markdown"
LICENCE = "PL copyright act art. 4 (normative acts not protected)"
PIN = "049d739ed5fbef65744456655bda795efeb25305"
LICENSE_BLOB = "eecb2500d1c7721b1f3e7ec853f5520bdb205be3"   # git rev-parse PIN:LICENSE in the holding
RIGHTS = "open"
RIGHTS_BASIS = ("ustawa z dnia 4 lutego 1994 r. o prawie autorskim i prawach pokrewnych, art. 4 pkt 1 "
                "(akty normatywne nie stanowią przedmiotu prawa autorskiego)")
TERMS_CLAUSE = ("\"Nie stanowią przedmiotu prawa autorskiego: 1) akty normatywne lub ich urzędowe projekty;\" "
                "(art. 4 pkt 1); the API documentation (https://api.sejm.gov.pl/) states no terms of use "
                "(REPRODUCE.md)")
RETRIEVAL_BASIS = ("holding commit " + PIN + "; acts read from the Sejm ELI API (api.sejm.gov.pl / eli.gov.pl) "
                   "at build 2026-10-28/2026-11-02 (REPRODUCE.md) and last checked against the source "
                   "2026-12-11T06:06:23Z (FRESHNESS.md); the fetch time of each file is not recorded")
REND_FORMAT = "marked_text"                 # idkeys.FMT
OBSERVED_ON = "2026-12-11T06:06:23Z"  # committer time of PIN (git log -1 --format=%cI), UTC
# File names carry Polish letters too ("art-095ł.md"; FLAG-60104 index comparison).
PROV_RE = re.compile(r"(?:art|par)-[0-9]+[a-z0-9_ąćęłńóśźż-]*\.md$")


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _impl() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    h = hashlib.sha256()
    for f in ("adapter.py", "effects.py"):
        with open(os.path.join(here, f), "rb") as fh:
            h.update(f.encode() + b"\0" + fh.read())
    return h.hexdigest()


IMPL = _impl()


def _rules_spec() -> str:
    """The effect grammar as text (patterns of effects.py), for the rules digest."""
    return "\n".join(v.pattern for k, v in sorted(vars(E).items())
                     if k.isupper() and hasattr(v, "pattern"))


RULES_SPEC = _rules_spec()


def is_provision(path: str) -> bool:
    p = path.split("/")
    return len(p) == 4 and (p[3] == "preambula.md" or bool(PROV_RE.match(p[3])))


def act_of(path: str) -> str:
    return "/".join(path.split("/")[:3])


ELI_RE = re.compile(r"/acts/(DU|MP)/(\d{4})/(\d+)>?")


def readme_info(readme: bytes | None) -> dict:
    """Title, gazette line and ELI address from the act folder's README.md."""
    if not readme:
        return {}
    lines = readme.decode("utf-8").split("\n")
    info = {"title": lines[0][2:].strip() if lines and lines[0].startswith("# ") else None}
    for ln in lines[1:6]:
        m = ELI_RE.search(ln)
        if m:
            info["eli"] = ln[ln.index("<") + 1:ln.rindex(">")] if "<" in ln and ">" in ln else None
            info["gazette"], info["year"], info["number"] = m.group(1).lower(), m.group(2), m.group(3)
            info["gazette_line"] = ln.split(" \u00b7 ")[0].strip()
        if ln.startswith("Tekst jednolity:"):
            info["consolidated"] = ln[len("Tekst jednolity:"):].strip()
    return info


def act_address(act: str, info: dict) -> str:
    t, y, n = act.split("/")
    if info.get("year") == y and info.get("number") == n:
        return "leg:pl/%s/%s/%s" % (info["gazette"], y, n)
    return "leg:pl/%s/%s/%s" % (t, y, n)


MARK_RE = re.compile(r"\(\s*(uchylon[ya]|uchylone|skreślon[ya]|skreślone|utracił[ay]?\s+moc|"
                     r"pominięt[ya]|pominięte)\s*\)\s*\.?")


def text_state(body: str) -> str:
    b = body.strip()
    m = MARK_RE.fullmatch(b)
    if not m:
        return "text"
    return "omitted_by_publisher" if m.group(1).startswith("pomini") else "repealed_marker"


# One label: number, letters (also Polish: 95ł), then superscript digits and modifier letters (130¹ᵃ, 22¹ʰ).
_LAB = r"[0-9]+[a-zA-Z0-9ąćęłńóśźż]*[\u00b9\u00b2\u00b3\u2070-\u2079\u207f\u2071\u02b0-\u02b8\u1d43-\u1dbf^0-9]*"
# "# Art. 5.", "# § 18.", "# Artykuł 2", and a range of articles in one file "# Art. 84-90." (FLAG-60104).
HEAD_RE = re.compile(r"#\s+(?P<raw>(?P<kw>Art\.|Artykuł|§)\s*(?P<lab>(?P<lo>" + _LAB + r")(?:-(?P<hi>" + _LAB
                     + r"))?))\s*\.?\s*$")


def parse_heading(line: str) -> dict:
    m = HEAD_RE.match(line)
    if not m:
        return {"label_raw": None, "label_key": None, "range": None}
    kind = "par" if m.group("kw") == "§" else "art"
    rng = [m.group("lo"), m.group("hi")] if m.group("hi") else None
    return {"label_raw": m.group("raw"), "label_key": kind + ":" + m.group("lab").lower(), "range": rng}


def _node(tid, key, parent, ord_, kind, a, b, th, basis, state="text", **kw):
    n = dict(tree_id=tid, node_key=key, parent_key=parent, ord=ord_, ord_source="file_order", kind=kind,
             segments=[[th, a, b, None]], basis=basis, state_printed=state, quality="ok")
    n.update(kw)
    return n


def _span(th, base, body, se):
    if not se:
        return None
    s, e = se
    return [th, base + len(body[:s].encode("utf-8")), base + len(body[:e].encode("utf-8"))]


AMENDING_TITLE = re.compile(r"(?:w\s+sprawie\s+zmiany|o\s+zmianie|zmieniając[aey])\s+(?P<rest>.*)$", re.S)
SEVERAL_ACTS = re.compile(r"\b(?:innych|niektórych)\s+(?:ustaw|rozporządzeń|dekretów)\b|\s(?:oraz|i)\s+(?:o\s+zmianie\s+)?(?:ustawy|ustaw|rozporządzenia|dekretu)\b")


def title_act(title: str | None):
    """The amended act named by an amending act's own title ("w sprawie zmiany … rozporządzenia
    … z dnia 6 lutego 1928 r."): (act, basis). Only a title that names a single dated act gives
    an act; any other amending title gives (None, "unresolved"); other titles give (None, None)."""
    t = AMENDING_TITLE.search(title or "")
    if not t:
        return None, None
    rest = t.group("rest")
    if SEVERAL_ACTS.search(rest):
        return None, "unresolved"
    a = E.find_act(rest, 0, len(rest), genitive=True)
    if not a:
        return None, "unresolved"
    return {k: v for k, v in a.items() if k != "span"}, "title"


def effect_rows(tid, acting, th, base, body, title=None):
    """Effect rows (table 9) of one provision body; recorded, never applied. An effect that
    names no act takes the act named by the amending act's title (ext.act_basis = "title",
    no span), or is marked ext.act_unresolved when the title names none or several."""
    res = E.extract(body)
    t_act, t_basis = title_act(title) if title else (None, None)
    rows = []
    for i, e in enumerate(res["effects"]):
        g = res["groups"][e["within"]] if e.get("within") is not None and e["within"] < len(res["groups"]) else None
        ext = {k: e[k] for k in ("item", "level", "grammar", "targets", "ranges", "whole_act",
                                 "target_inherited", "anchor", "new_designation", "punctuation", "new_text_unquoted", "scope", "heading") if k in e}
        ext["acting_span"] = _span(th, base, body, e["acting_span"])
        if e.get("act"):
            ext["act"] = {k: v for k, v in e["act"].items() if k != "span"}
            ext["act_span"] = _span(th, base, body, e["act"].get("span"))
        elif t_basis and e.get("targets") and not e.get("general_repeal"):
            if t_act:
                ext["act"], ext["act_basis"] = dict(t_act), "title"
            else:
                ext["act_unresolved"] = True
        for k in ("new_text_span", "new_designation_span", "anchor_text_span", "scope_span"):
            if e.get(k):
                ext[k] = _span(th, base, body, e[k])
        if g:
            ext["group_span"] = _span(th, base, body, g["group_span"])
        rows.append(dict(effect_id="e:" + sha(("%s|%d" % (tid, i)).encode())[:24], acting_node=acting,
                         action=e["action"], action_span=_span(th, base, body, e["action_span"]),
                         target_raw=_span(th, base, body, e.get("target_span")),
                         anchor_raw=_span(th, base, body, e.get("anchor_text_span")),
                         position=e.get("position"), old_text_span=_span(th, base, body, e.get("old_text_span")),
                         within=None, basis=e.get("basis", "rule"), ext=ext))
    return rows


def git_blob_id(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


LABEL_SPEC = "\n".join([HEAD_RE.pattern, MARK_RE.pattern, PROV_RE.pattern])


def _recipe(parser: str) -> str:
    """name@version as the identity contract writes a recipe (same as idkeys.recipe)."""
    if "@" in parser:
        return parser
    name, _, ver = parser.rpartition("-")
    return name + "@" + ver if name and ver else parser + "@0"


def as_text(data: bytes) -> bytes:
    s = data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
    return unicodedata.normalize("NFC", s).encode("utf-8")


def emit(out: dict, path: str, data: bytes, keys, run: str, expression: str, info: dict | None = None,
         commit: str = PIN, observed_on: str = OBSERVED_ON, blob: str | None = None) -> tuple[str, dict]:
    """Append the rows of one provision file to out (table -> rows; out["_blobs"])."""
    info = info or {}
    add = lambda t, r: out.setdefault(t, []).append(r)
    blobs = out.setdefault("_blobs", {})
    seen = out.setdefault("_seen", {"source": set(), "text": set()})
    h = sha(data)
    if h not in seen["source"]:
        seen["source"].add(h)
        blobs[h] = data
        add("source", dict(source_sha256=h, bytes=len(data)))
    aid = "acq:" + sha((h + "|" + path).encode())[:16]
    act = act_of(path)
    add("acquisition", dict(acquisition_id=aid, source_sha256=h, media_type=MEDIA, holding=HOLDING,
                            path=path, robots_state="bulk_release", licence=LICENCE,
                            authority="third_party", retrieved_from=info.get("eli"), commit=commit,
                            observed_on=observed_on, git_blob=git_blob_id(data),
                            rights=RIGHTS, rights_basis=RIGHTS_BASIS, terms_clause=TERMS_CLAUSE,
                            licence_file={"path": "LICENSE", "git_blob": LICENSE_BLOB},
                            retrieved_at=None, retrieval_basis=RETRIEVAL_BASIS))
    A = as_text(data)
    th = sha(A)
    # FLAG-70169: one text row per acquisition. Equal bytes in two files are two origins with
    # their own path and retrieval record, so the text row the rendition and tree join to names
    # the acquisition actually used (join key: text hash + acquisition), never the first file
    # seen with the same bytes. The bytes themselves are stored once.
    blobs[th] = A
    if (th, aid) not in seen["text"]:
        seen["text"].add((th, aid))
        add("text", dict(text_sha256=th, acquisition=aid, source_sha256=h, extractor=PARSER,
                         offset_unit="utf8-bytes", method="as_received"))
    work = act_address(act, info)
    corpus_expression = expression           # provision keys collide per act expression
    if getattr(keys, "CORE", False):              # identity core contract (idkeys.py)
        # One tree per provision file: equal bytes in two files of one act (for example
        # "(uchylony).") are two trees, so the provisional expression name carries the corpus
        # path. Gap (marked): provisional name, not a registry-minted expression key.
        expression = expression + "#" + path   # full corpus path: rendition keys omit the work
        rend = keys.rendition_id(expression, th, PARSER)
        digests = keys.build_spec_digests(IMPL, PARSER, RULES_SPEC, LABEL_SPEC)
        spec = {"expression": expression, "work": work, "digests": digests}
    else:                                         # reference profile glc-s1-ref-v1 (family tests)
        expression = expression + "#" + path   # work-scoped, as in the core profile
        rend = "r:" + sha((work + "|" + expression + "|" + th).encode())[:24]
        digests = {"text": th, "parser": PARSER, "implementation": IMPL, "file": path}
        spec = {"expression": expression, "digests": digests}
    add("rendition", dict(rendition_id=rend, work=work, expression=expression, text=th,
                          format=REND_FORMAT, components=[th], recipe=_recipe(PARSER), acquisition=aid))
    tid = keys.tree_id(work, expression, rend, digests)
    tree = dict(tree_id=tid, acquisition=aid, rendition=rend, root_key=None, origin="built", first_run=run,
                build_spec=spec)
    add("tree", tree)
    end = len(A.rstrip())
    k1 = keys.node_key(tid, [1])
    tree["root_key"] = k1
    nodes = [_node(tid, k1, None, 1, "instrument", 0, len(A), th, "file_layout",
                   ext={"act": act, "file": path, "title": info.get("title"),
                        "gazette": info.get("gazette_line"), "consolidated": info.get("consolidated")})]
    # lines: (start, end) byte offsets without the newline
    lines, i = [], 0
    while i <= len(A):
        j = A.find(b"\n", i)
        j = len(A) if j < 0 else j
        lines.append((i, j))
        i = j + 1
    hl = next((n for n, (a, b) in enumerate(lines) if A[a:b].startswith(b"# ")), None)
    st = {"path": path, "act": act, "work": work, "tree_id": tid, "unparsed": 0, "effects": 0,
          "sha_ok": blob is None or git_blob_id(data) == blob}
    o = 0
    pre = lines if hl is None else lines[:hl]
    if hl is None:
        o += 1
        kp = keys.node_key(tid, [1, o])
        body = A[:end].decode("utf-8")
        judicial = path.startswith("orzeczenie/")
        court = re.match(r"Trybunał Konstytucyjny\b", body)
        markers = list(re.finditer(rb"(?m)^orzeka:[ \t\r]*$", A[:end]))
        st.update(kind="preamble", state="text", label_key=None, provisions=0, stated=0)
        if judicial and court and len(markers) == 1 and A[markers[0].end():end].strip() and not re.search(
                r"(?im)^uzasadnienie\b", body):
            # The gazette key identifies a publication, not a court registry
            # decision. Hold both spans until the judicial identity is known.
            base = markers[0].start()
            op = keys.node_key(tid, [1, 2])
            candidates = effect_rows(tid, op, th, base, A[base:end].decode("utf-8"), info.get("title"))
            nodes[0]["quality"] = "parse_partial"
            for key, ordinal, role, start, stop in ((kp, 1, "header", 0, base),
                                                     (op, 2, "operative_part", base, end)):
                ext = {"reason": "judicial identity pending", "candidate_role": role}
                if key == op:
                    ext["candidate_effects"] = candidates
                n = _node(tid, key, k1, ordinal, "unparsed", start, stop, th, "rule", ext=ext)
                n["quality"] = "parse_partial"
                nodes.append(n)
            eff = []
            st.update(kind="unparsed", unparsed=2)
        else:
            candidates = effect_rows(tid, kp, th, 0, body, info.get("title"))
            eff = []
            if candidates or judicial or court or markers:
                # Preserve spans for review without publishing an acting recital.
                nodes[0]["quality"] = "parse_partial"
                n = _node(tid, kp, k1, o, "unparsed", 0, end, th, "rule",
                          ext={"reason": "unresolved acting role", "candidate_effects": candidates})
                n["quality"] = "parse_partial"
                nodes.append(n)
                st.update(kind="unparsed", unparsed=1)
            else:
                nodes.append(_node(tid, kp, k1, o, "preamble", 0, end, th, "file_layout", label_source="counted"))
                kr = keys.node_key(tid, [1, o, 1])
                nodes.append(_node(tid, kr, kp, 1, "recital", 0, end, th, "file_layout", label_source="counted"))
    elif path.endswith("/preambula.md") and not parse_heading(A[lines[hl][0]:lines[hl][1]].decode("utf-8"))["label_raw"]:
        # A preamble with a printed title line ("# KONSTYTUCJA RZECZYPOSPOLITEJ POLSKIEJ"):
        # preamble, its title as a heading, the words after it as one recital (FLAG-60104).
        ha, hb = lines[hl]
        o += 1
        kp = keys.node_key(tid, [1, o])
        nodes.append(_node(tid, kp, k1, o, "preamble", 0, end, th, "file_layout", label_source="counted"))
        c = 0
        for a, b in pre:
            if A[a:b].strip():
                c += 1
                n = _node(tid, keys.node_key(tid, [1, o, c]), kp, c, "unparsed", a, b, th, "rule")
                n["quality"] = "parse_partial"
                nodes.append(n)
                st["unparsed"] += 1
        c += 1
        nodes.append(_node(tid, keys.node_key(tid, [1, o, c]), kp, c, "heading", ha, hb, th, "publisher_markup"))
        rest = A[hb:end]
        if rest.strip():
            ra = hb + (len(rest) - len(rest.lstrip()))
            c += 1
            nodes.append(_node(tid, keys.node_key(tid, [1, o, c]), kp, c, "recital", ra, end, th, "file_layout",
                               label_source="counted"))
        eff = []
        st.update(kind="preamble", state="text", label_key=None, provisions=0, stated=0)
    else:
        for a, b in pre:
            if not A[a:b].strip():
                continue
            o += 1
            line = A[a:b].decode("utf-8")
            if line.startswith("## "):
                nodes.append(_node(tid, keys.node_key(tid, [1, o]), k1, o, "heading", a, b, th, "publisher_markup",
                                   ext={"division_line": True}))
            else:
                st["unparsed"] += 1
                n = _node(tid, keys.node_key(tid, [1, o]), k1, o, "unparsed", a, b, th, "rule")
                n["quality"] = "parse_partial"
                nodes.append(n)
        ha, hb = lines[hl]
        line = A[ha:hb].decode("utf-8")
        base = min(hb + 1, len(A))
        body = A[base:end].decode("utf-8") if base < end else ""
        state = text_state(body)
        hd = parse_heading(line)
        o += 1
        kp = keys.node_key(tid, [1, o])
        prov = _node(tid, kp, k1, o, "provision", ha, end, th, "publisher_markup", state)
        # The heading child owns its line; retain separators with the following words.
        if any(c.isalnum() for c in body):
            prov["segments"] = [[th, hb, end, "closing"]]
        name = path.rsplit("/", 1)[-1]
        if hd["label_raw"]:
            prov["label_raw"], prov["label_source"] = hd["label_raw"], "text"
            if hd["range"]:
                # One printed unit for a range (design tab, label_end): label_raw is the first
                # designation as printed, label_end the last; the key keeps the whole range.
                prov["label_raw"] = hd["label_raw"].rsplit("-", 1)[0]
                prov["label_end"] = hd["range"][1]
        else:
            prov["label_source"] = "counted"
        key = hd["label_key"]
        fm = re.match(r"(art|par)-0*([0-9]+[a-z0-9_ąćęłńóśźż]*)\.md$", name)
        fkey = fm.group(1) + ":" + fm.group(2) if fm else None
        pext = {"label_key": key, "label_from": "heading" if key else "none", "file_label": fkey}
        if key and fkey and key != fkey:
            pext["file_label_differs"] = True
        prov["ext"] = pext
        base_k = sha((work + "|" + (key or "file:" + name)).encode())[:20]
        first_prov = seen.setdefault("pk", {}).setdefault((corpus_expression, base_k), prov)
        # Provision keys are minted only by the store's resolver (IDENTITY.md); the parser keeps an
        # address-derived candidate in ext with an explicit pending status (FLAG-70138).
        pext["provision_candidate"] = "p:pl-" + base_k
        pext["identity_pending"] = "no_resolver"
        if first_prov is not prov:
            for row in (first_prov, prov):
                row["ext"]["identity_pending"] = "address_collision"
        nodes.append(prov)
        nodes.append(_node(tid, keys.node_key(tid, [1, o, 1]), kp, 1, "heading", ha, hb, th, "publisher_markup"))
        if hd["label_raw"]:
            add("stated_count", dict(tree_id=tid, kind="provision", count=1, basis="publisher_markup"))
        eff = effect_rows(tid, kp, th, base, body, info.get("title")) if body else []
        st.update(kind="provision", state=state, label_key=key, provisions=1, stated=1 if hd["label_raw"] else 0)
    for r in eff:
        add("effect", r)
    st["effects"] = len(eff)
    st["nodes"] = len(nodes)
    out.setdefault("node", []).extend(nodes)
    return tid, st
