"""One act folder (one file per provision) -> the rows of one tree.

Layout read (lint engine adapter lawlint.adapters.families, read only): an act is a folder; its
provision files are the text files of the folder and of its sub-folders (meta files and dot
folders left out), ordered by the folder's own index.txt / index.md when it names at least 80 %
of them, else by label. The engine's provisions_A gives the chunks (path, label_raw, file,
1-based line_start / line_end on splitlines); this module recomputes every byte range on the
NFC / LF text of each file, so the tree replays each file exactly.

Tree: root instrument with one segment per reading position (each file in reading order, repeats
included; ext.members = 1..N); under it one division per non-empty file
(ord_source contents_list when the index file ordered the files, else label_ordering), and in
each file, in file order: front matter note, lines that close the previous provision (note,
role carried_to_previous), the provision(s) with their heading line, division containers from
the splitter context when one file holds several chunks, tail furniture. A file whose text
equals an earlier file of the same act is read again at its own position: its own division and
nodes (own keys) over its whole text, ext.same_text_as naming the first file; the member map
(adapter.bind_members) binds every position to its acquisition, raw bytes and nodes. An empty file
keeps its position and member row but has no node (no extent to cover). A contents list the engine cuts out of a provision
stays inside that provision (stats toc_entries). Nothing is invented.
Keys: compiler.ids (identity/1, main c60e59f (glc-core-id 95b771b merged; keys.py as 97e42aa)) through ids.py. Gap (marked): expression
'current' only (dated versions not separated in gen1)."""
from __future__ import annotations

import os
import re
from pathlib import Path

from .adapter import (ENGINE, candidate, PARSER, IMPL, _step, spec_digests, sha, as_text, split_lines, line_offsets, trim, acquisition_rows, bind_members,
                      _kind, REPEALED, split_gap, printed_article)
from . import arrangement, commencement, embedded                                         # noqa: E402
from . import heading                                          # noqa: E402
from ..common import page_furniture                             # noqa: E402
from ..common import md_split                                   # noqa: E402
from .adapter import ANNEX_WORD, NUMBERED                       # noqa: E402
from lawlint.adapters.core import read_frontmatter            # noqa: E402
from lawlint.adapters.families import provisions_A, is_text, is_meta_file, _walk_dir   # noqa: E402

# FX7 (census class label_missing): the printed designation that opens a division heading or an annex
_DIV_PRINTED = re.compile(
    r"^[#*>\s]*((?:CAP[ÍI]TULO|Cap[íi]tulo|T[ÍI]TULO|T[íi]tulo|SUBSEC[ÇC][ÃA]O|Subsec[çc][ãa]o|SEC[ÇC][ÃA]O|Sec[çc][ãa]o|"
    r"SE[ÇC][ÃA]O|Se[çc][ãa]o|PARTE|Parte|LIVRO|Livro|LIBRO|Libro|SECCI[ÓO]N|Secci[óo]n|CHAPITRE|Chapitre|TITRE|Titre|"
    r"SOUS-SECTION|Sous-section|SECTION|Section|CHAPTER|Chapter|PART|Part|CAPO|Capo|TITOLO|Titolo|SEZIONE|Sezione|"
    r"CAPITOLUL|Capitolul|TITLUL|Titlul|SEC[ȚŢ]IUNEA|Sec[țţ]iunea)\s+(?:[IVXLCDM]{1,7}|[1-9]\d{0,2}(?:\.?[ºo°])?|"
    r"[ÚU]NIC[OA]|[ÚU]nic[oa]|PRELIMINAR|Preliminar|UNIQUE|unique)(?:-[A-Z])?)\.?(?=$|[\s,:;\-–—])")
_ANNEX_PRINTED = re.compile(
    r"^[#*>\s]*((?:ANEXO|Anexo|ANNEXE|Annexe|ANNEX|Annex|ALLEGATO|Allegato|ANEXA|Anexa)"
    r"(?:\s+(?:[IVXLC]{1,6}|[1-9]\d{0,2}(?:\.?º)?|[A-Z]|[ÚU]NICO|[ÚU]nico))?)(?=$|[\s.,:;\-–—(])")


def _printed(A, s, e, rx):
    """The designation printed at the start of the first line of A[s:e], when rx reads one there."""
    first = A[s:e].lstrip().split(b"\n", 1)[0].decode("utf-8", "replace").strip()
    m = rx.match(first)
    return m[1].strip() if m else None


def _printed_labels(nodes, texts):
    """Division and annex nodes without a label take the designation printed at the start of their own first
    line ("CAPÍTULO II", "SECÇÃO I", "ANEXO III"); a designation that is already a label in the tree or is printed
    twice (two bare "ANEXO", a chapter series repeated in an annexed regulation) labels neither."""
    have, cand = {}, []
    for n in nodes:
        if n.get("label_raw"):
            k = str(n["label_raw"]).strip().upper()
            have[k] = have.get(k, 0) + 1
            continue
        if n["kind"] not in ("division", "annex"):
            continue
        sg = (n.get("segments") or [None])[0]
        A = texts.get(sg[0]) if sg else None
        if not A or sg[2] <= sg[1]:
            continue
        lab = _printed(A, sg[1], sg[2], _DIV_PRINTED if n["kind"] == "division" else _ANNEX_PRINTED)
        if lab:
            k = lab.upper()
            have[k] = have.get(k, 0) + 1
            cand.append((n, lab, k))
    for n, lab, k in cand:
        if have[k] == 1:
            n.update(label_raw=lab, label_source="text")


BLIND = re.compile(r"^\W{0,6}(art[ií]culo|artigos?|artgo|article|artikel|art\.?\s?[º°·]?|section|sec\.?|§+|rule|regulation|clause|"
                   r"paragraph)\s*([0-9IVXLC][\w.\-]*)", re.I)
BLIND_NUM = re.compile(r"^#{1,6}\s*([0-9][0-9A-Za-z.\-]{0,12})[.)\s]")


def payload(root: str, rel: str, cfg: dict | None = None) -> dict:
    """The engine's file list of one act folder: {sub: [files]}, taken from lawlint _walk_dir itself
    (so language sub-folders that are acts of their own stay out); a plain walk when the engine
    yields nothing for this folder."""
    want = Path(rel)
    try:
        for k, (fam, r, pl) in enumerate(_walk_dir(Path(root), want, "A", cfg or {})):
            if r == want and fam == "A" and pl is not None:
                return pl
            if k > 50:
                break
    except OSError:
        pass
    d = os.path.join(root, rel)
    ents = list(os.scandir(d))
    out = {"": sorted(e.name for e in ents if e.is_file() and is_text(e.name) and not is_meta_file(e.name))}
    for s in sorted(e.name for e in ents if e.is_dir() and not e.name.startswith(".")):
        for r0, ds, fs in os.walk(os.path.join(d, s)):
            ds[:] = sorted(x for x in ds if not x.startswith("."))
            out[os.path.relpath(r0, d)] = sorted(f for f in fs if is_text(f) and not is_meta_file(f))
    return out


def index_ordered(root, rel, files):
    for idx in ("index.txt", "index.md"):
        p = os.path.join(root, rel, idx)
        if os.path.exists(p):
            names = set()
            for ln in open(p, encoding="utf-8", errors="replace").read().splitlines():
                names.update(os.path.basename(n) for n in re.findall(r"\(([^()\s]+\.(?:md|txt))\)", ln))
                if ln.strip().endswith((".md", ".txt")):
                    names.add(os.path.basename(ln.strip()))
            return bool(files) and sum(1 for f in files if os.path.basename(f) in names) >= len(files) * 0.8
    return False


# Units whose numbered member files name the provision's number (section-108A.md, סעיף-013-א.md, zuil-90-1.md,
# kap-03-paragraf-002.md): without an index file the files of one name pattern are read in the order of their numbers
# (s.108 before s.108A, 13 before 13א, kap. 3 § 2 before § 19), in the places the engine's label order gave that pattern
# (F15: the label order put 108A before 108, 13א before 13 and § 19 before § 2).
NAME_ORDER_UNITS = ("2:ax", "n:il", "n:bd", "n:mn")


def _name_key(f):
    b = re.sub(r"\.(?:md|txt)$", "", os.path.basename(f))
    return [(0, int(x), "") if x.isdigit() else (1, 0, x) for x in re.findall(r"\d+|\D+", b)]


def _name_order(order):
    slots = {}
    for i, f in enumerate(order):
        m = re.match(r"^(\D*?)\d", os.path.basename(f))
        if m:
            slots.setdefault((os.path.dirname(f), m.group(1)), []).append(i)
    out = list(order)
    for idx in slots.values():
        for i, f in zip(idx, sorted((order[i] for i in idx), key=_name_key)):
            out[i] = f
    return out


def blind_label(line: str) -> bool:
    return bool(BLIND.match(line.strip()) or BLIND_NUM.match(line))


def _bang(root_dir, f, cs):
    """The file's chunks re-cut by adapter.bang_recut when its regulation numbers read "N.! "."""
    from .adapter import bang_recut
    try:
        with open(os.path.join(root_dir, f), "rb") as fh:
            lines = split_lines(as_text(fh.read()).decode("utf-8"))[0]
    except OSError:
        return cs
    conv = [dict(path=list(c["path"]), label_raw=c.get("label_raw"), context=list(c.get("context") or []),
                 a=c["line_start"] - 1, b=c["line_end"]) for c in cs]
    bc = bang_recut(lines, conv) if conv else None
    if bc is None:
        return cs
    return [dict(path=c["path"], label_raw=c["label_raw"], context=c["context"], file=f,
                 line_start=c["a"] + 1, line_end=c["b"]) for c in bc]


def _register_rows(A, chunks):
    """Reject an entire spurious S + letter split, not isolated section labels.

    Romanian text exports can list company names (S.C.) or SM- row codes
    inside an article. Send the intact member through the normal article
    reader only when *all* boundaries are such rows, with positive evidence
    beyond a bare SC. Mixed, contextual and explicit sections stay as given.
    """
    if (not A.startswith((b"# Text\n", b"# Text\r\n")) or len(chunks) < 3
            or chunks[0]["path"] != ["pre"] or chunks[0].get("context")):
        return False
    anchored = False
    for c in chunks[1:]:
        if c.get("context"):
            return False
        lab = c.get("label_raw") or ""
        if c["path"] == ["sec:m"] and re.fullmatch(r"SM-(?: *[A-Z]+[0-9]+)?", lab):
            anchored |= lab != "SM-"
        elif c["path"] == ["sec:c"] and re.fullmatch(r"S\.C\.|SC(?: .+)?", lab):
            anchored |= lab == "S.C."
        else:
            return False
    return anchored


