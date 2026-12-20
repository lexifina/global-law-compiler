"""Per-unit line readings that some sub-national indexes were built with (index META.json "line_shim").

The landing adapter must read the same provision marks as the index it reconciles with, so the readings are
mirrored here (the shared engine does not carry them yet; request FR-L19-10). Source of the semantics: the
lane-local reading used by the sub indexer (lane L19 shim.py, sha256
73da13a2f23c9a0b6ed35b45ca1c446cd2638c2a7c64c10c8042646515da84c2). Nothing here is imported from that file.

pt_md: Brazilian state files written as a heading line '## Art. 1º' followed by the body line 'Art. 1º ...'.
  Only the heading line starts an article ('## Art. 12-A' is article 12-A); once a heading line was seen in the
  file, a body 'Art. N' line is text. Before any heading line, a body 'Art. Nº' line starts article N with the
  ordinal sign read as the separator.
en_dash: South Australian drafting, '12A—Heading' (number, em dash, capitalised heading under 200 characters).
ko: Korean local units, '## 제N조(heading)' (조의M -> N-M); a '## 부칙' line (addenda, also '## 부칙(...)' and
  '## 부칙<...>') opens an addenda block sch:1, sch:2, ... in file order, and 제N조 lines after the first 부칙 stay in
  the addenda text (they are the addenda's own articles, not main article numbers). Basis: the local Korean indexes
  were built with lane L20b ko.py (sha256 ab70e67e66752ea319fbfcf431134c091aef5f40ff6bb6b4d6d0ae3971c6ba4e), which
  replaces the engine's split for language ko; their META.json records line_shim null. Applied when the index
  META.json names the reading or index_reading shows it (index labels 제N조, META line_shim null). es_ord: carried for completeness (no unit of this family uses it).
ja: Japanese local ordinances and rules (reiki layout): an article line is '第N条' (also '## 第N条', '第N条のM' -> N-M,
  '第N条のMのK' -> N-M-K; digits ASCII, full-width or kanji) standing alone or followed by a space (U+3000 or ' ')
  and its text; a line where the designation runs on into other words ('第3条第2項中「…」', '第3条から第5条まで',
  '第3条の規定') is a cross-reference, not an article. '第N編/章/節/款' lines (under 60 characters) are structure
  (part, chap, div, subdiv). A '附則' / '附　則' / '付則' line, alone or with its amending instrument in brackets
  and an optional '抄', opens a supplementary-provisions block sch:1, sch:2, ... in file order (as ko addenda); its
  numbered paragraphs and articles stay inside it. The caption line in brackets printed before an article
  ('（趣旨）') is that article's caption (layout()). A '目次' line opens a contents list: nothing is read until the
  list's first entry recurs (the body's first heading) or an article line comes. Once a '## 第N条' heading line
  was seen in a file, a plain '第N条　…' line is the article's text (as pt_md). Basis: the reiki texts themselves (spot files
  japan-nagawa-city-law ordinance 2005 c2607-203505-95383355, japan-miyagi-kawasaki-city-law regulation 2023
  c2607-043249-82747449, and a census of 300 files); the shared engine's classify_line reads no Japanese
  designation, and the units' indexes record one provision per act. Applied by index_reading to units whose
  langs is ['ja'] and whose META.json names no reading. Lines it does not read are not classified at all.
The stored text is never changed; only the classification of a line is."""
import contextlib
import re

KINDS = ("pt_md", "en_dash", "ko", "es_ord", "ja")
ACTIVE = [None]             # the reading in force inside using() (layout() reads it for ja)
_JN = r"([0-9\uff10-\uff19\u3007\u4e00\u4e8c\u4e09\u56db\u4e94\u516d\u4e03\u516b\u4e5d\u5341\u767e\u5343]+)"
_JA = re.compile(r"^\s*(?:#{1,6}\s*)?第\s?" + _JN + r"\s?条(?:の" + _JN + r")?(?:の" + _JN + r")?(?:[\u3000 ]+(.*))?$")
_JA_DELETE = re.compile(r"^\s*(第" + _JN + r"条(?:から第" + _JN + r"条まで|及び第" + _JN + r"条))[ 　]+削除\s*$")
_JA_ST = re.compile(r"^\s*(?:#{1,6}\s*)?第\s?" + _JN + r"\s?([編章節款])(?:[\u3000 ]+(.{0,50}))?\s*$")
_JA_ADD = re.compile(r"^\s*(?:#{1,6}\s*)?[附付][\u3000 ]*則[\u3000 ]*(?:[（(][^）)]{0,80}[）)])?[\u3000 ]*(?:抄)?\s*$")
_JA_UNIT = {"編": "part", "章": "chap", "節": "div", "款": "subdiv"}
_KD = {c: i for i, c in enumerate("〇一二三四五六七八九")}


