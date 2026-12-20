"""Repositories per provision (family F-repo-prov): one held folder of a law repository holds one act, one file per provision (WIP: adapted from the per-act adapter).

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
Keys: compiler.ids (identity/1, main c60e59f (glc-core-id 95b771b merged; keys.py as 97e42aa)), through ids.py; root path [], children below it."""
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

from . import ADAPTER_VERSION   # noqa: E402
from . import heading   # noqa: E402
from ..common.printed_label import printed_label   # noqa: E402
from ..common import md_split   # noqa: E402
from ..common import page_furniture   # noqa: E402

PARSER = "repo_prov/" + ADAPTER_VERSION
_HERE = os.path.dirname(os.path.abspath(__file__))


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _impl():
    h = hashlib.sha256()
    for f in sorted(os.listdir(_HERE)):
        if f.endswith(".py"):
            h.update(f.encode() + b"\0" + open(os.path.join(_HERE, f), "rb").read())
    for name in ("span_close.py", "heading_sets.py", "furniture.py", "boundaries.py",
                 "execution_formula.py", "printed_label.py", "cjk_numerals.py", "label_numbers.py",
                 "md_series.py", "md_split.py", "page_furniture.py"):
        with open(os.path.join(_HERE, "..", "common", name), "rb") as src:
            h.update(b"common/" + name.encode() + b"\0" + src.read())
    with open(os.path.join(_HERE, "..", "..", "tests", "shared", "absorb.py"), "rb") as src:
        h.update(b"tests/shared/absorb.py\0" + src.read())
    return h.hexdigest()


IMPL = _impl()


def candidate(unit: str, base: str) -> dict:
    """The parser-local address of a provision (unit + sha256(work|path)[:20]). It is not a
    citeable key: the provision key p: is minted only by the identity registry (ids_bind)."""
    return {"address": unit.replace("/", "-") + "-" + base, "status": "pending"}
RULES_FILES = (os.path.join(ENGINE, "lawlint", "adapters", "core.py"),
               os.path.join(ENGINE, "lawlint", "adapters", "families.py"))


def _step(parent, nxt):
    """(ord, path) of a new node. The root: ord 1, path []; below it the path is the parent's
    path plus this node's ord (the root's ord is never part of a path)."""
    if parent is None:
        return 1, []
    pk = parent["node_key"]
    o = nxt.get(pk, 0) + 1
    nxt[pk] = o
    return o, parent["_p"] + [o]


def label_spec() -> str:
    from . import folder
    pats = [KEYLIST, NUMTITLE, RULE, REPEALED, MDH, ANNEX_HEAD, _ORDINAL, folder.BLIND, folder.BLIND_NUM] + folder.embedded.PATTERNS
    return "\n".join(["annex:" + ",".join(sorted(ANNEX))] + [p.pattern + "/%d" % p.flags for p in pats])


def spec_digests() -> dict:
    from . import ids
    return dict(ids.build_spec(IMPL, PARSER, RULES_FILES, label_spec()))
KEYLIST = re.compile(r"^- [^:\n]{1,48} : ")
NUMTITLE = re.compile(r"^\d{1,5}/\d{4}\s+\S")
RULE = re.compile(r"^\s*(?:-{3,}|\*{3,}|_{3,})\s*$")
ANNEX = {"ann", "sch", "app", "anl", "anx", "annex", "schedule", "anhang", "anexo", "bijlage", "liite", "melléklet",
         "ek", "příloha", "priloha", "παράρτημα", "ملحق"}
SIG = {"sig", "fin", "end", "firma", "cierre", "signature", "signatures", "podpis", "closing"}
SEC_PAGE = re.compile(r"^Section \d{3}$")
SEC_HEAD = re.compile(r"^(\d{3})\.(?: -- (\d{3})\.)? (\S.*?)\s*$")
GAP_ART = re.compile(r"^(Art(?:\.|icle|ikel)?)\s*(\d+[a-z]*\d*)\.?(?=\s|$)")
RESERVED = re.compile(r"^\(?reserved\)?\.?$", re.I)
REPEALED = re.compile(r"^\W*(?:art\.?[^-]{0,20}-\s*)?\(?(abrog[ée]s?|repealed|aufgehoben|weggefallen|"
                      r"revogad[oa]s?|derogad[oa]s?|vervallen|abrogad[oa]s?|kumottu|hatályon kívül|"
                      r"zrušen[oa]?|mülga)\)?\W*$", re.I)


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


