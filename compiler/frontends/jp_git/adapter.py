"""Japanese adapter (pilot P5): one tree per text file of the held repository at the PIN
(corpora/japan-law, tip tree). A law folder holds README.md (publisher listing, not parsed),
art-*.md, suppl/*.md, appdx/*.md (or main-appdx/*.md), title.md, toc.md, enact.md,
main.md and preamble.md. The text is the NFC form of the bytes (method as_received).

Tree shape (decision: one tree per file; containers carry no words of their own):
  instrument (root, whole text)
    heading            "## 第六章…" division line (ext division) or "（caption）" before an article
    provision          "第N条　…" lead line = own words; label_raw from the lead label
      paragraph        "２　…" (label_raw "２") or an unnumbered line (counted)
        point          "- 一　…", nested by indent (2 spaces a level); label_raw "一", "イ", "（１）"
        table > row > cell   "| … |" lines (separator line inside the table's extent)
                             (cell ext col: printed column, blank cells counted)
  suppl/*.md: instrument > carried (amending act's supplementary provisions, origin
    supplementary_of_amending_act, ext carried_from) or division (suppl/original.md,
    origin original) > heading "# 附　則…" (label_raw on the container) + body as above;
    an annex printed inside the file (a short margin line 附則別表第一, 別記様式 …, see
    annex_head) opens an annex box under the container, up to the next annex head or article.
  appdx/*.md: instrument > annex (label_raw: first line up to "（" or "　") > heading + body.
  title.md: headings (law number, title); toc.md: heading + points; enact.md: enacting_words;
  preamble.md: preamble > paragraph; main.md: provision (label counted) > body.
A body of exactly 削除 sets state_printed repealed_marker.
Keys use the reference functions (glcv.keys) until compiler/ids lands.
"""
from __future__ import annotations
import hashlib
import os
import re
import unicodedata
from . import labels as L
from . import versions as V

PARSER = "jp_git-1"
ROLE = {"title.md": "題名", "toc.md": "目次", "enact.md": "制定文", "main.md": "本則",
        "preamble.md": "前文"}
ANNEX_DIRS = ("appdx", "main-appdx")
_PARA = re.compile(r"([０-９0-9]+)　")
_SEP = re.compile(r"^\|(\s*:?-{3,}:?\s*\|)+\s*$")
_CELL = re.compile(r"(?<!\\)\|")
_SUPPL = re.compile(r"^#\s*(.*?)\s*$")


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _impl() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    h = hashlib.sha256()
    for f in ("adapter.py", "labels.py", "versions.py"):
        with open(os.path.join(here, f), "rb") as fh:
            h.update(f.encode() + b"\0" + fh.read())
    return h.hexdigest()


IMPL = _impl()


def as_text(data: bytes) -> bytes:
    s = data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
    return unicodedata.normalize("NFC", s).encode("utf-8")


def file_role(path: str) -> str:
    """art | suppl | annex | title | toc | enact | main | preamble | other_md | other (by file name)."""
    parts = path.split("/")
    name = parts[-1]
    if len(parts) > 1 and parts[-2] == "suppl":
        return "suppl"
    if len(parts) > 1 and parts[-2] in ANNEX_DIRS:
        return "annex"
    if name.startswith("art-"):
        return "art"
    if name in ROLE:
        return name[:-3]
    return "other_md" if name.endswith(".md") else "other"


