"""Repositories per act (family F-repo-act): one held file of a law repository holds one act.

The pattern follows glc-f-land-act 4edcbef compiler/frontends/landact/adapter.py (layout, line
offsets, acquisition rows, emit); this family adds the two title forms its repositories use.
emit() turns one file into the rows of one tree. The provision split reuses the lint engine
splitter (lawlint.adapters.core.split_text, read only) on the lines the legacy index read
(lawlint.adapters.families.provisions_B), so tree and index provisions are counted on one basis;
every byte range is recomputed here on the NFC / LF text so the tree replays exactly.

Front part, in file order (each optional):
  note     front_matter        YAML block between two '---' lines at the top;
  heading  title               a '# ' line, or (no '#' title) a first line '<no>/<year> <title>'
                               as the Finnish statute book prints it;
  note     publisher_line      one line after the title followed by a '---' rule (gazette
                               editions: 'Magyar Közlöny ... · [hiteles PDF](...)');
  note     publisher_key_list  '- key : value' lines.
Then the chunks: preamble, provision (owns its words, childless), annex; division containers
from the splitter context with a heading leaf over their marker lines; any other non-blank
run is a furniture leaf. Nothing is invented: every node covers bytes of the file.
Keys: the identity core contract (idkeys.py: compiler.ids at a pinned commit);
the reference profile glcv.keys remains for the family tests."""
from __future__ import annotations

import hashlib
import os
import re
import sys
import unicodedata

try:   # the pinned lint engine (compiler/frontends/LINT_ENGINE_PIN); GLC_LINT_ENGINE overrides it
    from compiler.frontends.lint_engine import engine_on_path, provision_chunks
except ImportError:   # imported with compiler/frontends, not the repository root, on sys.path
    from lint_engine import engine_on_path, provision_chunks
ENGINE = engine_on_path()
from lawlint.adapters.core import split_text, read_frontmatter   # noqa: E402

from ..common import boundaries as BOUNDARIES  # noqa: E402
from . import ADAPTER_VERSION   # noqa: E402
from . import lines as LINES     # noqa: E402
from . import passes as PASSES   # noqa: E402

PARSER = "repoact/" + ADAPTER_VERSION
_HERE = os.path.dirname(os.path.abspath(__file__))


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _impl():
    h = hashlib.sha256()
    for f in sorted(os.listdir(_HERE)):
        if f.endswith(".py"):
            h.update(f.encode() + b"\0" + open(os.path.join(_HERE, f), "rb").read())
    # Build identity must also include the shared vocabulary and detector.
    for mod in (BOUNDARIES, BOUNDARIES.absorb, BOUNDARIES.furniture,
                PASSES._label_numbers, PASSES._page_furniture):
        with open(mod.__file__, 'rb') as f:
            h.update(mod.__name__.encode() + b"\0" + f.read())
    for fn in (PASSES.headings_for, PASSES.close_span):
        with open(fn.__code__.co_filename, 'rb') as f:
            h.update(fn.__module__.encode() + b"\0" + f.read())
    return h.hexdigest()


IMPL = _impl()
RULE_FILES = [os.path.join(os.path.dirname(os.path.abspath(split_text.__code__.co_filename)), f)
              for f in ("core.py", "families.py")]
KEYLIST = re.compile(r"^- [^:\n]{1,48} : ")
NUMTITLE = re.compile(r"^\d{1,5}/\d{4}\s+\S")
RULE = re.compile(r"^\s*(?:-{3,}|\*{3,}|_{3,})\s*$")
ANNEX = {"ann", "sch", "app", "anl", "anx", "annex", "schedule", "anhang", "anexo", "bijlage", "liite", "melléklet",
         "ek", "příloha", "priloha", "παράρτημα", "ملحق"}
REPEALED = re.compile(r"^\W*(?:art\.?[^-]{0,20}-\s*)?\(?(abrog[ée]s?|repealed|aufgehoben|weggefallen|"
                      r"revogad[oa]s?|derogad[oa]s?|vervallen|abrogad[oa]s?|kumottu|hatályon kívül|"
                      r"zrušen[oa]?|mülga)\)?\W*$", re.I)
LABEL_SPEC = "\n".join([KEYLIST.pattern, NUMTITLE.pattern, RULE.pattern, " ".join(sorted(ANNEX)), REPEALED.pattern])


def media_type(path: str) -> str:
    return "text/plain" if path.endswith(".txt") else "text/markdown"


def as_text(data: bytes) -> bytes:
    """The text the tree indexes: NFC of the UTF-8 source with CR LF / CR made LF (C01 replay)."""
    s = data.decode("utf-8")
    return unicodedata.normalize("NFC", s.replace("\r\n", "\n").replace("\r", "\n")).encode("utf-8")


LINE_SEP = re.compile("\r\n|[\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029]")