def emit_act(out: dict, rec: dict, keys, run: str, cfg: dict | None = None, act: dict | None = None):
    """Append the rows of one act folder to out. rec as adapter.emit (path = the act folder,
    relative to the corpus root; root = the corpus root). Returns (tree_id, stats)."""
    root_dir, rel = rec.get("read_root") or rec["root"], rec["path"]
    pl = payload(root_dir, rel, cfg)
    chunks = provisions_A(Path(root_dir), Path(rel), pl, dict(act or {}), cfg or {})
    toc = [c for c in chunks if c.get("path") == ["toc"]]
    chunks = [c for c in chunks if c.get("path") != ["toc"]]
    listed = [os.path.join(rel, s, f) if s else os.path.join(rel, f) for s, fs in sorted(pl.items()) for f in fs]
    order = []
    for c in chunks:
        if c["file"] not in order:
            order.append(c["file"])
    order += [f for f in listed if f not in order]
    if rec["unit"] in NAME_ORDER_UNITS and not index_ordered(root_dir, rel, listed):
        order = _name_order(order)
    if rec["unit"] in ANNEX_FILES:                        # annexes after the sections, in their own order
        order = ([f for f in order if not ANNEX_FILES[rec["unit"]].match(os.path.basename(f))]
                 + [f for f in order if ANNEX_FILES[rec["unit"]].match(os.path.basename(f))])
    by_file = {}
    for c in chunks:
        by_file.setdefault(c["file"], []).append(c)
    for f in list(by_file):
        by_file[f] = _bang(root_dir, f, by_file[f])
    files = []                                            # (path, data, h, aid, A, th)
    for f in order:
        with open(os.path.join(root_dir, f), "rb") as fh:
            data = fh.read()
        r = dict(rec, path=f, retrieved_from="file:" + os.path.join(rec["root"], f))
        files.append((f, data) + acquisition_rows(out, r, data))
    if rec["unit"] == "n:ro" and len(files) == 1:
        f, _, _, _, A, _ = files[0]
        if f.endswith("/text.md") and _register_rows(A, by_file.get(f, [])):
            by_file[f] = [dict(path=["text"], file=f, label_raw=None)]
    ths = [x[5] for x in files]
    work, expr = rec["work"], rec["expression"]
    seq = ths or [sha(b"")]                               # one component per reading position; no file: the empty text
    fmt = keys.fmt_of(files[0][0]) if files else "plain_text"
    comps = [(t, keys.recipe(PARSER)) for t in seq]
    rend = keys.rendition_id(expr, fmt, comps)
    rendition = dict(rendition_id=rend, work=work, expression=expr, text=ths[0] if ths else None, format=fmt,
                     components=[list(c) for c in comps])
    if files:   # the member binding the harness reads (glcv baseline._member): the folder is the act id (unit/act),
        # each member read is named by its path inside the act folder (sub-folders kept), in reading order
        rendition["ext"] = dict(folder=rec["unit"] + "/" + rec["act"], files=[os.path.relpath(x[0], rel) for x in files],
                                components=[list(c) for c in comps])
    out.setdefault("rendition", []).append(rendition)
    digests = spec_digests()
    tid = keys.tree_id(work, expr, rend, digests)
    tree = dict(tree_id=tid, work=work, acquisition=files[0][3] if files else None, rendition=rend, root_key=None,
                origin="built", first_run=run, build_spec={"expression": expr, "digests": digests})
    out.setdefault("tree", []).append(tree)
    qual = "print_derived" if rec.get("print_derived") else "ok"
    nodes, nxt = [], {}

    def child(kind, parent, th, s0, e0, ord_source="file_order", **kw):
        pk = parent["node_key"] if parent else None
        o, p = _step(parent, nxt)
        n = dict(tree_id=tid, node_key=keys.node_key(tid, p), parent_key=pk, ord=o, ord_source=ord_source,
                 kind=kind, segments=[[th, s0, e0, None]], basis="file_layout", state_printed="text",
                 quality=qual, _p=p)
        n.update(kw)
        nodes.append(n)
        return n

    root = child("instrument", None, None, 0, 0, ext={"unit": rec["unit"], "act": rec["act"], "folder": rel,
                                                      "members": list(range(1, len(files) + 1))})
    root["segments"] = [[x[5], 0, len(x[4]), None] for x in files]
    if rec["unit"] in ("n:kr", "n:tw"):
        relative = ((os.path.relpath(f, rel), A) for f, _, _, _, A, _ in files)
        root["ext"].update(commencement.evidence(rec["unit"], relative))
    fsrc = "contents_list" if index_ordered(root_dir, rel, listed) else "label_ordering"
    st = dict(provisions=0, preamble=0, annex=0, division=0, furniture=0, repealed=0, signature=0, reserved=0, files=len(files),
              twin_files=0, empty_files=0, heading_files=0, carried=0, carried_headings=0, front_matter=0, toc_entries=len(toc),
              path_labels=0, blind_labels=0)
    pk_seen, first = {}, {}
    prefix = embedded.regulation_prefix(files, by_file)
    last, seq = None, []                                  # (text, text hash, division) of the non-empty files
    members = embedded._member_index(files, by_file, rec["unit"])
    for pos, (f, data, h, aid, A, th) in enumerate(files, 1):
        ext = {"file": os.path.basename(f), "source_path": f, "member": pos}
        if th in first:                                   # same text as an earlier file of the act
            st["twin_files"] += 1
            # read again at its own position: a member occurrence is its own coordinate space (harness
            # 23627460, test_member_overlap), so the repeat gets its own division and nodes over its
            # whole text; same_text_as names the first file (no zero-length dup_of pointer)
            ext.update(same_text_as=first[th][0])
        if not A:                                         # empty file: member row only, no extent
            st["empty_files"] += 1
            first.setdefault(th, (f, None))
            continue
        d = child("division", root, th, 0, len(A), ord_source=fsrc, ext=ext, label_source="counted")
        first.setdefault(th, (f, d["node_key"]))
        if not A.strip():
            st["empty_files"] += 1
            continue
        if os.path.basename(f) in TITLE_FILES.get(rec["unit"], ()) and _title_file(A, th, d, child, st):
            pass
        elif f in prefix:
            _embedded(child, d, A, th, prefix[f], by_file[f][0], st, pk_seen, rec, work)
        else:
            _file_nodes(A, th, d, by_file.get(f, []), child, st, pk_seen, rec, work, members)
        last = (A, th, d)
        seq.append(last)
    annex_at, arts = {}, []
    if rec["unit"] in WHOLE_TEXT_UNITS:
        arts = [x for x in seq if re.match(r"^gr-\d|^texti\.md$", x[2]["ext"]["file"])]
        for A0, th0, d0 in arts:
            cuts = _is_annex_lines(A0)
            if cuts:
                annex_at[d0["node_key"]] = cuts
        if arts:                                      # the transitional provisions follow the act's last article
            A0, th0, d0 = arts[-1]
            if "bráðabirgða".encode() in A0 or "BRÁÐABIRGÐA".encode() in A0:
                st["carried_headings"] += _is_transitional(nodes, A0, th0, d0, child, st, pk_seen, rec, work,
                                                           d0["ext"].get("source_path"),
                                                           (annex_at.get(d0["node_key"]) or [None])[0])
        for (A0, th0, d0), (A1, _, _) in zip(seq, seq[1:]):
            st["carried_headings"] += (_trailing_chapter(nodes, A0, th0, d0, child)
                                       or _next_chapter_caption(nodes, A0, th0, d0, A1, child))
    elif rec["unit"] in IL_UNITS:    # "פרק ד'1: ..." ending s.18 (V8 at 5beac4d8): the next chapter's heading
        for A0, th0, d0 in seq[:-1]:
            st["carried_headings"] += _trailing_chapter(nodes, A0, th0, d0, child, _il_head)
    elif rec["unit"] in MN_UNITS:
        for n_, (A0, th0, d0) in enumerate(seq):
            made = _mn_trailing_chapter(nodes, A0, th0, d0, child) if n_ < len(seq) - 1 else 0
            st["carried_headings"] += made or _mn_mid_chapter(nodes, A0, th0, d0, child, st)
    if last and rec["unit"] in SIGNER:
        end = fur = None
        if rec["unit"] in MN_UNITS:          # a page number "1" printed after the signer (law/2025/17355416876311)
            A0, th0, d0 = last
            e0 = len(A0.rstrip())
            c0 = A0.rfind(b"\n", 0, e0) + 1
            if c0 > 0 and re.fullmatch(rb"\s*\d{1,3}\s*", A0[c0:e0]) and SIGNER[rec["unit"]].match(
                    A0[A0.rfind(b"\n", 0, max(c0 - 1, 0)) + 1:c0].decode("utf-8", "replace").strip()):
                end, fur = len(A0[:c0].rstrip()), trim(A0, c0, e0)
        made = _signer_line(nodes, *last, child, SIGNER[rec["unit"]], end=end)
        st["signature"] += made
        if made and fur:
            child("furniture", last[2], last[1], fur[0], fur[1], label_source="counted")
            st["furniture"] += 1
    elif last and rec["unit"] in IL_UNITS:     # "* ראובן ריבליןנשיא המדינה" ... closing the last section (V8 at 5beac4d8)
        A0 = last[0]
        L0 = A0.rstrip().split(b"\n")
        k = len(L0)
        while k > 0 and len(L0) - k < 8 and IL_SIGNER.match(L0[k - 1].decode("utf-8", "replace").strip()):
            k -= 1
        if k < len(L0) and k > 0:
            st["signature"] += _signer_line(nodes, *last, child, None, cut=len(b"\n".join(L0[:k])) + 1)
    elif last and rec["unit"] in CLOSING_BLOCK:
        if arts and last[2] is not arts[-1][2] and re.match(r"^(?:vidauki|fylgiskjal)", last[2]["ext"]["file"]):
            last = arts[-1]                   # the closing ends the last article's file, the annex files follow it
        end = (annex_at.get(last[2]["node_key"]) or [None])[0]
        end = len(last[0][:end].rstrip()) if end else None
        made = _signer_line(nodes, *last, child, None, CLOSING_BLOCK[rec["unit"]], end=end)
        if not made and rec["unit"] in WHOLE_TEXT_UNITS:
            ls = _is_seal_start(last[0], end)         # "Ólafur Ragnar Grímsson." "(L. S.)" "Eygló Harðardóttir." ...
            made = _signer_line(nodes, *last, child, None, cut=ls, end=end) if ls else 0
        st["signature"] += made
    for A0, th0, d0 in seq:                           # IS: annexes printed in an article's file, after the signature
        if d0["node_key"] in annex_at:
            st["annex"] += _carve_annexes(nodes, A0, th0, d0, child, annex_at[d0["node_key"]])
    # page numbers and running heads printed inside a provision (common/page_furniture.py), file by file
    done = set()
    for _f, _data, _h, _aid, A, th in files:
        if A and th not in done:
            done.add(th)
            st["furniture"] += page_furniture.carve(
                nodes, A, th, lambda k, p, s, e, _th=th, **kw: child(k, p, _th, s, e, **kw), trim, labelled=True)
    _hull(nodes)
    _printed_labels(nodes, {th: A for _f, _d, _h, _a, A, th in files})
    heading.mark_roles(nodes)
    for n in nodes:
        del n["_p"]
    tree["root_key"] = root["node_key"]
    bind_members(out, nodes, root, tid, [(f, h, aid, len(data), th) for f, data, h, aid, A, th in files])
    out.setdefault("node", []).extend(nodes)
    stats = dict(nodes=len(nodes), provisions=st["provisions"], whole_text=False, references=0, unparsed=0,
                 divisions=st["division"], annexes=st["annex"], preamble=st["preamble"],
                 repealed_marker=st["repealed"], front_matter=st["front_matter"] > 0)
    stats.update({k: st[k] for k in ("files", "twin_files", "empty_files", "heading_files", "carried",
                                     "toc_entries", "path_labels", "blind_labels", "furniture", "signature",
                                     "reserved")})
    return tid, stats


# A title file held as a member of the act (named by the publisher's layout): the act's printed title, and in
# IL also the act's arrangement (its chapter headings, each with "- סעיף N", the first section under it),
# enacting words and editorial notes. Never a provision (V6 at 65d98ff6: a printed heading coded as a body node).
TITLE_FILES = {"2:ax": {"rubrik.md"}, "n:il": {"000-כותרת.md"}}

# AX annex files (bilaga-01.md, path bilaga:N): annexes, read after the act's sections (V8 at 5beac4d8: annexes held as
# provisions and ordered among the sections by label).
ANNEX_FILES = {"2:ax": re.compile(r"^bilaga-[0-9]+[a-z]?\.md$")}
ANNEX_PATH = {"2:ax": re.compile(r"^bilaga:[0-9]+[a-z]?$")}


def _kind_of(c, unit):
    """_kind of a chunk, with the unit's annex files as annexes."""
    p = c.get("path") or []
    if unit in ANNEX_PATH and len(p) == 1 and ANNEX_PATH[unit].match(p[0]) and ANNEX_FILES[unit].match(
            os.path.basename(c.get("file") or "")):
        return "annex"
    return _kind(p)


# AX section files: the publisher prints the section's place in the act right under its label line as field lines
# ("Avdelning: DEL III GRUNDSKOLAN", "Kapitel: 1 kap. Inledande bestämmelser", "Rubrik: Allmänt stadgande"): the part,
# chapter and group headings above the section. Each is a heading leaf (role division_heading), not text of the section
# (V8 at 5beac4d8: "Kapitel: N kap. <caption>" inside every § provision of chaptered acts, serious).
FIELD_LINES = {"2:ax": re.compile(r"^(Avdelning|Kapitel|Rubrik):[ \t]+\S")}


def _field_lines(A, th, n, r, child, rx) -> int:
    """Heading leaves of n for the field lines right below the provision's first line (no blank line between).
    Returns the number made."""
    s, e = r
    k = A.find(b"\n", s, e)
    made = 0
    while 0 <= k < e:
        a = k + 1
        k = A.find(b"\n", a, e)
        b = e if k < 0 else k
        m = rx.match(A[a:b].decode("utf-8", "replace").strip())
        hr = trim(A, a, b) if m else None
        if not hr:
            break
        child("heading", n, th, hr[0], hr[1], label_source="counted", ext={"role": "division_heading", "field": m[1]})
        made += 1
    return made
OUTLINE_LINE = re.compile(r"^(?:#{2,6}\s+\S|-\s+\S)")
PUBLICATION_LINE = re.compile(r"^(?:FFS|SFS|ÅFS)\s+\d{1,5}/\d{4}$")   # the title block's gazette number (AX)
EDITORIAL_LINE = re.compile(r"^(?:\(\(.*|[-_*=]{3,})$")


def _title_file(A, th, d, child, st) -> bool:
    """One title file: its first line (and a gazette number below it) is the act's title (heading, role title); each run of markdown
    heading lines and "- " entries is the publisher's arrangement of the act (note, role arrangement);
    "((...))" notes and rules are editorial notes; other lines are the act's preamble (enacting words).
    Makes nothing and returns False when the file is blank or its first line is over 300 characters."""
    lines, seps = split_lines(A.decode("utf-8"))
    off = line_offsets(lines, seps)
    bpos = lambda i: len(A) if i >= len(lines) else min(off[i], len(A))
    idx = [i for i, ln in enumerate(lines) if ln.strip()]
    if not idx or len(lines[idx[0]]) > 300:
        return False
    groups = [[("heading", "title"), idx[0], idx[0] + 1]]
    rest = idx[1:]
    if rest and rest[0] == idx[0] + 1 and PUBLICATION_LINE.match(lines[rest[0]].strip()):
        groups[0][2], rest = rest[0] + 1, rest[1:]
    for i in rest:
        t = lines[i].strip()
        g = (("note", "arrangement") if OUTLINE_LINE.match(t)
             else ("note", "editorial") if EDITORIAL_LINE.match(t) else ("preamble", None))
        if groups[-1][0] == g:
            groups[-1][2] = i + 1
        else:
            groups.append([g, i, i + 1])
    for (kind, role), i0, i1 in groups:
        r = trim(A, bpos(i0), bpos(i1))
        if not r:
            continue
        child(kind, d, th, r[0], r[1], label_source="counted", **({"ext": {"role": role}} if role else {}))
        if role == "title":
            st["heading_files"] += 1
        elif kind == "preamble":
            st["preamble"] += 1
    return True