BLANK = (b" ", b"\n", b"\t", b"\v", b"\f", b"\x1c", b"\x1d", b"\x1e")


def trim(A: bytes, s: int, e: int):
    """Shrink [s, e) to its non-blank bytes; None when blank."""
    while s < e and A[s:s + 1] in BLANK:
        s += 1
    while e > s and A[e - 1:e] in BLANK:
        e -= 1
    return (s, e) if s < e else None


def layout(s: str):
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
                and len(lines[p]) <= 1000:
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
    ch = provision_chunks(split_text(lines[split_from:], first_line=split_from + 1, md_only=md))
    if ch and len(ch) >= 2:
        chunks = [dict(path=c["path"], label_raw=c.get("label_raw"), context=list(c.get("context") or []),
                       a=c["line_start"] - 1, b=c["line_end"]) for c in ch]
        whole = False
        chunks = page_sections(lines, chunks)
        chunks = pt_recut(lines, chunks)
    else:
        chunks = [dict(path=["text"], label_raw=None, context=[], a=max(split_from, j), b=len(lines))]
        whole = True
    bc = bang_recut(lines, chunks)
    if bc is not None:
        chunks, whole = bc, False
    # F1: a count of numbered headings or designator lines the splitter did not open, or a provision
    # heading left inside the provision before it (common.md_split)
    if whole and (run := md_split.whole(lines, chunks[0]["a"], ANNEX_WORD.match, plain=True)):
        chunks, whole = run, False
    elif not whole:
        chunks = md_split.missed(lines, chunks, lambda p: _kind(p) == "provision" and bool(NUMBERED.match(p[0])))
    return lines, seps, fm, front, chunks, whole


NUMBERED = re.compile(r"(?:art|par|sec|reg|rule):[0-9]")
ANNEX_WORD = re.compile(r"^(bijlage|anexo|anexos|annex|annexe|anlage|anhang|za[łl][aą]cznik|schedule|appendix|"
                        r"lampiran|allegato|p[řr][íi]loha|liite|mell[ée]klet|anex[aă]|prilog|bilaga|bilag)\b", re.I)


BANG = re.compile(r"^(\d{1,3})\.!\s+\S")
BANG_PART = re.compile(r"^PART [IVXLC]+\s*[\u2014\u2013-]")
BANG_SCH = re.compile(r"^([A-Z]+(?:-[A-Z]+)?) SCHEDULE\s*$")


def bang_recut(lines, chunks):
    """Gazette texts whose regulation numbers came out of the PDF as "N.! text" (a stray "!" after
    the dot): when the lines "1.! ", "2.! ", ... run in sequence (each next number at most 2 ahead)
    and the splitter found fewer body chunks, re-cut from the first PART heading before "1.! ":
    one chunk per regulation, the PART lines as division context, each "<ORDINAL> SCHEDULE" line
    after the last regulation an annex. Otherwise None."""
    seq, n = [], 1
    for i, ln in enumerate(lines):
        m = BANG.match(ln)
        if m and n <= int(m.group(1)) <= n + 2 and (seq or int(m.group(1)) == 1):
            seq.append((i, int(m.group(1))))
            n = int(m.group(1)) + 1
    body = [c for c in chunks if c["path"] != ["pre"]]
    if len(seq) < 3 or len(body) >= len(seq):
        return None
    last = seq[-1][0]
    sch = [i for i in range(last + 1, len(lines)) if BANG_SCH.match(lines[i].strip())]
    end = sch[0] if sch else len(lines)
    parts = [i for i in range(chunks[0]["a"], end) if BANG_PART.match(lines[i].strip())]
    start = seq[0][0]
    p0 = [i for i in parts if i < start]
    if p0 and start - p0[-1] <= 3:
        start = p0[-1]
    parts = [i for i in parts if i >= start]
    a0 = chunks[0]["a"] if chunks[0]["path"] == ["pre"] else min(c["a"] for c in chunks)
    out = [dict(path=["pre"], label_raw=None, context=[], a=a0, b=start)] if start > a0 else []
    ctx = []
    for j, (i, k) in enumerate(seq):
        b = seq[j + 1][0] if j + 1 < len(seq) else end
        own = [q for q in parts if q < i]
        if own:
            ctx = ["part:" + re.match(r"PART ([IVXLC]+)", lines[own[-1]].strip()).group(1).lower()]
        nxt_part = [q for q in parts if i < q < b]
        out.append(dict(path=list(ctx) + ["reg:%d" % k], label_raw="%d." % k, context=list(ctx), a=i,
                        b=nxt_part[0] if nxt_part else b))
    for j, i in enumerate(sch):
        out.append(dict(path=["sch:%d" % (j + 1)], label_raw=None, context=[], a=i,
                        b=sch[j + 1] if j + 1 < len(sch) else len(lines)))
    return out