def split_lines(s: str):
    """Lines and their separators, splitting exactly where str.splitlines() does (the legacy index
    reads text with splitlines, so a form feed or other page separator ends a line there too).
    Unlike splitlines, the text after the last separator is kept as a final (possibly empty) line,
    so the lines with their separators rebuild s exactly."""
    lines, seps, p = [], [], 0
    for m in LINE_SEP.finditer(s):
        lines.append(s[p:m.start()])
        seps.append(m.group())
        p = m.end()
    lines.append(s[p:])
    return lines, seps


def line_offsets(lines, seps=None):
    """Byte offset of each line (incremental, no prefix re-encoding). seps: the separator after
    each line (from split_lines); None means every separator is a single '\\n'."""
    off, p = [], 0
    for i, ln in enumerate(lines):
        off.append(p)
        p += len(ln.encode("utf-8")) + (len(seps[i].encode("utf-8")) if seps is not None and i < len(seps) else 1)
    return off


# Record separators still split lines for the legacy index but are not
# Unicode White_Space. Keep their bytes in the owning segment.
BLANK = (b" ", b"\n", b"\t", b"\v", b"\f")


def trim(A: bytes, s: int, e: int):
    """Shrink [s, e) to its non-blank bytes; None when blank."""
    while s < e and A[s:s + 1] in BLANK:
        s += 1
    while e > s and A[e - 1:e] in BLANK:
        e -= 1
    return (s, e) if s < e else None


# a body sentence that ends in its enactment citation, e.g. "... (Ord. 3646 § 1, 1995)": text, not a publisher line
CITED_BODY = re.compile(r"\S.{39,}[.;:]\s*\((?:Ord|Prior code|Res)\b[^)]*\)\s*$")


# Catalogue titles on one-section records often repeat a shorter local
# address in the body. A title alone does not own the body's label.
_TITLES = {
    's:us-in': r'(IC \d+(?:[.-]\d+)+|\d+ IAC \d+(?:[.-]\d+)+)',
    's:us-nj': r'(N\.J\.S\. \d+[A-Za-z]?:\d+[A-Za-z]{0,5}(?:[-.]\d+[A-Za-z]?)*)',
    's:us-mt': r'(\d+(?:\.\d+){2,})',
    's:us-dc': r'(D\.C\. Code § \d+[A-Za-z]?(?:[-.:]\d+[A-Za-z]?)+)',
    's:us-ca': r'California [A-Za-z ,\'&-]{1,80}Code (§ \d+[a-z]?(?:\.\d+[a-z]?)*)',
    's:us-ut': r'Utah Code (§ \d+[A-Za-z]?(?:[.-]\d+[A-Za-z]?)+)',
    's:us-ct': r'(\d+[a-z]?(?:[.-]\d+[a-z]?){2,})',
    'l:us-ca-local': r'(\d+(?:\.\d+){2,})',
    'l:us-il-local': r'(\d+(?:-\d+){2,})',
    'n:fi': r'(\d+/\d{4})',
}


def _printed_title(unit, line):
    if unit in _TITLES:
        m = re.match(r'^(?:#\s+)?' + _TITLES[unit] + r'(?=\.?(?:\s|$))', line)
        if m:
            return m[1]


def _repeat_section(unit, title, line):
    """Only a matching standalone marker on the first body line."""
    label = _printed_title(unit, title)
    if not label:
        return
    if unit == 's:us-in' and label.startswith('IC '):
        section = label.rsplit('-', 1)[-1]
        pattern = r'Sec\.\s+' + re.escape(section) + r'\.'
    elif unit == 's:us-nj':
        # The enacted section in the session law can differ from the
        # codification in the title. Its dot is escaped in this edition.
        enacted = re.match(r'(\d{1,4})\\\.(?=\s+[A-Za-z(])', line.lstrip())
        if enacted:
            return enacted[1], enacted[0]
        section = label.split()[-1]
        pattern = re.escape(section) + r'\.'
    elif unit == 's:us-mt':
        section = label
        pattern = re.escape(section)
    else:
        return
    m = re.match(pattern + r'(?=\s|$)', line.lstrip())
    if m:
        return section, m[0]