# The signer printed as the last line of an act's last file (MN: the chairman of the State Great Khural or his
# deputy, the secretary of the Khural's office or of the Little Khural): the act's signature, not text of
# its last provision (V6 at 65d98ff6: closing-only in every MN law read).
SIGNER = {"n:mn": re.compile(r"^(?:МОНГОЛ УЛСЫН|БНМАУ-ЫН|БНМА УЛСЫН)\s+(?:ИХ|БАГА)\s+ХУРЛЫН\b[^a-zа-яёөү]*?"
                             r"\bДАРГА(?:\s*[А-ЯЁӨҮ]{1,3}\.\s?\S+|\s+[А-ЯЁӨҮ-]+)?\s*$")}   # "ДАРГАЦ.НЯМДОРЖ" (F15)


# IS: the closing of a regulation or act printed after its last article: the issuing office with place and date
# ("Atvinnuvega- og nýsköpunarráðuneytinu, 11. apríl 2017."), "F. h. ráðherra," and the signers, and the
# publication line "B deild - Útgáfud.: 12. apríl 2017" (V6 at 65d98ff6: closing in the last provision).
_IS_MONTH = r"(?:janúar|febrúar|mars|apríl|maí|júní|júlí|ágúst|september|október|nóvember|desember)"
CLOSING_BLOCK = {"n:is": re.compile(r"^[A-ZÁÉÍÓÚÝÞÆÖ][^\n]{0,100}?,\s*(?:hinn\s+)?\d{1,2}\.\s*" + _IS_MONTH
                                    + r"\s+\d{4}(?:[.,]|\b)(?:\s+[A-ZÁÉÍÓÚÝÞÆÖ][^\n]{0,80})?\s*$")}   # ". Ólafur Ragnar Grímsson." after the date
_CLOSING_LINES = 12
IS_SEAL = re.compile(r"^\(L\.\s?S\.\)$")
IS_NAME = re.compile(r"^[A-ZÁÉÍÓÚÝÞÆÖ][\w.\- ]{2,60}\.$")


def _is_seal_start(A, end=None):
    """IS: the start of the signatures when the closing has no place-and-date line (or it is not where it should be):
    the name line right above "(L. S.)" among the last lines, then names, "(L. S.)", "|" and the publication line only."""
    end = end or len(A.rstrip())
    L, pos = [], 0
    for ln in A[:end].split(b"\n"):
        L.append((pos, ln.decode("utf-8", "replace").strip()))
        pos += len(ln) + 1
    nb = [x for x in L if x[1]][-10:]
    k = next((j for j, x in enumerate(nb) if IS_SEAL.match(x[1])), None)
    if not k or not IS_NAME.match(nb[k - 1][1]):
        return None
    if not all(IS_NAME.match(t) or IS_SEAL.match(t) or t == "|" or IS_PUBLICATION.match(t) for _, t in nb[k - 1:]):
        return None
    return nb[k - 1][0]


def _closing_start(A, end, rx):
    """Offset of the last line before end that rx matches, followed only by up to _CLOSING_LINES short lines
    (signers, "F. h. ...", a publication line) that open no article; None when there is none."""
    pos, seen = end, 0
    while pos > 0:
        a = A.rfind(b"\n", 0, pos - 1) + 1 if pos > 1 else 0
        t = A[a:pos].decode("utf-8", "replace").strip()
        if t:
            if rx.match(t):
                return a
            if len(t) > 120 or seen >= _CLOSING_LINES or re.match(r"^\d{1,3}\.\s*gr\.", t):
                return None
            seen += 1
        if a == 0:
            return None
        pos = a
    return None


def _trailing_chapter(nodes, A, th, d, child, is_chapter=None) -> int:
    """IS: a file (not the act's last) that ends with the next chapter's line ("II. KAFLI Umsjón.", or "II. KAFLI" with
    one caption line under it, "Breytingar á lögum nr. 97/1987, ..." too): that chapter heading leaves the file's last
    node (heading, role division_heading; V6 at 65d98ff6: reglugerð 806/1999 articles 3, 4, 12, 13, 17). Chapter lines
    right above it (repealed chapters, "## II. kafli. …", "## III. kafli. …") leave with it, one heading each (F15).
    Returns the nodes made."""
    is_chapter = is_chapter or _is_chapter
    end = len(A.rstrip())
    c1 = A.rfind(b"\n", 0, end) + 1
    t1 = A[c1:end].decode("utf-8", "replace").strip()
    cut = None
    if is_chapter(t1) and len(t1) <= 160:
        cut = c1
    elif (c1 > 0 and t1 and len(t1) <= 200 and t1[:1].isupper() and not t1.endswith((":", ";", ","))
          and (not any(ch.isdigit() for ch in t1) or t1.startswith("Breyting"))):
        e2 = len(A[:c1].rstrip())
        c2 = A.rfind(b"\n", 0, e2) + 1
        t2 = A[c2:e2].decode("utf-8", "replace").strip()
        if is_chapter(t2) and len(t2) <= 40:
            cut = c2
    if cut is None or cut <= 0 or not trim(A, 0, cut):
        return 0
    cuts = [cut]
    while True:                                   # chapter lines right above it
        e2 = len(A[:cuts[0]].rstrip())
        c2 = A.rfind(b"\n", 0, e2) + 1 if e2 > 0 else 0
        t2 = A[c2:e2].decode("utf-8", "replace").strip()
        if c2 <= 0 or not is_chapter(t2) or len(t2) > 160 or not trim(A, 0, c2):
            break
        cuts.insert(0, c2)
    if len(cuts) == 1:
        return _carve_tail(nodes, A, th, d, child, cut, end, "heading", ext={"role": "division_heading"})
    made = _carve_tail(nodes, A, th, d, child, cuts[0], cuts[1], "heading", ext={"role": "division_heading"})
    if not made:
        return 0
    by = {n["node_key"]: n for n in nodes}
    for j, a in enumerate(cuts[1:], 1):           # the bytes after the first heading: owned by no node yet
        r = trim(A, a, cuts[j + 1] if j + 1 < len(cuts) else end)
        if r:
            child("heading", d, th, r[0], r[1], label_source="counted", ext={"role": "division_heading"})
            made += 1
    return made


def _next_chapter_caption(nodes, A, th, d, A1, child) -> int:
    """IS: the next file opens with a chapter line and no caption under it ("## II. KAFLI" then "### 4. gr."), and
    this file ends with a short line of its own paragraph ("Stjórnsýsla."): that line is the next chapter's
    caption (heading, role next_caption), not text of this file's last node. Returns the nodes made."""
    nxt = [t.strip() for t in A1.decode("utf-8", "replace").splitlines() if t.strip()]
    if len(nxt) < 2 or not IS_BARE_CHAPTER.match(nxt[0]) or not IS_ART_HEAD.match(nxt[1]):
        return 0
    end = len(A.rstrip())
    cut = A.rfind(b"\n", 0, end) + 1
    t = A[cut:end].decode("utf-8", "replace").strip()
    before = A[:cut].rstrip(b" \t")
    if (cut <= 0 or not before.endswith(b"\n\n") or not t or len(t) > 80 or len(t.split()) > 6
            or not t[:1].isupper() or any(ch.isdigit() for ch in t) or t.startswith("#")
            or not trim(A, 0, cut)):
        return 0
    return _carve_tail(nodes, A, th, d, child, cut, end, "heading", ext={"role": "next_caption"})


def _carve_tail(nodes, A, th, d, child, cut, end, kind, **kw) -> int:
    """Shrink the nodes of division d that reach past cut to end before it, and make [cut, end) a `kind` node of
    d; nothing when a node starts at or after cut. Returns the number of nodes made (0 or 1)."""
    by = {n["node_key"]: n for n in nodes}

    def inside(n):
        while n.get("parent_key") and n["parent_key"] != d["node_key"]:
            n = by[n["parent_key"]]
        return n.get("parent_key") == d["node_key"]
    sub = [n for n in nodes if inside(n)]
    if not sub or any(sg[0] == th and sg[1] >= cut and sg[2] > sg[1] for n in sub for sg in n["segments"]):
        return 0
    cuts = []
    for n in sub:
        for sg in n["segments"]:
            if sg[0] == th and sg[2] > cut:
                r = trim(A, sg[1], cut)
                if not r:
                    return 0
                cuts.append((sg, r[1]))
    if not cuts:
        return 0
    for sg, e in cuts:
        sg[2] = e
    child(kind, d, th, cut, end, label_source="counted", **kw)
    return 1


IL_SIGNER = re.compile(r"^\*\s+\S.{0,100}(?:נשיא|ראש הממשלה|שר|שרת|יושב ראש|יושבת ראש|ממלא מקום|ממלאת מקום)\S*(?:\s\S+){0,6}$")


def _signer_line(nodes, A, th, d, child, rx, block=None, end=None, cut=None) -> int:
    """Move the last line of the last file (rx), or the closing block that starts at the last line `block`
    matches, out of the nodes that hold it into a signature node of the file's division, when text remains
    before it (up to end, default the last non-blank byte). Returns the number of nodes made."""
    end = end or len(A.rstrip())
    if cut is not None:
        if cut <= 0 or cut >= end or not trim(A, 0, cut):
            return 0
    elif block is not None:
        cut = _closing_start(A, end, block)
        if cut is None or cut <= 0 or not trim(A, 0, cut):
            return 0
    else:
        cut = A.rfind(b"\n", 0, end) + 1
        if cut <= 0 or not rx.match(A[cut:end].decode("utf-8").strip()) or not trim(A, 0, cut):
            return 0
        for _ in range(2):                    # the signers above it (chairman above the secretary, F15)
            c2 = A.rfind(b"\n", 0, max(cut - 1, 0)) + 1 if cut > 1 else 0
            if c2 <= 0 or not rx.match(A[c2:cut].decode("utf-8", "replace").strip()) or not trim(A, 0, c2):
                break
            cut = c2
    by = {n["node_key"]: n for n in nodes}

    def inside(n):
        while n.get("parent_key") and n["parent_key"] != d["node_key"]:
            n = by[n["parent_key"]]
        return n.get("parent_key") == d["node_key"]
    sub = [n for n in nodes if inside(n) and not all(sg[0] == th and sg[1] >= end for sg in n["segments"])]
    if not sub or any(sg[0] == th and sg[1] >= cut and sg[2] > sg[1] for n in sub for sg in n["segments"]):
        return 0
    cuts = []
    for n in sub:
        for sg in n["segments"]:
            if sg[0] == th and sg[2] > cut:
                r = trim(A, sg[1], cut)
                if not r:
                    return 0
                cuts.append((sg, r[1]))
    if not cuts:
        return 0
    for sg, e in cuts:
        sg[2] = e
    child("signature", d, th, cut, end, label_source="counted")
    return 1


# BD (n:bd) section files: "# caption" then "N. text"; amended text may open with footnote marks or brackets.
BD_UNITS = ("n:bd",)
BD_LABEL = re.compile(r"^(?:\[\^\d+\]|\[)*\s*(\d{1,4})([A-Z]{0,3})\.\s+\S")
BD_FOOTNOTE = re.compile(r"^\[\^\d+\]:\s")
_BD_PATH = re.compile(r"(sec|art):(\d{1,4})([A-Za-z]{0,3})")


def _bd_caps(t: str) -> bool:
    """A plain capitals heading line (CHAPTER VIII, OF THE EXTINCTION OF TRUSTS), not a section label."""
    t = t.strip()
    return (0 < len(t) <= 120 and not t.startswith("#") and not BD_LABEL.match(t) and t.upper() == t
            and sum(ch.isalpha() for ch in t) >= 4)


# A section label line of a BD file, also as a range of repealed or omitted sections ("8-10. [Repealed by ...]",
# "5A and 5B. [Omitted ...]") and in Bengali ("৯। ...", "১১ক। ..."; V8 at 5beac4d8: s.10 inside s.9 of the Bank
# Resolution Act 2026, s.5 inside s.4 of the Special Solar Power Ordinance 2026, repealed entries inside the previous
# section, serious).
_BN_DIGITS = str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")
_BN_LETTERS = dict(zip("কখগঘঙচছজঝঞ", "ABCDEFGHIJ"))
BD_RUN = re.compile(r"^[\u200b-\u200d\ufeff]*(?:\[\^\d+\]|\[)*\s*(\d{1,4})([A-Z]{0,3})"
                    r"(?:\s*(?:-|–|—|and|to)\s*(\d{1,4})([A-Z]{0,3}))?\.\s+\S")
BD_RUN_BN = re.compile(r"^[\u200b-\u200d\ufeff]*(?:\[\^\d+\]|\[)*\s*([০-৯]{1,4})([কখগঘঙচছজঝঞ]?)"
                       r"(?:\s*(?:-|–|—|ও|হইতে|থেকে)\s*([০-৯]{1,4})([কখগঘঙচছজঝঞ]?))?\s*।\s*\S")


_OPERAND_END = re.compile(r"(?::|যথাঃ?|যথা\s*:|namely|as follows|following\s+\w+\s+shall be \w+|יבוא|לאמור|כדלקמן|נאמר|"
                          r"svohljóðandi|orða[sð]t svo|orðist svo|hljóði svo|hljóðar svo)"
                          r"\s*[-—–:]*\s*$", re.I)
_QUOTE_START = re.compile(r"^\s*[“”\"„«'‘]")


