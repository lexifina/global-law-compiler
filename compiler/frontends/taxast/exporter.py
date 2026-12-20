"""core rows -> taxast/1.

export_imported: rows made by importer.import_tree back to the upstream bytes. Nothing is
recomputed that the upstream file carried: every field comes from the core fields or from
ext.tax, and text read from the source goes back through the same proved alignment.
export_built: a tree we built ourselves (no ext.tax) to a taxast/1 document the tax effort
can read; ids follow FORMAT.md (<CC>/<ACT>/<path>, "~n" on duplicates).
"""
import hashlib
import json
import re

_NUM = re.compile(r"-?[0-9]+(?:\.[0-9]+)?")

from .align import Alignment
from .importer import sha1_rule
from .profile import BASE_KEYS, HEADING_KIND_NATIVE, ROOT_KIND_NATIVE, tax_kind_out


class ExportError(Exception):
    pass


def dumps(doc):
    """The upstream serialisation (measured on all 2,541 trees): compact, UTF-8, no newline."""
    return json.dumps(doc, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def _index(rows):
    by_key = {r["node_key"]: r for r in rows}
    kids = {}
    for r in rows:
        if r["parent_key"] is not None:
            kids.setdefault(r["parent_key"], []).append(r)
    for v in kids.values():
        v.sort(key=lambda r: r["ord"])
    return by_key, kids


def export_imported(rows, source_bytes=None):
    root = rows[0]
    if root.get("kind_native") != ROOT_KIND_NATIVE:
        raise ExportError("first row is not an imported root")
    t = root["ext"]["tax"]
    by_key, kids = _index(rows)
    align = None
    nodes = []
    body = [r for r in rows if r["kind_native"] not in (ROOT_KIND_NATIVE, HEADING_KIND_NATIVE)]
    body.sort(key=lambda r: r["ext"]["tax"]["seq"])
    if [r["ext"]["tax"]["seq"] for r in body] != list(range(len(body))):
        raise ExportError("node sequence has a gap or a repeat")
    for r in body:
        x = r["ext"]["tax"]
        par = by_key[r["parent_key"]]
        pid = None if par is root else par["ext"]["tax"]["id"]
        heads = [c for c in kids.get(r["node_key"], []) if c["kind_native"] == HEADING_KIND_NATIVE]
        if len(heads) > 1:
            raise ExportError("two headings on %r" % x["id"])
        if heads and "title" in x:
            raise ExportError("two title carriers on %r" % x["id"])
        # a title with a proved place is a heading child; any other is kept on the node
        title = heads[0]["ext"]["tax"]["title"] if heads else x.get("title")
        if x.get("text_from_span"):
            if align is None:
                if source_bytes is None:
                    raise ExportError("text kept in the source but no source given")
                align = Alignment(source_bytes)
            (_, a, b, _), = r["segments"]
            text = align.text[a:b].decode("utf-8")
        else:
            text = x["text"]
        if "span" in x:
            span = x["span"]
        elif r["segments"]:
            if align is None:
                if source_bytes is None:
                    raise ExportError("span kept as a segment but no source given")
                align = Alignment(source_bytes)
            (_, a, b, _), = r["segments"]
            span = {"start": align.unmap(a), "end": align.unmap(b)}
        else:
            span = None
        n = {"id": x["id"], "kind": tax_kind_out(r["kind"], r["kind_native"]), "parent": pid,
             "num": None if r["label_source"] == "counted" else r["label_raw"],
             "title": title, "text": text,
             "text_sha1": x["text_sha1"] if "text_sha1" in x else sha1_rule(text),
             "span": span,
             "repealed": x["repealed"] if "repealed" in x else r["state_printed"] == "repealed_marker",
             "in_force_from": x["in_force_from"], "amended_by": x["amended_by"], "refs": x["refs"]}
        n.update(x.get("x", {}))
        nodes.append(n)
    doc = {}
    for k in t["top_order"]:
        doc[k] = nodes if k == "nodes" else t["doc"][k]
    return doc


_WORD = [  # (core kinds, printed word pattern, id prefix)
    (("provision", "division"), r"(?:article|artículo|artikel|art\.?)", "art."),
    (("provision",), r"(?:section|sec\.?|s\.)", "s"),
    (("annex",), r"(?:schedule|sch\.?)", "sch"),
    (("annex",), r"(?:annex|anexo|anhang)", "annex"),
    (("annex",), r"(?:appendix)", "app"),
    (("division",), r"(?:part)", "pt"),
    (("division",), r"(?:chapter|chap\.?)", "ch"),
    (("division",), r"(?:title)", "title"),
    (("division",), r"(?:section)", "sect"),
    (("division",), r"(?:subsection)", "subsect"),
    (("division",), r"(?:book)", "book"),
]
STYLE_BARE = {"uk": "s", "eu": "art."}  # bare provision numbers: UK s<n>, EU art.<n>


def id_part(kind, label_raw, label_source=None, ord_=None, style=None):
    """One path part of a taxast/1 provision id (FORMAT.md, "Provision ids") from a core label.

    Counted labels (no printed number) use the ordinal. Enclosing brackets and a trailing full
    stop are dropped ("(1)" -> 1, "1." -> 1, "(a)" -> a); "Article 1" -> art.1, "SCHEDULE 2" -> sch2,
    "PART 1" -> pt1, "CHAPTER I" -> chI; "§ 1" -> §1; bare UK section numbers s<n>, EU art.<n>.
    """
    lab = " ".join((label_raw or "").split())
    if label_source == "counted" or not lab:
        return str(ord_)
    lab = lab.rstrip(".").strip()
    m = re.fullmatch(r"\((.*)\)", lab)
    if m and "(" not in m.group(1) and ")" not in m.group(1):
        lab = m.group(1).strip()
    for kinds, pat, pre in _WORD:
        if kind in kinds:
            m = re.fullmatch(pat + r"\s*(.*)", lab, flags=re.I)
            if m:
                lab = pre + m.group(1)
                break
    else:
        if kind == "provision" and style in STYLE_BARE and re.match(r"[0-9]", lab):
            lab = STYLE_BARE[style] + lab
    lab = "".join(lab.split()).replace("/", "-")
    return lab or str(ord_)


def _seg_text(r, texts):
    out = []
    for th, a, b, _role in r.get("segments") or []:
        out.append(texts[th][a:b].decode("utf-8"))
    return " ".join(out)


def _own_text(r, kids, texts):
    """FORMAT.md: text is the node's own text, not its children's. Core segments of a parent
    cover its children, so the children's ranges (every descendant, headings included: a
    heading goes to title) are cut out of the parent's segments; the pieces left are trimmed
    and joined by one space."""
    cut = {}
    stack = list(kids.get(r["node_key"], []))
    while stack:
        c = stack.pop()
        for th, a, b, _role in c.get("segments") or []:
            cut.setdefault(th, []).append((a, b))
        stack.extend(kids.get(c["node_key"], []))
    out = []
    for th, a, b, _role in r.get("segments") or []:
        pos = a
        for ca, cb in sorted(cut.get(th, [])):
            if cb <= pos or ca >= b:
                continue
            if ca > pos:
                out.append(texts[th][pos:ca])
            pos = max(pos, cb)
        if pos < b:
            out.append(texts[th][pos:b])
    pieces = [" ".join(x.decode("utf-8").split()) for x in out]
    return " ".join(x for x in pieces if x)


def heads_title(heads, texts):
    """A node's title: its heading children's words, in order, joined by one space (a number
    line and a title line printed as two headings both go into title, nothing is dropped)."""
    t = " ".join(" ".join(_seg_text(h, texts).split()) for h in heads)
    return t or None


def _num_cell(s):
    t = "".join(s.split())
    return float(t) if _NUM.fullmatch(t) else None


def _table_cells(t, kids, texts):
    """FORMAT.md table nodes: rows = [[cell strings]], numeric cells also in num_rows, cols =
    header strings (core marks no header rows, so cols stays empty); the caller sets text = cells
    joined " | ", rows joined "; ". Row and cell nodes are not written as nodes (a cell's whole text, its
    sub-nodes included, is the cell string)."""
    rows = []
    for rw in kids.get(t["node_key"], []):
        if rw["kind"] != "row":
            continue
        rows.append([" ".join(_seg_text(c, texts).split())
                     for c in kids.get(rw["node_key"], []) if c["kind"] == "cell"])
    return {"cols": [], "rows": rows, "num_rows": [[_num_cell(x) for x in r] for r in rows]}


def export_built(rows, texts, cc, act, title=None, lang=None, source=None, style=None):
    """rows: core node rows of one tree (root first); texts: {text_sha256: bytes}."""
    by_key, kids = _index(rows)
    root = rows[0]
    nodes, used = [], {}

    def walk(r, prefix, pid):
        for c in kids.get(r["node_key"], []):
            if c["kind"] in ("heading", "row", "cell"):
                continue
            base = prefix + "/" + id_part(c["kind"], c.get("label_raw"), c.get("label_source"),
                                          c["ord"], style)
            used[base] = used.get(base, 0) + 1
            nid = base if used[base] == 1 else "%s~%d" % (base, used[base])
            heads = [h for h in kids.get(c["node_key"], []) if h["kind"] == "heading"]
            text = _own_text(c, kids, texts)
            n = {"id": nid, "kind": tax_kind_out(c["kind"], c.get("kind_native")), "parent": pid,
                 "num": c.get("label_raw") or None,
                 "title": heads_title(heads, texts),
                 "text": text, "text_sha1": sha1_rule(text), "span": None,
                 "repealed": c.get("state_printed") == "repealed_marker",
                 "in_force_from": None, "amended_by": [], "refs": []}
            if c["kind"] == "table":
                tc = _table_cells(c, kids, texts)
                if tc["rows"]:
                    n["text"] = "; ".join(" | ".join(r) for r in tc["rows"])
                    n["text_sha1"] = sha1_rule(n["text"])
                n.update(tc)
            n["core"] = {"node_key": c["node_key"], "kind": c["kind"]}
            nodes.append(n)
            walk(c, base, nid)

    walk(root, "%s/%s" % (cc, act), None)
    st = {"sections": sum(n["kind"] == "section" for n in nodes),
          "subsections": sum(n["kind"] == "subsection" for n in nodes),
          "items": sum(n["kind"] == "item" for n in nodes),
          "tables": sum(n["kind"] == "table" for n in nodes),
          "formulas": sum(n["kind"] == "formula" for n in nodes), "refs": 0, "refs_resolved": 0}
    return {"format": "taxast/1", "cc": cc, "act": act, "title": title, "lang": lang,
            "source": source or {"file": None, "sha256": None, "bytes": None,
                                 "parser": "glc-core", "url": None},
            "versions": [], "nodes": nodes, "stats": st}


def sha256(b):
    return hashlib.sha256(b).hexdigest()