def layout(s: str, line_reading=None, detail=False, unit=None, path=None):
    """Front part and chunks of one text, with 0-based line ranges [a, b) on s.split("\\n").
    The splitter reads lines[a:] where a skips only front matter and a '# ' title, exactly as
    the legacy index did; the other front notes only move where the first chunk starts."""
    lines, seps = split_lines(s)
    fm, body0 = read_frontmatter(lines)
    front, a = [], body0
    if body0:
        front.append(("note", 0, body0, {"role": "front_matter"}))
    while a < len(lines) and not lines[a].strip():
        a += 1
    split_from, k = a, a
    if a < len(lines) and re.match(r"^#\s", lines[a]):
        front.append(("heading", a, a + 1, {"role": "title"}))
        split_from = k = a + 1
    elif a < len(lines) and NUMTITLE.match(lines[a]) and len(lines[a]) <= 600:
        front.append(("heading", a, a + 1, {"role": "title", "title_form": "number_title_line"}))
        k = a + 1
    if front and front[-1][0] == "heading":
        p = k
        while p < len(lines) and not lines[p].strip():
            p += 1
        q = p + 1
        while q < len(lines) and not lines[q].strip():
            q += 1
        if p < len(lines) and q < len(lines) and RULE.match(lines[q]) and not RULE.match(lines[p]) \
                and len(lines[p]) <= 1000 and not CITED_BODY.search(lines[p]) \
                and any(ln.strip() for ln in lines[q + 1:]):   # a closing rule with nothing after: the line is the body
            front.append(("note", p, q + 1, {"role": "publisher_line"}))
            k = q + 1
    while k < len(lines) and not lines[k].strip():
        k += 1
    j = k
    while j < len(lines) and KEYLIST.match(lines[j]):
        j += 1
    if j > k:
        front.append(("note", k, j, {"role": "publisher_key_list"}))
    md = sum(1 for ln in lines if ln.startswith("#")) >= 3
    used = line_reading
    ka = LINES.vlg_units(lines, split_from) if unit == "s:be-vlg" else None
    if line_reading in ("ko", "ko_addenda") and (unit or "").split(":")[-1].split("-")[0] == "kr":
        ka = LINES.kr_units(lines, split_from)
    if not ka and line_reading == "ko_addenda":
        ka = LINES.split_ko_addenda(lines, split_from)
    if ka:
        ch = None
    else:
        with LINES.reading(line_reading):           # the unit index's own line reading (lines.py)
            ch = _fold_md_echo(provision_chunks(split_text(lines[split_from:], first_line=split_from + 1, md_only=md)), lines)
        if not line_reading and any(LINES.ES_ORD_LINE.match(ln) for ln in lines[split_from:]):
            with LINES.reading("es_ord"):           # ordinal-glyph article marks (lines.ES_ORD_LINE)
                ch2 = _fold_md_echo(provision_chunks(split_text(lines[split_from:], first_line=split_from + 1, md_only=md)), lines)
            if _nprov(ch2) > _nprov(ch):
                ch, used = ch2, "es_ord_detected"
    if ka:
        chunks, whole = ka, False
    elif ch and len(ch) >= 2:
        chunks = [dict(path=c["path"], label_raw=c.get("label_raw"), context=list(c.get("context") or []),
                       a=c["line_start"] - 1, b=c["line_end"]) for c in ch]
        whole = False
    else:
        chunks = [dict(path=["text"], label_raw=None, context=[], a=max(split_from, j), b=len(lines))]
        whole = True
    if not ka:
        chunks = PASSES.run(lines, chunks, split_from, unit=unit, path=path)
        if unit == 's:ca-mb':
            chunks = PASSES.mb_versos(lines, seps, chunks)
        # A flattened decree may share its signature line with the
        # approval stamp. Do not assign the appended rules to the decree.
        if len(chunks) == 1 and chunks[0]["path"] == ["text"]:
            c = chunks[0]
            for i in range(c["a"] + 1, c["b"] - 2):
                if (lines[i].rstrip().endswith("УТВЕРЖДЕНЫ")
                        and lines[i + 1].strip() == "постановлением Правительства"
                        and lines[i + 2].strip() == "Российской Федерации"):
                    body = "\n".join(lines[c["a"]:i])
                    if "ПОСТАНОВЛЕНИЕ" in body and "постановляет:1. Утвердить" in body:
                        chunks = [dict(c, b=i), dict(c, a=i, path=[PASSES.UNP + ":approval_shared_line"])]
                    break
        if (unit in ('s:us-in', 's:us-nj', 's:us-mt') and split_from > body0 and chunks
                and chunks[0]['path'] == ['text'] and chunks[0]['a'] < len(lines)):
            repeated = _repeat_section(unit, lines[split_from - 1], lines[chunks[0]['a']])
            if repeated:
                section, label = repeated
                chunks[0] = dict(chunks[0], path=['sec:' + section], label_raw=label)
        whole = len(chunks) == 1 and chunks[0]["path"] == ["text"]
        _ord_glyph_labels(lines, chunks)
    if detail:
        return lines, seps, fm, front, chunks, whole, used
    return lines, seps, fm, front, chunks, whole


def _fold_md_echo(ch, lines):
    """A markdown heading line that names a provision ("## Art. 1º") followed, after blank lines only, by the
    provision's own mark line with the same designation ("Art. 1º Fica ...") is one provision: the heading chunk
    takes the next chunk's lines (portaria 064/2026 SEFAZ/MT); otherwise the two overlap as twin provisions."""
    if not ch:
        return ch
    out = []
    for c in ch:
        p = out[-1] if out else None
        if (p is not None and p["path"] == c["path"] and (p["path"] or ["text"])[0] not in ("pre", "text")
                and lines[p["line_start"] - 1].lstrip().startswith("#")
                and not any(ln.strip() for ln in lines[p["line_start"]:c["line_start"] - 1])):
            out[-1] = dict(p, heading=p.get("heading") or c.get("heading"), line_end=c["line_end"],
                           text="\n".join(lines[p["line_start"]:c["line_end"]]).strip("\n"))
            continue
        out.append(c)
    return out