def _operand_at(lines, k) -> bool:
    """Label line k is text being inserted or substituted by an amendment (the line before it ends with ":", "যথাঃ—",
    "namely:—", "יבוא:", or it opens with a quotation mark), not a section of this act."""
    j = k - 1
    while j >= 0 and not lines[j].strip():
        j -= 1
    return bool(_QUOTE_START.match(lines[k]) or (j >= 0 and _OPERAND_END.search(lines[j].strip())))


def _bd_run_label(line):
    """(start, end) keys (number, letters) of a BD section label line, or None."""
    x = BD_RUN.match(line)
    if x:
        a = (int(x[1]), x[2])
        return a, ((int(x[3]), x[4]) if x[3] else a)
    x = BD_RUN_BN.match(line)
    if x:
        a = (int(x[1].translate(_BN_DIGITS)), _BN_LETTERS.get(x[2], ""))
        return a, ((int(x[3].translate(_BN_DIGITS)), _BN_LETTERS.get(x[4], "")) if x[3] else a)
    return None


def _bd_next_sections(lines, i0, c):
    """A section file that goes on to print the act's next section(s) (Explosives Act 1884 section-14.md holds
    ss.14-18; Railways Act s.71E holds 71F): [(line, (number, letters))] where each next section's label line
    is, or None. Only a strictly rising run of labels after the file's own label, each within 3 of the one
    before (71E -> 71F, 127 -> 128, "7." -> "8-10. [Repealed ...]" -> "11."); any other numbered line (a list "1.",
    a repeat, a far number) gives None. A range keeps its end in the letters ((8, "-10"): path sec:8-10)."""
    m = _BD_PATH.fullmatch((c.get("path") or [""])[0]) if len(c.get("path") or []) == 1 else None
    part = not m and len(c.get("path") or []) == 1 and re.match(r"^part-[IVXLC0-9]+[A-Z]?\.md$", os.path.basename(c.get("file") or ""))
    if not m and not part:
        return None
    own = prev = (int(m[2]), m[3].upper()) if m else None
    seen, hits = False, []
    for k in range(i0, len(lines)):
        x = _bd_run_label(lines[k])
        if not x:
            if seen and _QUOTE_START.match(lines[k]) and _bd_run_label(_QUOTE_START.sub("", lines[k])):
                return None                       # a quoted section: the file holds an amendment's operands
            continue
        key, end = x
        if not seen and own is None:              # a part file (part-V.md): its entries from the first label on
            seen, prev = True, end
            hits.append((k, key if end == key else (key[0], key[1] + "-%d%s" % end)))
            continue
        if not seen:
            if key != own:
                return None
            seen, prev = True, max(end, own)
            continue
        if key <= prev or key[0] > prev[0] + 3 or end < key or _operand_at(lines, k):
            return None
        hits.append((k, key if end == key else (key[0], key[1] + "-%d%s" % end)))
        prev = end
    return hits or None


IS_PLAIN_ART = re.compile(r"^(\d{1,3})\.\s*gr\.\s+[A-ZÁÉÍÓÚÝÞÆÖ][^\n]{0,80}\.\s*$")
# an article inserted by amendment, printed in brackets inside the previous article's file ("[63. gr.", "[4. gr.] Um allar
# ...", "[20. gr. Framkvæmdanefnd búvörusamninga."): its own article (F15: 1,719 IS documents held such articles inside
# the previous article)
IS_BRACKET_ART = re.compile(r"^\[\s*(\d{1,3})\.\s*gr\.(?:\s*([A-Za-zÁÉÍÓÚÝÞÆÖáéíóúýþæö])\.(?=\s|$|\]))?\]?\s*"
                            r"(?:$|…|[A-ZÁÉÍÓÚÝÞÆÖ\[(„\"])")


def _is_label(key):
    """The printed label of an IS article key: "43." (as the article files), "16. gr. a" for a lettered article."""
    return "%d." % key[0] if not key[1] else "%d. gr. %s" % key


def _is_next_articles(lines, i0, c):
    """IS: an article file (art:N) that goes on to print the next articles as plain heading lines
    ("43. gr. Dvalarleyfi.", "44. gr. ...") or as bracketed lines of articles inserted by amendment ("[63. gr.",
    "[55. gr. A."): [(line, (number, letter))] of each next article, or None. Plain lines must run N+1, N+2, ...;
    a bracketed line may skip repealed numbers (at most 10) or add a letter; any other such line (a repeat, a step
    back, a far number, an amending operand) leaves the file as it is."""
    path = c.get("path") or []
    m = re.fullmatch(r"art:(\d{1,3})", path[0]) if len(path) == 1 else None
    if not m:
        return None
    prev, hits = (int(m[1]), ""), []
    for k in range(i0, len(lines)):
        t = lines[k].strip()
        x, br = IS_PLAIN_ART.match(t), False
        if not x:
            x, br = IS_BRACKET_ART.match(t), True
        if not x:
            continue
        key = (int(x[1]), (x[2] or "") if br else "")
        cmp = (key[0], key[1].upper())
        if cmp == prev and not hits:
            continue                                  # the file's own article printed as a plain line
        if (cmp <= prev or key[0] > prev[0] + (10 if br else 1) or (not br and key[0] != prev[0] + 1)
                or _operand_at(lines, k)):
            return None
        hits.append((k, key))
        prev = cmp
    return hits or None


# MN (n:mn) article files zuil-N.md ("N дугаар зүйл.Caption", then "N.1. ..." points): the chapter (or part) that
# opens at an article is printed at the top of its file ("НЭГДҮГЭЭР БҮЛЭГ" / "НИЙТЛЭГ ҮНДЭСЛЭЛ", "I ХЭСЭГ", with editorial
# notes "/Энэ бүлгийн гарчигт ... /"): those lines are division headings (notes), and the provision starts at the article
# line; a chapter printed at the end of the previous article's file is the next chapter's heading; an article file that
# goes on to print the next article(s) is one provision per article (V8 at 5beac4d8: chapter heading + caption + art. 1
# in one unlabelled provision, chapter II heading inside art. 7, law/2011/256, serious).
MN_UNITS = ("n:mn",)
_MN_SUP = str.maketrans("¹²³⁴⁵⁶⁷⁸⁹⁰", "1234567890")
MN_ART = re.compile(r"^([0-9З]{1,3}(?:\.\d{1,3})?)([¹²³⁴⁵⁶⁷⁸⁹⁰]{0,2})\s*(?:дүгээр|дугаар|дахь|-р)\s*зүйл(?![а-яёөүa-z])")   # "З", "2З": Cyrillic З for 3
MN_CHAPTER = re.compile(r"^(?:[А-ЯЁӨҮ]+\s+)?[А-ЯЁӨҮY]+(?:ДУГААР|Д[ҮY]ГЭЭР)\s+(?:ДЭД\s+)?(?:Б[ҮY]ЛЭГ|ХЭСЭГ)\.?(?:\s|$)|"
                        r"^[IVXLC0-9]{1,6}\s*(?:-Р\s+|\.\s*)?(?:ДЭД\s+)?(?:Б[ҮY]ЛЭГ|ХЭСЭГ)\.?(?:\s|$)")
MN_FILE = re.compile(r"^zuil-(\d{1,3})(?:-(\d{1,2}))?\.md$")


def _mn_chapter(t: str) -> bool:
    t = t.strip()
    return 0 < len(t) <= 160 and bool(MN_CHAPTER.match(t.upper()))


# MN: the act's opening file ehlel.md ("МОНГОЛ УЛСЫН ХУУЛЬ", "2011 оны 10 дугаар сарын 6-ны өдөр", "Улаанбаатар хот",
# "ЖОЛООЧИЙН ДААТГАЛЫН ТУХАЙ"): the capitals lines are the act's title (heading, role title), the date and place of
# adoption a publication note, "/Шинэчилсэн найруулга/" an editorial note; other lines stay preamble (a printed title
# coded inside a preamble is serious, V8 at 5beac4d8 for IS).
MN_DATE = re.compile(r"^\d{4}\s*оны\s.{0,40}сар.{0,60}$|^(?:Төрийн ордон\s*,?\s*)?Улаанбаатар(?:\s+хот)?\.?\s*$|"
                     r"^Төрийн ордон\.?\s*$")


def _mn_caps(t: str) -> bool:
    letters = [ch for ch in t if ch.isalpha()]
    return 0 < len(t) <= 300 and len(letters) >= 4 and sum(ch.isupper() for ch in letters) >= 0.9 * len(letters)


def _mn_head(A, lines, bpos, i, cur, d, th, child, st, f):
    """MN ehlel.md / text.md: the head lines (capitals title lines, the date and place, "/.../" notes) as title headings
    and notes; then, when the text goes on to print articles, one chunk per article (chapter lines above an article open
    its division), the text before the first article a preamble chunk. Returns (cur, i, chunks): i the first line not
    read (len(lines) when all was), chunks None when the rest stays with the file's chunk."""
    nb = [k for k in range(i, len(lines)) if lines[k].strip()]
    arts = any(MN_ART.match(lines[k].strip()) for k in nb)
    groups, stop, chapter = [], None, False
    for k in nb:
        t = lines[k].strip()
        if MN_ART.match(t) or (_mn_chapter(t) and arts):
            stop = k
            break
        if _mn_chapter(t):                    # the first chapter's heading, its articles in the article files
            groups.append([("heading", "division_heading"), k, k + 1])
            chapter = True
            continue
        if chapter and _mn_caps(t) and groups[-1][0] == ("heading", "division_heading"):
            groups[-1][2] = k + 1             # its caption
            continue
        g = (("note", "publication") if MN_DATE.match(t) else ("note", "editorial") if t.startswith("/")
             else ("heading", "title") if _mn_caps(t) and not chapter else None)
        if g is None:
            stop = k
            break
        if groups and groups[-1][0] == g:
            groups[-1][2] = k + 1
        else:
            groups.append([g, k, k + 1])
    if not any(g == ("heading", "title") for g, _, _ in groups):
        return cur, i, None
    for (kind, role), k0, k1 in groups:
        r = trim(A, max(cur, bpos(k0)), bpos(k1))
        if not r:
            continue
        child(kind, d, th, r[0], r[1], label_source="counted", ext={"role": role})
        if role == "title":
            st["heading_files"] += 1
        cur = r[1]
    if stop is None:
        return cur, len(lines), None
    return cur, stop, _mn_chunker(lines, stop, f)


def _mn_chunker(lines, k0, f):
    """MN whole text from line k0: one chunk per article line, numbers rising; None when there is none or they do not rise."""
    arts = []
    for k in range(k0, len(lines)):
        x = MN_ART.match(lines[k].strip())
        if not x or "." in x[1] or _operand_at(lines, k) or _QUOTE_START.match(lines[k]):
            continue
        sup = x[2].translate(_MN_SUP)
        key = (int(x[1].replace("З", "3")), "-" + sup if sup else "")
        if arts and (key <= arts[-1][1] or key[0] > arts[-1][1][0] + 3):
            return None
        arts.append((k, key))
    if not arts:
        return None
    out, ctx = [], []
    for n, (k, key) in enumerate(arts):
        ch = _mn_block(lines, k)
        lo = arts[n - 1][0] + 1 if n else k0
        start = ch if ch is not None and ch >= lo else k
        if start > k0 and not out and any(lines[j].strip() for j in range(k0, start)):
            out.append(dict(path=["pre"], label_raw=None, context=[], line_start=k0 + 1, line_end=start, file=f))
        if ch is not None and ch >= lo:
            ctx = ["h0@%d" % ch]
            if out:
                out[-1]["line_end"] = min(out[-1]["line_end"], ch)
        end = arts[n + 1][0] if n + 1 < len(arts) else len(lines)
        out.append(dict(path=["art:%d%s" % key], label_raw=None, context=list(ctx), line_start=k + 1, line_end=end, file=f))
    return [x for x in out if any(ln.strip() for ln in lines[x["line_start"] - 1:x["line_end"]])]


def _mn_lead(A, lines, bpos, i, cur, d, th, child, st):
    """MN: the heading lines above a file's article line (at most 8 lines, the first a chapter or part line): one
    heading per chapter/part line with its caption lines, "/.../" lines as editorial notes. Returns (cur, i): the first
    byte and line of the article."""
    nb = [k for k in range(i, min(len(lines), i + 24)) if lines[k].strip()][:9]
    a = next((k for k in nb if MN_ART.match(lines[k].strip())), None)
    if not nb or a is None or a == nb[0] or not (_mn_chapter(lines[nb[0]]) or _mn_caps(lines[nb[0]].strip())):
        return cur, i                         # (a caption in capitals: its chapter line ends the previous file)
    groups = []
    for k in (k for k in nb if k < a):
        t = lines[k].strip()
        g = "note" if t.startswith("/") else "heading"
        if g == "heading" and (len(t) > 400 or re.match(r"^\d+(?:\.\d+)+", t)):
            return cur, i
        if groups and groups[-1][0] == g and not (g == "heading" and _mn_chapter(t)):
            groups[-1][2] = k + 1
        else:
            groups.append([g, k, k + 1])
    for g, k0, k1 in groups:
        r = trim(A, max(cur, bpos(k0)), bpos(k1))
        if not r:
            continue
        if g == "heading":
            child("heading", d, th, r[0], r[1], label_source="counted", ext={"role": "division_heading"})
            st["carried_headings"] += 1
        else:
            child("note", d, th, r[0], r[1], label_source="counted", ext={"role": "editorial"})
            st["carried"] += 1
        cur = r[1]
    return cur, a