def ja_int(t):
    """'12', '１２', '十二', '百五' -> '12', '12', '12', '105' (the number as ASCII digits)."""
    t = t.translate({0xff10 + i: 0x30 + i for i in range(10)})
    if t.isdigit():
        return str(int(t))
    if all(c in _KD for c in t):
        return str(int("".join(str(_KD[c]) for c in t)))
    n, cur = 0, 0
    for c in t:
        if c in _KD:
            cur = _KD[c]
        else:
            n += (cur or 1) * {"十": 10, "百": 100, "千": 1000}[c]
            cur = 0
    return str(n + cur)
_KO = re.compile(r"^\s*#{1,6}\s*제\s?(\d+)\s?조(?:의\s?(\d+))?\s*(.*)$")
_KO_ADD = re.compile(r"^##\s+부\s*칙(?=\s|\(|<|〈|（|$)")
KO_ADDENDA = "addenda"      # placeholder number of a '## 부칙' block; layout() numbers the blocks 1.. in file order
_SA = re.compile(r"^\s*(\d{1,4}[A-Z]{0,3})\u2014([A-Z].{0,190})$")
_PT = re.compile(r"^\s*#{1,6}\s*Art\.?\s?(\d+)\s?[º°o]?\s?(?:-\s?([A-Z]{1,2}))?\.?\s*$")
_PTB = re.compile(r"^\s*Art\.?\s?(\d+)\s?[º°o]?\s?(?:-\s?([A-Z]{1,2})\b)?")
_ES = re.compile(r"^(\s*(?:#{1,6}\s*)?(?:\*\*)?\s*art(?:[íi]culo|\.)?\s{0,3}\d+)\s?[º°]", re.I)


def make(kind, orig):
    """A classify_line replacement for one file (state: last heading article seen)."""
    if kind not in KINDS:
        raise ValueError("unknown line reading %r" % kind)
    last = [None]
    toc = [None, True]          # ja: contents list (None: none seen; "": opened; entry: first entry), still open

    def f(line):
        if kind == "ja":
            t = line.strip().lstrip("#").strip()
            if toc[0] is None and t in ("目次", "目　次"):       # a contents list: its entries start nothing
                toc[0] = ""
                return None
            if toc[0] == "":                                    # its first entry, repeated where the body starts
                if t:
                    toc[0] = t
                return None
            if toc[0] and toc[1]:
                if t != toc[0] and not _JA.match(line):
                    return None
                toc[1] = False
            if _JA_ADD.match(line):
                return "sch", KO_ADDENDA, line.strip().lstrip("#").strip(), ""
            deleted = _JA_DELETE.fullmatch(line)
            if deleted:  # One printed designation, even among markdown article markers.
                link = "-to-" if deleted[3] else "-and-"
                return "art", ja_int(deleted[2]) + link + ja_int(deleted[3] or deleted[4]), "削除", "."
            m = _JA.match(line)
            if m:
                n = "-".join(ja_int(g) for g in m.groups()[:3] if g)
                if line.lstrip().startswith("#"):
                    last[0] = n
                elif last[0] is not None:                       # '## 第1条' heading over '第1条　text': text
                    return None
                return "art", n, (m.group(4) or "").strip(), "."
            m = _JA_ST.match(line)
            if m:
                return _JA_UNIT[m.group(2)], ja_int(m.group(1)), (m.group(3) or "").strip(), "."
            return None
        if kind == "ko":
            if _KO_ADD.match(line):   # addenda block: annex-like; the splitter keeps its 제N조 lines inside it
                return "sch", KO_ADDENDA, line[3:].strip(), ""
            m = _KO.match(line)
            if m:
                return "art", m.group(1) + (f"-{m.group(2)}" if m.group(2) else ""), m.group(3), "."
        elif kind == "en_dash":
            m = _SA.match(line)
            if m:
                return "art", m.group(1), m.group(2), "."
        elif kind == "pt_md":
            m = _PT.match(line)
            if m:
                last[0] = m.group(1) + (f"-{m.group(2)}" if m.group(2) else "")
                return "art", last[0], "", ""
            b = _PTB.match(line)
            if b:
                if last[0] is not None:
                    return None
                if re.match(r"\s?[º°]", line[b.end(1):]):
                    return ("art", b.group(1) + (f"-{b.group(2)}" if b.group(2) else ""),
                            re.sub(r"^\s?[º°]\s?(?:-\s?[A-Z]{1,2}\b)?\.?", "", line[b.end(1):]), ".")
        elif kind == "es_ord" and ("º" in line[:40] or "°" in line[:40]):
            line = _ES.sub(lambda m: m.group(1), line, 1)
        return orig(line)
    return f