def _nprov(ch):
    """Number of splitter chunks that are provisions (not the preamble or a whole text)."""
    return sum(1 for c in (ch or []) if (c.get("path") or ["text"])[0] not in ("pre", "text"))


def _ord_glyph_labels(lines, chunks):
    """Cite the printed ordinal glyph: on an anchored ES_ORD_LINE whose raw text continues the
    label with exactly one of the glyphs º or °, the label is extended by that one glyph."""
    for c in chunks:
        lab = c.get("label_raw")
        a = c.get("a")
        if not lab or a is None or a >= len(lines) or _kind(c["path"]) != "provision":
            continue
        ln = lines[a]
        if not LINES.ES_ORD_LINE.match(ln):
            continue
        i = ln.find(lab)
        if i < 0 or ln[:i].strip(" \t#*"):
            continue
        nxt = ln[i + len(lab):i + len(lab) + 1]
        if nxt in ("º", "°"):
            c["label_raw"] = lab + nxt


def _kind(path):
    st = path[0] if path else ""
    u = st.split(":", 1)[0].lower()
    if st == "intro:1":    # unnumbered prose directly under a Part
        return "paragraph"
    if st == "pre":
        return "preamble"
    if st.startswith(PASSES.FURN + ":"):
        return "furniture"
    if u == "heading":
        return "heading"
    if u == "note":
        return "note"
    if u == PASSES.UNP:
        return "unparsed"
    if u in ANNEX:
        return "annex"
    return "provision"


def acquisition_rows(out, rec, data):
    """source (one per byte content), acquisition (one per held unit + path + bytes [+ revision]:
    never shared across paths, versions or twins), text (one per normalized text)."""
    add = lambda t, r: out.setdefault(t, []).append(r)
    blobs = out.setdefault("_blobs", {})
    seen = out.setdefault("_seen", {"source": set(), "text": set(), "acq": set()})
    h = sha(data)
    if h not in seen["source"]:
        seen["source"].add(h)
        blobs[h] = data
        add("source", dict(source_sha256=h, bytes=len(data)))
    bind = h + "|" + rec["unit"] + "|" + rec["path"] + ("|" + rec["revision"] if rec.get("revision") else "")
    aid = "acq:" + sha(bind.encode())[:16]
    if aid not in seen["acq"]:
        seen["acq"].add(aid)
        acq = dict(acquisition_id=aid, source_sha256=h, media_type=media_type(rec["path"]), holding=rec["holding"],
                   path=rec["path"], robots_state=rec.get("robots_state") or "not_recorded",
                   licence=rec.get("licence") or "not_recorded", authority=rec.get("authority") or "third_party",
                   # rights/terms are not in the held records: stated as such, so promotion withholds the row
                   rights=rec.get("rights") or "not_recorded",
                   retrieval_basis=("corpus_commit" if rec.get("commit") else
                                    "held_copy_mtime" if rec.get("retrieved_at") else "not_recorded"))
        for f in ("retrieved_from", "retrieved_at", "commit", "revision", "release", "observed_on", "official_url"):
            if rec.get(f):
                acq[f] = rec[f]
        add("acquisition", acq)
    A = as_text(data)
    th = sha(A)
    if th not in seen["text"]:
        seen["text"].add(th)
        blobs[th] = A
        add("text", dict(text_sha256=th, acquisition=aid, source_sha256=h, extractor=PARSER,
                         offset_unit="utf8-bytes", method="as_received"))
    return h, aid, A, th


_FLAT_MARKER = re.compile(r'(?im)^[ \t#]*(?:art(?:\.|[ií])|sec(?:tion)?\b|madde\b|§)')
_NON_BODY = re.compile(
    r"^(?:#{1,6}\s*)?(?:form(?:ulaire)?|formul[aä]r|model|template|contents|table of contents|sommaire|"
    r"annex[e]?|bijlage|schedule|appendix|anlage|annexo|anexo|annexure|příloha|melléklet)\b", re.I)


def _tails(A, r, lang, country, last, signed, in_annex=False):
    """Shared cuts strictly inside a contiguous leaf. Never invent addresses for new articles."""
    text = A[r[0]:r[1]].decode('utf-8')
    host = 'signature' if signed else 'annex' if in_annex else 'provision'
    if host == 'provision' and _NON_BODY.match(text):
        return ()
    pts = BOUNDARIES.split_points(text, lang, country, last, host=host)
    # Only permit explicit page interruptions here. The resume is not a new annex.
    if in_annex and any(p.kind != ('annex' if j % 2 else 'furniture') for j, p in enumerate(pts)):
        return ()
    if not pts or any(p.kind not in ('signature', 'annex', 'heading', 'note', 'furniture') for p in pts):
        return ()
    return tuple((kind, a + r[0], b + r[0]) for a, b, kind in BOUNDARIES.partition(text, pts, host)[1:])