def _mn_block(lines, k):
    """MN: the chapter/part line (with its caption and note lines) right above article line k, at most 6 lines up."""
    up = [j for j in range(max(0, k - 12), k) if lines[j].strip()][-6:]
    ch = next((j for j in up if _mn_chapter(lines[j])), None)
    if ch is None or any(MN_ART.match(lines[j].strip()) or re.match(r"^\d+\.\d", lines[j].strip())
                         or len(lines[j].strip()) > 200 for j in up if j > ch):
        return None
    return ch


def _mn_trailing_chapter(nodes, A, th, d, child) -> int:
    """MN: a file that ends with the next chapter's heading (a chapter line, its caption lines and "/.../" notes, at
    most 6 short lines, no article or point line): the chapter line leaves the file's last node as a heading (role
    division_heading) and the notes after its caption as an editorial note."""
    L, pos = [], 0
    for ln in A.split(b"\n"):
        L.append((pos, ln.decode("utf-8", "replace").strip()))
        pos += len(ln) + 1
    nb = [x for x in L if x[1]]
    j = next((k for k in range(len(nb) - 1, max(len(nb) - 7, 0) - 1, -1) if _mn_chapter(nb[k][1])), None)
    if not j or any(MN_ART.match(t) or re.match(r"^\d+\.\d", t) or (len(t) > 400 and not t.startswith("/"))
                    for _, t in nb[j + 1:]):
        return 0
    caps = [t for _, t in nb[j + 1:] if not t.startswith("/")]
    if len(caps) > 2 or any(len(t) > 300 or (len(t) > 120 and not _mn_caps(t)) for t in caps) or any(
            not t.startswith("/") and any(u.startswith("/") for _, u in nb[j + 1:q + j + 1]) for q, (_, t) in enumerate(nb[j + 1:])):
        return 0                                  # at most two caption lines, the notes after them
    end = len(A.rstrip())
    note = next((p for p, t in nb[j + 1:] if t.startswith("/")), None)
    made = _carve_tail(nodes, A, th, d, child, nb[j][0], note if note is not None else end, "heading",
                       ext={"role": "division_heading"})
    if made and note is not None:
        r = trim(A, note, end)
        if r:
            child("note", d, th, r[0], r[1], label_source="counted", ext={"role": "editorial"})
            made += 1
    return made


def _mn_mid_chapter(nodes, A, th, d, child, st) -> int:
    """MN: a chapter line inside an article file with more text after it and no article line (law/2016/11601 zuil-14.md:
    "ДӨРӨВДҮГЭЭР БҮЛЭГ БУСАД ЗҮЙЛ" then the points of art. 15, whose label line is not printed): the chapter line (with
    its caption lines in capitals) is a heading and the text after it a provision of its own, unlabelled (F15)."""
    L, pos = [], 0
    for ln in A.split(b"\n"):
        L.append((pos, pos + len(ln), ln.decode("utf-8", "replace").strip()))
        pos += len(ln) + 1
    nb = [x for x in L if x[2]]
    j = next((k for k in range(2, len(nb)) if _mn_chapter(nb[k][2])), None)
    if j is None or any(MN_ART.match(x[2]) for x in nb[j:]):
        return 0
    h = j + 1
    while h < len(nb) and (_mn_caps(nb[h][2]) or nb[h][2].startswith("/")) and not SIGNER["n:mn"].match(nb[h][2]):
        h += 1
    if h >= len(nb):
        return 0
    rest = [x for x in nb[h:] if not SIGNER["n:mn"].match(x[2])]
    if not rest or not re.match(r"^\d+\.\d", rest[0][2]):
        return 0                                  # only the points of a next article ("15.1. ...") are read so
    end = len(A.rstrip())
    made = _carve_tail(nodes, A, th, d, child, nb[j][0], nb[h][0], "heading", ext={"role": "division_heading"})
    if not made:
        return 0
    r = trim(A, nb[h][0], end)
    if r:
        child("provision", d, th, r[0], r[1], label_source="counted", ext={"path": ["art:after-chapter"]})
        st["provisions"] += 1
        made += 1
    return made


def _mn_next_articles(lines, i0, f):
    """MN: [(line, (number, sup))] of each next article an article file prints after its own article line (zuil-5.md
    going on to "6 дугаар зүйл.Caption"), or None: only a strictly rising run, each within 3 of the one before."""
    m = MN_FILE.match(os.path.basename(f or ""))
    if not m:
        return None
    prev, seen, hits = (int(m[1]), "-" + m[2] if m[2] else ""), False, []
    for k in range(i0, len(lines)):
        x = MN_ART.match(lines[k].strip())
        if not x:
            if seen and _QUOTE_START.match(lines[k]) and MN_ART.match(_QUOTE_START.sub("", lines[k]).strip()):
                return None
            continue
        sup = x[2].translate(_MN_SUP)
        if "." in x[1]:
            return None                           # "1.1 дүгээр зүйл" (chapter.article numbering): not read here
        key = (int(x[1].replace("З", "3")), "-" + sup if sup else "")
        if not seen:
            if key != prev:
                return None
            seen = True
            continue
        if key <= prev or key[0] > prev[0] + 3 or _operand_at(lines, k):
            return None
        hits.append((k, key))
        prev = key
    return hits or None


# IL (n:il) section files "סעיף-007.md" / "סעיף-031-א.md" ("# סעיף 7: caption", then the text): a file that goes on to
# print the next section(s) as plain "N. caption" lines (Population Registry Law 1965 s.7 holds "8. הגדרת "מוסד"";
# Consumer Protection Law 1981 s.31א holds ss.32-44 and the schedules) is one provision per section; chapter lines
# ("פרק ז': הוראות שונות") above a next section are division headings; a schedule heading ("תוספת ראשונה") after the
# last of them opens an annex (V8 at 5beac4d8: s.8 inside s.7, s.32 inside s.31א, s.20 inside s.19, serious).
IL_UNITS = ("n:il",)
IL_FILE = re.compile(r"^סעיף-0*(\d{1,4})(?:-([א-ת]{1,2}))?(?:-\d+)?\.md$")
IL_LABEL = re.compile(r"^(\d{1,4})([א-ת]{0,2})\s?\.\s+\S")
IL_CHAPTER = re.compile(r"^(?:פרק|סימן|חלק)\s+[א-ת]{1,3}(?:['׳]\d{0,2}|\d{0,2}['׳]?)\s*(?:[:\-–]|$)")
IL_SCHEDULE = re.compile(r"^(?:#+\s*)?(?:ה?תוספת|נספח)(?:\s|$)")


def _il_head(t: str) -> bool:
    return bool(IL_CHAPTER.match(t.strip()))


def _il_next_sections(lines, i0, f):
    """IL: [(line, (number, letters))] of each next section a section file prints after its own text, and the line of
    a schedule heading after them (or None). Only a strictly rising run after the file's own number, each within 3
    of the one before (7 -> 8, 31א -> 32, 110נא -> 110נב); any other "N." line (a list, a repeat, a far number) before
    the schedule heading gives (None, None). The schedule lines: every schedule heading from the first one on."""
    m = IL_FILE.match(os.path.basename(f or ""))
    if not m:
        return None, None
    prev, hits = (int(m[1]), m[2] or ""), []
    for k in range(i0 + 1, len(lines)):
        t = lines[k].strip()
        if hits and IL_SCHEDULE.match(t):
            return hits, [j for j in range(k, len(lines)) if IL_SCHEDULE.match(lines[j].strip())]
        x = IL_LABEL.match(t)
        if not x:
            if _QUOTE_START.match(t) and IL_LABEL.match(_QUOTE_START.sub("", t)):
                return None, None
            continue
        key = (int(x[1]), x[2])
        if key <= prev or key[0] > prev[0] + 3 or _operand_at(lines, k):
            return None, None
        hits.append((k, key))
        prev = key
    return hits or None, None


def _bd_pieces(A, th, d, r, c, lines, bpos, cuts, child, st, pk_seen, rec, work, head=None, label=None, annex_at=None,
               block=None):
    """One provision per section the file prints, in byte order: the "# " caption line above a next section's
    label belongs to it; "## " and plain capitals lines above it are division headings. annex_at: the line of a
    schedule headings after the last section: each opens an annex (to the next one, the last to the end of the extent).
    block(lines, k): the first line of a heading block above label line k (all of it one heading), or None."""
    pre = c["path"][0].split(":")[0]
    if pre not in ("sec", "art") and rec["unit"] in BD_UNITS:
        pre = "sec"                               # entries of a part file are sections
    head = head or _bd_caps
    starts = []
    for k, key in cuts:
        s0, up = k, k                         # headings above the label, blank lines between them included
        b0 = block(lines, k) if block else None
        if b0 is not None and bpos(b0) > r[0]:
            starts.append((b0, k, key, True))
            continue
        while up - 1 > 0 and bpos(up - 1) > r[0] and (not lines[up - 1].strip() or lines[up - 1].lstrip()
                                                      .startswith("#") or head(lines[up - 1])):
            up -= 1
            if lines[up].strip():
                s0 = up
        starts.append((s0, k, key, False))
    rr = trim(A, r[0], bpos(starts[0][0]))
    if rr and all(x.lstrip().startswith("#") for x in A[rr[0]:rr[1]].decode("utf-8", "replace").split("\n") if x.strip()) \
            and not _BD_PATH.fullmatch((c.get("path") or [""])[0]):
        child("heading", d, th, rr[0], rr[1], label_source="counted", ext={"role": "division_heading"})
        st["carried_headings"] += 1
    elif rr:
        _provision(child, d, A, th, rr, c, "provision", st, pk_seen, rec, work)
    notes = next((f for f in range(starts[-1][1] + 1, len(lines)) if BD_FOOTNOTE.match(lines[f])), None)
    if notes is not None and not all(BD_FOOTNOTE.match(x) or not x.strip() or x[:1] in " \t"
                                     for x in lines[notes:]):
        notes = None                            # footnote definitions closing the file: the file's, not the last section's
    if annex_at:
        notes = None
    for n, (s0, k, key, whole) in enumerate(starts):
        end = (bpos(starts[n + 1][0]) if n + 1 < len(starts) else bpos(notes) if notes is not None
               else bpos(annex_at[0]) if annex_at else r[1])
        j = k if whole else s0
        while j < k and (not lines[j].strip() or lines[j].lstrip().startswith("##") or head(lines[j])):
            j += 1
        hr = trim(A, bpos(s0), bpos(j)) if j > s0 else None
        if hr:
            child("heading", d, th, hr[0], hr[1], label_source="counted", ext={"role": "division_heading"})
            st["carried_headings"] += 1
        rr = trim(A, bpos(j), end)
        if rr:
            _provision(child, d, A, th, rr, dict(c, path=["%s:%d%s" % (pre, key[0], key[1])],
                                                 label_raw=label(key) if label else None),
                       "provision", st, pk_seen, rec, work)
    fr = trim(A, bpos(notes), r[1]) if notes is not None else None
    if fr:
        child("note", d, th, fr[0], fr[1], label_source="counted", ext={"role": "editorial"})
    for j, k in enumerate(annex_at or ()):
        ar = trim(A, bpos(k), bpos(annex_at[j + 1]) if j + 1 < len(annex_at) else r[1])
        if ar:
            child("annex", d, th, ar[0], ar[1], label_raw=lines[k].strip().lstrip("#").strip(), label_source="text")
            st["annex"] += 1


def _bd_echo(A, th, n, lines, bpos, i0, c, child):
    """A part heading printed again as a plain capitals line between the section's caption and its label
    (Treasure-Trove Act 1878 s.4: PROCEDURE ON FINDING TREASURE) is a heading inside the provision."""
    s0, e0 = n["segments"][0][1], n["segments"][0][2]
    for k in range(i0, len(lines)):
        a = bpos(k)
        if a >= e0:
            return
        t = lines[k].strip()
        if BD_LABEL.match(lines[k]):
            return
        if (a >= s0 and t and not t.startswith("#") and len(t) >= 6 and t.upper() == t
                and sum(ch.isalpha() for ch in t) >= 5 and not any(ch.isdigit() for ch in t)):
            hr = trim(A, a, bpos(k + 1))
            if hr and hr[0] > s0:
                child("heading", n, th, hr[0], hr[1], label_source="counted", ext={"role": "division_heading"})
            return


# A whole regulation held as one text file (IS stjornartidindi texti.md: "1. gr. Gildissvið." ... "n. gr. ..." as
# plain lines, chapter lines "II. KAFLI" / "## III. kafli." above an article): one provision per printed article
# (common.md_split, as the single-file emitter since F1), chapter lines as division headings (V6 at 65d98ff6:
# a whole regulation held in one provision, serious).
WHOLE_TEXT_UNITS = ("n:is",)