_ORDINAL = re.compile(
    r'^(?:#{1,6}[ \t]{1,16})?(?P<label>(?P<stem>(?:Artigo|ARTIGO|Art\.|ART\.)[ \t]{1,16}(?P<num>[1-9][0-9]{0,5})\.)'
    r'º(?:-(?P<suffix>[A-Z]{1,3}))?)(?=\s|[.,;:)]|$)')


_MEMBER_ADDRESS = re.compile(r'(art|sec|par):([0-9]+(?:-[0-9]+)*[a-z]?)')
_WORDS = {
    'art': re.compile(r'(?:art(?:\.|icle|igo|icolo|[ií]culo|icolul)|статья|الفصل|madde|члан)\s*', re.I),
    'sec': re.compile(r'(?:(?:sec(?:tion|\.)|§)\s*)?', re.I),
    'par': re.compile(r'§\s*'),
}


def _member_designation(data, span, step):
    """Fill a counted member only with the same printed kind and *whole* number.

    No fallback for a text, annex, continuation, or a conflicting designation.
    Bare dotted numbers are used on section files, not article paragraphs.
    """
    address = _MEMBER_ADDRESS.fullmatch(step)
    if not address:
        return None
    start, end = span
    prefix = data[start:min(end, start + 2048)].decode('utf-8', errors='replace')
    first = prefix.lstrip('\ufeff \t\n\r\u3000\xa0').partition('\n')[0]
    if '|' in first:
        return None
    lab = printed_label(first, lang='ko' if '조' in first[:24] else '')
    if not lab:
        return None
    kind, number = address.groups()
    if kind == 'art' and lab.startswith('제'):
        a, _, b = number.partition('-')
        return lab if lab == f'제{a}조' + ('의' + b if b else '') else None
    word = _WORDS[kind].match(lab)
    if not word:
        return None
    tail = lab[word.end():]
    if not word[0]:
        return lab if tail == number + '.' else None
    if re.fullmatch(re.escape(number) + r'(?:\.?[º°])?[.:]?', tail, re.I):
        return lab
    return None


def printed_article(data, span, label, path):
    """Restore an ordinal clipped at the dot in an already identified article.

    Only complete designations at the left edge, with agreement of both
    label and terminal path component. Like the file-label convention,
    art-019-A maps to art:19a. Never search for a citation inside the text.
    """
    if not label and path:
        return _member_designation(data, span, path[-1]) or label, path
    if not label or not path or not label.endswith('.') or not path[-1].startswith('art:'):
        return label, path
    start, end = span
    m = _ORDINAL.match(data[start:min(end, start + 80)].decode('utf-8', errors='replace'))
    if not m or m['stem'] != label or path[-1] != 'art:' + m['num']:
        return label, path
    step = path[-1] + (m['suffix'] or '').lower()
    return m['label'], [*path[:-1], step]


def _kind(path):
    st = path[0] if path else ""
    u = st.split(":", 1)[0].lower()
    if st in ("pre", "pre:0", "praeambel", "vistos", "title:0"):
        return "preamble"
    if u in ANNEX:
        return "annex"
    if u in SIG or u.startswith("end-"):
        return "signature"                        # closing / signature block: a leaf, not a provision
    return "provision"


PT_ART = re.compile(r"^\W{0,6}(?:Art\.?\s*º\s*[·.]?\s*|Art\.·\s*|Art\.\s+|ARTGO\s+|ARTIGOS?\s+)(\d{1,4})\.?\s*º")


def _artno(c):
    st = c["path"][-1] if c.get("path") else ""
    if st.startswith("art:") and st[4:].isdigit():
        return int(st[4:])
    return None