def _section_caption(unit, raw, label):
    """Local byte bounds of a printed caption *after* the designation.

    These publishers put ordinary sentences in the same slot. A bare marker
    followed by unstyled prose is not evidence of a separate heading.
    """
    if not label or unit not in ('n:fi', 'n:cz', 'l:cz'):
        return None
    s = raw.decode('utf-8')
    if unit == 'n:fi':
        m = re.match(r'### \d+ *(?:[a-z] *)?§ +([^\n]+)\n', s)
    else:
        mark = r'(?:### )?(?:§ *\d+[a-z]?|Čl\. *(?:\d+[a-z]?|[IVXLCDM]+))'
        m = re.match(mark + r'(?: +|\s*\n\s*(?=\*\*))([^\n]+)\n', s)
    if not m or label not in s[:m.start(1)]:
        return None
    cap = m[1].strip()
    if not cap or len(cap) > 150:
        return None
    if unit == 'n:fi':
        if (not cap[0].isupper() or (not cap[-1].isalnum() and not cap.endswith('.'))
                or len(cap.split()) > 12 or (cap.endswith('.') and len(cap.split()) > 5)
                or re.search(r'(?i)\b(?:on|ovat|oli|ei|eivät|saa|voidaan|tulee|pitää|jos|jollei|kun|tämä|tämän|sovelletaan|säädetään|muutetaan|kumotaan)\b', cap)):
            return None
    elif cap.startswith('**'):
        if not re.fullmatch(r'\*\*[^*]+\*\*', cap):
            return None
    elif (not cap[0].isupper() or not cap[-1].isalnum() or len(cap.split()) > 12
          or re.search(r'(?i)\b(?:je|jsou|musí|lze|nabývá|mění|stanoví|zrušuje)\b', cap)):
        return None
    a = len(s[:m.start(1)].encode())
    return trim(raw, a, a + len(m[1].encode())) if s[m.end():].strip() else None