def classify(s: str):
    """(type, info) of one non-blank line."""
    t = s.lstrip(" ")
    ind = len(s) - len(t)
    if t.startswith("#"):
        return "hash", None
    if t.startswith("- "):
        body = t[2:]
        lab = body.split("　", 1)[0] if "　" in body else None
        return "item", (ind // 2, lab, ind + 2)
    if t.startswith("|"):
        return ("sep" if _SEP.match(t) else "row"), None
    m = _PARA.match(t)
    if m and not ind:
        return "para", m.group(1)
    la = L.lead_article(t) if not ind else None
    if la:
        return "art", la
    if t.startswith("（") and t.endswith("）"):
        return "paren", None
    return "plain", None


def body_state(body: str) -> str:
    return "repealed_marker" if body.strip(" 　") == "削除" else "text"


class N:
    __slots__ = ("kind", "s", "e", "ch", "label", "ls", "state", "ext", "basis", "own")

    def __init__(self, kind, s, e, label=None, ls=None, basis="file_layout", ext=None):
        self.kind, self.s, self.e, self.ch = kind, s, e, []
        self.label, self.ls, self.state, self.ext, self.basis = label, ls, "text", ext or {}, basis

    def add(self, c):
        self.ch.append(c)
        return c

    def close(self):
        for c in self.ch:
            c.close()
            self.e = max(self.e, c.e)
            self.s = min(self.s, c.s)
        return self


def lines(A: bytes):
    """(start, end, str) of each non-blank line (end excludes the newline)."""
    out, pos = [], 0
    for raw in A.split(b"\n"):
        if raw.strip():
            out.append((pos, pos + len(raw), raw.decode("utf-8")))
        pos += len(raw) + 1
    return out


def _cells(row: N, s: int, line: str):
    b = line.encode("utf-8")
    cuts = [m.start() for m in re.finditer(rb"(?<!\\)\|", b)]
    for k, (a, z) in enumerate(zip(cuts, cuts[1:]), 1):   # k: printed column, blank cells counted
        if b[a + 1:z].strip():
            row.add(N("cell", s + a + 1, s + z, ext={"col": k}))


_ANNEX_HEAD = re.compile(r"(附則)?(別表|様式|別記|別図|別紙|付録|附録|別冊)")


def annex_head(t: str) -> bool:
    """A line that opens an annex inside a supplementary-provision file: it starts with
    (附則)別表/様式/別記/別図/別紙/付録/附録/別冊 at the margin and, its （…） parts left out,
    is short (at most 40 characters) and has no "、" or "。" (a sentence such as
    別表第二備考の規定は、… is text)."""
    if t != t.lstrip(" 　") or not _ANNEX_HEAD.match(t):
        return False
    bare = re.sub(r"（[^（）]*）", "", t.strip())
    return len(bare) <= 40 and "、" not in bare and "。" not in bare


def body(box: N, ls, i: int, *, articles=True, provision=None, annexes=False):
    """Parse lines ls[i:] into box (a container). Returns nothing; nodes are added in place.
    annexes: split annexes printed inside the file (annex_head lines) into their own annex boxes;
    an annex runs to the next annex head or the next article line, its body without articles."""
    prov, para, pts, table = provision, None, [], None
    top, top_articles = box, articles

    def holder():
        return pts[-1][1] if pts else (para or prov or box)
    while i < len(ls):
        s, e, t = ls[i]
        typ, info = classify(t)
        if typ not in ("row", "sep"):
            table = None
        if annexes and box is not top and (typ == "art" or (
                typ == "paren" and i + 1 < len(ls) and classify(ls[i + 1][2])[0] == "art")):
            box, articles = top, top_articles   # an article line (or its caption) closes the annex
        if annexes and typ == "plain" and annex_head(t):
            prov, para, pts = None, None, []
            box = top.add(N("annex", s, e, _annex_label(t), "text", ext={"heading_full": t.strip(" 　")}))
            box.add(N("heading", s, e))
            articles = False
        elif typ == "hash":
            prov, para, pts = None, None, []
            h = box.add(N("heading", s, e))
            dv = L.division(t.lstrip("#").strip(" 　"))
            if dv:
                raw, unit, key = dv
                h.label, h.ls, h.ext = raw, "text", {"division": unit, "division_key": key}
        elif typ == "art" and articles:
            raw, key, _ = info
            para, pts = None, []
            prov = box.add(N("provision", s, e, raw, "text", ext={"label_key": key}))
            rest = t[len(raw):]
            if body_state(rest) == "repealed_marker":
                prov.state = "repealed_marker"
        elif typ == "paren" and (prov is None or (i + 1 < len(ls) and classify(ls[i + 1][2])[0] == "art")):
            prov, para, pts = None, None, []
            box.add(N("heading", s, e, basis="rule", ext={"caption": True}))
        elif typ == "para":
            pts = []
            para = (prov or box).add(N("paragraph", s, e, info, "text"))
            if body_state(t[len(info) + 1:]) == "repealed_marker":
                para.state = "repealed_marker"
        elif typ == "item":
            lvl, lab, _ = info
            while pts and pts[-1][0] >= lvl:
                pts.pop()
            par = holder()
            p = par.add(N("point", s, e, lab, "text" if lab else "counted"))
            if lab and body_state(t.lstrip(" ")[2 + len(lab) + 1:]) == "repealed_marker":
                p.state = "repealed_marker"
            pts.append((lvl, p))
        elif typ in ("row", "sep"):
            if table is None:
                table = holder().add(N("table", s, e))
            if typ == "row":
                _cells(table.add(N("row", s, e)), s, t)
            else:
                table.e = max(table.e, e)
        else:  # plain, paren inside a provision, an article label where articles are off
            if t.startswith(" ") and pts:
                pts[-1][1].add(N("paragraph", s, e, None, "counted"))
            else:
                pts = []
                para = (prov or box).add(N("paragraph", s, e, None, "counted"))
        i += 1


def _annex_label(h: str) -> str:
    """Label of an annex from its first line: the line up to the first "（" that is not at its
    start, or the first "　", " " or "〔". A leading parenthesised part is kept:
    別表第一（第二条関係） -> 別表第一; （別表）第一号表（第四十八条関係） -> （別表）第一号表;
    図一　標準手錠 -> 図一; a line with none of these is its own label."""
    h = h.strip(" 　")
    i = 0
    if h.startswith("（"):
        j = h.find("）")
        i = j + 1 if j > 0 else 0
    while True:   # a parenthesised sub-number belongs to the label: 別表第二（一） stays whole
        m = re.search(r"[（　 〔]", h[i:])
        if not m or i + m.start() == 0:
            return h
        k = i + m.start()
        n = re.match(r"（[" + L.KCLS + r"0-9０-９]{1,4}）", h[k:])
        if not n:
            return h[:k]
        i = k + n.end()


def law_of(path: str) -> str:
    """Folder of the law (everything before the file name and its sub-folder)."""
    parts = path.split("/")
    cut = -2 if len(parts) > 1 and parts[-2] in ("suppl",) + ANNEX_DIRS else -1
    return "/".join(parts[:cut])


def parse(A: bytes, path: str) -> tuple[N, dict]:
    """The node tree of one file; info has role, label and origin facts."""
    ls = lines(A)
    role = file_role(path)
    name = path.rsplit("/", 1)[-1]
    root = N("instrument", 0, len(A))
    info = {"role": role, "file": name}
    if not ls:
        return root, info
    if role == "art":
        body(root, ls, 0)
    elif role in ("suppl", "annex"):
        s, e, t = ls[0]
        m = _SUPPL.match(t)
        hs = m.group(1) if m else t.strip(" 　")
        if role == "suppl":
            orig = name == "original.md"
            box = root.add(N("division" if orig else "carried", s, e, hs, "text"))
            pm = re.search(r"（[^（）]*）\s*$", hs)
            box.ext = {"origin": "original" if orig else "supplementary_of_amending_act"}
            if pm and not orig:
                box.ext["carried_from"] = pm.group(0)
            info["origin"] = box.ext["origin"]
        else:
            box = root.add(N("annex", s, e, _annex_label(hs), "text", ext={"heading_full": hs}))
            info["heading_full"] = hs
        box.add(N("heading", s, e))
        body(box, ls, 1, annexes=role == "suppl")
        info["label"] = box.label
    elif role == "title":
        for s, e, t in ls:
            root.add(N("heading", s, e))
    elif role == "toc":
        body(root, ls, 0, articles=False)
    elif role == "enact":
        root.add(N("enacting_words", ls[0][0], ls[-1][1]))
    elif role == "preamble":
        box = root.add(N("preamble", ls[0][0], ls[0][1]))
        for s, e, t in ls:
            box.add(N("paragraph", s, e, None, "counted"))
    elif role == "main":
        prov = root.add(N("provision", ls[0][0], ls[0][1], None, "counted"))
        body(root, ls, 0, articles=False, provision=prov)
    elif role == "other_md":   # e.g. constitution/1946/joyu.md (上諭): headings and paragraphs
        body(root, ls, 0, articles=False)
    else:
        u = root.add(N("unparsed", ls[0][0], ls[-1][1], ext={"reason": "file kind not modelled"}))
        u.basis = "rule"
        info["unparsed"] = 1
    if name in ROLE:
        info["role_label"] = ROLE[name]
    root.close()
    first = next((c for c in _walk(root) if c.kind == "provision"), None)
    if role == "art" and first is not None:
        info["label"] = first.label
    return root, info


def _walk(n):
    for c in n.ch:
        yield c
        yield from _walk(c)


def _role_segments(data, th, start, end, children, label):
    """Partition own bytes without moving the outer extent or dropping separators."""
    pieces = []
    pos = start
    for i, child in enumerate(children):
        if pos < child.s:
            pieces.append([th, pos, child.s, 'between' if i else 'lead_in'])
        pos = max(pos, child.e)
    if pos < end:
        pieces.append([th, pos, end, 'closing'])
    words = b' '.join(data[s:e] for _, s, e, _ in pieces).decode('utf-8').strip()
    words = words.removeprefix((label or '').strip())
    if any(c.isalnum() for c in words):
        return pieces
    return [[th, start, end, None]]


RECIPE = "jp_git@1"   # rendition recipe (identity contract, table 29)


def _rows(n: N, tid: str, th: str, keys, path: list, parent, out: list, data: bytes, kp=None):
    """Flatten n (at node path `path`) into node rows; children get ord 1.. in byte order.
    kp: the identity-contract key path (root empty, then the ord of every step), when given."""
    row = dict(tree_id=tid, node_key=keys.node_key(tid, path if kp is None else kp), parent_key=parent, ord=path[-1],
               ord_source="file_order", kind=n.kind, segments=[[th, n.s, n.e, None]], basis=n.basis,
               state_printed=n.state, quality="parse_partial" if n.kind == "unparsed" else "ok")
    if n.kind in ("provision", "paragraph", "point", "annex", "carried", "division"):
        if n.label is not None and n.ls == "text":
            row["label_raw"], row["label_source"] = n.label, "text"
        else:
            row["label_source"] = "counted"
    elif n.label is not None and n.ls == "text":
        row["label_raw"], row["label_source"] = n.label, "text"
    if n.ext:
        row["ext"] = dict(n.ext)
    children = sorted(n.ch, key=lambda c: (c.s, c.e))
    if children and n.kind in ("provision", "paragraph", "point", "cell"):
        row["segments"] = _role_segments(data, th, n.s, n.e, children, row.get("label_raw"))
    out.append(row)
    for i, c in enumerate(children, 1):
        _rows(c, tid, th, keys, path + [i], row["node_key"], out, data, None if kp is None else kp + [i])
    return row


def emit(out: dict, path: str, data: bytes, keys, run: str, expression: str, law_id: str,
         commit: str = V.PIN, observed_on: str = V.OBSERVED_ON, tax: bool = False,
         ids_keys=None, wx=None, spec4=None) -> tuple[str, dict]:
    """Append the rows of one text file to out (table -> rows; out["_blobs"]).
    With ids_keys (compiler.ids.keys), wx = (minted work key, minted expression key) and spec4
    (the four build-spec digests), every key is the identity contract's: acquisition, rendition,
    tree (per-file rules digest), node (root path empty); provisions get a candidate address
    (ext.provision_candidate) and no provision key, which the caller mints."""
    add = lambda t, r: out.setdefault(t, []).append(r)
    blobs = out.setdefault("_blobs", {})
    seen = out.setdefault("_seen", {"source": set(), "text": set()})
    h = sha(data)
    if h not in seen["source"]:
        seen["source"].add(h)
        blobs[h] = data
        add("source", dict(source_sha256=h, bytes=len(data)))
    K = ids_keys
    if K is None:
        aid = "acq:" + sha((h + "|" + path).encode())[:16]
    else:
        aid = K.acquisition_key(h, V.HOLDING, path, "commit", commit)
    add("acquisition", dict(acquisition_id=aid, source_sha256=h, media_type=V.MEDIA, holding=V.HOLDING,
                            path=path, robots_state="bulk_release", licence=V.LICENCE,
                            authority="third_party", retrieved_from=V.ORIGIN, commit=commit,
                            observed_on=observed_on))
    A = as_text(data)
    th = sha(A)
    if th not in seen["text"]:
        seen["text"].add(th)
        blobs[th] = A
        add("text", dict(text_sha256=th, acquisition=aid, source_sha256=h, extractor=PARSER,
                         offset_unit="utf8-bytes", method="as_received"))
    work = V.act_address(law_id)
    if K is None:
        rend = "r:" + sha((work + "|" + expression + "|" + th).encode())[:24]
        add("rendition", dict(rendition_id=rend, work=work, expression=expression, text=th))
        digests = {"text": th, "parser": PARSER, "implementation": IMPL, "file": path}
        tid = keys.tree_id(work, expression, rend, digests)
        tree = dict(tree_id=tid, acquisition=aid, rendition=rend, root_key=None, origin="built", first_run=run,
                    build_spec={"expression": expression, "digests": digests})
    else:
        w, x = wx
        rend = K.rendition_key(x, "marked_text", [(th, RECIPE)])
        rs = seen.setdefault("rendition", set())
        if rend not in rs:
            rs.add(rend)
            add("rendition", dict(rendition_id=rend, work=w, expression=x, text=th, format="marked_text",
                                  components=[[th, RECIPE]], recipe=RECIPE,
                                  ext={"work_address": work, "expression_label": expression}))
        spec = dict(spec4, rules=sha((spec4["rules"] + "\0jp_git:file\0" + path).encode()))
        tid = K.tree_key(w, x, rend, spec)
        tree = dict(tree_id=tid, work=w, acquisition=aid, rendition=rend, root_key=None, origin="built",
                    first_run=run, build_spec={"expression": x, "digests": dict(
                        spec, text=th, parser=PARSER, implementation=IMPL, file=path)})
    add("tree", tree)
    root, info = parse(A, path)
    root.ext = {"law_id": law_id, "file": path, "role": info["role"]}
    if tax:
        root.ext["tax"] = True
    if "role_label" in info:
        root.ext["role_label"] = info["role_label"]
    rows = []
    _rows(root, tid, th, keys if K is None else K, [1], None, rows, A, None if K is None else [])
    tree["root_key"] = rows[0]["node_key"]
    role, name = info["role"], path.rsplit("/", 1)[-1]
    ctx = {"art": "", "main": "main|"}.get(role, role + ":" + name + "|")
    pk = seen.setdefault("pk", {})
    for r in rows:
        if r["kind"] != "provision":
            continue
        key = (r.get("ext") or {}).get("label_key")
        base = sha((work + "|" + ctx + (key if key is not None else "file:" + name)).encode())[:20]
        first = pk.setdefault((expression, base), r)
        if K is not None:
            r.setdefault("ext", {})["provision_candidate"] = "jp:" + base
        if first is r:
            if K is None:
                r["provision_key"] = "p:jp-" + base
        else:
            first.pop("provision_key", None)
            for x in (first, r):
                x.setdefault("ext", {})["identity_pending"] = "address_collision"
    out.setdefault("node", []).extend(rows)
    info.update(path=path, law_id=law_id)
    return tid, info