def pt_recut(lines, chunks):
    """Article lines the splitter did not take as a cut ("Art.º 7.º", "Art.·16.º", "ARTGO 21.º",
    "ARTIGOS 11.º"): cut a chunk at such a line only when its number is missing from the article
    sequence and lies strictly between the chunk's article and the next one (at most 3 ahead)."""
    nums = [_artno(c) for c in chunks]
    have = {n for n in nums if n is not None}
    if len(have) < 2:
        return chunks
    out = []
    for j, c in enumerate(chunks):
        n0 = nums[j]
        if n0 is None:
            out.append(c)
            continue
        nxt = next((n for n in nums[j + 1:] if n is not None), None)
        cur = dict(c)
        for i in range(c["a"] + 1, c["b"]):
            m = PT_ART.match(lines[i])
            if not m:
                continue
            n = int(m.group(1))
            prev = _artno(cur)
            if n in have or prev is None or not (prev < n and (nxt is None or n < nxt)) or n - prev > 3:
                continue
            cur["b"] = i
            out.append(cur)
            cur = dict(path=list(c["path"][:-1]) + ["art:%d" % n], label_raw=m.group(0).strip(),
                       context=list(c.get("context") or []), a=i, b=c["b"])
            have.add(n)
        out.append(cur)
        # lines between this chunk and the next one (a division heading the splitter left
        # outside both): an article line there starts its own chunk up to the next chunk
        if j + 1 < len(chunks) and nxt is not None and chunks[j + 1]["a"] > c["b"]:
            for i in range(c["b"], chunks[j + 1]["a"]):
                m = PT_ART.match(lines[i])
                if not m:
                    continue
                n = int(m.group(1))
                prev = _artno(cur)
                if n in have or prev is None or not (prev < n < nxt) or n - prev > 3:
                    continue
                nc = chunks[j + 1]
                if cur is not c and cur["a"] >= c["b"]:
                    cur["b"] = i                  # an earlier article cut in this gap ends here
                cur = dict(path=list(nc["path"][:-1]) + ["art:%d" % n], label_raw=m.group(0).strip(),
                           context=list(nc.get("context") or []), a=i, b=nc["a"])
                out.append(cur)
                have.add(n)
    return out


def page_sections(lines, chunks):
    """Page-headed rule books (e.g. IDAPA): the splitter cut on running page lines "Section NNN Page N".
    Re-split from the first such chunk on the numbered upper-case section headings "NNN. TITLE." /
    "NNN. -- MMM. (RESERVED)" (contents lines with dotted leaders are left in the preamble)."""
    body = [c for c in chunks if c["path"] != ["pre"]]
    if not body or not all(SEC_PAGE.match(c.get("label_raw") or "") for c in body):
        return chunks
    heads = []
    for i in range(body[0]["a"], len(lines)):
        t = lines[i].strip()
        m = SEC_HEAD.match(t)
        if m and "....." not in t and m.group(3) == m.group(3).upper() and re.search(r"[A-Z]", m.group(3)):
            heads.append((i, m))
    if len(heads) < len(body):
        return chunks
    out = [dict(c, b=heads[0][0]) for c in chunks if c["path"] == ["pre"]]
    for j, (i, m) in enumerate(heads):
        n = m.group(1) + ("-" + m.group(2) if m.group(2) else "")
        lab = m.group(1) + "." + (" -- " + m.group(2) + "." if m.group(2) else "")
        out.append(dict(path=["sec:" + n], label_raw=lab, context=[], a=i,
                        b=heads[j + 1][0] if j + 1 < len(heads) else len(lines),
                        reserved=bool(RESERVED.match(m.group(3).strip()))))
    return out