def _whole_text(lines, i0, c):
    """The engine's one unlabelled chunk of a whole-text file re-cut at its printed article count, or None."""
    path = c.get("path") or []
    if (len(path) != 1 or NUMBERED.match(path[0]) or _kind(path) != "provision" or c.get("label_raw")
            or any(c.get(x) for x in ("context", "contents", "form", "reserved", "join"))):
        return None
    run = md_split.whole(lines, i0, ANNEX_WORD.match, plain=True)
    if not run or sum(1 for x in run if NUMBERED.match(x["path"][0])) < 2:
        return None
    out = [dict(path=x["path"], label_raw=x["label_raw"], context=list(x["context"]), line_start=x["a"] + 1,
                line_end=x["b"], file=c["file"]) for x in run]
    md = [tuple(x["context"]) for x in out]
    ctx = []
    for k, x in enumerate(out):
        head = _chapter_above(lines, x["line_start"] - 1, out[k - 1]["line_start"] if k else i0)
        if md[k] and (k == 0 or md[k] != md[k - 1]):
            ctx = list(md[k])                         # a division md_split read itself
        elif head is not None and NUMBERED.match(x["path"][0]):
            ctx = ["h0@%d" % head]                    # "IV. KAFLI Ýmis ákvæði." above the article: its division
            if k:
                out[k - 1]["line_end"] = min(out[k - 1]["line_end"], head)
        x["context"] = list(ctx)
    return [x for x in out if any(ln.strip() for ln in lines[x["line_start"] - 1:x["line_end"]])]


IS_ART_HEAD = re.compile(r"^#{1,6}\s*\d{1,3}\.\s*gr\.")
IS_CHAPTER = re.compile(r"^(?:#{1,6}\s*)?[IVXLC]{1,7}\.\s*(?:KAFLI|[Kk]afli|HLUTI|[Hh]luti)(?:\s*$|[.:]|\s+[A-ZÁÉÍÓÚÝÞÆÖ\[…]|"
                        r"(?=[A-ZÁÉÍÓÚÝÞÆÖ][a-záéíóúýþæö]))")   # "## I. KAFLIBreyting ..." (no space, V8 at 5beac4d8)
# (a chapter heading, not a reference to one: "IV. kafli laganna, Ferðamálasjóður, fellur brott." is an instruction)
IS_CHAPTER_REF = re.compile(r"\b(?:laganna|reglugerðarinnar|reglugerðar|brott|orðast|svohljóðandi)\b")
IS_BARE_CHAPTER = re.compile(r"^(?:#{1,6}\s*)?[IVXLC]{1,7}\.\s*(?:KAFLI|[Kk]afli)\.?\s*$")

# IS: the transitional provisions printed after an act's last article in that article's file ("## Ákvæði til
# bráðabirgða." then "I.", "II.", ... each over its text): a division of their own (heading + one provision per
# numbered item), not text of the last article (V8 at 5beac4d8: the transitional heading inside the last article, serious).
IS_TRANS = re.compile(r"^(?:#{1,6}\s*)?\[?\s*(?:Ákvæði|ÁKVÆÐI)\s+til\s+(?:bráðabirgða|BRÁÐABIRGÐA)\.?\s*(?:…\s*)?\]?\s*$")
IS_ROMAN_ITEM = re.compile(r"^\[?\s*([IVXLC]{1,7})\.\s*\]?\s*$")


# IS: an annex printed in an article's file after the article's text ("## Fylgiskjal.", "[Viðauki I við lög um vörugjald.]",
# "VIÐAUKI (sjá PDF-skjal)"): an annex node from that line (the next such line opens the next annex), not text of the
# article (F15: 767 IS article files).
IS_ANNEX_HEAD = re.compile(r"^(?:#{1,6}\s*)?\[?\s*(?:Fylgiskjal|FYLGISKJAL|Fylgiskjöl|FYLGISKJÖL|Viðauki|VIÐAUKI|Viðaukar|VIÐAUKAR)"
                           r"(?:\s+[IVXLC0-9]{1,6}[.:]?|\s*[.:])?(?:\s.{0,80})?$")
_IS_ANNEX_NOT = re.compile(r"(?::|svohljóðandi|orða[sð]t svo|orðist svo|fell(?:ur|a) brott|breytist)\s*\]?$")


def _is_annex_lines(A):
    """Byte offsets of the annex heading lines of an IS article file (see IS_ANNEX_HEAD), or None."""
    L, pos = [], 0
    for ln in A.split(b"\n"):
        L.append((pos, ln.decode("utf-8", "replace").strip()))
        pos += len(ln) + 1
    nb = [x for x in L if x[1]]
    out = []
    for j in range(2, len(nb)):
        t = nb[j][1]
        if (len(t) <= 100 and IS_ANNEX_HEAD.match(t) and not _IS_ANNEX_NOT.search(t)
                and not _OPERAND_END.search(nb[j - 1][1])):
            if not out and any(IS_TRANS.match(x[1]) for x in nb[j:]):
                continue                              # transitional provisions after it: not the act's annex
            out.append(nb[j][0])
    return out or None


def _carve_annexes(nodes, A, th, d, child, cuts) -> int:
    """Shrink the nodes of file d to end before cuts[0] and make one annex per cut, to the next (the last to the end)."""
    by = {n["node_key"]: n for n in nodes}

    def inside(n):
        while n.get("parent_key") and n["parent_key"] != d["node_key"]:
            n = by[n["parent_key"]]
        return n.get("parent_key") == d["node_key"]
    sub = [n for n in nodes if inside(n)]
    cut, end = cuts[0], len(A.rstrip())
    if any(sg[0] == th and sg[1] >= cut and sg[2] > sg[1] for n in sub for sg in n["segments"]):
        return 0
    shrink = []
    for n in sub:
        for sg in n["segments"]:
            if sg[0] == th and sg[2] > cut:
                r = trim(A, sg[1], cut)
                if not r:
                    return 0
                shrink.append((sg, r[1]))
    for sg, e in shrink:
        sg[2] = e
    made = 0
    for j, a in enumerate(cuts):
        r = trim(A, a, cuts[j + 1] if j + 1 < len(cuts) else end)
        if r:
            lab = A[r[0]:A.find(b"\n", r[0], r[1]) if A.find(b"\n", r[0], r[1]) >= 0 else r[1]].decode("utf-8", "replace")
            child("annex", d, th, r[0], r[1], label_raw=lab.strip().lstrip("#").strip()[:100], label_source="text")
            made += 1
    return made


def _is_transitional(nodes, A, th, d, child, st, pk_seen, rec, work, f, stop=None) -> int:
    """Carve the transitional provisions out of file d (see IS_TRANS). Returns the nodes made (0 when the file
    has no such heading after its first line, or a node starts after it)."""
    L, pos = [], 0
    for ln in A.split(b"\n"):
        L.append((pos, pos + len(ln), ln.decode("utf-8", "replace").strip()))
        pos += len(ln) + 1
    nb = [k for k, x in enumerate(L) if x[2]]
    if stop is not None:
        nb = [k for k in nb if L[k][0] < stop]
    t = next((k for k in nb[1:] if IS_TRANS.match(L[k][2])), None)
    if t is None or nb.index(t) < 2 or L[nb[nb.index(t) - 1]][2].endswith((":", "svohljóðandi", "svohljóðandi:")):
        return 0                                      # no text of the article before it, or an amending operand
    cut, end = L[t][0], len(A[:stop].rstrip()) if stop is not None else len(A.rstrip())
    by = {n["node_key"]: n for n in nodes}

    def inside(n):
        while n.get("parent_key") and n["parent_key"] != d["node_key"]:
            n = by[n["parent_key"]]
        return n.get("parent_key") == d["node_key"]
    sub = [n for n in nodes if inside(n)]
    if not sub or any(sg[0] == th and sg[1] >= cut and sg[2] > sg[1] for n in sub for sg in n["segments"]):
        return 0
    cuts = []
    for n in sub:
        for sg in n["segments"]:
            if sg[0] == th and sg[2] > cut:
                r = trim(A, sg[1], cut)
                if not r:
                    return 0
                cuts.append((sg, r[1]))
    if not cuts:
        return 0
    for sg, e in cuts:
        sg[2] = e
    dv = child("division", d, th, cut, cut, ext={"step": "transitional"}, label_source="counted")
    st["division"] += 1
    hr = trim(A, L[t][0], L[t][1])
    child("heading", dv, th, hr[0], hr[1], label_source="counted", ext={"role": "division_heading"})
    items = [k for k in nb if k > t and IS_ROMAN_ITEM.match(L[k][2])]
    starts = ([L[t][1]] if not items or trim(A, L[t][1], L[items[0]][0]) else []) + [L[k][0] for k in items]
    labels = ([None] if len(starts) > len(items) else []) + [IS_ROMAN_ITEM.match(L[k][2])[1] for k in items]
    made = 2
    for j, a in enumerate(starts):
        r = trim(A, a, starts[j + 1] if j + 1 < len(starts) else end)
        if not r:
            continue
        lab = labels[j]
        _provision(child, dv, A, th, r, dict(path=["trans:" + (lab or "0")], label_raw=lab + "." if lab else None,
                                             file=f), "provision", st, pk_seen, rec, work)
        made += 1
    return made


# IS: the publisher's intro file inngangur.md: "# Inngangur", the act's title ("# Lög um ..., nr. 88/2009", and in the
# gazette text the printed title again), the publication line ("Stjórnartíðindi A, nr. 66/2005, 20. maí 2005",
# "2009 nr. 88 18. ágúst"), status and history notes ("**Felld úr gildi ...**", "Tóku gildi ...", "L. 84/2011 ..."),
# the enacting words ("FORSETI ÍSLANDS gjörir kunnugt: ..."), and in some decrees and regulations the articles
# themselves ("1. gr. Forsætisráðuneyti."). Title = heading (role title), publication = note (publication), status and
# history = editorial notes, enacting words = preamble, articles = one provision each (V8 at 5beac4d8: the printed
# title and publication line inside the inngangur preamble, 54 serious; articles 1-15 in the preamble).
IS_INTRO_LABEL = re.compile(r"^#{1,6}\s*Inngangur\s*$")
IS_PUBLICATION = re.compile(r"^(?:Stjórnartíðindi\s+[ABC]\b|\d{4}\s+nr\.\s+\d+[a-z]?\s+\d{1,2}\.\s+\S+|[ABC]\s*deild\s*[-–—]\s*Útgáfud)")
IS_HISTORY = re.compile(r"^(?:\*\*|Ferill málsins|Tók(?:u)? gildi|Breytt með|L\.\s*\d|Rg\.\s*\d|Augl\.\s*\d|"
                        r"Felld(?:ur|ar)? úr gildi|Ef í lögum þessum er|Ef í reglugerð þessari er)")
IS_TITLE_WORD = re.compile(r"^(?:Lög|Reglugerð|Reglugerðir|Auglýsing|Forsetaúrskurður|Forsetabréf|Gjaldskrá|Samþykkt|Reglur|"
                           r"Tilskipun|Konungsúrskurður|Úrskurður|Ákvörðun|Siðareglur|Starfsreglur|Samningur|"
                           r"Bráðabirgðalög|Fjárlög|Fjáraukalög|Þingsályktun|Skipulagsskrá|Erindisbréf)\b")
IS_ARTICLE_LINE = re.compile(r"^(?:#{1,6}\s*)?\[?\d{1,3}\.\s*gr\.(?!,| laganna| reglugerðar| samnings)")
IS_MD_ART = re.compile(r"^#{1,6}\s*\[?\s*(\d{1,3})\.\s*gr\.(?:\s*([A-Za-z])\.(?=\s|$|\]))?\]?\s*(?:$|…|[A-ZÁÉÍÓÚÝÞÆÖ\[(„\"])")


def _is_chunker(lines, k0, f):
    """IS whole text from line k0: one chunk per article line ("# 1. gr.", "[2. gr. Caption.", "3. gr. Caption."), keys
    rising (a gap of at most 10 or a letter), at least two; chapter lines right above an article open its division
    (context h0@line); text before the first article is a preamble chunk. None when the article lines do not rise."""
    arts = []
    for k in range(k0, len(lines)):
        t = lines[k].strip()
        x = IS_MD_ART.match(t) or IS_BRACKET_ART.match(t) or IS_PLAIN_ART.match(t)
        if not x or _operand_at(lines, k):
            continue
        key = (int(x[1]), x[2] if x.re is not IS_PLAIN_ART and x.lastindex and x.lastindex >= 2 and x[2] else "")
        if arts and ((key[0], key[1].upper()) <= (arts[-1][1][0], arts[-1][1][1].upper())
                     or key[0] > arts[-1][1][0] + 10):
            return None
        arts.append((k, key))
    if len(arts) < 2:
        return None
    out, ctx = [], []
    if any(lines[j].strip() for j in range(k0, arts[0][0])):
        out.append(dict(path=["pre"], label_raw=None, context=[], line_start=k0 + 1, line_end=arts[0][0], file=f))
    for n, (k, key) in enumerate(arts):
        lo = arts[n - 1][0] + 1 if n else k0
        head = _chapter_above(lines, k, lo)
        if head is not None:
            ctx = ["h0@%d" % head]
            if out:
                out[-1]["line_end"] = min(out[-1]["line_end"], head)
        end = arts[n + 1][0] if n + 1 < len(arts) else len(lines)
        out.append(dict(path=["art:%d%s" % key], label_raw=_is_label(key), context=list(ctx), line_start=k + 1,
                        line_end=end, file=f))
    return [x for x in out if any(ln.strip() for ln in lines[x["line_start"] - 1:x["line_end"]])]


IS_ENACTING = re.compile(r"^(?:FORSETI ÍSLANDS|Forseti Íslands|HANDHAFAR VALDS FORSETA|Handhafar valds forseta|"
                         r"gjör[ia] kunnugt|forsætisráðherra, forseti Alþingis|Samkvæmt tillögu)")
IS_ENACTING_LINE = re.compile(r"^(?:FORSETI ÍSLANDS|Forseti Íslands|HANDHAFAR VALDS FORSETA ÍSLANDS[^.]{0,80}|"
                              r"gjör[ia] kunnugt\s*:?)$")   # the enacting words' own lines (a decree with no title)