def emit(out: dict, rec: dict, data: bytes, keys, run: str) -> tuple[str, dict]:
    """Append the rows of one file to out. rec: unit, act, path (relative to the corpus root), work,
    expression, holding, licence, authority, robots_state, retrieved_from / commit / release,
    revision, observed_on, print_derived (bool: words read from a print text layer upstream)."""
    h, aid, A, th = acquisition_rows(out, rec, data)
    work, expr = rec["work"], rec["expression"]
    if getattr(keys, "CORE", False):              # identity core contract (idkeys.py)
        if not expr.startswith("x:"):             # provisional expression name, one per work
            expr = work + "#" + expr
        rend = keys.rendition_id(expr, th, PARSER)
        digests = keys.build_spec_digests(IMPL, PARSER, RULE_FILES, LABEL_SPEC)
        spec = {"expression": expr, "work": work, "digests": digests}
    else:                                         # reference profile glc-s1-ref-v1 (family tests)
        rend = "r:" + sha((work + "|" + expr + "|" + th).encode())[:24]
        digests = {"text": th, "parser": PARSER, "implementation": IMPL, "file": rec["unit"] + "/" + rec["path"]}
        spec = {"expression": expr, "digests": digests}
    out.setdefault("rendition", []).append(dict(rendition_id=rend, work=work, expression=expr, text=th))
    tid = keys.tree_id(work, expr, rend, digests)
    tree = dict(tree_id=tid, acquisition=aid, rendition=rend, root_key=None, origin="built", first_run=run,
                build_spec=spec)
    out.setdefault("tree", []).append(tree)
    qual = "print_derived" if rec.get("print_derived") else "ok"
    lines, seps, fm, front, chunks, whole, used = layout(A.decode("utf-8"), rec.get("line_reading"), detail=True, unit=rec.get("unit"), path=rec.get("path"))
    off = line_offsets(lines, seps)
    bpos = lambda i: len(A) if i >= len(lines) else min(off[i], len(A))
    cpos = lambda c: min(bpos(c["a"]) + len(lines[c["a"]][:c["col"]].encode("utf-8")), len(A)) \
        if c.get("col") and c["a"] < len(lines) else bpos(c["a"])
    nodes, nxt = [], {}

    def child(kind, parent, s0, e0, basis="file_layout", **kw):
        pk = parent["node_key"] if parent else None
        p = (parent["_p"] if parent else []) + [nxt.get(pk, 0) + 1]
        nxt[pk] = p[-1]
        n = dict(tree_id=tid, node_key=keys.node_key(tid, p), parent_key=pk, ord=p[-1], ord_source="file_order",
                 kind=kind, segments=[[th, s0, e0, None]], basis=basis, state_printed="text", quality=qual, _p=p)
        n.update(kw)
        nodes.append(n)
        return n

    root = child("instrument", None, 0, len(A), ext={"unit": rec["unit"], "act": rec["act"], "file": rec["path"]})
    assert len(lines) == len(off) and (not lines or off[-1] + len(lines[-1].encode("utf-8")) == len(A))
    cur = 0                                       # first byte not yet owned
    for kind, a, b, ext in front:
        r = trim(A, max(bpos(a), cur), bpos(b))
        if r:
            node = child(kind, root, r[0], r[1], ext=dict(ext, editorial_by="publisher"), label_source="counted")
            if kind == 'heading':
                label = _printed_title(rec['unit'], lines[a])
                if label:
                    node.update(label_raw=label, label_source='text')
            cur = r[1]
    stack, pk_seen, last_prov = [], {}, None
    counts = dict(provision=0, heading=0, paragraph=0, preamble=0, annex=0, division=0, furniture=0, repealed=0, note=0, unparsed=0)
    country = rec['unit'].split(':')[-1].split('-')[0].upper()
    terminal = max((i for i, c in enumerate(chunks) if _kind(c['path']) == 'provision'), default=-1)
    # A join after intervening furniture still belongs to the preceding provision.
    linked = set()
    pending = False
    for j in range(len(chunks) - 1, -1, -1):
        if chunks[j].get('join'):
            pending = True
        if pending:
            linked.add(j)
            if not chunks[j].get('join') and _kind(chunks[j]['path']) == 'provision':
                pending = False
    cut_count = 0
    last_annex = None
    for i, c in enumerate(chunks):
        nxa = cpos(chunks[i + 1]) if i + 1 < len(chunks) else len(A)
        a = max(cpos(c), cur)
        e = len(A) if i + 1 == len(chunks) else max(min(bpos(c["b"]), nxa), a)
        if c.get("end_col") is not None and 0 < c["b"] <= len(lines):   # chunk ends at a mid-line mark
            e = max(min(e, bpos(c["b"] - 1) + len(lines[c["b"] - 1][:c["end_col"]].encode("utf-8"))), a)
        ctx = c["context"]
        keep = 0
        while keep < len(stack) and keep < len(ctx) and stack[keep][0] == ctx[keep]:
            keep += 1
        # A fresh printed division can repeat the preceding number. Open each
        # explicitly marked level (and give each its own heading, not a joint one).
        marks = c.get("division_marks", [])
        if marks:
            keep = min(keep, len(ctx) - len(marks))
        del stack[keep:]
        gap = trim(A, cur, a)                     # lines between the last owned piece and this chunk
        if len(ctx) > keep:
            # new divisions open: the gap lines are the marker lines the splitter read as their context
            for j, step in enumerate(ctx[keep:]):
                par = stack[-1][1] if stack else root
                at = gap[0] if gap else a
                d = child("division", par, at, at, ext={"step": step}, label_source="counted")
                counts["division"] += 1
                stack.append((step, d))
                offset = j - (len(ctx) - keep - len(marks))
                r = None
                if gap and marks and offset >= 0:
                    end = bpos(marks[offset + 1]) if offset + 1 < len(marks) else gap[1]
                    r = trim(A, max(gap[0], bpos(marks[offset])), min(end, gap[1]))
                elif gap and j == len(ctx) - keep - 1:
                    r = gap
                if r:
                    head = child("heading", d, r[0], r[1], label_source="counted")
                    if rec.get('line_reading') in ('ko', 'ko_addenda'):
                        title = A[r[0]:r[1]].decode('utf-8')
                        m = re.match(r'^(?:##\s+)?(제\s*\d+\s*[장절]|부\s*칙)', title)
                        if m:
                            head.update(label_source='text', label_raw=m[1])
            gap = None
        elif gap:
            a = gap[0]                            # e.g. a "## Article" marker line: part of this chunk
        par = stack[-1][1] if stack else root
        r = trim(A, a, e)
        if not r:
            continue
        if (c.get('resume_annex') and last_annex is not None and
                last_annex['parent_key'] == par['node_key']):
            last_annex['segments'].append([th, r[0], r[1], None])
            cur = r[1]
            continue
        if c.get("join") and last_prov is not None and last_prov["parent_key"] == par["node_key"]:
            # a provision going on after page furniture: a further segment of the same node
            last_prov["segments"].append([th, r[0], r[1], None])
            if "pexpr" in last_prov["ext"]:
                body = "\n".join(A[s0:e0].decode("utf-8") for _, s0, e0, _ in last_prov["segments"]).strip()
                lab = last_prov.get("label_raw")
                if lab and lab in body:
                    body = body.split(lab, 1)[1]
                body = re.sub(r"^#+\s*\S*\s*", "", body.strip()) if body.startswith("#") else body
                last_prov["ext"]["pexpr"] = keys.pexpr_key(body)
            cur = r[1]
            continue
        if c.get("join") and c["path"][-1:] != ["cont"]:   # no provision to go on: its own address
            c = dict(c, path=list(c["path"]) + ["cont"])
        k = "provision" if whole else _kind(c["path"])
        # A detached first article can follow several lines of enactment.
        # The one existing address stays with the only printed provision.
        if (whole and k == 'provision' and not ctx and len(chunks) == 1 and i not in linked and not c.get('join')
                and not c.get('label_raw') and 'count_exception' not in c):
            lang = rec.get('lang', '')
            # Several regional indexes supply a language group instead of a language.
            if lang == 'es/pt':
                lang = {'IT': 'it', 'AR': 'es', 'ES': 'es', 'MX': 'es', 'BR': 'pt', 'PT': 'pt'}.get(country, lang)
            raw = A[r[0]:r[1]]
            text = raw.decode()
            spans = ()
            if ((not lang or lang.lower().split('-')[0] in {'und', 'en', 'it', 'tr', 'es', 'pt', 'fr'} or country == 'BE')
                    and '\n' in text and not _NON_BODY.match(text) and _FLAT_MARKER.search(text)):
                spans = BOUNDARIES.resplit_unlabelled(text, lang, country)
            if (len(spans) == 2 and spans[0][2] in ('heading', 'preamble')
                    and spans[1][2] == 'provision'):
                prefix, cut = spans[0][2], spans[1][0]
                marker = BOUNDARIES.unlabelled_marker(raw[cut:].decode())
                if marker:
                    child(prefix, par, r[0], r[0]+cut, label_source='counted')
                    counts[prefix] = counts.get(prefix, 0) + 1
                    cut_count += 1
                    r = r[0]+cut, r[1]
                    c = dict(c, label_raw=marker)
        extra = ()
        signed = country == 'BE' and c['path'] == ['furn:signature']
        in_annex = k == 'annex' and country == 'US'
        if i not in linked and (k == 'provision' or signed or in_annex):
            extra = _tails(A, r, rec.get('lang', ''), country, i == terminal, signed, in_annex)
            if extra:
                r = r[0], extra[0][1]
        counts[k] += 1
        if k == "unparsed":                       # bytes held but not read as structure: reason on the node
            n = child(k, par, r[0], r[1], ext={"path": c["path"], "reason": c["path"][0].split(":", 1)[1]},
                      quality="parse_partial")
        else:
            n = child(k, par, r[0], r[1], ext={"path": c["path"]})
        if "count_exception" in c:
            n["ext"]["count_exception"] = c["count_exception"]
        lab = c.get("label_raw")
        if lab and lab.encode("utf-8") in A[r[0]:r[1]]:
            n["label_raw"], n["label_source"] = lab, "text"
        else:
            n["label_source"] = "counted"
        if k == "provision":
            body = A[r[0]:r[1]].decode("utf-8").strip()
            if lab and lab in body:
                body = body.split(lab, 1)[1]
            body = re.sub(r"^#+\s*\S*\s*", "", body.strip()) if body.startswith("#") else body
            if len(body) < 80 and REPEALED.match(body.replace("\n", " ")):
                n["state_printed"] = "repealed_marker"
                counts["repealed"] += 1
            # no provision key is minted here: the identity resolver (compiler/ids) mints it at release.
            # The node carries the address it would be resolved from, marked pending.
            if hasattr(keys, "pexpr_key"):        # expression key of the provision (enacted words)
                n["ext"]["pexpr"] = keys.pexpr_key(body)
            base = sha((work + "|" + "/".join(c["path"])).encode())[:20]
            n["ext"]["provision_candidate"] = dict(work=work, path=list(c["path"]), digest=base)
            n["ext"]["identity_status"] = "pending"
            if i not in linked:
                caption = _section_caption(rec['unit'], A[r[0]:r[1]], lab)
                if caption:
                    a, b = (r[0] + pos for pos in caption)
                    # Own the printed designation and body, not a copy of the child.
                    n['segments'] = [[th, *trim(A, r[0], a), 'lead_in'],
                                     [th, *trim(A, b, r[1]), 'closing']]
                    child('heading', n, a, b, label_source='counted',
                          ext={'path': [*c['path'], 'heading:1']})
                    counts['heading'] += 1
            last_prov = n
            first = pk_seen.setdefault(base, n)
            if first is not n:
                for x in (first, n):
                    x["ext"]["identity_pending"] = "address_collision"
        if c.get('bylaw_children'):
            from . import wellington
            wellington.carve(c, n, lines, A, bpos, trim, child, counts)
        if k != 'furniture':
            last_annex = n if k == 'annex' else None
        cur = r[1]
        for kind, start, end in extra:
            if in_annex and kind == 'annex':
                n['segments'].append([th, start, end, None])
                cur = end
                continue
            counts[kind] = counts.get(kind, 0) + 1
            cut_count += 1
            child(kind, par, start, end, label_source='counted',
                  ext={'path': [kind + ':terminal:' + str(counts[kind])], 'boundary': 'shared'})
            cur = end
    tail = trim(A, cur, len(A))
    if tail:
        child("furniture", root, tail[0], tail[1], label_source="counted")
        counts["furniture"] += 1
    hull = {}
    for n in reversed(nodes):                     # children come after their parents
        if n["kind"] == "division" and n["node_key"] in hull:
            n["segments"] = [[th, hull[n["node_key"]][0], hull[n["node_key"]][1], None]]
        pk = n["parent_key"]
        # A list may reach the end of the enclosing division even when its
        # parent owns only a lead-in. Carry descendant bounds up through
        # word-bearing nodes without changing their disjoint own segments.
        if pk and n["node_key"] in hull and n["kind"] in ("paragraph", "provision"):
            s0, e0 = hull[n["node_key"]]
            a0, b0 = hull.get(pk, (s0, e0))
            hull[pk] = (min(a0, s0), max(b0, e0))
        for _, s0, e0, _ in n["segments"]:
            if pk and s0 < e0:
                a0, b0 = hull.get(pk, (s0, e0))
                hull[pk] = (min(a0, s0), max(b0, e0))
    for n in nodes:
        del n["_p"]
    tree["root_key"] = root["node_key"]
    out.setdefault("node", []).extend(nodes)
    st = dict(nodes=len(nodes), provisions=counts["provision"], whole_text=whole, references=0,
              unparsed=counts["unparsed"], notes=counts["note"], divisions=counts["division"], annexes=counts["annex"], preamble=counts["preamble"],
              repealed_marker=counts["repealed"], front_matter=bool(fm))
    if rec['unit'] == 'l:nz-wellington' and chunks and chunks[0]['path'] == ['heading:part']:
        st['bylaw_opening'] = chunks[0]['a'] + 1
    if rec['unit'] == 'l:bg' and chunks and chunks[0]['a'] == 0:
        # Record how the old line-one unit was represented, not a printed
        # count. The index comparison also requires a matching legacy path.
        if any(c['path'] == ['heading:draft'] for c in chunks):
            st['consultation_opening'] = 'pre'
        elif not st['provisions'] and any(c['path'][0] in (
                'note:notice', 'note:description', 'heading:announcement', 'heading:plan',
                'heading:assessment') for c in chunks):
            st['consultation_opening'] = 'text'
    if cut_count:
        st.update(shared_cuts=cut_count, whole_text=False)
    if counts.get('signature'):
        st['signatures'] = counts['signature']
    if counts["paragraph"]:
        st["paragraphs"] = counts["paragraph"]
    for c in chunks:
        if "count_exception" in c:
            st["count_exception"] = c["count_exception"]
    if used == "es_ord_detected":
        st["line_reading_detected"] = used
    return tid, st