def split_gap(A: bytes, gap):
    """The lines between owned pieces under a new division: its heading is the gap's first
    non-blank line; when later lines start article addresses ("Art. 183quater1."), each becomes
    its own provision piece [("provision", (s, e), label_raw, label)], other lines a note.
    Without such lines the whole gap stays the heading (as before)."""
    s0, e0 = gap
    seg = A[s0:e0].decode("utf-8")
    nl = seg.find("\n")
    if nl < 0:
        return [("heading", gap, None, None)]
    lines, pos, p = seg.split("\n"), [], s0
    for ln in lines:
        pos.append(p)
        p += len(ln.encode("utf-8")) + 1
    arts = [(k, GAP_ART.match(ln)) for k, ln in enumerate(lines) if k and GAP_ART.match(ln)]
    if not arts:
        # a heading paragraph followed by running text (a blank line, then prose): the
        # heading is the first paragraph, the rest a note, so prose is not a heading
        b = next((k for k, ln in enumerate(lines) if k and not ln.strip()), None)
        if b is not None and b <= 4 and len(seg.encode("utf-8")) - (pos[b] - s0) > 400:
            h, r = trim(A, s0, pos[b]), trim(A, pos[b], e0)
            if h and r:
                return [("heading", h, None, None), ("note", r, None, None)]
        return [("heading", gap, None, None)]
    out = [("heading", trim(A, s0, pos[1]), None, None)]
    if trim(A, pos[1], pos[arts[0][0]]):
        out.append(("note", trim(A, pos[1], pos[arts[0][0]]), None, None))
    for j, (k, m) in enumerate(arts):
        end = pos[arts[j + 1][0]] if j + 1 < len(arts) else e0
        r = trim(A, pos[k], end)
        if r:
            out.append(("provision", r, m.group(0).strip(), m.group(2)))
    return out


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
                   licence=rec.get("licence") or "not_recorded", authority=rec.get("authority") or "third_party")
        for f in ("retrieved_from", "commit", "revision", "release", "observed_on", "official_url"):
            if rec.get(f):
                acq[f] = rec[f]
        add("acquisition", acq)
    A = as_text(data)
    th = sha(A)
    rows = seen.setdefault("text_row", {})
    if th not in seen["text"]:
        seen["text"].add(th)
        blobs[th] = A
        rows[th] = dict(text_sha256=th, acquisition=aid, source_sha256=h, extractor=PARSER,
                        offset_unit="utf8-bytes", method="as_received")
        add("text", rows[th])
    elif th in rows and h != rows[th]["source_sha256"]:
        # another raw form (line ends, NFC) of a text already held: keep the raw -> normalized edge
        also = rows[th].setdefault("also_from", [])
        if not any(x["source_sha256"] == h for x in also):
            also.append(dict(source_sha256=h, acquisition=aid))
            # the second raw form is a source of its own: it gets its own text row (same normalized
            # bytes, its own source and acquisition), so the inventory finds a text for every source
            add("text", dict(text_sha256=th, acquisition=aid, source_sha256=h, extractor=PARSER,
                             offset_unit="utf8-bytes", method="as_received"))
    return h, aid, A, th


def bind_members(out, nodes, root, tid, files):
    """The member map of one tree: one row per reading position (1-based, repeats and empty files
    included), bound to its acquisition, raw bytes and normalized text. Every non-root node takes the
    member of its top-level ancestor (ext.member); each row lists that member's node keys and leaf
    spans [node_key, start, end] in creation order. files: [(path, source_sha256, acquisition,
    bytes, text_sha256)] in reading order."""
    by = {n["node_key"]: n for n in nodes}
    rk = root["node_key"]
    ths = [x[4] for x in files]
    rep = len(set(ths)) < len(ths)          # a repeated text: each member occurrence is its own space, so
    for n in nodes:                         # every node also names its member file (ext.file)
        if n is root:
            continue
        e = n.setdefault("ext", {})
        if "member" not in e or (rep and "file" not in e):
            p = n
            while p["parent_key"] != rk:
                p = by[p["parent_key"]]
            pe = p.get("ext") or {}
            if "member" not in e:
                e["member"] = pe.get("member", 1)
            if rep and "file" not in e and "file" in pe:
                e["file"] = pe["file"]
    kids = {n["parent_key"] for n in nodes}
    rows, counts = [], {}
    for pos, (path, h, aid, size, th) in enumerate(files, 1):
        own = [n for n in nodes if n is not root and n["ext"]["member"] == pos]
        rows.append(dict(route="emit", tree_id=tid, position=pos, path=path, file=os.path.basename(path),
                         acquisition=aid, source_sha256=h, bytes=size, text_sha256=th,
                         duplicate_index=counts.get(th, 0), read=True,
                         node_keys=[n["node_key"] for n in own],
                         leaf_spans=[[n["node_key"], s, e] for n in own
                                     for s, e in heading.own_spans(n, n["node_key"] in kids)]))
        counts[th] = counts.get(th, 0) + 1
    root.setdefault("ext", {})["members"] = list(range(1, len(files) + 1))
    out.setdefault("_member_map", []).extend(rows)
    return rows


TITLE_DOCS = {"2:ax": {"rubrik.md"}}   # a title file the frame lists as a document of its own