IS_NUMBER_LINE = re.compile(r"^\d{1,4}/\d{4}\.?$")                   # "263/1986": the gazette number


def _is_intro(A, lines, bpos, i, cur, d, th, child, st, c, texti=False):
    """Nodes for the intro file's head (see IS_INTRO_LABEL) up to its first article or chapter line when the file goes
    on to print at least two articles (then also returns their chunks), else to its end. Returns (cur, i, chunks).
    texti (a whole text, texti.md): only the head lines (label, title, publication, number, history, enacting words)
    are read; the text from the first other line on stays with the file's chunk unless it prints two or more
    articles; the text between the head and the first article is preamble."""
    nb = [k for k in range(i, len(lines)) if lines[k].strip()]
    body, run = None, None
    for k in nb:
        t = lines[k].strip()
        if IS_ARTICLE_LINE.match(t) or (_is_chapter(t) and len(t) <= 120):
            if sum(1 for j in nb if j >= k and IS_ARTICLE_LINE.match(lines[j].strip())) >= 2:
                run = (_is_chunker(lines, k, c.get("file"))
                       or _whole_text(lines, k, dict(c, path=["text"], label_raw=None)))
                if run:
                    body = k
            break
    groups, title_seen, head_zone, cap, stop = [], False, True, 0, None
    for k in (k for k in nb if body is None or k < body):
        t = lines[k].strip()
        if cap and len(t) <= 100 and not _is_chapter(t) and not t.startswith("#") and groups:
            cap -= 1                                  # a caption line under a chapter line
            groups[-1][2] = k + 1
            continue
        cap = 0
        if _is_chapter(t) and len(t) <= 120 and not texti:   # "I. KAFLI" (its articles are in the article files)
            groups.append([("heading", "division_heading"), k, k + 1])
            cap = 0 if len(t.split()) > 2 else 2
            continue
        if IS_INTRO_LABEL.match(t):
            g = ("note", "editorial")
        elif t.startswith("#") and head_zone and len(t) <= 600 and not (texti and IS_ARTICLE_LINE.match(t)):
            g, title_seen = ("heading", "title"), True
        elif IS_PUBLICATION.match(t) and len(t) <= 200:
            g = ("note", "publication")
        elif texti and head_zone and IS_NUMBER_LINE.match(t):
            g = ("note", "publication")
        elif IS_HISTORY.match(t):
            g = ("note", "editorial")
        elif head_zone and IS_TITLE_WORD.match(t) and len(t) <= 600 and not t.endswith(":"):
            g, title_seen = ("heading", "title"), True
        elif texti and (IS_ENACTING_LINE.match(t) or (title_seen and IS_ENACTING.match(t))):
            g = ("preamble", None)
        elif not texti and title_seen and len(t) <= 100 and len(t.split()) >= 2 and _mn_caps(t):
            g = ("heading", "division_heading")       # "INNGANGUR OG GILDISSVIÐ" over the text that follows
        elif texti and body is None:
            stop = k                                  # the text itself: stays with the file's chunk
            break
        else:
            g, head_zone = ("preamble", None), False
        if groups and groups[-1][0] == g and g[0] != "heading":
            groups[-1][2] = k + 1
        else:
            groups.append([g, k, k + 1])
    if not title_seen and not run and not (texti and groups and all(g == ("preamble", None) for g, _, _ in groups)):
        return cur, i, None
    for (kind, role), k0, k1 in groups:
        r = trim(A, max(cur, bpos(k0)), bpos(k1))
        if not r:
            continue
        child(kind, d, th, r[0], r[1], label_source="counted", **({"ext": {"role": role}} if role else {}))
        if kind == "preamble":
            st["preamble"] += 1
        elif role == "title":
            st["heading_files"] += 1
        cur = r[1]
    if stop is not None:
        return cur, stop, None
    return cur, (body if body is not None else len(lines)), run


def _is_chapter(t: str) -> bool:
    return bool(IS_CHAPTER.match(t)) and not IS_CHAPTER_REF.search(t)


def _chapter_above(lines, a, lo):
    """The line of a chapter heading ("II. KAFLI", "## III. kafli. Gildissvið", with at most two short caption
    lines under it) right above line a and below line lo, or None."""
    j, block = a - 1, []
    while j >= lo and len(block) < 3:
        t = lines[j].strip()
        if not t:
            j -= 1
            continue
        if len(t) > 120:
            return None
        block.insert(0, j)
        if _is_chapter(t):
            return j
        j -= 1
    return None


def _carried_class(t: str) -> str:
    """Class of a line above a file's own "# " label line: a markdown heading line is a division
    heading unless its text continues the previous provision (starts with "(", a digit or lower case,
    or ends with a comma or semicolon); a line without "#" is an editorial note."""
    if not t.startswith("#"):
        return "editorial"
    x = t.lstrip("#").strip()
    if not x or x[0] in "([" or x[0].isdigit() or (x[0].isalpha() and x[0].islower()) or x.endswith((",", ";")):
        return "carried"
    return "heading"


def _provision(child, par, A, th, r, c, kind, st, pk_seen, rec, work):
    if kind == "provision":
        lab, addr = printed_article(A, r, c.get("label_raw"), c["path"])
        c = dict(c, label_raw=lab, path=addr)
    n = child(kind, par, th, r[0], r[1], ext={"path": c["path"], "source_path": c["file"]})
    st[{"provision": "provisions"}.get(kind, kind)] += 1
    lab = c.get("label_raw")
    if lab and lab.encode("utf-8") in A[r[0]:r[1]]:
        n["label_raw"], n["label_source"] = lab, "text"
    else:
        n["label_source"] = "counted"
    if kind != "provision":
        return n
    enclosed = (len(c['path']) >= 2 and c['path'][-1].startswith('art:')
                and c['path'][-2].startswith('q') and c['path'][-2][1:].isdecimal())
    hd = c.get('_lead') or heading.heading_span(A, r[0], r[1], n.get("label_raw"),
                                                 caption=c.get("_caption"), enclosed=enclosed)
    if not hd:
        hd = heading.numbered_section(A, *r, n.get("label_raw"), rec["unit"], c)
    # A register row directly below the article label is content, not a title.
    if (hd and rec["unit"] == "n:ro" and (lab or "").startswith("Articolul ")
            and re.match(rb"(?:S\.C\.|SC(?: |$)|SM-(?: *[A-Z]+[0-9]+|$))", A[hd[0]:hd[1]])):
        hd = None
    if hd:
        child("heading", n, th, hd[0], hd[1], label_source="counted", ext={"role": "provision_heading"})
    elif rec["unit"] in FIELD_LINES:
        st["carried_headings"] += _field_lines(A, th, n, r, child, FIELD_LINES[rec["unit"]])
    body = A[r[0]:r[1]].decode("utf-8")
    first = next((ln for ln in body.splitlines() if ln.strip()), "")
    st["path_labels"] += bool(c["path"] and ":" in c["path"][0])
    st["blind_labels"] += blind_label(first)
    b2 = body.strip()
    if lab and lab in b2:
        b2 = b2.split(lab, 1)[1]
    b2 = re.sub(r"^#+\s*\S*\s*", "", b2.strip()) if b2.startswith("#") else b2
    b2 = re.sub(r"\s*<[^>]*>\s*$", "", b2.replace("\n", " ")).strip()   # trailing "<AR ...>" source note
    if len(b2) < 80 and REPEALED.match(b2):
        n["state_printed"] = "repealed_marker"
        st["repealed"] += 1
    base = sha((work + "|" + "/".join(c["path"])).encode())[:20]
    first_n = pk_seen.setdefault(base, n)
    n["ext"]["provision_candidate"] = candidate(rec["unit"], base)
    if first_n is not n:
        for x in (first_n, n):
            x["ext"]["identity_pending"] = "address_collision"
    return n


_PT_DIV_STEP = re.compile(r"(?:chap|cap|sec|subsec|tit|part|liv|div|subdiv):[0-9ivxlcdm]+(?:-[a-z])?", re.I)


def _pt_heading_lines(ls):
    """Only division lines and their short captions: no sentence, paragraph number, list item or quotation."""
    ts = [t.strip().lstrip("#").strip() for t in ls if t.strip()]
    return bool(ts) and all(
        _DIV_PRINTED.match(t) or (len(t) <= 150 and not t.endswith((".", ";", ":", ","))
                                  and not re.match(r"[\d\[«\"(a-z]", t)) for t in ts)


def _pt_division_chunks(chunks, lines):
    """Portugal (FX7, TRIAGE2 b74413bd: decreto-regulamentar/1977/7): the splitter emits a chapter or section
    heading ("CAPÍTULO II", caption, "SECÇÃO I", ...) as its own chunk (path [chap:ii]) right before the
    article that opens that division (context [..., chap:ii]); held as a provision labelled "CAPÍTULO II" it
    leaves the division it opens unlabelled. Drop such a chunk when the next chunk of the same file follows
    it without a gap and opens that division (the step is in its context and not in the previous chunk's):
    its lines then become the new division's heading (the division gap rule). The chunk must hold only the
    division line(s) and their captions."""
    out = []
    for k, c in enumerate(chunks):
        path = c.get("path") or []
        nxt = chunks[k + 1] if k + 1 < len(chunks) else None
        prev = out[-1] if out else None
        if (len(path) == 1 and _PT_DIV_STEP.fullmatch(path[0]) and nxt and nxt.get("file") == c.get("file")
                and nxt["line_start"] == c["line_end"] + 1 and path[0] in (nxt.get("context") or [])
                and path[0] not in ((prev or {}).get("context") or [])
                and not any(c.get(x) for x in ("join", "form", "contents", "reserved", "context"))
                and _DIV_PRINTED.match(c.get("label_raw") or "") is not None
                and _pt_heading_lines(lines[c["line_start"] - 1:c["line_end"]])):
            continue
        out.append(c)
    return out