@contextlib.contextmanager
def using(kind, *modules):
    """Within the block, modules' classify_line is the reading `kind` (fresh state); restored afterwards.
    kind None: nothing changes."""
    if not kind:
        yield
        return
    saved = [(m, m.classify_line) for m in modules]
    f = make(kind, saved[0][1])
    prev = ACTIVE[0]
    try:
        ACTIVE[0] = kind
        for m in modules:
            m.classify_line = f
        yield
    finally:
        ACTIVE[0] = prev
        for m, g in saved:
            m.classify_line = g


INDENT_FAST = 40


def indent_fast(base):
    """base (the engine's classify_line) on the line without its leading indentation when that indentation is
    INDENT_FAST characters or more. The engine's patterns begin '^\\s*', so the result is the same; on lines
    indented by thousands of spaces (column layouts from print) the engine call takes about half a second, the
    stripped call microseconds. Lines with Arabic-Indic digits in their first 40 characters keep the engine call
    (the engine translates those digits by position)."""
    def f(line):
        k = len(line) - len(line.lstrip())
        if k < INDENT_FAST:
            return base(line)
        s = line[k:]
        if any("\u0660" <= ch <= "\u06f9" for ch in s[:40]):
            return base(line)
        return base(s)
    f.base = base
    return f


@contextlib.contextmanager
def fast_lines(*modules):
    """Within the block, modules' classify_line is indent_fast(engine classify_line); restored afterwards."""
    saved = [(m, m.classify_line) for m in modules]
    f = indent_fast(saved[0][1])
    try:
        for m in modules:
            m.classify_line = f
        yield
    finally:
        for m, g in saved:
            m.classify_line = g


_KO_LABEL = re.compile(r"^제\s?\d+\s?조(?:의\s?\d+)?$")


def index_reading(index_dir, langs, meta_shim):
    """The line reading of a unit whose index META.json names none (line_shim null) but whose provisions table
    shows it: a Korean unit (langs has 'ko') whose index labels are 제N조 article designations was split at
    '## 제N조(...)' heading lines, which the shared engine's classify_line does not read. Returns (kind, basis);
    (None, basis) when the index does not show the reading. Reads one column of provisions.parquet."""
    if meta_shim:
        return meta_shim, "index META.json line_shim"
    if list(langs or []) == ["ja"]:
        return "ja", ("index META.json line_shim null; langs ja; the shared engine reads no Japanese article "
                      "designation (第N条) and the index records whole-act provisions; reading ja from the texts")
    if "ko" not in (langs or []):
        return None, "index META.json line_shim null"
    import pyarrow.parquet as pq
    labs = [l for l in pq.read_table(index_dir + "/provisions.parquet", columns=["label_raw"])
            .column("label_raw").to_pylist() if l]
    n = sum(1 for l in labs if _KO_LABEL.match(l))
    if labs and 2 * n >= len(labs):
        return "ko", ("index META.json line_shim null; index provisions labels 제N조 %d of %d labelled rows "
                      "(reading not recorded in META)" % (n, len(labs)))
    return None, "index META.json line_shim null; index labels 제N조 %d of %d" % (n, len(labs))