def emit(out: dict, rec: dict, data: bytes, keys, run: str) -> tuple[str, dict]:
    """Append the rows of one file to out. rec: unit, act, path (relative to the corpus root), work,
    expression, holding, licence, authority, robots_state, retrieved_from / commit / release,
    revision, observed_on, print_derived (bool: words read from a print text layer upstream)."""
    h, aid, A, th = acquisition_rows(out, rec, data)
    work, expr = rec["work"], rec["expression"]
    fmt, comps = keys.fmt_of(rec["path"]), [(th, keys.recipe(PARSER))]
    rend = keys.rendition_id(expr, fmt, comps)
    out.setdefault("rendition", []).append(dict(rendition_id=rend, work=work, expression=expr, text=th, format=fmt,
                                                components=[list(c) for c in comps]))
    digests = spec_digests()
    tid = keys.tree_id(work, expr, rend, digests)
    tree = dict(tree_id=tid, work=work, acquisition=aid, rendition=rend, root_key=None, origin="built", first_run=run,
                build_spec={"expression": expr, "digests": digests})
    out.setdefault("tree", []).append(tree)
    qual = "print_derived" if rec.get("print_derived") else "ok"
    lines, seps, fm, front, chunks, whole = layout(A.decode("utf-8"))
    off = line_offsets(lines, seps)
    bpos = lambda i: len(A) if i >= len(lines) else min(off[i], len(A))
    nodes, nxt = [], {}

    def child(kind, parent, s0, e0, basis="file_layout", **kw):
        pk = parent["node_key"] if parent else None
        o, p = _step(parent, nxt)
        n = dict(tree_id=tid, node_key=keys.node_key(tid, p), parent_key=pk, ord=o, ord_source="file_order",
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
            child(kind, root, r[0], r[1], ext=dict(ext, editorial_by="publisher"), label_source="counted")
            cur = r[1]
    stack, pk_seen = [], {}
    counts = dict(provision=0, preamble=0, annex=0, division=0, furniture=0, repealed=0, signature=0, reserved=0)
    if os.path.basename(rec["path"]) in TITLE_DOCS.get(rec["unit"], ()):
        r = trim(A, cur, len(A))
        if r and b"\n" not in A[r[0]:r[1]].strip() and r[1] - r[0] <= 600:
            # the act's printed title held as a file of its own (2:ax 1976:22 rubrik.md beside text.md): a title
            # heading, not an unlabelled provision (V8 at 5beac4d8)
            child("heading", root, r[0], r[1], label_source="counted", ext={"role": "title"})
            chunks, whole, cur = [], False, r[1]

    def _provision(n, body, lab, path):
        if lab and lab in body:
            body = body.split(lab, 1)[1]
        body = re.sub(r"^#+\s*\S*\s*", "", body.strip()) if body.startswith("#") else body
        b1 = re.sub(r"\s*<[^>]*>\s*$", "", body.replace("\n", " ")).strip()   # trailing "<AR ...>" source note
        if len(b1) < 80 and REPEALED.match(b1):
            n["state_printed"] = "repealed_marker"
            counts["repealed"] += 1
        base = sha((work + "|" + "/".join(path)).encode())[:20]
        first = pk_seen.setdefault(base, n)
        n["ext"]["provision_candidate"] = candidate(rec["unit"], base)
        if first is not n:
            for x in (first, n):
                x["ext"]["identity_pending"] = "address_collision"
    for i, c in enumerate(chunks):
        nxa = bpos(chunks[i + 1]["a"]) if i + 1 < len(chunks) else len(A)
        a = max(bpos(c["a"]), cur)
        e = len(A) if i + 1 == len(chunks) else max(min(bpos(c["b"]), nxa), a)
        ctx = c["context"]
        keep = 0
        while keep < len(stack) and keep < len(ctx) and stack[keep][0] == ctx[keep]:
            keep += 1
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
                if gap and j == len(ctx) - keep - 1:
                    for gk, gr, glab, gnum in split_gap(A, gap):
                        if gk != "provision":
                            child(gk, d, gr[0], gr[1], label_source="counted")
                            continue
                        gp = ctx + ["art:" + gnum]
                        glab, gp = printed_article(A, gr, glab, gp)
                        gn = child("provision", d, gr[0], gr[1], ext={"path": gp, "path_source": "division_gap"},
                                   label_raw=glab, label_source="text")
                        counts["provision"] += 1
                        _provision(gn, A[gr[0]:gr[1]].decode("utf-8").strip(), glab, gp)
            gap = None
        elif gap:
            a = gap[0]                            # e.g. a "## Article" marker line: part of this chunk
        par = stack[-1][1] if stack else root
        r = trim(A, a, e)
        if not r:
            continue
        from . import embedded
        last = i + 1 == len(chunks)
        if whole:
            # Some collections have both per-article directories and loose
            # full texts. Use the same guarded article frame on the latter.
            ps = embedded._framed_run(A, *r, "provision", c["path"])
            if not ps and len(chunks) == 1:
                ps = embedded.loose_order(A, *r, c, rec)
            if ps and all(p["kind"] in ("provision", "enacting_words", "preamble", "signature", "heading", "note", "furniture")
                          for p in ps) and embedded._covers(A, *r, ps):
                ps = embedded.partition_members(A, *r, "provision", c, ps, last=last, unit=rec["unit"])
                for p in ps:
                    k, lab = p["kind"], p.get("label")
                    n = child(k, par, p["s"], p["e"], label_source="text" if lab else "counted")
                    for sub in p.get("children", ()):
                        child(sub["kind"], n, sub["s"], sub["e"], label_source="counted")
                    if k in counts:
                        counts[k] += 1
                    if k == "provision":
                        lab, addr = printed_article(A, (p["s"], p["e"]), lab, p["path"])
                        n["label_raw"], n["ext"] = lab, {"path": addr}
                        _provision(n, A[p["s"]:p["e"]].decode("utf-8"), lab, addr)
                whole = False
                cur = r[1]
                continue
        k = "provision" if whole else _kind(c["path"])
        parts = embedded.partition_members(A, *r, k, c, last=last, unit=rec["unit"])
        extent = r
        if parts:
            r = (parts[0]["s"], parts[0]["e"])
        if k == "provision" and not c.get("reserved"):
            lab, addr = printed_article(A, r, c.get("label_raw"), c["path"])
            c = dict(c, label_raw=lab, path=addr)
        n = child(k, par, r[0], r[1], ext={"path": c["path"]})
        if c.get("reserved"):
            n["state_printed"] = "reserved"       # "NNN. (RESERVED)": a placeholder, not counted as a provision
            counts["reserved"] += 1
        else:
            counts[k] += 1
        lab = c.get("label_raw")
        if lab and lab.encode("utf-8") in A[r[0]:r[1]]:
            n["label_raw"], n["label_source"] = lab, "text"
        else:
            n["label_source"] = "counted"
        if k == "provision" and not c.get("reserved"):
            _provision(n, A[r[0]:r[1]].decode("utf-8").strip(), lab, c["path"])
            hd = heading.heading_span(A, r[0], r[1], n.get("label_raw"))
            if hd:
                child("heading", n, hd[0], hd[1], label_source="counted", ext={"role": "provision_heading"})
        for part in (parts or [])[1:]:
            n = child(part["kind"], par, part["s"], part["e"], label_source="counted")
            if part["kind"] in counts:
                counts[part["kind"]] += 1
            for sub in part.get("children", ()):
                child(sub["kind"], n, sub["s"], sub["e"], label_source="counted")
        cur = extent[1]
    tail = trim(A, cur, len(A))
    if tail:
        child("furniture", root, tail[0], tail[1], label_source="counted")
        counts["furniture"] += 1
    # page numbers and running heads printed inside a provision (common/page_furniture.py), held as furniture
    counts["furniture"] += page_furniture.carve(nodes, A, th, child, trim, labelled=True)
    hull = {}
    for n in reversed(nodes):                     # children come after their parents
        if n["kind"] == "division" and n["node_key"] in hull:
            n["segments"] = [[th, hull[n["node_key"]][0], hull[n["node_key"]][1], None]]
        s0, e0 = n["segments"][0][1], n["segments"][0][2]
        pk = n["parent_key"]
        if pk and s0 < e0:
            a0, b0 = hull.get(pk, (s0, e0))
            hull[pk] = (min(a0, s0), max(b0, e0))
    heading.mark_roles(nodes)
    for n in nodes:
        del n["_p"]
    tree["root_key"] = root["node_key"]
    bind_members(out, nodes, root, tid, [(rec["path"], h, aid, len(data), th)])
    out.setdefault("node", []).extend(nodes)
    st = dict(nodes=len(nodes), provisions=counts["provision"], whole_text=whole, references=0,
              unparsed=0, divisions=counts["division"], annexes=counts["annex"], preamble=counts["preamble"],
              repealed_marker=counts["repealed"], front_matter=bool(fm),
              signature=counts["signature"], reserved=counts["reserved"])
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