MDH = re.compile(r"^(#{1,6})\s+\S")
ANNEX_HEAD = re.compile(r"^#{1,6}\s*(bijlage|anexo|anexos|annex|annexe|anlage|anhang|za[łl][aą]cznik|schedule|appendix|"
                        r"lampiran|allegato|p[řr][íi]loha|liite|mell[ée]klet|anex[aă]|prilog|bilaga|bilag)\b", re.I)


def refine(lines, chunks):
    """Markdown structure the splitter left inside chunks (used only when it gave no context):
    headings of a higher level than the article markers open divisions (their line becomes the
    division heading); annex headings start an annex chunk. Returns (chunks, pre_consumed)."""
    if any(c["context"] for c in chunks):
        return chunks, 0
    lev = [len(MDH.match(lines[c["a"]]).group(1)) for c in chunks
           if c["path"] != ["pre"] and c["a"] < len(lines) and MDH.match(lines[c["a"]])]
    art = min(lev) if lev else None
    out, stack, pre_consumed, nann = [], [], 0, 0

    def push(c, a, b):
        if b > a:
            out.append(dict(c, a=a, b=b, context=[s for _, s in stack]))
    for c in chunks:
        a = c["a"]
        cuts = []
        for i in range(c["a"] + (0 if c["path"] == ["pre"] else 1), min(c["b"], len(lines))):
            m = MDH.match(lines[i])
            if not m:
                continue
            if ANNEX_HEAD.match(lines[i]) and c["path"][0].split(":")[0] != "ann":
                cuts.append((i, "annex", 0))
            elif art is not None and len(m.group(1)) < art:
                cuts.append((i, "division", len(m.group(1))))
        if not cuts:
            push(c, a, c["b"])
            continue
        cur = dict(c)
        for i, kind, lv in cuts:
            if i > a and (cur["path"] != ["pre"] or lines[a:i] and any(l.strip() for l in lines[a:i])):
                push(cur, a, i)
            elif cur["path"] == ["pre"]:
                pre_consumed = 1
            if kind == "division":
                while stack and stack[-1][0] >= lv:
                    stack.pop()
                stack.append((lv, "h%d@%d" % (lv, i)))
                # the heading line is the gap the emitter reads as the division heading
                a = i + 1
                cur = dict(c, path=list(c["path"]) + ["cont"], label_raw=None)
            else:
                nann += 1
                stack[:] = []
                a = i
                cur = dict(c, path=["ann:%d" % nann], label_raw=None)
        if cur["path"] == ["pre"] and not any(l.strip() for l in lines[a:c["b"]]):
            continue
        if cur["path"][-1:] == ["cont"] and not any(l.strip() for l in lines[a:c["b"]]):
            continue
        push(cur, a, c["b"])
    return out, pre_consumed