def _file_nodes(A, th, d, chunks, child, st, pk_seen, rec, work, members=None):
    lines, seps = split_lines(A.decode("utf-8"))
    off = line_offsets(lines, seps)
    bpos = lambda i: len(A) if i >= len(lines) else min(off[i], len(A))
    _, body0 = read_frontmatter(lines)
    cur, relabel = 0, False
    if body0:
        r = trim(A, 0, bpos(body0))
        if r:
            child("note", d, th, r[0], r[1], ext={"role": "front_matter", "editorial_by": "publisher"},
                  label_source="counted")
            st["front_matter"] += 1
            cur = r[1]
    i = body0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if rec["unit"] in WHOLE_TEXT_UNITS:
        ka = next((k for k in range(i, len(lines)) if IS_ART_HEAD.match(lines[k].strip())), len(lines))
        nbl = [ln.strip() for ln in lines[i:ka] if ln.strip()]
        if len(nbl) >= 2 and all(IS_CHAPTER.match(t) and len(t) <= 200 for t in nbl):
            # IS: the publisher's outline of the act's chapter headings printed in a file (gr-052.md of reglugerð
            # 903/2024, above "### 52. gr."): an arrangement note, not text of a provision labelled "I." (F15)
            r = trim(A, max(cur, bpos(i)), bpos(ka))
            if r:
                child("note", d, th, r[0], r[1], label_source="counted", ext={"role": "arrangement"})
                cur = r[1]
            if ka >= len(lines) or not trim(A, bpos(ka), len(A)):
                return
            i, relabel = ka, True
    if (rec["unit"] in WHOLE_TEXT_UNITS and len(chunks) == 1 and _kind(chunks[0]["path"]) == "preamble"
            and os.path.basename(chunks[0].get("file") or "") == "inngangur.md"):
        cur, i0, run = _is_intro(A, lines, bpos, i, cur, d, th, child, st, chunks[0])
        if i0 != i or run:
            if not run:
                return
            i, chunks = i0, run
    elif (rec["unit"] in WHOLE_TEXT_UNITS and len(chunks) == 1 and _kind(chunks[0]["path"]) == "provision"
            and os.path.basename(chunks[0].get("file") or "") == "texti.md" and not chunks[0].get("label_raw")
            and not any(chunks[0].get(x) for x in ("context", "contents", "form", "reserved", "join"))):
        cur, i0, run = _is_intro(A, lines, bpos, i, cur, d, th, child, st, chunks[0], texti=True)
        if i0 != i or run:
            if i0 >= len(lines):
                return
            i = i0
            if run:
                chunks = run
    if i < len(lines) and lines[i].startswith("##"):          # lines that close the previous provision
        j0 = next((k for k in range(i + 1, min(len(lines), i + 8)) if lines[k].startswith("# ")), None)
        if j0 is None and rec["unit"] in WHOLE_TEXT_UNITS and _is_chapter(lines[i]):
            # IS: "## I. KAFLI" above "### 1. gr.": the chapter line is a division heading, the article starts below
            j0 = next((k for k in range(i + 1, min(len(lines), i + 8)) if IS_ART_HEAD.match(lines[k])), None)
            if j0 is not None:
                relabel = True
        if j0 is None and rec["unit"] in BD_UNITS:   # division headings straight above the section's text
            j0 = next((k for k in range(i + 1, min(len(lines), i + 8))
                       if lines[k].strip() and not lines[k].startswith("##")), None)
            if j0 is None or not BD_LABEL.match(lines[j0]):
                j0 = None
        if j0 is not None:
            groups = []                                       # one group per run of lines of one class
            for k in range(i, j0):
                t = lines[k].strip()
                if not t:
                    continue
                g = _carried_class(t)
                # Keep a wrapped title together, but not two labelled levels.
                if groups and groups[-1][0] == g and not (g == "heading" and embedded.division_marker(t)):
                    groups[-1][2] = k + 1
                else:
                    groups.append([g, k, k + 1])
            for g, k0, k1 in groups:
                r = trim(A, max(cur, bpos(k0)), bpos(k1))
                if not r:
                    continue
                if g == "heading":                            # a division heading line ("# Part 2", "## Chapter I")
                    child("heading", d, th, r[0], r[1], label_source="counted", ext={"role": "division_heading"})
                    st["carried_headings"] += 1
                else:
                    child("note", d, th, r[0], r[1], label_source="counted",
                          ext={"role": "carried_to_previous" if g == "carried" else "editorial"})
                    st["carried"] += 1
                cur = r[1]
            i = j0
    if (rec["unit"] in MN_UNITS and len(chunks) == 1 and os.path.basename(chunks[0].get("file") or "") in ("ehlel.md", "text.md")
            and not any(chunks[0].get(x) for x in ("context", "contents", "form", "reserved", "join"))):
        cur, i0, run = _mn_head(A, lines, bpos, i, cur, d, th, child, st, chunks[0].get("file"))
        if i0 != i:
            if i0 >= len(lines):
                return
            i = i0
            if run:
                chunks = run
    elif rec["unit"] in MN_UNITS:
        cur, i = _mn_lead(A, lines, bpos, i, cur, d, th, child, st)
    if not chunks:                                            # a heading stored as a file
        r = trim(A, cur, len(A))
        if r:
            child("heading", d, th, r[0], r[1], label_source="counted")
            st["heading_files"] += 1
        return
    if rec["unit"] in WHOLE_TEXT_UNITS and len(chunks) == 1:
        chunks = _whole_text(lines, i, chunks[0]) or chunks
    split = len(chunks) > 1 or "context" in chunks[0]
    if not split:
        c = chunks[0]
        if relabel and c.get("label_raw") and not re.match(r"\d", c["label_raw"]):
            m = re.search(r"(\d{1,3}\.)\s*gr\.", lines[i]) if i < len(lines) else None
            c = dict(c, label_raw=m.group(1) if m else None)   # the article's number ("### 1. gr."), not the chapter's
        r = trim(A, max(cur, bpos(i)), len(A))
        if r:
            if c.get("path") == ["reprint-notes"]:
                child("note", d, th, *r, label_source="counted", ext={"role": "editorial"})
                return
            if (rec["unit"] in BD_UNITS and _kind(c["path"]) == "provision"
                    and not any(c.get(x) for x in ("context", "contents", "form", "reserved", "join"))):
                cuts = _bd_next_sections(lines, i, c)
                if cuts:
                    _bd_pieces(A, th, d, r, c, lines, bpos, cuts, child, st, pk_seen, rec, work)
                    return
            if (rec["unit"] in MN_UNITS and _kind(c["path"]) == "provision"
                    and not any(c.get(x) for x in ("context", "contents", "form", "reserved", "join"))):
                cuts = _mn_next_articles(lines, i, c.get("file"))
                if cuts:
                    _bd_pieces(A, th, d, r, c, lines, bpos, cuts, child, st, pk_seen, rec, work, head=_mn_chapter,
                               block=_mn_block)
                    return
            if (rec["unit"] in IL_UNITS and _kind(c["path"]) == "provision"
                    and not any(c.get(x) for x in ("context", "contents", "form", "reserved", "join"))):
                cuts, sched = _il_next_sections(lines, i, c.get("file"))
                if cuts:
                    _bd_pieces(A, th, d, r, c, lines, bpos, cuts, child, st, pk_seen, rec, work, head=_il_head,
                               label=lambda key: "%d%s." % key, annex_at=sched)
                    return
            if (rec["unit"] in WHOLE_TEXT_UNITS and _kind(c["path"]) == "provision"
                    and not any(c.get(x) for x in ("context", "contents", "form", "reserved", "join"))):
                cuts = _is_next_articles(lines, i, c)
                if cuts:
                    _bd_pieces(A, th, d, r, c, lines, bpos, cuts, child, st, pk_seen, rec, work, head=_is_chapter,
                               label=_is_label)   # printed "43. gr.", labelled "43." as the files
                    return
            pieces = None
            if c.get("path") == ["text"]:                 # whole text: its own arrangement of sections
                pieces = arrangement.split(A, r[0], r[1], c, embedded._lines, embedded._piece, embedded._seq,
                                           embedded._annex)
                if pieces and not embedded._covers(A, r[0], r[1], pieces):
                    pieces = None
            kind = _kind_of(c, rec["unit"])
            if pieces:
                pieces = embedded.partition_members(A, *r, kind, c, pieces, unit=rec["unit"])
            else:
                pieces = embedded.split_file(A, *r, kind, dict(c, _members=members), unit=rec["unit"])
            if pieces is None:
                n = _provision(child, d, A, th, r, c, _kind_of(c, rec["unit"]), st, pk_seen, rec, work)
                if rec["unit"] in BD_UNITS and n["kind"] == "provision":
                    _bd_echo(A, th, n, lines, bpos, i, c, child)
            else:
                _embedded(child, d, A, th, pieces, c, st, pk_seen, rec, work)
        return
    if i < len(lines) and lines[i].lstrip().startswith("#") and i < chunks[0]["line_start"] - 1:
        r = trim(A, max(cur, bpos(i)), bpos(i + 1))
        if r:
            child("heading", d, th, r[0], r[1], label_source="counted")
            cur = r[1]
    if rec['unit'] == 'n:pt' and len(chunks) >= 3:
        chunks = embedded.pt_merge_operands(chunks, lines)
    if rec['unit'] == 'n:pt' and len(chunks) >= 2:
        chunks = _pt_division_chunks(chunks, lines)
    if rec['unit'] == 'n:pt' and len(chunks) >= 2:
        article, sig = chunks[-2:]
        if (_kind(sig['path']) == 'signature' and len(article['path']) == 1
                and re.fullmatch(r'art:[1-9]\d*', article['path'][0])
                and article['file'].rsplit('/', 1)[-1] == 'texto.md'
                and article['line_end'] == sig['line_start']-1
                and not any(c.get(k) for c in (article, sig)
                            for k in ('context', 'contents', 'form', 'reserved', 'join'))):
            first, stop = article['line_start']-1, article['line_end']
            cut = embedded.approval_start(A, bpos(first), bpos(stop))
            if cut is not None:
                idx = next((j for j in range(first+1, stop) if bpos(j) == cut), None)
                if idx is not None:
                    chunks = [*chunks[:-2], dict(article, line_end=idx), dict(sig, line_start=idx+1)]
    if rec['unit'] == 'n:tr' and len(chunks) >= 2:
        chunks = embedded.serial_titles(A, chunks, lines, bpos)
    if rec["unit"] == "n:pt" and not cur and len(chunks) >= 3:
        attached = embedded.indexed_regulation(A, chunks, lines, bpos)
        if attached:
            pre = chunks[0]
            prefix, ann, cur, chunks = attached
            _embedded(child, d, A, th, prefix, pre, st, pk_seen, rec, work)
            d = child("annex", d, th, ann, len(A), label_raw="ANEXO", label_source="text")
            st["annex"] += 1
            child("heading", d, th, ann, cur, label_source="counted", ext={"role": "division_heading"})
    stack = []
    for k, c in enumerate(chunks):
        a = max(bpos(c["line_start"] - 1), cur)
        nxa = bpos(chunks[k + 1]["line_start"] - 1) if k + 1 < len(chunks) else len(A)
        e = len(A) if k + 1 == len(chunks) else max(min(bpos(c["line_end"]), nxa), a)
        ctx = list(c.get("context") or [])
        keep = 0
        while keep < len(stack) and keep < len(ctx) and stack[keep][0] == ctx[keep]:
            keep += 1
        del stack[keep:]
        gap = trim(A, cur, a)
        if len(ctx) > keep:
            for j, step in enumerate(ctx[keep:]):
                par = stack[-1][1] if stack else d
                at = gap[0] if gap else a
                dv = child("division", par, th, at, at, ext={"step": step}, label_source="counted")
                st["division"] += 1
                stack.append((step, dv))
                title = c.get("_titles", {}).get(step)
                if title:
                    child("heading", dv, th, *title, label_source="counted", ext={"role": "division_heading"})
                elif gap and j == len(ctx) - keep - 1:
                    for gk, gr, glab, gnum in split_gap(A, gap):
                        if gk != "provision":
                            child(gk, dv, th, gr[0], gr[1], label_source="counted")
                        else:
                            gc = dict(path=ctx + ["art:" + gnum], label_raw=glab, file=c["file"], context=ctx)
                            gn = _provision(child, dv, A, th, gr, gc, "provision", st, pk_seen, rec, work)
                            gn["ext"]["path_source"] = "division_gap"
            gap = None
        elif gap:
            a = gap[0]
        par = stack[-1][1] if stack else d
        r = trim(A, a, e)
        if not r:
            continue
        kd = _kind_of(c, rec["unit"])
        last = k + 1 == len(chunks)
        if c.get('_division'):
            at, label = c['_division']
            pieces = [dict(kind='provision', s=r[0], e=at, orig=True),
                      dict(kind='heading', s=at, e=r[1], role='division_heading', printed_division=label)]
        elif kd in ("preamble", "signature"):
            pieces = embedded.split_file(A, *r, kd, c, last=last, unit=rec["unit"])
        else:
            pieces = embedded.execution(A, *r, c) if kd == "provision" else None
            next_annex = next_article = None
            if rec['unit'] == 'n:pt' and not last:
                following = chunks[k+1]
                if (following.get('path') == ['ann:i'] and following.get('file') == c['file']
                        and not any(following.get(key) for key in ('contents', 'form', 'reserved', 'join'))):
                    next_annex = nxa
                elif following['file'] == c['file'] and c['line_end']+1 == following['line_start']:
                    next_article = following
            pieces = embedded.partition_members(A, *r, kd, c, pieces, last=last,
                                                unit=rec["unit"], next_annex=next_annex,
                                                next_article=next_article)
        if pieces is None:
            _provision(child, par, A, th, r, c, kd, st, pk_seen, rec, work)
        else:                                     # a preamble or closing chunk holding other matter
            _embedded(child, par, A, th, pieces, c, st, pk_seen, rec, work)
        cur = r[1]
    tail = trim(A, cur, len(A))
    if tail:
        child("furniture", d, th, tail[0], tail[1], label_source="counted")
        st["furniture"] += 1


def _embedded(child, par, A, th, pieces, c, st, pk_seen, rec, work):
    """Nodes for the pieces of one file extent (embedded.split_file): the chunk's own piece keeps
    its address; a provision found in the text gets the path the rule gave it."""
    for p in pieces:
        k = p["kind"]
        if p.get("orig"):
            orig = dict(c, label_raw=p["label"], _caption=p.get("caption")) if p.get("label") else c
            _provision(child, par, A, th, (p["s"], p["e"]), orig, k, st, pk_seen, rec, work)
        elif k == "provision" and p.get("path"):
            gc = dict(path=p["path"], label_raw=p.get("label"), file=c["file"])
            n = _provision(child, par, A, th, (p["s"], p["e"]), gc, k, st, pk_seen, rec, work)
            n["ext"]["path_source"] = "embedded"
            if p.get("count") is False and p.get("point"):  # a numbered point of a decision counted once
                st["provisions"] -= 1
                n["ext"]["decision_point"] = True
            elif p.get("count") is False:                 # repeats a provision file of the same act
                st["provisions"] -= 1
                st["embedded_repeats"] = st.get("embedded_repeats", 0) + 1
                n["ext"]["repeats_file"] = True
        elif p.get("printed_division"):
            child(k, par, th, p["s"], p["e"], label_raw=p["printed_division"], label_source="text",
                  ext={"role": p["role"]})
        elif k in ("quote", "annex"):
            kw = (dict(label_raw=p["label"], label_source="text") if k == "annex" and p.get("label")
                  else dict(label_source="counted"))
            n = child(k, par, th, p["s"], p["e"], **kw)
            if k == "annex":
                st["annex"] += 1
            if "children" in p:
                _embedded(child, n, A, th, p["children"], c, st, pk_seen, rec, work)
        elif k == "table":
            child(k, par, th, p["s"], p["e"], label_source="counted", quality="table_flattened")
        else:
            kw = {"ext": {"role": p["role"]}} if p.get("role") else {}
            child("provision" if k == "provision" else k, par, th, p["s"], p["e"], label_source="counted", **kw)
            if k in ("signature", "preamble") and p.get("count") is not False:
                st[k] += 1
            elif k == "provision":
                st["provisions"] += 1


def _hull(nodes):
    """Division extents become the hull of their children (per text); files keep the whole text."""
    hull = {}
    for n in reversed(nodes):
        if n["kind"] == "division" and "step" in (n.get("ext") or {}) and n["node_key"] in hull:
            n["segments"] = [[n["segments"][0][0]] + list(hull[n["node_key"]]) + [None]]
        if not n["segments"]:                      # act folder without payload files: no text, no extent
            continue
        s0, e0 = n["segments"][0][1], n["segments"][0][2]
        pk = n["parent_key"]
        if pk and s0 < e0 and len(n["segments"]) == 1:
            a0, b0 = hull.get(pk, (s0, e0))
            hull[pk] = (min(a0, s0), max(b0, e0))
