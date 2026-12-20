"""F2A adapter: one tree per landing act folder (one file per provision).

build_act(unit, act_row, files) -> dict of table rows (source, acquisition, text, rendition, tree, node,
index_act) plus "_blobs" {sha: bytes} and "_stats".  unit: {"unit", "part", "root", "licence",
"corpus_repo", optional "commit", "retrieved_from", "retrieved_at", "file_times" {path: UTC instant},
"authority", "robots_state", "observed_on"};
act_row: {"act_id", "corpus_path", "title", "official_url"}; files: {file name: bytes} as held in the folder
(index.txt and the json/title metadata included; they are read for order, never as provisions).

Layout read (measured in the F2A units): index.txt gives the reading order; pre/preamble files hold the
title, purpose and enacting words; each other file holds one provision whose designation, when printed,
opens its first line.  A provision file that runs on into a following designation of the same level that
has no file of its own in the folder is split there (path-blind: the designations are read from the words).
A text.md alone holds the whole act and is split by the engine's text splitter.  Keys are not set here:
run.finish() computes content and subtree keys with the validator's Index."""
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
from lawlint.adapters.core import split_text      # noqa: E402

from . import addresses, labels                                # noqa: E402
from . import members as member_replay              # noqa: E402
from ..common import boundaries  # noqa: E402
from ..common.furniture import place_date_line, trailing_for  # noqa: E402
from ..common import page_furniture  # noqa: E402
from ..common.span_close import DEFAULT_TRAILING, close_span  # noqa: E402
from ..common.heading_sets import headings_for  # noqa: E402
from ..common.line_coordinates import line_coordinates  # noqa: E402

ADAPTER_VERSION = "0.1.0"
PARSER = "landprov/" + ADAPTER_VERSION
MEDIA = "text/markdown"
# media type of a held file by its extension (a .txt file is plain text; a .md file marked text)
MEDIA_OF = {".txt": "text/plain", ".md": "text/markdown", ".pdf": "application/pdf", ".html": "text/html"}
RECIPE = "landprov@" + ADAPTER_VERSION   # the recipe of each rendition component (identity/1: name@version)
_HERE = os.path.dirname(os.path.abspath(__file__))
META_FILES = {"index.txt", "meta.json", "title.md", "toc.json", "README.md",   # README.md: title card (lv-local)
              "dataset-license.txt"}   # the publisher's data licence (2:sa): not act text
# long-title (au-qld, au-nsw) and encabezado (ar-b): the index gives these files the path ['pre'] (census
# over all 16 units: every such file is pre, none is body); held as preamble nodes
PRE_STEMS = {"pre", "preamble", "preambulo", "preámbulo", "ievads", "序言", "前言", "long-title", "encabezado"}
TOC_STEMS = {"toc", "contents", "目录", "目錄", "indice", "índice", "saturs"}
WHOLE_STEMS = {"text", "body", "full", "texto"}
# a whole-text file named by a content hash (de local units: text-8877be9310.md)
WHOLE_HASHED = re.compile(r"^(text|body|full|texto)-[0-9a-f]{8,}$")
SOURCE_RENDITIONS = {"source.html", "source.htm"}   # fetched page beside text.txt (tr local)
# a title file (br-sp: 000-titulo.md holds the act's title, summary and enacting words; the index gives it
# the path ['title:0']): a preamble, never a provision
TITLE_STEM = re.compile(r"^\d*-?t[ií]tulo$")
# a file whose only line is the heading of a Part, Division, Chapter or Subdivision (au-nsw pt-001.md:
# "# Part 1 Preliminary"): the designation word, its number or letter, then heading words with no closing stop
HEADING_ONLY = re.compile(r"^[\s#*]*(Part|Division|Chapter|Subdivision)\s+(\d+[A-Za-z]{0,2}|[IVXLC]+|[A-Z])"
                          r"(\s+.*?(?<![.;:,]))?[\s*]*$")
SIG_STEMS = {"firma", "firmas", "sig", "signature", "signatures", "paraksts", "署名"}
# the source page's record card captured after the last point (likumi.lv "Tiesību akta pase" block): not act text
FURNITURE = re.compile(r"^\s*(Tiesību akta pase)\s*$")
# words of an instrument that amends another (cr municipal reforms: "Se reforma el artículo 8 ... para que se lea
# así:", "Modificación de artículos:"): the article lines after them are the amended text it carries
# a contents entry: a dot leader to the line's end or a page number (Artículo 1. Objetivo. ........ 3)
LEADER = re.compile(r"(\.{4,}|…{2,}|(\s\.){3,})\s*\d*\s*$")
# an article designation followed by the act it belongs to (Artículo 34 de la Ley General de Control Interno):
# a reference, not an article opening
ES_REF = re.compile(r"^\s*,?\s*(de|del)\s+(la\s+|el\s+)?(ley|c[óo]digo|reglamento|constituci[óo]n|decreto)\b", re.I)
# a line that opens with an article designation of another act or a further part of this one (Article 5 of
# Protocol 31 to the Agreement shall be amended, Article 58 of Regulation (EU) 2016/1628 is replaced): a
# sentence, not an article opening
EN_REF = re.compile(r"^[\s#*]*article\s+\d+[a-z]{0,2}(\s*\(\d+[a-z]?\))?\s+(of|to|in)\s+(the\s+|this\s+|that\s+)?"
                    r"(protocol|regulation|directive|decision|implementing|delegated|council|commission|agreement|"
                    r"treaty|convention|act|annex|code|statute|rules)\b", re.I)
AMEND_LEAD = re.compile(r"\b(reforma\w*|reformen|modifica\w*|adiciona\w*|se\s+lean?|l[ée]ase)\b", re.I)
ANNEX = re.compile(r"^(ann|annex|anexo|anexos|sch|schedule|app|appendix|pielikums|附件|附表)(\b|[-_\d])", re.I)
# characters that continue a reference after an article designation (第38条第1項, 第5条及び, 第3条の規定):
# a line opening so is not an article line
REF_CONT_WORD = set("項号及又若、・，,中にをはがと乃から")
# a chain of further designations closed by the line's end, a space or a joining word (第38条第1項第1号, 第5条第2項に);
# 第11条第1号被保険者は opens article 11 (a term that begins with 第1号)
_N = r"[0-9０-９一二三四五六七八九十百]+"
JOINT_ONE = re.compile(r"(及び|・|から)第(%s)条(?:まで)?" % _N)
REF_CHAIN = re.compile(r"^(?:第%s[項号](?:の%s)?)+(?:$|[ \t\u3000]|[、，,及又若中にをはがとのから])" % (_N, _N))
# articles printed jointly on one line (第19条及び第20条　削除, 第3条から第5条まで　削除): an article line
JOINT = re.compile(r"^(?:及び|・)第[0-9０-９一二三四五六七八九十百]+条(?:の[0-9０-９一二三四五六七八九十]+)?[ \t\u3000]"
                   r"|^から第[0-9０-９一二三四五六七八九十百]+条(?:の[0-9０-９一二三四五六七八九十]+)?まで[ \t\u3000]")
# a signing line of a body (For the Regional Steering Committee, On behalf of the Council): short, no closing stop
SIGN_LINE = re.compile(r"^[\s#*]*(for|on behalf of)\s+the\s+[^.;:,]{3,70}\s*$", re.I)
TOC_LINE = re.compile(r"^[\s#*]*(目\s*录|目\s*錄|目\s*次|contents|table of contents|tabla de contenidos?|contenidos?|índice|indice|saturs)\s*$", re.I)
ENACT = re.compile(r"^[\s#*]*(be it enacted|resolved by|the congress (of the united states )?enacts|"
                   r"la asamblea legislativa|decreta|nolemj|pieņemt|saeima ir pieņēmusi)", re.I)
# the enacting formula of a Brazilian state or municipal act ("O GOVERNADOR DO ESTADO DE SÃO PAULO:", then
# "Faço saber que a Assembleia Legislativa decreta e eu promulgo a seguinte lei:"), printed after the title lines
BR_ENACT = re.compile(r"^[\s#*]*(O GOVERNADOR|A GOVERNADORA|O PREFEITO|A PREFEITA|O PRESIDENTE|A PRESIDENTE|"
                      r"O VICE-GOVERNADOR|Fa[çc]o saber|FA[ÇC]O SABER)\b")
REPEALED = re.compile(r"^\W*(\S+\s+){0,3}\(?(repealed|derogad[oa]s?|anulad[oa]s?|izslēgts|zaudējis spēku|"
                      r"删除|废止)\)?\W*$", re.I)


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _impl():
    h = hashlib.sha256()
    for f in sorted(os.listdir(_HERE)):
        if f.endswith(".py"):
            h.update(f.encode() + b"\0" + open(os.path.join(_HERE, f), "rb").read())
    return h.hexdigest()


IMPL = _impl()


def _digest(obj):
    import json
    return sha(json.dumps(obj, sort_keys=True, ensure_ascii=False, default=sorted).encode())


def _file_sha(path):
    return sha(open(path, "rb").read())


# identity/1 build specification: exactly four digests (schema, adapter, rules, labels); no time or run
BUILD_SPEC = {
    "schema": _file_sha(os.path.join(os.path.dirname(os.path.dirname(_HERE)), "tests", "glcv", "spec.py")),
    "adapter": IMPL,
    "rules": _digest({"meta": META_FILES, "pre": PRE_STEMS, "toc": TOC_STEMS, "whole": WHOLE_STEMS,
                      "whole_hashed": WHOLE_HASHED.pattern, "sig": SIG_STEMS, "furniture": FURNITURE.pattern,
                      "annex": ANNEX.pattern, "toc_line": TOC_LINE.pattern, "enact": ENACT.pattern,
                      "repealed": REPEALED.pattern, "media": MEDIA_OF, "recipe": RECIPE}),
    "labels": _file_sha(os.path.join(_HERE, "labels.py")),
}


def as_text(data: bytes) -> bytes:
    """NFC of the UTF-8 source with CR LF / CR made LF (the C01 replay rule)."""
    s = data.decode("utf-8")
    return unicodedata.normalize("NFC", s.replace("\r\n", "\n").replace("\r", "\n")).encode("utf-8")


def line_offsets(lines):
    """Byte offset of each line of s.split("\\n") (lines already LF-normalised): the UTF-8 starts of the
    shared common/line_coordinates in 'lf' mode."""
    return line_coordinates("\n".join(lines), mode="lf")[2]


def trim(A: bytes, s: int, e: int):
    while s < e and A[s:s + 1] in (b" ", b"\n", b"\t"):
        s += 1
    while e > s and A[e - 1:e] in (b" ", b"\n", b"\t"):
        e -= 1
    return (s, e) if s < e else None


def stem_of(name):
    return name.rsplit(".", 1)[0] if "." in name else name


def file_role(name):
    st = stem_of(name).lower()
    if st in PRE_STEMS or TITLE_STEM.match(st):
        return "preamble"
    if st in TOC_STEMS:
        return "toc"
    if st in WHOLE_STEMS or WHOLE_HASHED.match(st):
        return "whole"
    if st in SIG_STEMS:
        return "signature"
    if ANNEX.match(st):
        return "annex"
    return "provision"


def _rendition_of_txt(n, files):
    """Why a fetched page is not read: the same act's text is held beside it as a .txt file taken from it
    (tr local: summary.html beside summary.txt; source.html beside text.txt). None when it is read."""
    low = n.lower()
    if not (low.endswith(".html") or low.endswith(".htm")):
        return None
    if stem_of(n) + ".txt" in files:
        return "the text of this page is held beside it as %s.txt" % stem_of(n)
    if n in SOURCE_RENDITIONS and "text.txt" in files:
        return "the text of this page is held beside it as text.txt"
    return None


def renditions_not_read(files):
    """[(file, why)] of held files that are neither metadata nor read as text: a page whose text is held
    beside it as .txt, and a .txt reading made from page images ("ocr" in its name)."""
    out = []
    for n in sorted(files):
        if n in META_FILES or n.endswith(".json"):
            continue
        if n.lower().endswith(".txt") and "ocr" in n.lower():
            out.append((n, "a reading made from page images; not marked as read from print here"))
            continue
        why = _rendition_of_txt(n, files)
        if why:
            out.append((n, why))
    return out


def reading_order(files):
    """Text files in index.txt order, then any other held text file by name. -> (names, ord_source)."""
    # a .txt file is act text (2:pk body.txt), except a reading made from page images (name with "ocr"):
    # those words are not marked as read from print here, so the file is left out (an empty act if alone)
    # A fetched page whose text is held beside it as .txt is not read a second time (renditions_not_read).
    skip = {n for n, _ in renditions_not_read(files)}
    texts = [n for n in files if n not in META_FILES and not n.endswith(".json") and n not in skip]
    idx = files.get("index.txt")
    if idx is not None:
        listed = [l.strip() for l in idx.decode("utf-8", "replace").split("\n") if l.strip()]
        listed = [n for n in dict.fromkeys(listed) if n in files and n in texts]
        if listed:
            return listed + sorted(n for n in texts if n not in listed), "contents_list"
    return sorted(texts), "label_ordering"


def _cn_division(t):
    t = t.strip(' #*\t\n\r\u3000')
    return bool(len(t) <= 40 and re.match('第[一二三四五六七八九十百]+[章编节節編]', t)
                and not re.search('[。；，：、.,;:]', t))


def _cn_heading_member(nm):
    return '-zz-heading-' in nm and nm.startswith(('chap-', 'part-', 'div-'))


def heading_only(lines, nm=''):
    """A heading member may wrap onto continuation lines, but never over an article."""
    body = [ln for ln in lines if ln.strip()]
    if _cn_heading_member(nm) and 1 <= len(body) <= 3 and _cn_division(body[0]):
        return sum(len(t.strip()) for t in body) <= 40 and all(
            re.match('[一-龥]', t.strip()) and not labels.line_label(t) and not re.search('[。；，：.:]', t)
            for t in body[1:])
    return len(body) == 1 and bool(HEADING_ONLY.match(body[0]))


def first_label(lines):
    for i, ln in enumerate(lines):
        if ln.strip():
            return i, labels.line_label(ln)
    return None, None


def _quoted_lines(lines):
    """Balanced block introduced by a colon. Do not carry an open quote past EOF."""
    ends = {"'": "'", '"': '"', '‘': '’', '“': '”', '«': '»'}
    previous, closing, start = '', None, 0
    for i, line in enumerate(lines):
        t = line.strip()
        if not t:
            continue
        if closing is None and previous.endswith(':') and t[0] in ends:
            start, closing = i, ends[t[0]]
        if closing and t.rstrip('.,;:').endswith(closing) and (i > start or len(t) > 1):
            yield from range(start, i + 1)
            closing = None
        previous = t


def split_points(lines, own, owned_keys):
    """0-based lines where a further provision of the file's own level opens: its designation follows the
    file's own in number, is not repeated, and has no file of its own in the act folder; a bare number
    with no designation word opens one only as the next number."""
    if not own:
        return []
    u, d = labels.unit_of(own[0]), labels.depth(own[0])
    if u not in ("art", "pt", "trans", "sec"):
        return []
    last, last_key = _num(own[0]), own[0]
    out, seen = [], {own[0]}
    i0, _ = first_label(lines)
    quoted = set(_quoted_lines(lines))
    for i in range(i0 + 1, len(lines)):
        if i in quoted:
            continue
        lab = labels.line_label(lines[i])
        if not lab or labels.unit_of(lab[0]) != u or labels.depth(lab[0]) != d:
            continue
        if EN_REF.match(lines[i]) or (lab[1] and ES_REF.match(lines[i].strip()[len(lab[1]):])):
            continue
        k, n = lab[0], _num(lab[0])
        if k in owned_keys and not _cjk_sequel(lines[i], lab, n, last, owned_keys):
            continue
        if k in seen or n is None or last is None or n <= last and \
                not (u == "sec" and _sec_order(k) > _sec_order(last_key)):
            continue
        # a line that opens with a bare number ("1923 Act ...", "4110 Uzkrājumi ...", "32 Prokuratūra |"): a
        # year, code or table row as often as a provision; it opens one only as the very next number
        if lab[1] and lab[1].isdigit() and lines[i].lstrip().startswith(lab[1] + " ") and n != last + 1:
            continue
        out.append((i, lab))
        seen.add(k)
        last, last_key = n, k
    return out


# words after a CJK article designation that make the line a reference to it, not its opening
CJK_REF_AFTER = re.compile(r"^(?:规定|規定|所称|所稱|的|之|款|项|項|和|及|、|至|到|或|中|第)")


def _cjk_sequel(line, lab, n, last, owned_keys):
    """A CJK article line ("第十五条　…") whose designation another file of the folder holds: it still opens a
    provision of this file when it starts the line, is followed by a space and text, not by words that
    make it a reference ("第十五条规定的"), continues this file's numbers (the next, or the one after an
    unread designation), and its line differs from the first line of every file holding that designation
    (a folder of a gazette issue holds several instruments, each with its own article files)."""
    raw = lab[1]
    if not raw.startswith("第") or n is None or last is None or n not in (last + 1, last + 2):
        return False
    t = line.lstrip(" \t\u3000#*")
    if not t.startswith(raw):
        return False
    rest = t[len(raw):]
    if not rest[:1] in ("\u3000", " ", "\t") or not rest.strip() or CJK_REF_AFTER.match(rest.strip()):
        return False
    firsts = owned_keys.get(lab[0], ()) if isinstance(owned_keys, dict) else ()
    return isinstance(owned_keys, dict) and line.strip() not in firsts


def _sec_order(key):
    """Order of a dotted section number (sec:1101.652 < sec:1101.653): its parts as numbers."""
    v = key.split(":", 1)[1].split("-")[0]
    return tuple(int(re.match(r"\d+", x).group(0)) for x in v.split("."))


def _num(key):
    v = key.split(":", 1)[1].split("-")[0].split(".")[0]
    return int(v) if v.isdigit() else None


def _art_order(key):
    """Order of an article designation with its branch numbers (art:14 < art:14-2 < art:14-3 < art:15):
    (main, branch, ...) as numbers; None when the main number is not one."""
    n = _num(key)
    if n is None:
        return None
    rest = key.split(":", 1)[1].split(".")[0].split("-")[1:]
    return (n,) + tuple(int(x) for x in rest if x.isdigit())


def blocks(lines, a, b):
    """Maximal runs of non-blank lines in [a, b) -> list of (start, end) 0-based line ranges."""
    out, i = [], a
    while i < b:
        if not lines[i].strip():
            i += 1
            continue
        j = i
        while j < b and lines[j].strip():
            j += 1
        out.append((i, j))
        i = j
    return out


class Tree:
    """Node rows of one act tree; ords are kept dense per parent."""

    def __init__(self, keys, tid):
        self.keys, self.tid, self.nodes, self.nxt = keys, tid, [], {}

    def add(self, kind, parent, th, s, e, ord_source="file_order", basis="file_layout", **kw):
        pk = parent["node_key"] if parent else None
        o = self.nxt.get(pk, 0) + 1
        self.nxt[pk] = o
        p = (parent["_p"] + [o]) if parent else []       # identity/1: the root's path is empty
        n = dict(tree_id=self.tid, node_key=self.keys.node_key(self.tid, p), parent_key=pk, ord=o,
                 ord_source=ord_source, kind=kind, segments=[[th, s, e, None]], basis=basis,
                 state_printed="text", quality="ok", label_source="counted", _p=p)
        n.update(kw)
        self.nodes.append(n)
        return n


AR_ENACT = re.compile(r"^[\s#*]*EL SENADO Y\s*C[ÁA]MARA DE DIPUTADOS\b")


def _preface_runs(T, c, th, A, lines, off, a, b, ext, bl):
    """Known layouts where neither blank lines nor a single initial title
    delimit the operative material. Return False for ordinary block handling."""
    bp = lambda i: off[i] if i < len(lines) else len(A)
    live = [i for i in range(a, b) if lines[i].strip()]
    if not live:
        return False
    first, last = live[0], live[-1]
    title = ('heading', 'title')
    words = ('note', 'preamble_words')
    division = ('heading', 'structural_heading')
    end = bp(b)
    starts = {}
    def add(i, j, what, **kw):
        span = trim(A, bp(i), bp(j))
        if span:
            T.add(what[0], c, th, *span, ext={'role': what[1]}, **kw)

    # An inline salutation sometimes follows a title wrapped over blank lines.
    for i in live[:5]:
        if len(lines[i]) > 85 or CJK_SENTENCE.search(lines[i].rstrip('：')):
            break
        m = re.search('报告(全国人民代表大会常务委员会：)', lines[i])
        if m:
            boundary = bp(i) + len(lines[i][:m.start(1)].encode())
            T.add('heading', c, th, bp(first), boundary, ext={'role': 'title'})
            T.add('note', c, th, *trim(A, boundary, bp(i+1)), ext={'role': 'addressee'})
            for j, k in bl:
                if k > i+1:
                    add(max(j, i+1), k, words)
            return True
    # Amending decision followed by a consolidated instrument. The points
    # belong to the decision; only the latter instrument supplies the articles.
    lead = next((i for i in live if lines[i].rstrip().endswith('作如下修改：')), None)
    if lead is not None:
        limit = next((i for i in live if i > lead and lines[i].startswith('本决定自')), None)
        if limit is not None:
            pts = [(i, m[0]) for i in live if lead < i < limit and
                   (m := re.match(r'[一二三四五六七八九十百]+、', lines[i]))]
            if [x[1] for x in pts[:2]] == ['一、', '二、']:
                prior = [i for i in live if i < lead]
                date = next((i for i in reversed(prior) if CN_DATE_LINE.match(lines[i])), None)
                header = [i for i in prior if date is None or i > date]
                if not header:
                    return False
                if date is not None:
                    add(first, prior[1] if len(prior) > 1 else header[0], title)
                    if len(prior) > 1:
                        add(prior[1], header[0], words)
                for i, j in zip(header, header[1:] + [lead]):
                    if lines[i].startswith(('(', '（')):
                        add(header[0], i, title)
                        add(i, lead, words)
                        break
                else:
                    add(header[0], lead, title)
                add(lead, pts[0][0], ('enacting_words', 'decision'))
                for (i, label), (j, _) in zip(pts, pts[1:] + [(limit, '')]):
                    add(i, j, ('paragraph', 'amendment_point'), label_raw=label, label_source='text')
                contents = False
                for i, j in bl:
                    if j <= limit:
                        continue
                    i = max(i, limit)
                    if re.fullmatch('目\\s*录', lines[i].strip()):
                        contents = True
                    what = ('note', 'contents_list') if contents else words
                    if not contents and lines[i].endswith('法'):
                        what = title
                    if i == last and _cjk_head(lines[i]) and any(lines[h] == lines[i] for h in live if h < i):
                        what = division
                    add(i, j, what)
                return True

    if (len(live) >= 4 and lines[first].startswith('Ministru kabineta ') and
            re.match(r'Rīgā \d{4}\.', lines[live[1]])):
        starts = {first: title, live[1]: ('note', 'issue_date'), live[2]: title}
        for i in live[3:]:
            if lines[i].startswith(('Izdoti ', 'Izdota ', 'Izdots ')):
                starts[i] = ('note', 'legal_basis')
            if lines[i].startswith('Izdarīt '):
                starts[i] = ('enacting_words', 'amendment')
        if len(starts) == 3:
            return False
    elif (lines[first].strip() == 'INTRODUCTION' or ext.get('role') == 'after_contents') and len(live) > 2:
        starts = {first: title, live[1]: words}
        for i in live[1:]:
            if _division_title(lines[i]) or STRUCT_HEAD.fullmatch(lines[i].strip()):
                starts[i] = division
        if division not in starts.values():
            return False
    elif any(lines[i].startswith('REGLAMENTO ') and lines[i].isupper() for i, _ in bl):
        # Captions recur after the enacting formula, wrapped across several
        # one-line blocks. Never join a subsequent chapter into the title.
        state = None
        for i, j in bl:
            t = lines[i].strip()
            if TOC_LINE.match(t):
                return False
            if AR_DIV.fullmatch(t):
                state = division
            elif t.startswith('REGLAMENTO ') and t.isupper():
                state = title
            elif t in ('ACUERDAN,', 'DECRETAN:'):
                state = ('enacting_words', 'enactment')
            elif state == title and lines[max(starts)].startswith('REGLAMENTO ') and t.isupper() and len(t) <= 110 and j-i == 1:
                continue
            elif state == division and len(t) < 100 and not SENTENCE_END.search(t):
                state = None
                continue
            else:
                state = title if i == first else words
            starts[i] = state
    if not starts:
        return False
    _line_children(T, c, th, A, lines, off, end, starts)
    return True


def _blocks_node(T, kind, root, th, A, lines, off, a, b, ext):
    """A preamble-like container: one leaf child per block (heading, enacting words, contents list, note)."""
    bp = lambda i: len(A) if i >= len(lines) else off[i]
    bl = blocks(lines, a, b)
    if kind == "preamble":
        # a block that runs from the title lines into the enacting formula with no blank line between: two
        # blocks, cut at the formula's first line
        sp = []
        for i, j in bl:
            cut = next((x for x in range(i + 1, j) if BR_ENACT.match(lines[x]) or AR_ENACT.match(lines[x])), None)
            sp += [(i, cut), (cut, j)] if cut is not None else [(i, j)]
        bl = sp
    r = trim(A, bp(a), bp(b))
    if not r or not bl:
        return None
    c = T.add(kind, root, th, r[0], r[1], ord_source="contents_list", ext=ext)
    if kind == "preamble" and _preface_runs(T, c, th, A, lines, off, a, b, ext, bl):
        return c
    toc = False
    prev_title = None
    for k, (i, j) in enumerate(bl):
        rr = trim(A, bp(i), bp(j))
        if not rr:
            continue
        first = lines[i]
        if TOC_LINE.match(first):
            toc = True
        if toc:
            kd, role = "note", "contents_list"
        elif (first.lstrip().startswith("#") or first.strip() == "MECLİS KARARI") and j > i + 1 and any(lines[x].strip() for x in range(i + 1, j)):
            # a markdown heading line followed by text in the same block: the heading is its own line only
            h = trim(A, bp(i), bp(i + 1))
            if h:
                T.add("heading", c, th, h[0], h[1], ext={"role": "title"})
            rest = trim(A, bp(i + 1), bp(j))
            if rest:
                T.add("note", c, th, rest[0], rest[1], ext={"role": "preamble_words" if kind == "preamble" else kind + "_words"})
            prev_title = None
            continue
        elif first.lstrip().startswith("#") or (k == 0 and kind == "preamble") or re.fullmatch(
                r'\d{4} YILI BÜTÇE KARARNAMESİ', first.strip()):
            kd, role = "heading", "title"
        elif kind == "preamble" and prev_title is not None and prev_title.rstrip().endswith(("、", "，", "和", "及")) \
                and j - i <= 2 and len(first.strip()) <= 60 and not CJK_SENTENCE.search(first):
            # a title printed over two lines with a blank between: the first line ends in an enumeration comma
            kd, role = "heading", "title"
        elif ENACT.match(first) or BR_ENACT.match(first) or AR_ENACT.match(first):
            kd, role = "enacting_words", None
        else:
            kd, role = "note", "preamble_words"
        x = {"role": role} if role else {}
        T.add(kd, c, th, rr[0], rr[1], ext=x)
        prev_title = lines[j - 1] if role == "title" else None
    return c


BR_PROMULGO = re.compile(r"^[\s#*]*(Fa[çc]o saber|FA[ÇC]O SABER)\b|^.{0,200}\bdecreta e eu\b.{0,200}\bpromulgo\b")
BR_PUBLISHED = re.compile(r"^[\s#*]*Publicad[ao]s?\b")
# a Brazilian article line ("Artigo 3º - ", "Artigo 4.º - ", "Art. 2.° - "): designation, ordinal sign, dash
BR_ART = re.compile(r"^[\s#*]*(?:Artigo|Art\.)[ \t]+(\d{1,4})[ \t]*(?:\.?[ \t]*[º°o]\.?)?[ \t]*[-–—][ \t]*\S")
BR_TITLE = re.compile(r"^[\s#*]*(LEI|DECRETO|RESOLU[ÇC][ÃA]O)[ \t]+(N\.?|N[º°]\.?|n[º°]\.?)?[ \t]*[0-9]")
BR_VETOED = re.compile(r"^[\s#*]*Partes vetadas\b", re.I)


def _br_articles(lines, a, b, least=1):
    """Lines in [a, b) that open a Brazilian article (BR_ART), numbers rising, quoted lines skipped:
    [(line, n)], or [] when fewer than `least`."""
    quoted = set(_quoted_lines(lines[:b]))
    out, last = [], None
    for i in range(a, b):
        m = BR_ART.match(lines[i])
        if not m or i in quoted:
            continue
        n = int(m.group(1))
        if last is not None and n <= last:
            continue
        out.append((i, n))
        last = n
    return out if len(out) >= least else []


BR_LEI_TAIL = re.compile(r"(seguinte lei|seguinte decreto|decreta)\s*:\s*$", re.I)


def _br_final_articles(lines, i0, end):
    """The act's own articles printed in one file after its closing words were cut at the file's address
    (a file "Artigo 133 - ..." that holds an amended article, then the act's own "Artigo 4.º - " ..
    "Artigo 8.º - "; or a file that opens with the end of the enacting formula, "... a seguinte lei:",
    then "Artigo 1.º - ", "Artigo 2.º - "): (enacting_line or None, [(line, n, raw)]), else None. Only
    where the articles rise in number, are not quoted, and there is either a closing formula
    or an explicit enactment before a run of at least two articles."""
    first = next((i for i in range(i0, end) if lines[i].strip()), None)
    if first is None:
        return None
    m0 = BR_ART.match(lines[first])
    quoted = set(_quoted_lines(lines[:end]))
    run, last = [], None
    for i in range(first + 1, end):
        m = BR_ART.match(lines[i])
        if not m or i in quoted:
            continue
        n = int(m.group(1))
        if m0 is not None and n >= int(m0.group(1)) and not run:
            continue
        if last is not None and n <= last:
            return None
        rm = re.match(r"[\s#*]*(.*?)[ \t]*[-\u2013\u2014]", lines[i])
        run.append((i, n, rm.group(1) if rm else "Artigo %d" % n))
        last = n
    if not run:
        return None
    if m0 is not None:
        return (None, run)
    pre = [lines[i] for i in range(first, run[0][0]) if lines[i].strip()]
    if run[0][1] == 1 and pre and len(pre) <= 4 and BR_LEI_TAIL.search(pre[-1].strip()):
        return (first, run)
    return None


CN_DATE_LINE = re.compile(r"^[\s\-~|*]*[一二三四五六七八九〇○零大从入]{4}年[一二三四五六七八九十〇○零]{1,3}月"
                          r"[一二三四五六七八九十〇○零]{1,3}日")
CN_TAIL = re.compile(r"^[\s\-~|*]*(补正|補正|更正|编辑[，,：:]|編輯[，,：:]|订阅处|订閱处|訂閱處|国外总发行|國外總發行)")


CN_ATTACH = re.compile(r"^[國国][務务]院[^。，；]{1,16}[關关][於于][^。，；]{1,30}[規规]定\s*$")
CN_UNCERTAIN = re.compile(r"^\s*第[一二三四五六七八九十百]+奈。")


def _cn_signed(lines, first, date):
    """Joint declaration: multiple offices in succession before the dateline."""
    officers = []
    for i in range(date - 1, first, -1):
        if not lines[i].strip():
            continue
        if not re.fullmatch(r'[\u3400-\u9fff]{2,20}(?:总统|主席|总理)(?:\s+.{1,30})?', lines[i].strip()):
            break
        officers.append(i)
    return officers[-1] if len(officers) >= 2 else None


def _cn_following(lines, i0, end):
    """Further instruments printed in a gazette issue's provision file after the file's own article (a
    notice or a regulation: one to three short title lines, then a date line 一九八五年二月二十五日 ...):
    ([(title line, date line or None)], tail line or None), the tail being the issue's corrigendum and imprint lines
    (补正, 编辑，出版 ..., 订阅处, 国外总发行); None when no such title and date is printed."""
    starts = []
    for d in range(i0 + 1, end):
        if not CN_DATE_LINE.match(lines[d]) or len(lines[d].strip()) > 60:
            continue
        if _cn_signed(lines, i0, d) is not None:
            continue
        k, tl = d, []
        while k - 1 > i0 and len(tl) < 3:
            t = lines[k - 1].strip()
            if not t:
                k -= 1
                continue
            if len(t) > 30 or CJK_SENTENCE.search(t.rstrip("，,、")) or labels.line_label(t):
                break
            tl.append(k - 1)
            k -= 1
        if tl and min(tl) > i0 and (not starts or min(tl) > starts[-1][1]):
            starts.append((min(tl), d))
    if not starts:
        return None
    tail = next((i for i in range(starts[-1][1] + 1, end) if CN_TAIL.match(lines[i])), None)
    # An undated attachment after a dated forwarding notice.
    result = []
    for (a, d), stop in zip(starts, [x[0] for x in starts[1:]] + [tail or end]):
        result.append((a, d))
        if any("通知" in line for line in lines[a:d]):
            result.extend((i, None) for i in range(d + 1, stop) if CN_ATTACH.match(lines[i]))
    return result, tail


def _second_text_nodes(T, c, th, A, lines, off, a, b, ext):
    """Children of a second printing held as a carried container (its heading at line a): the words
    before its first article a note, each article a note that names its designation (the act's own
    provisions already hold those articles), and its closing formula a signature."""
    bp = lambda i: len(A) if i >= len(lines) else off[i]
    arts = _br_articles(lines, a + 1, b)
    stop, parts = _execution(lines, arts[-1][0], b, 's:br-sp') if arts else (b, [])
    first = arts[0][0] if arts else stop
    r = trim(A, bp(a + 1), bp(first))
    if r:
        T.add("note", c, th, r[0], r[1], ext={"role": "enacting_words_printed_again"})
    for k, (i, n) in enumerate(arts):
        j = arts[k + 1][0] if k + 1 < len(arts) else stop
        r = trim(A, bp(i), bp(j))
        if r:
            T.add("note", c, th, r[0], r[1], ext={"role": "article_printed_again", "designation": "art:%d" % n})
    if stop < b:
        _emit_execution(T, c, th, A, lines, off, stop, b, parts, ext)


def _second_text(lines, i0, end):
    """A second act printed in a provision file after the file's own article (a republication or a
    correction: 'Republicação' / 'Retificação - LEI Nº ...', then the enacting formula 'O GOVERNADOR ...:' and
    'Faço saber que ... promulgo a seguinte lei:', or 'A ASSEMBLÉIA LEGISLATIVA ... decreta e eu ... promulgo',
    then its own Artigo 1º ...): the line where that act begins, or None. It begins after the own act's last
    publication line ('Publicada na ...') above the formula, else at the formula's first line; only where an
    article line follows the formula."""
    f = next((i for i in range(i0 + 1, end) if BR_PROMULGO.match(lines[i])), None)
    if f is None:
        return None
    if not any(BR_ART.match(lines[j]) or ((labels.line_label(lines[j]) or (None,))[0] and
               labels.unit_of(labels.line_label(lines[j])[0]) == "art") for j in range(f + 1, end)):
        return None
    k = f
    while k - 1 > i0 and BR_ENACT.match(lines[k - 1]):
        k -= 1
    p = next((i for i in range(k - 1, i0, -1) if BR_PUBLISHED.match(lines[i])), None)
    start = p + 1 if p is not None and p + 1 < k else k
    while start < k and not lines[start].strip():
        start += 1
    # Names and offices may follow the publication line. Preserve a correction title
    # printed above the law number, but do not attach the officers to the new law.
    if not re.match(r"^[\s#*]*(Retifica|Republica)", lines[start], re.I):
        start = next((i for i in range(start, k) if BR_TITLE.match(lines[i])), start)
    return start if start > i0 else None


def _sign_heading(T, n, th, A, r, raw):
    """The heading printed after a section-sign label on the provision's first line, when that line is a
    heading line ("# § 1.1 Definitions.", "# 1 Tex. Admin. Code § 3.11 - Title"): a heading child whose span
    is the words after the label (and after a separating dash) to the end of that line."""
    nl = A.find(b"\n", r[0], r[1])
    le = r[1] if nl < 0 else nl
    first = A[r[0]:le]
    rb = raw.encode("utf-8")
    at = first.find(rb)
    if at < 0 or not first.lstrip().startswith(b"#"):
        return None
    s = r[0] + at + len(rb)
    m = re.match(rb"\s*(?:-|\xe2\x80\x93|\xe2\x80\x94)?\s*", A[s:le])
    h = trim(A, s + m.end(), le)
    if not h:
        return None
    return T.add("heading", n, th, h[0], h[1], ord_source="file_order", ext={"role": "title"})


HEADING_FILE = re.compile(r"heading-\d+$")


def _own_heading(T, n, th, A, r):
    """A provision that prints no number, held in a file the publisher cut at a heading (heading-NNNNN)
    and opened by that marked heading line ('## SHORT TITLE.') above its body: the line is a heading
    child and the provision's own words are the body after it. Only the leading line is taken; a
    provision that is the heading line alone is left whole. Other files are not read this way: there a
    marked first line without a number can be the article's designation ('# Sole article')."""
    nl = A.find(b"\n", r[0], r[1])
    if nl < 0 or not A[r[0]:nl].startswith(b"#"):
        return None
    h, b = trim(A, r[0], nl), trim(A, nl, r[1])
    if not h or not b or not A[h[0]:h[1]].lstrip(b"#").strip():
        return None
    n["segments"] = [[th, b[0], b[1], "closing"]]
    return T.add("heading", n, th, h[0], h[1], basis="publisher_markup", ext={"role": "title"})


def _shared_tail(A, start, end, unit, last, host="provision"):
    # One whole leaf before keying, in the byte coordinates of this member.
    country = unit.split(":")[-1].split("-")[0].upper()
    body = A[start:end].decode("utf-8")
    # LV offices can introduce an operative subject. Delegate their execution
    # only to the existing complete office-block check above.
    last = last and country != "LV"
    points = boundaries.split_points(body, country=country, last=last, host=host)
    allowed = {"annex"} if host == "signature" else {"annex", "signature", "heading", "note"}
    if not points or any(p.kind not in allowed for p in points):
        return end, ()
    spans = boundaries.partition(body, points, host)
    return start + spans[0][1], [(start + a, start + b, kind) for a, b, kind in spans[1:]]


AR_DIV = re.compile(r'(?:T[IÍ]TULO|CAP[IÍ]TULO|SECCI[ÓO]N)\s+(?:[IVXLCDM]+|\d+)', re.I)
CR_CHAPTER = re.compile(r'CAP[IÍ]TULO +\d+')


def _line_children(T, c, th, A, lines, off, end, starts):
    """Partition a secondary text at known line boundaries. The numbers are
    local to this text, not provision addresses of the publishing instrument."""
    cuts = sorted(starts)
    for i, j in zip(cuts, cuts[1:] + [len(lines)]):
        span = trim(A, off[i], off[j] if j < len(lines) else end)
        if span:
            kd, role = starts[i]
            T.add(kd, c, th, *span, ext={'role': role})


def _attachment_body(T, c, th, A, body):
    data = A[slice(*body)].decode('utf-8').split('\n')
    offsets = [body[0]+i for i in line_offsets(data)]
    starts = {0: ('note', 'attachment_text')}
    for i, ln in enumerate(data):
        t = ln.strip()
        if re.fullmatch(r'\d+\.\s*pants', t) or BR_ART.match(t):
            starts[i] = ('note', 'attached_article')
        elif re.fullmatch(r'SECCI[ÓO]N(?: +\d+\..*)?', t):
            j = i+1
            if ' ' not in t:
                # A wrapped section number, sometimes even one word per line.
                while j < len(data) and not data[j].strip():
                    j += 1
                if j == len(data) or not re.match(r'\d+\.', data[j].strip()):
                    continue
                j += 1
            starts[i] = ('heading', 'section')
            if j < len(data):
                starts[j] = ('note', 'attachment_text')
    _line_children(T, c, th, A, data, offsets, body[1], starts)


def _publication(A, lines, off, a, b, unit):
    # The dispositive formula alone is not the start of the new instrument.
    # Require an independent title as well, and keep the entire block together.
    if unit == '2:cr-gaceta' and re.search(r'Publíquese la Resolución', lines[a], re.I):
        title, formula = r'RESOLUCI[ÓO]N N[°º] *\d+', 'RESUELVE:'
    elif unit == 's:ar-b':
        title, formula = r'DECRETO (?:N[°º] *)?\d+', 'DECRETA:'
    else:
        return None
    i = next((k for k in range(a+1, b) if re.match(title, lines[k].strip())), None)
    if i is None or not any(t.strip() == formula for t in lines[i+1:b]):
        return None
    if i > a+1 and lines[i-1].strip().startswith('DEPARTAMENTO DE '):
        i -= 1
    end = off[b] if b < len(lines) else len(A)
    starts = {i: ('heading', 'title')}
    enacted = False
    for k in range(i+1, b):
        t = lines[k].strip()
        if not t:
            continue
        if t in ('CONSIDERANDO:', 'POR TANTO:', formula):
            starts[k] = ('enacting_words', 'formula')
            enacted |= t == formula
        elif enacted and re.match(r'\d+\. ', t):
            starts[k] = ('note', 'resolution_item')
        elif enacted and re.match(r'Managua, Nicaragua.*\d{4}', t):
            starts[k] = ('signature', 'closing_formula')
        elif (len(starts) == 1 and not re.match(title, t)) or starts[max(starts)][0] == 'enacting_words':
            starts[k] = ('note', 'preamble_words')
    return i, end, starts


def _title_body(T, root, th, A, lines, off, ext, unit):
    if unit == 's:ar-b':
        divs = [i for i, t in enumerate(lines) if i and AR_DIV.fullmatch(t.strip())]
        if not divs or not any(t.strip() == 'LEY' for t in lines[:divs[0]]):
            return False
        _blocks_node(T, 'preamble', root, th, A, lines, off, 0, divs[0], dict(ext))
        for i, j in zip(divs, divs[1:] + [len(lines)]):
            end = off[j] if j < len(lines) else len(A)
            T.add('heading', root, th, *trim(A, off[i], end), ext=dict(ext, role='division'))
        return True
    if unit != 's:br-sp':
        return False
    # An earlier printing in the title member, including wrapped Artigo / 1.º.
    art = [i for i, t in enumerate(lines[:-1]) if i and t.strip() == 'Artigo' and
           BR_ART.match('Artigo ' + lines[i+1].strip())]
    if len(art) < 2 or not any(BR_PROMULGO.match(t) for t in lines[:art[0]]):
        return False
    _blocks_node(T, 'preamble', root, th, A, lines, off, 0, art[0], dict(ext))
    starts = {i: ('note', 'reprinted_article') for i in art}
    for i in range(art[-1]+1, len(lines)):
        t = lines[i].strip()
        if t.startswith('Palácio dos Bandeirantes,'):
            starts[i] = ('signature', 'closing_formula')
        elif t == 'LEI' or BR_TITLE.match(t):
            starts[i] = ('heading', 'title')
        elif BR_CORRECTION.match(t):
            starts[i] = ('note', 'correction')
    c = T.add('carried', root, th, *trim(A, off[art[0]], len(A)), ord_source='contents_list',
              ext=dict(ext, role='earlier_printing'))
    _line_children(T, c, th, A, lines, off, len(A), starts)
    return True


def _policy_headings(T, c, th, A, lines, off, end):
    chapters = [i for i in range(end) if CR_CHAPTER.fullmatch(lines[i].strip())]
    if len(chapters) < 2:
        return
    toc = next((i for i in range(chapters[0]) if lines[i].strip() == 'TABLA DE CONTENIDO'), None)
    if toc is not None:
        divider = next((i for i in range(chapters[0]+1, end) if lines[i].strip() == '—o0o—'), None)
        if divider is None:
            return
        T.add('note', c, th, *trim(A, off[toc], off[divider]), ext={'role': 'contents_list'})
        chapters = [i for i in chapters if i > divider]
    for i in chapters:
        j = next((j for j in range(i+1, end) if lines[j].strip()), i)
        if len(lines[j]) > 140 or j in chapters:
            j = i
        T.add('heading', c, th, *trim(A, off[i], off[j]+len(lines[j].encode())), ext={'role': 'chapter'})


def _emit_tail(T, root, th, A, spans, ext, st):
    for a, b, kind in spans:
        r = trim(A, a, b)
        if not r:
            continue
        if kind == "heading":
            _emit_headings(T, root, th, [r], ext, st)
            continue
        if kind == "annex":
            c = T.add(kind, root, th, *r, ord_source="contents_list", ext=dict(ext, role="attached_document"))
            j = A.find(b"\n", *r)
            h = trim(A, r[0], j) if j >= 0 else r
            T.add("heading", c, th, *h, ext={"role": "title"})
            body = trim(A, h[1], r[1])
            if body:
                _attachment_body(T, c, th, A, body)
        else:
            T.add(kind, root, th, *r, ord_source="contents_list", ext=dict(ext))
        st[kind] = st.get(kind, 0) + 1


def _printed_member(unit, name, first):
    """Presentation only: the member address and its printed label can disagree."""
    line = first.strip().lstrip('#* ').strip()
    stem = stem_of(name or '')
    if unit in ('l:cr', '2:cr-gaceta') and stem.startswith('articulo-'):
        m = re.match(r'(Art[ií]culo\s+\d+)\s+\(sic\)\.?[—–-]', line, re.I)
        if m:
            return m[1]
        m = re.match(r'(?:\d{1,4}-|[IVXLCDM]{1,8}\.)\s', line)
        if m:
            return m[0].rstrip()
    elif unit == 'l:tr' and stem == 'summary':
        m = re.match(r'(?:\d{1,3}-|[a-zçğıöşü]\))\s', line)
        if m:
            return m[0].rstrip()
    elif unit == 'l:lv-local' and (m := re.fullmatch(r'pt-(\d+)', stem)):
        n = re.match(r'(\d+)\.(?=\s)', line)
        if n and int(m[1]) == int(n[1]):
            return n[0]
    elif unit in ('s:au-nsw', 's:au-qld') and (m := re.search(r'(?:^|-)(pt|sec)-(\d+)$', stem)):
        n = re.match(r'Part\s+(\d+)\b' if m[1] == 'pt' else r'(\d+)(?=$|\s+\[Repealed\])', line)
        if n and int(m[2]) == int(n[1]):
            return n[0]
    return addresses.provision(unit, stem, line, first.lstrip().startswith('#'))


def _provision(T, root, th, A, s, e, lab, work, unit, path, pk_seen, ext):
    r = trim(A, s, e)
    if not r:
        return None
    n = T.add("provision", root, th, r[0], r[1], ord_source="contents_list", ext=ext)
    body = A[r[0]:r[1]].decode("utf-8").strip()
    if not lab and ext.get('split_basis') != 'marked_sections':
        # no label from the address: the provision's own first line may print it ('SECTION 1.')
        first = next((ln for ln in body.split("\n") if ln.strip()), "")
        lab = labels.text_label(first)
        if _reiki(unit) and ext.get('part') == 'supplementary':
            # An explicit opening has already passed the article / paragraph
            # filters. Never reinstate an amendment reference rejected there.
            lab = None
        if not lab and unit == 's:br-sp':
            # Preserve even a damaged ordinal glyph verbatim, only before
            # the legislative dash. This is presentation, not a split key.
            br = re.match(r'^[#*\s]*(Artigo\s+(\d{1,5})(?:\.?[ \t]*[º°o�]\.?|\.)?)\s*[-–—]', body, re.I)
            if br:
                lab = ('art:' + br[2], br[1])
        if not lab and (printed := _printed_member(unit, ext.get('file'), first)):
            lab = (path, printed)
    if lab and lab[1].encode("utf-8") in A[r[0]:r[1]]:
        n["label_raw"], n["label_source"] = lab[1], "text"
    if lab and (lab[1].startswith("§") or unit == "2:us-cfr" and lab[1][:1].isdigit()) and n.get("label_raw"):
        _sign_heading(T, n, th, A, r, lab[1])
    if unit == '2:us-cfr':
        # Distinguish the cited order from its actual reprinted heading.
        for m in re.compile(rb'(?m)^Sec\. (\d+)\. [^\n]{1,150}?\.(?=\.01\s)').finditer(A, *r):
            if re.search(rb'Section ' + m[1] + rb' of [^\n]{1,90} is reprinted [^\n]*\.\s*$', A[r[0]:m.start()]):
                T.add('heading', n, th, *m.span(), label_raw='Sec. ' + m[1].decode(), label_source='text',
                      ext={'role': 'reprinted_heading'})
        parts = list(re.compile(rb'(?im)^part ([ivx]+)\xe2\x80\x94[^\n]+').finditer(A, r[0], r[1]))
        if [m[1].upper() for m in parts] == [b'I', b'II', b'III', b'IV']:
            for m in parts:
                T.add('heading', n, th, *m.span(), ext={'role': 'schedule_part'})
    if not lab and HEADING_FILE.match(stem_of(ext.get("file") or "")) and not ext.get("split_from"):
        _own_heading(T, n, th, A, r)
    if lab and _reiki(unit) and ext.get('split_basis') in ('article_lines', 'point_lines'):
        # A typographic caption immediately before a designation travels
        # with that article/paragraph, but is not part of its operative text.
        first = body.split('\n', 1)[0].strip()
        if is_caption(first) and CJK.search(first) and '\n' in body and (
                labels.LEAD.sub('', body.split('\n', 1)[1], count=1).startswith(lab[1])):
            # body has had Unicode whitespace stripped; r starts before
            # ideographic indents. Own the original line through the caption,
            # not the same byte count starting at the indent.
            printed = first.encode()
            end = A.index(printed, r[0], r[1]) + len(printed)
            T.add('heading', n, th, r[0], end, ext={'role': 'title'})
    if lab and lab[1] in body:
        body = body.split(lab[1], 1)[1]
    cov = _joint_covers(lab, body) if lab else None
    if cov:
        n["ext"]["covers"] = cov
    if len(body) < 80 and REPEALED.match(body.replace("\n", " ")):
        n["state_printed"] = "repealed_marker"
    # the address within the act; the p: key is given after the build by the resolver (mint.py)
    n["ext"]["provision_candidate"] = path
    if path in pk_seen:
        pk_seen[path]["ext"]["address_repeated"] = True
        n["ext"]["address_repeated"] = True
    else:
        pk_seen[path] = n
    return n


def _main_body(nodes):
    """(provisions, articles) of the act's main body: provisions under no annex, no carried amending-act
    container and no division of the act's own supplementary provisions; a joint line counts as the
    articles it covers."""
    by = {n["node_key"]: n for n in nodes}
    memo = {}

    def outside(k):
        path = []
        while k is not None and k not in memo:
            x = by.get(k)
            if x is None:
                break
            if x["kind"] in ("carried", "annex") or x["ext"].get("origin") == "original":
                memo[k] = True
                break
            path.append(k)
            k = x.get("parent_key")
        v = memo.get(k, False) if k is not None else False
        for q in path:
            memo[q] = v
        return v

    pv = [n for n in nodes if n["kind"] == "provision" and not outside(n.get("parent_key"))]
    return len(pv), sum(len(n["ext"].get("covers") or [1]) for n in pv)


def _joint_covers(lab, body):
    """Article keys of a line printed for several articles (第19条及び第20条　削除: art:19, art:20;
    第3条から第5条まで　削除: art:3 to art:5), else None."""
    if labels.unit_of(lab[0]) != "art" or "-" in lab[0] or not JOINT.match(body):
        return None
    lo = _num(lab[0])
    keys, rest = [lab[0]], body
    while True:
        m = JOINT_ONE.match(rest)
        if not m:
            break
        hi = labels.kan(m.group(2))
        if hi is None or lo is None or hi <= lo:
            return None
        keys += ["art:%d" % v for v in range(lo + 1, hi + 1)] if m.group(1) == "から" else ["art:%d" % hi]
        lo, rest = hi, rest[m.end():]
    return keys if len(keys) > 1 and len(keys) <= 200 else None


def is_pdf(name, data: bytes) -> bool:
    """A PDF by its name or by its signature, decided before any text decoding."""
    return name.lower().endswith(".pdf") or data[:1024].lstrip(b"\x00\t\n\r\f ").startswith(b"%PDF-")


def media_of(name):
    return MEDIA_OF.get("." + name.rsplit(".", 1)[-1].lower() if "." in name else "", MEDIA)


def _acq(out, unit, path, data, url=None):
    add = lambda t, r: out.setdefault(t, []).append(r)
    blobs, seen = out.setdefault("_blobs", {}), out.setdefault("_seen", {"source": set(), "text": set()})
    h = sha(data)
    if h not in seen["source"]:
        seen["source"].add(h)
        blobs[h] = data
        add("source", dict(source_sha256=h, bytes=len(data)))
    # a file held from neither a commit nor a release: its retrieval time as the corpus records it, the
    # file's own (manifest row) before the unit's crawl time; absent when the corpus records none
    when = None if unit.get("commit") or unit.get("release") else \
        ((unit.get("file_times") or {}).get(path) or unit.get("retrieved_at"))
    rev = unit.get("commit") or unit.get("release") or when or ""
    aid = "acq:" + sha("|".join((h, unit["unit"], path, rev)).encode())[:16]
    acq = dict(acquisition_id=aid, source_sha256=h, media_type=media_of(path), holding=unit.get("holding") or unit["unit"],
               path=path, robots_state=unit.get("robots_state") or "not_recorded",
               licence=unit.get("licence") or "not_recorded", authority=unit.get("authority") or "third_party")
    for f in ("retrieved_from", "commit", "release", "observed_on"):
        if unit.get(f):
            acq[f] = unit[f]
    if when:
        acq["retrieved_at"] = when
    if url and not any(unit.get(f) for f in ("retrieved_from", "commit", "release")):
        # a holding with no repository revision (read page by page from the publisher): the act's
        # official address is where its bytes were retrieved from
        acq["retrieved_from"] = url
    add("acquisition", acq)
    return h, aid


STUB_LINE = re.compile(r"^\s*(\d+)\.\s*punkts\s*$")
COUNTER = re.compile(r"^\s*(\d+)\s*$")
LV_SIGN = re.compile(r"^\s*[^.;:]{3,90}\b(priekšsēdētāj\w*|izpilddirektor\w*)\s+(\S+\s+){0,3}\S*[^.\s]\s*$")
LV_NOTE = re.compile(r"^\s*paskaidrojuma raksts\s*$", re.I)


def _annex_line(line):
    """A line that is an annex designation and nothing else ("1. pielikums")."""
    lb = labels.line_label(line)
    return bool(lb) and labels.unit_of(lb[0]) == "ann" and lb[1] == line.strip()


def _folio_runs(parsed):
    """Independent short counters advancing with successive local points.
    Require two adjacent observations at a common offset, each isolated
    after a completed clause. Count both inner and final member breaks."""
    candidates = {}
    for nm, (lines, _) in parsed.items():
        prev = point = None
        active = [i for i, line in enumerate(lines) if line.strip()]
        for j, i in enumerate(active):
            t = lines[i].strip()
            m = re.match(r'^(\d{1,4})\.\s', t)
            if m:
                point = int(m[1])
            elif point and re.fullmatch(r'\d{1,4}', t) and lines[prev].rstrip().endswith(('.', ')')):
                if j+1 == len(active) or re.match(r'^\s*\d+\.\s', lines[active[j+1]]):
                    candidates[nm, i] = point, int(t)
            prev = i
    pairs = set(candidates.values())
    return {k for k, (n, p) in candidates.items() if (n-1, p-1) in pairs or (n+1, p+1) in pairs}


def _counter_pairs(lines):
    """{number: line} of the points printed under a counter line: a line that holds only the number N,
    directly followed by a line that opens "N. "."""
    out = {}
    for i in range(1, len(lines)):
        m = COUNTER.match(lines[i - 1])
        if m and lines[i].startswith(m.group(1) + ". "):
            out.setdefault(int(m.group(1)), i)
    return out


def _contents_stubs(prov):
    """{file: number} of the files that hold only a contents entry ("17. punkts") of a point whose text
    another file of the act prints under its counter line: the entry is paired with that text."""
    pairs = {nm: _counter_pairs(ls) for nm, ls in prov.items()}
    out = {}
    for nm, ls in prov.items():
        m = STUB_LINE.match(next((x for x in ls if x.strip()), ""))
        if m and any(int(m.group(1)) in p for o, p in pairs.items() if o != nm):
            out[nm] = int(m.group(1))
    return out


def _counter_body(T, root, th, A, lines, off, work, uslug, pk_seen, ext, st, nm):
    """A point file whose page goes on with the following points, each under its counter line: one
    provision per point, cut at the counter pairs in number order; each counter is a note. After the last
    point the counters go on over text with no number: a signature line is a signature, any other text is
    a provision with no point address. An annex opens at its own line, the explanatory note at its title."""
    i0, lab = first_label(lines)
    if i0 is None or not lab or labels.unit_of(lab[0]) != "pt" or _num(lab[0]) is None:
        return False
    pairs, n, cuts = _counter_pairs(lines), _num(lab[0]) + 1, []
    endl = next((i for i in range(i0 + 1, len(lines)) if FURNITURE.match(lines[i])), len(lines))
    while n in pairs and (cuts[-1][0] if cuts else i0) < pairs[n] < endl:
        cuts.append((pairs[n], ("pt:%d" % n, "%d." % n)))
        n += 1
    if not cuts:
        return False
    bp = lambda i: len(A) if i >= len(lines) else off[i]
    after = cuts[-1][0] + 1
    note = next((i for i in range(after, endl) if LV_NOTE.match(lines[i])), None)
    if note is not None and note - 1 >= after and lines[note - 1].rstrip()[-1:] in "\"”“»":
        note -= 1                                          # the act's title printed above the words
    stop = endl if note is None else note
    anns = [i for i in range(after, stop) if _annex_line(lines[i])]
    body_end = anns[0] if anns else stop
    tail, m = [], n                                        # counters after the last point, in number order
    for i in range(after, body_end):
        if COUNTER.match(lines[i]) and int(lines[i]) == m:
            tail.append(i)
            m += 1
    marks = [(0, lab)] + cuts
    counter = lambda i: T.add("note", root, th, *trim(A, bp(i), bp(i + 1)), ord_source="contents_list",
                              ext=dict(ext, role="printed_counter", corroborated_by="counter_pairs:%d" % len(cuts)))
    for k, (a, lb) in enumerate(marks):
        b = marks[k + 1][0] - 1 if k + 1 < len(marks) else (tail[0] if tail else body_end)
        if k:
            counter(a - 1)
        _provision(T, root, th, A, bp(a), bp(b), lb, work, uslug, lb[0], pk_seen,
                   dict(ext, split_from=nm, split_basis="counter_pairs") if k else ext)
    last_key, un = marks[-1][1][0], 0
    for k, i in enumerate(tail):
        b = tail[k + 1] if k + 1 < len(tail) else body_end
        counter(i)
        r = trim(A, bp(i + 1), bp(b))
        if not r:
            continue
        first = next(x for x in lines[i + 1:b] if x.strip())
        if LV_SIGN.match(first):
            T.add("signature", root, th, r[0], r[1], ord_source="file_order", ext=ext)
            st["signature"] = st.get("signature", 0) + 1
            continue
        un += 1
        key = "%s#after:%s%s" % (nm, last_key, "" if un == 1 else "-%d" % un)
        _provision(T, root, th, A, bp(i + 1), bp(b), None, work, uslug, key, pk_seen,
                   dict(ext, split_from=nm, split_basis="counter_pairs", unnumbered=True, follows=last_key))
        st["unnumbered"] = st.get("unnumbered", 0) + 1
    st["splits"] += len(cuts) + un
    for k, a in enumerate(anns):
        b = anns[k + 1] if k + 1 < len(anns) else stop
        c = _head_container(T, "annex", root, th, A, lines, off, a, b, dict(ext, label_raw=lines[a].strip()))
        r = trim(A, bp(a + 1), bp(b))
        if c and r:
            T.add("note", c, th, r[0], r[1], ext={"role": "annex_words"})
        st["annex"] += 1
    if note is not None:
        r = trim(A, bp(note), bp(endl))
        if r:
            T.add("note", root, th, r[0], r[1], ord_source="file_order", ext=dict(ext, role="explanatory_note"))
    r = trim(A, bp(endl), len(A)) if endl < len(lines) else None
    if r:
        T.add("note", root, th, r[0], r[1], ord_source="contents_list", ext=dict(ext, role="source_page_record"))
        st["furniture"] = st.get("furniture", 0) + 1
    return True


def build_act(unit, act_row, files, keys=None, run="landprov", ids=None):
    """Rows of one act tree (see the module note). Never raises on an unreadable file: it is kept as a
    source with a not-read row."""
    # keys: the identity core (identity/1, pinned in ident.py); the argument is kept for old callers and ignored
    from .ident import keys
    out = {}
    uslug, act = unit["unit"], act_row["act_id"]
    address = "leg:%s/%s" % (uslug, act)
    expr_label = act_row.get("expression") or unit.get("expression") or "current"
    # ids: the (w:, x:) pair minted for this act by mint.mint_works; without it (unit tests of the
    # layout) the address and expression label stand in
    work, expr = ids if ids else (address, expr_label)
    names, osrc = reading_order(files)
    role_of = (lambda nm: "whole") if act_row.get("single_file") else file_role
    texts, dup_of, unread = [], {}, []
    # the member map: one row per reading position (1-based, unread files included), bound to its
    # acquisition and raw bytes; equal bytes at two positions are two members (duplicate index)
    members, pos_of = [], {}
    for pos, nm in enumerate(names, 1):
        # an act held as one file (corpus_path names the file itself): that file is the acquisition
        path = act_row["corpus_path"] if act_row.get("single_file") else "%s/%s" % (act_row["corpus_path"], nm)
        h, aid = _acq(out, unit, path, files[nm], act_row.get("official_url"))
        mrow = dict(position=pos, file=nm, path=path, acquisition=aid, source_sha256=h, bytes=len(files[nm]),
                    text_sha256=None, duplicate_index=None, read=False)
        members.append(mrow)
        pos_of[nm] = pos
        # a PDF is never read as text, even when its bytes decode as UTF-8 (an ASCII-only PDF)
        pdf = is_pdf(nm, files[nm])
        try:
            A = None if pdf else as_text(files[nm])
        except UnicodeDecodeError:
            A = None
        if A is None:
            # the document is the source itself (its sha256, as in the inventory); the acquisition is kept
            out.setdefault("notread", []).append(dict(document=h, reason="layout_unrecognised",
                                                      ext={"file": nm, "why": "PDF" if pdf else "not UTF-8",
                                                           "acquisition": aid, "member": pos}))
            unread.append(nm)
            continue
        th = sha(A)
        mrow.update(text_sha256=th, read=True,
                    duplicate_index=sum(1 for m in members[:-1] if m["text_sha256"] == th))
        if th in out["_seen"]["text"]:
            if any(t[2] == th for t in texts):
                # same bytes at another place in the reading order: a further occurrence (index.txt lists it),
                # sharing the text blob; its provision node is kept (lv-vestnesis "-dup-N" files)
                dup_of[nm] = next(t[0] for t in texts if t[2] == th)
        else:
            out["_seen"]["text"].add(th)
            out["_blobs"][th] = A
            out.setdefault("text", []).append(dict(text_sha256=th, acquisition=aid, source_sha256=h,
                                                   extractor=PARSER, offset_unit="utf8-bytes",
                                                   method="as_received"))
        texts.append((nm, A, th))
    ths = [t[2] for t in texts]
    fmt = "plain_text" if texts and all(t[0].lower().endswith(".txt") for t in texts) else "marked_text"
    rend = tid = None
    if texts:
        rend = keys.rendition_key(expr, fmt, [(th, RECIPE) for th in ths])
        tid = keys.tree_key(work, expr, rend, BUILD_SPEC)
    out.setdefault("rendition", []).append(dict(rendition_id=rend, work=work, expression=expr, format=fmt,
                                                text=ths[0] if ths else None,
                                                ext={"components": [[th, RECIPE] for th in ths],
                                                     "files": [t[0] for t in texts],
                                                     "folder": uslug + "/" + act_row["corpus_path"],
                                                     # held files not read as text, each with its reason and
                                                     # sha256 (accounted, never a silent loss)
                                                     "not_read": [[nm, why, sha(files[nm])] for nm, why in
                                                                  ([] if act_row.get("single_file") else
                                                                   renditions_not_read(files))]}))
    tree = dict(tree_id=tid, work=work, rendition=rend, root_key=None, origin="built", first_run=run,
                build_spec={"expression": expr, "digests": dict(BUILD_SPEC)})
    out.setdefault("tree", []).append(tree)
    st_all, st_pre = act_row.get("stated"), act_row.get("stated_pre") or 0
    ia = dict(act=uslug + "/" + act, instrument_id=work,
              provisions=None if st_all is None else st_all - st_pre)
    # the index counts a preamble file as a provision row; the tree holds it as a preamble node, so the
    # comparison is on body provisions (no explanation: the check stays strict)
    out.setdefault("index_act", []).append(ia)
    if not texts:
        out["_stats"] = dict(nodes=0, provisions=0, unparsed=len(unread), references=0, tree_id=tid, empty=True)
        out["tree"] = []
        return out
    T = Tree(keys, tid)
    root = T.add("instrument", None, ths[0], 0, len(texts[0][1]), ord_source="file_order",
                 ext={"unit": uslug, "act": act, "title": act_row.get("title"), "address": address,
                      "expression_label": expr_label})
    root["segments"] = [[th, 0, len(A), None] for _, A, th in texts]
    root["ext"]["members"] = [pos_of[nm] for nm, _, _ in texts]
    from . import running_print
    owned = {}
    parsed = {}
    jp = _reiki(uslug)
    for nm, A, th in texts:
        if jp:
            A = A[:running_print.body(A)[0]]
        lines, _, starts = line_coordinates(A.decode("utf-8"), mode="lf")
        parsed[nm] = (lines, starts)
    folios = _folio_runs(parsed) if uslug == 'l:lv-local' else set()
    stubs = {} if act_row.get("single_file") else _contents_stubs(
        {nm: parsed[nm][0] for nm, _, _ in texts if role_of(nm) == "provision"})
    for nm, _, _ in texts:
        lines = parsed[nm][0]
        if role_of(nm) == "provision" and nm not in stubs and not heading_only(lines, nm):
            i_, lab = first_label(lines)
            if lab:
                owned.setdefault(lab[0], set()).add(lines[i_].strip())
    pk_seen, st = {}, dict(splits=0, whole=0, preamble=0, annex=0, toc=0, repealed=0, heading_files=0)
    terminal = next((n for n, _, _ in reversed(texts) if role_of(n) == "provision" and n not in stubs
                     and not heading_only(parsed[n][0], n)), None)
    for nm, A, th in (running_print.members(T, root, texts, pos_of) if jp else texts):
        lines, off = parsed[nm]
        role = role_of(nm)
        bp = lambda i: len(A) if i >= len(lines) else off[i]
        ext = {"file": nm, "member": pos_of[nm]}
        if nm in dup_of.values():
            ext["also_held_as"] = sorted(k for k, v in dup_of.items() if v == nm)
        if nm in dup_of:
            ext["same_text_as"] = dup_of[nm]
        if uslug == 'l:tr' and role == 'provision':
            from . import council
            if council.write(T, root, th, A, lines, off, work, uslug, pk_seen, ext, st):
                continue
        if uslug.startswith(('l:de-', 's:mx-', 'l:mx-', '2:mx-')) and role in ('provision', 'whole'):
            from . import local_print
            if local_print.write(T, root, th, A, lines, off, work, uslug, pk_seen, ext, st, role):
                continue
        if (uslug in ('2:us-sal-split', '2:us-pl-split') or uslug.startswith('l:us-')) and role in (
                'preamble', 'provision', 'whole'):
            from . import american
            if american.write(T, root, th, A, lines, off, work, uslug, pk_seen, ext, st, role, act):
                continue
        if role in ("preamble", "annex", "toc"):
            kind = {"preamble": "preamble", "annex": "annex", "toc": "annex"}[role]
            if role == "toc":
                r = trim(A, 0, len(A))
                if r:
                    T.add("note", root, th, r[0], r[1], ord_source="contents_list", ext=dict(ext, role="contents_list"))
                st["toc"] += 1
                continue
            if role == "preamble" and _title_body(T, root, th, A, lines, off, ext, uslug):
                st[role] += 1
            elif _blocks_node(T, kind, root, th, A, lines, off, 0, len(lines), ext):
                st[role] += 1
            continue
        if role == "signature":
            stop, tail = _shared_tail(A, 0, len(A), uslug, True, host=role)
            r = trim(A, 0, stop)
            if r:
                T.add("signature", root, th, r[0], r[1], ord_source="contents_list", ext=ext)
                st["signature"] = st.get("signature", 0) + 1
            _emit_tail(T, root, th, A, tail, ext, st)
            continue
        if role == "whole":
            _whole(T, root, th, A, lines, off, work, uslug, pk_seen, ext, st)
            continue
        # a file that holds only the contents entry of a point printed in another file: a note paired
        # with that point, never a second body
        if nm in stubs:
            r = trim(A, 0, len(A))
            T.add("note", root, th, r[0], r[1], ord_source="contents_list",
                  ext=dict(ext, role="contents_list", entry_of="pt:%d" % stubs[nm]))
            st["contents_stubs"] = st.get("contents_stubs", 0) + 1
            continue
        # a file that holds one structural heading line and nothing else: a heading node, not a provision
        # (by content: exactly one non-blank line, and it is a Part/Division/Chapter/Subdivision heading)
        if heading_only(lines, nm):
            r = trim(A, 0, len(A))
            T.add("heading", root, th, r[0], r[1], ord_source="file_order", ext=dict(ext, role="structural_heading"))
            st["heading_files"] += 1
            continue
        # a file that holds a whole act in a folder of such files (front matter, then title lines and
        # articles): split at its own article lines, keys under the file's name
        i0, lab = first_label(lines)
        lead = _file_opening(lines, i0, uslug, nm) if i0 is not None and lab is None else None
        # Cited articles in the municipal recitals do not form a whole act.
        recital = (uslug == 'l:cr' and lead and any(
            MUNI_FORMULA.fullmatch(t.strip()) or 'considerando' in t.lower() or 'CERTIFICACIÓN' in t
            for t in lines[:lead[0]]) and not _article_lines(lines, lead[-1] + 1, least=1))
        if not recital and (_reiki(uslug) or lines and lines[0].strip() == "---" or lab is None) and \
                _whole_by_lines(T, root, th, A, lines, off, work, uslug, pk_seen, ext, st, prefix=nm + "#"):
            continue
        if _counter_body(T, root, th, A, lines, off, work, uslug, pk_seen, ext, st, nm):
            continue
        if i0 is None:
            continue
        # A split-file recital ending with the adopting formula, not the
        # operative article with the same number in a later member.
        if (uslug == '2:eu' and lab and _adopting(lines) and
                any(other != nm and first_label(parsed[other][0])[1] == lab
                    for other, _, _ in texts) and
                _recital_fragment(T, root, th, A, lines, off, i0, ext)):
            st['preamble'] += 1
            st['recital_files'] = st.get('recital_files', 0) + 1
            continue
        # a structural heading printed above the file's first article ("- SECCIÓN SETIMA -", then its title
        # line): a heading node, and the provision starts at the article line
        if lead and lead[0] > i0:
            _municipal_intro(T, root, th, A, lines, off, lead[0], ext)
            st['preamble'] += 1
        if not lead and _cn_heading_member(nm) and _cn_division(lines[i0]):
            body = next((j for j in range(i0+1, len(lines)) if lines[j].strip()), None)
            if body is not None:
                lead = [i0, body]
        if not lead and lab is None:
            lead = _leading_heading(lines, i0)
        if lead is not None:
            i0 = lead[-1]
            lab = labels.line_label(lines[i0])
            if (not lab and uslug == '2:cn-gongbao-split' and _cn_heading_member(nm)
                    and _cn_division(lines[lead[0]])):
                # Only at the opening below the chapter, not quoted references
                # in running text. An orphan closing quote stays in the span.
                t = lines[i0].strip()
                if re.match(r'”第[一二三四五六七八九十百]+[条條](?![”」])', t):
                    lab = labels.line_label(t[1:])
                elif item := re.match(r'(?:\([一二三四五六七八九十]+\)|（[一二三四五六七八九十]+）)', t):
                    lab = (nm, item[0])
        endl = next((i for i in range(i0 + 1, len(lines)) if FURNITURE.match(lines[i])), len(lines))
        cn_start = (lab and labels.unit_of(lab[0]) == "art") or labels.point_label(lines[i0])
        cnf = _cn_following(lines, i0, endl) if cn_start and CJK.search(lines[i0]) else None
        cn_end = endl
        if cnf is not None:
            endl = cnf[0][0][0]
        start = i0 if lead else 0
        cuts = [(i + start, l) for i, l in split_points(lines[start:endl], [lab[0]] if lab else [], owned)]
        bounds = [(i0 if lead is not None else 0, lab)] + cuts
        for h0, h1 in zip(lead or [], (lead or [])[1:]):
            r_ = trim(A, bp(h0), bp(h1))
            if r_:
                T.add("heading", root, th, r_[0], r_[1], ord_source="contents_list",
                      ext=dict(ext, role="structural_heading"))
                st["leading_heading"] = st.get("leading_heading", 0) + 1
        fend = cn_end
        if fend < len(lines):
            r = trim(A, off[fend], len(A))
            st["furniture"] = st.get("furniture", 0) + 1
        # the act's closing formula after its last article ("Palácio dos Bandeirantes, <date>", "Dada en la
        # Sala de Sesiones ...", "IN WITNESS WHEREOF") and the short signature block after it: a signature node
        sec = _second_text(lines, max(i0, bounds[-1][0]), endl) if not ext.get("address_repeated") else None
        sec_end = endl
        if sec is not None:
            endl = sec
        exec_end = endl
        endl, parts = _execution(lines, max(i0, bounds[-1][0]), exec_end, uslug)
        clo = endl
        # trailing structural headings, stacked ones included (CHAPTER 2 + title, then SECTION 1 + title)
        endl, hrs = _heading_tail(A, lines, off, max(i0, bounds[-1][0]), endl)
        # the next point's counter printed alone on the file's last line ("18" closing the file of point 17):
        # a printed_counter note, not provision text
        ctr = None
        nb_ = [i for i in range(max(i0, bounds[-1][0]) + 1, endl) if lines[i].strip()]
        lk = bounds[-1][1][0] if bounds[-1][1] else None
        if nb_ and lk and labels.unit_of(lk) == "pt" and _num(lk) is not None and \
                COUNTER.match(lines[nb_[-1]]):
            printed = int(lines[nb_[-1]].strip())
            # Latvian loose counters also occur out of sequence. Require a separately
            # numbered point in this act and a completed sentence before the counter.
            before = nb_[-2] if len(nb_) >= 2 else max(i0, bounds[-1][0])
            if (nm, nb_[-1]) in folios or printed == _num(lk) + 1 or (uslug.split(":")[-1].startswith("lv-") and
                    printed > _num(lk) and "pt:%d" % printed in owned and lines[before].rstrip().endswith(".")):
                ctr = (nb_[-1], endl)
                endl = nb_[-1]
        # a document attached after the last provision and opened by its title and a contents line
        # (TABLE OF CONTENTS): an annex container, never provision text; signature lines printed
        # before it (For the Regional Steering Committee / The President) are a signature
        anx = sig = None
        tl = next((i for i in range(max(i0, bounds[-1][0]) + 1, endl) if TOC_LINE.match(lines[i])), None)
        # only in a file that opens with a provision designation or a caption line (# Sole article): in a
        # file with neither, the text after a contents line is the body of the instrument itself
        if tl is not None and (lab is not None or lines[i0].lstrip().startswith("#")):
            anx = next((i for i in range(tl - 1, bounds[-1][0], -1) if lines[i].strip()), None)
            if anx is not None and anx > bounds[-1][0] + 1:
                sig = next((i for i in range(bounds[-1][0] + 1, anx) if SIGN_LINE.match(lines[i])), None)
            elif anx is not None and anx <= bounds[-1][0]:
                anx = None
        aend = endl
        if anx is not None:
            endl = sig if sig is not None else anx
        brk = {}
        bfa = _br_final_articles(lines, i0, endl) if (lab is None and not cuts and lead is None and
                                                     (clo < exec_end or BR_LEI_TAIL.search(lines[i0]))) else None
        if bfa and clo == exec_end and (bfa[0] is None or len(bfa[1]) < 2):
            bfa = None
        if bfa is not None:
            if bfa[0] is not None:
                r_ = trim(A, bp(bfa[0]), bp(bfa[1][0][0]))
                if r_:
                    T.add("enacting_words", root, th, r_[0], r_[1], ord_source="contents_list",
                          ext=dict(ext, role="enacting_formula_tail"))
                bounds = []
            for (i_, n_, raw_) in bfa[1]:
                bounds.append((i_, ("art:%d" % n_, raw_)))
                brk[i_] = "%s#art:%d" % (stem_of(nm), n_)
            st["final_articles"] = st.get("final_articles", 0) + len(bfa[1])
        for k, (a, lb) in enumerate(bounds):
            b = bounds[k + 1][0] if k + 1 < len(bounds) else endl
            key = brk.get(a) or (lb[0] if lb else stem_of(nm))
            x = dict(ext, split_from=nm) if k else ext
            stop, tail = bp(b), ()
            cut = None
            if folios and lb and lb[0].startswith('pt:') and b < endl:
                last = next((i for i in range(b-1, a, -1) if lines[i].strip()), None)
                if (nm, last) in folios:
                    cut = last
                    stop = bp(last)
            attached = _publication(A, lines, off, a, b, uslug) if b == endl else None
            if attached:
                stop = bp(attached[0])
            elif lb and b == endl and not (ctr or hrs or anx is not None or sec is not None):
                stop, tail = _shared_tail(A, bp(a), stop, uslug, nm == terminal and clo == exec_end)
            pv = _provision(T, root, th, A, bp(a), stop, lb, work, uslug, key, pk_seen, x)
            _emit_tail(T, root, th, A, tail, ext, st)
            if cut is not None:
                T.add('note', root, th, *trim(A, bp(cut), bp(b)), ord_source='contents_list',
                      ext=dict(ext, role='printed_counter'))
                st['printed_counter'] = st.get('printed_counter', 0) + 1
            if attached:
                i, end, starts = attached
                c = T.add('carried', root, th, *trim(A, off[i], end), ord_source='contents_list',
                          ext=dict(ext, role='attached_document'))
                _line_children(T, c, th, A, lines, off, end, starts)
            if pv and uslug in ('l:cr', '2:eu', '2:cr-gaceta', 's:ar-b', 's:us-tx'):
                _embedded(T, pv, th, A, lines, off, a, b, stop, uslug, lb, nm)
        st["splits"] += len(cuts)
        if ctr:
            r_ = trim(A, bp(ctr[0]), bp(ctr[1]))
            if r_:
                T.add("note", root, th, r_[0], r_[1], ord_source="contents_list",
                      ext=dict(ext, role="printed_counter", counter_of="pt:%s" % printed))
                st["printed_counter"] = st.get("printed_counter", 0) + 1
        if sig is not None:
            r_ = trim(A, bp(sig), bp(anx))
            if r_:
                T.add("signature", root, th, r_[0], r_[1], ord_source="file_order", ext=ext)
                st["signature"] = st.get("signature", 0) + 1
        if anx is not None:
            c = _head_container(T, "annex", root, th, A, lines, off, anx, aend, dict(ext, role="attached_document"))
            r_ = trim(A, bp(anx + 1), bp(aend))
            if c and r_:
                T.add("note", c, th, r_[0], r_[1], ext={"role": "contents_list"})
            st["annex"] += 1
        _emit_headings(T, root, th, hrs, ext, st)
        if clo < exec_end:
            _emit_execution(T, root, th, A, lines, off, clo, exec_end, parts, ext)
            st["closing_formula"] = st.get("closing_formula", 0) + 1
        if sec is not None:
            # the second act: a carried container (its first line its heading) with its own articles,
            # outside the file's act and its counts
            c = _head_container(T, "carried", root, th, A, lines, off, sec, sec_end,
                                dict(ext, split_from=nm, role="second_text"))
            if c and trim(A, bp(sec + 1), bp(sec_end)):
                _second_text_nodes(T, c, th, A, lines, off, sec, sec_end, ext)
            st["second_text"] = st.get("second_text", 0) + 1
        if cnf is not None:
            # Keep the full title and date separate from the articles, including
            # where OCR leaves an uncertain final marker in a carried instrument.
            ss, tail = cnf
            ends = [x[0] for x in ss[1:]] + [tail if tail is not None else cn_end]
            for q, ((a_, date), b_) in enumerate(zip(ss, ends)):
                c = _head_container(T, "carried", root, th, A, lines, off, a_, b_,
                                    dict(ext, split_from=nm, role="following_instrument"), head_end=date)
                if not c:
                    continue
                body = a_ + 1
                if date is not None:
                    body = date + 1
                    rr = trim(A, bp(date), bp(body))
                    T.add("note", c, th, *rr, ext={"role": "issue_date"})
                last = next((i for i in range(b_ - 1, body, -1) if lines[i].strip()), None)
                stop = last if last and CN_UNCERTAIN.match(lines[last]) else b_
                if trim(A, bp(body), bp(stop)):
                    _articles_into(T, c, th, A, lines, off, body, stop, work, uslug, pk_seen,
                                   dict(ext, split_from=nm), "%s#instr:%d/" % (stem_of(nm), q + 1))
                if stop != b_:
                    rr = trim(A, bp(stop), bp(b_))
                    T.add("note", c, th, *rr, ext={"role": "uncertain_marker"})
            if tail is not None:
                r_ = trim(A, bp(tail), bp(cn_end))
                if r_:
                    T.add("note", root, th, r_[0], r_[1], ord_source="contents_list",
                          ext=dict(ext, role="issue_tail"))
            st["following_instrument"] = st.get("following_instrument", 0) + len(ss)
        if fend < len(lines) and r:
            T.add("note", root, th, r[0], r[1], ord_source="contents_list", ext=dict(ext, role="source_page_record"))
    running_print.separate(T, root, uslug, act, texts, pos_of)
    for n in T.nodes:
        if n["kind"] == "provision" and n.get("state_printed") == "repealed_marker":
            st["repealed"] += 1
    # the index counts a heading-only file or split recital as a provision row; the tree holds it as a heading node
    if ia["provisions"] is not None:
        ia["provisions"] -= st["heading_files"] + st.get("recital_files", 0)
    # the index cuts a decree printed twice at both printings; the tree holds the second printing as a note
    # that names the span it repeats, so those index rows are explained by count (never beyond it)
    reps = [n for n in T.nodes if n["kind"] == "note" and (n.get("ext") or {}).get("role") == "repeated_printing"]
    nprov = sum(1 for n in T.nodes if n["kind"] == "provision")
    if reps and isinstance(ia["provisions"], int) and nprov < ia["provisions"]:
        again = sum(n["ext"].get("articles", 0) for n in reps)
        if ia["provisions"] <= nprov + again:
            ia["explanation"] = ("index rows of a repeated printing: the text prints its %d articles a second "
                                 "time (committee report's copy), held as %d repeated_printing note(s); the "
                                 "index counts %d rows, the tree %d provisions" % (again, len(reps),
                                                                                   ia["provisions"], nprov))
            st["c08_repeated_printing"] = ia["provisions"] - nprov
    # a further occurrence with the same bytes as an earlier file shares that file's text blob, so its
    # nodes cannot yet carry coordinates of their own (C03 sibling overlap); such a tree is held with the
    # reason until occurrence coordinates are agreed with the verifier (FLAG-10167): never emitted with
    # an exemption for equal text
    if dup_of:
        out["_held"] = dict(reason="repeated_occurrence_same_bytes",
                            files=sorted("%s=%s" % (k, v) for k, v in dup_of.items()))
    blobs = {th: A for _, A, th in texts}
    if uslug == 'l:tr' or uslug.split(':')[-1].split('-')[0] == 'cn':
        _internal_print(T, blobs, uslug == 'l:tr')
    # page numbers and running heads printed inside a provision (common/page_furniture.py), file by file, after
    # the TR/CN print partition above, so that a whole TR council page head stays one running_page node and its
    # division heads stay (F8; before, a "-2-" carved first left the provision out of that partition)
    for _nm, A_, th_ in texts:
        st["furniture"] = st.get("furniture", 0) + page_furniture.carve(
            T.nodes, A_, th_, lambda k, p, s, e, _th=th_, **kw: T.add(k, p, _th, s, e, **kw), trim, labelled=True)
    # a file held whole as one unnumbered provision gives up its explicit page lines ("-2-", "Sayfa 1 / 2")
    for _nm, A_, th_ in texts:
        st["furniture"] = st.get("furniture", 0) + page_furniture.carve(
            T.nodes, A_, th_, lambda k, p, s, e, _th=th_, **kw: T.add(k, p, _th, s, e, **kw), trim,
            unlabelled_explicit=True)
    st["furniture"] = st.get("furniture", 0) + _furniture_between(T, texts)
    for n in T.nodes:
        del n["_p"]
        addresses.structure(n, uslug, blobs, _ordinal_heading)
    mark_roles(T.nodes, blobs)
    _bind_members(T.nodes, root, members, tid)
    out["_member_map"] = members
    tree["root_key"] = root["node_key"]
    out["node"] = T.nodes
    main, covered = _main_body(T.nodes)
    out["_stats"] = dict(nodes=len(T.nodes), provisions=sum(1 for n in T.nodes if n["kind"] == "provision"),
                         provisions_main=main, articles_main=covered, unparsed=len(unread), references=0, tree_id=tid, files=len(names),
                         duplicate_files=len(dup_of), **st)
    return out


WORDS_MODEL = {"provision", "paragraph", "subparagraph", "point", "indent", "recital", "cell"}


def _furniture_between(T, texts):
    """Page lines (common/page_furniture.py) in the own words of a provision that has children, between them
    (TR "...yapılması" / "-2-" / "(2) Belediye ..."): each becomes a furniture child put in text order; the
    siblings after it get the next ords and are re-keyed by occurrence path with their subtrees. A numbered
    provision gives up every page line, an unnumbered one its explicit page lines only. Only where the children
    already stand in text order in the same file, and never a line at the provision's edge (F8)."""
    made = 0
    for _nm, A, th in texts:
        found = [f for f in page_furniture.spans(A) if f[2] in ("folio", "running_head")]
        if not found:
            continue
        explicit = [f for f in found if f[2] == "folio" and page_furniture._EXPLICIT.match(
            A[f[0]:f[1]].decode("utf-8", "replace").translate(page_furniture._DIGITS))]
        kids = {}
        for n in T.nodes:
            kids.setdefault(n["parent_key"], []).append(n)
        for n in list(T.nodes):
            ks = sorted(kids.get(n["node_key"], ()), key=lambda c: c["ord"])
            if n["kind"] != "provision" or not ks or len(n["segments"]) != 1 or n["segments"][0][0] != th:
                continue
            if n["segments"][0][3] is not None or any(g[0] != th for c in ks for g in c["segments"]):
                continue
            hull = [(min(g[1] for g in c["segments"]), max(g[2] for g in c["segments"])) for c in ks]
            if any(b[0] < a[0] for a, b in zip(hull, hull[1:])):
                continue                    # children not in text order: left as they are
            s0, e0 = n["segments"][0][1], n["segments"][0][2]
            pool = found if n.get("label_raw") else explicit
            fs = [f for f in page_furniture.inside(pool, s0, e0)
                  if not any(a < f[1] and f[0] < b for a, b in hull) and trim(A, s0, f[0]) and trim(A, f[1], e0)]
            if not fs:
                continue
            for f0, f1, r in fs:
                ks.append(T.add("furniture", n, th, f0, f1, label_source="counted", ext={"role": r}))
                made += 1
            ks.sort(key=lambda c: min(g[1] for g in c["segments"]))
            _rekey(T, n, ks, kids)
            kids = {}
            for m in T.nodes:
                kids.setdefault(m["parent_key"], []).append(m)
    return made


def _rekey(T, parent, order, kids):
    """Give parent's children the ords of `order` (1..n) and every node below them the key of its new path."""
    new = {}

    def walk(c, p):
        new[c["node_key"]] = p
        for g in kids.get(c["node_key"], ()):
            walk(g, p + [g["ord"]])
    for i, c in enumerate(order, 1):
        walk(c, parent["_p"] + [i])
    keys = {old: T.keys.node_key(T.tid, p) for old, p in new.items()}
    for i, c in enumerate(order, 1):
        c["ord"] = i
    for n in T.nodes:
        if n["node_key"] in new:
            n["_p"] = new[n["node_key"]]
        if n["parent_key"] in keys:
            n["parent_key"] = keys[n["parent_key"]]
    for n in T.nodes:
        if n["node_key"] in keys:
            n["node_key"] = keys[n["node_key"]]
    T.nxt = {keys.get(k, k): v for k, v in T.nxt.items()}


def _internal_print(T, blobs, tr):
    """Partition residual print in leaf runs (including carried reports).

    Do this before the words model assigns lead/between/closing intervals;
    non-word leaves must not acquire children over just part of their text.
    """
    parents = {n['parent_key'] for n in T.nodes}
    for n in list(T.nodes):
        if n['node_key'] in parents or len(n['segments']) != 1:
            continue
        h, s, e, role = n['segments'][0]
        if role is not None or n['kind'] not in WORDS_MODEL | {'note'}:
            continue
        buf = blobs[h][s:e]
        if tr and not any(t in buf for t in (b'KARAR', b'T.C', b' Raporu')):
            continue
        if not tr and '第'.encode() not in buf:
            continue
        lines, starts, pos = [], [], s
        for line in buf.splitlines(True):
            if line.strip():
                lines.append(' '.join(line.decode('utf-8', 'replace').split()))
                starts.append(pos)
            pos += len(line)
        starts.append(e)
        if not tr and n['kind'] == 'note' and n['ext'].get('role') == 'preamble_words':
            if len(lines) == 1 and _cn_division(lines[0]):
                n['kind'], n['ext']['role'] = 'heading', 'structural_heading'
        if n['kind'] not in WORDS_MODEL or len(lines) < 2:
            continue
        if tr:
            from . import council
            runs = council.inside(lines)
        else:
            runs = ((i, i+1, 'heading', 'structural_heading') for i, t in enumerate(lines)
                    if i and _cn_division(t) and not any(re.fullmatch('目 *录', u) for u in lines[:i]))
        for i, j, kd, what in runs:
            if i or j < len(lines):
                rr = trim(blobs[h], starts[i], starts[j])
                if rr:
                    T.add(kd, n, h, *rr, ext={'role': what})


def mark_roles(nodes, blobs):
    """Table 2, segments: a node of the words model with words of its own around its children (a section
    with its heading child) holds those own pieces as its segments, each marked lead_in (before the first
    child), between or closing (after the last child). Every own byte stays in a piece, so the node's
    extent (the hull of its pieces) is unchanged. A node whose only own words are its printed label keeps
    its plain segment."""
    kids = {}
    pages = {n['parent_key'] for n in nodes if n['kind'] == 'furniture' and
             n.get('ext', {}).get('role') == 'running_page'}
    for n in nodes:
        if n["parent_key"] is not None and len(n["segments"]) == 1:
            kids.setdefault(n["parent_key"], []).append(tuple(n["segments"][0][:3]))
    for n in nodes:
        if n["kind"] not in WORDS_MODEL or len(n["segments"]) != 1 or n["segments"][0][3] is not None:
            continue
        th, s, e, _ = n["segments"][0]
        cut = sorted((a, b) for t, a, b in kids.get(n["node_key"], ()) if t == th)
        if not cut:
            continue
        A = blobs[th]
        pieces, pos = [], s
        for cs, ce in cut:
            if cs > pos:
                pieces.append((pos, cs))
            pos = max(pos, ce)
        if pos < e:
            pieces.append((pos, e))
        own = b" ".join(A[a:b] for a, b in pieces).decode("utf-8", "replace").strip()
        lab = (n.get("label_raw") or "").strip()
        if lab and own.startswith(lab):   # the printed designation is not a lead-in
            own = own[len(lab):]
        if (not pieces or n["node_key"] not in pages) and not any(c.isalnum() for c in own):
            continue
        first, last = cut[0][0], max(b for _, b in cut)
        n["segments"] = [[th, a, b, "lead_in" if b <= first else "closing" if a >= last else "between"]
                         for a, b in pieces]


def _bind_members(nodes, root, members, tid):
    """Each node takes the member of its nearest ancestor that has one when it has none of its own; each
    map row lists the node keys read from it and its leaf spans [node_key, start, end] in tree order."""
    by = {n["node_key"]: n for n in nodes}
    for n in nodes:
        if n is root:
            continue
        e = n.setdefault("ext", {})
        if "member" not in e:
            p = by.get(n["parent_key"])
            while p is not None and p is not root and "member" not in (p.get("ext") or {}):
                p = by.get(p["parent_key"])
            if p is not None and p is not root:
                e["member"] = p["ext"]["member"]
    kids = {n["parent_key"] for n in nodes}
    for m in members:
        m["tree_id"] = tid
        own = [n for n in nodes if n is not root and (n.get("ext") or {}).get("member") == m["position"]]
        m["node_keys"] = [n["node_key"] for n in own]
        m["leaf_spans"] = [[n["node_key"], sg[1], sg[2]] for n in own for sg in member_replay.own_spans(n, kids)]


def _dab_layout(T, root, th, A, lines, off, work, unit, pk_seen, ext, st):
    """Chaptered regulations: contents leaders repeat article numbers; the
    body prints consecutive article captions and sometimes repeats *chapter*
    numbers. Respect those designations rather than renumbering them."""
    at = lambda i: off[i] if i < len(lines) else len(A)
    events, seq = [], []
    # A wrapped article in the contents can lack a leader on its first line.
    first = next((i for i, line in enumerate(lines)
                  if re.fullmatch(r'Chapter +1', line.strip())), len(lines))
    for i, line in enumerate(lines[first:], first):
        z = line.strip()
        if re.fullmatch(r'Chapter +[0-9]+', z):
            events.append((i, 'division', z))
        elif re.fullmatch(r'FORMS|Form +[0-9]+|SCHEDULE|Schedule *- *[0-9]+', z):
            events.append((i, 'annex', z))
        elif (m := re.match(r'(Article +([0-9]+))[.:](?: |$)', z)) and not LEADER.search(z):
            seq.append(int(m[2]))
            events.append((i, 'provision', m[1]))
    if len(seq) < 2 or seq != list(range(1, len(seq) + 1)) or events[0][1] != 'division':
        return False
    start = events[0][0]
    toc = next((i for i in range(start) if lines[i].strip().lower() == 'contents'), start)
    for a, b, role in ((0, toc, 'front_matter'), (toc, start, 'contents_list')):
        if r := trim(A, at(a), at(b)):
            T.add('note', root, th, *r, ext=dict(ext, role=role))
    target = root
    for k, (a, kind, label) in enumerate(events):
        b = events[k + 1][0] if k + 1 < len(events) else len(lines)
        if kind == 'provision':
            addr = 'art:' + label.split()[-1]
            _provision(T, target, th, A, at(a), at(b), (addr, label), work, unit,
                       ext['file'] + '#' + addr, pk_seen, dict(ext, split_basis='article_lines'))
            continue
        end = next((i for i, what, _ in events[k + 1:] if what != 'provision'), len(lines))
        c = _head_container(T, kind, root, th, A, lines, off, a, end, dict(ext))
        c.update(label_raw=label, label_source='text')
        target = c
        if r := trim(A, at(a + 1), at(b)):
            role = 'heading_note' if kind == 'division' else 'annex_words'
            T.add('note', c, th, *r, ext=dict(ext, role=role))
        if kind == 'annex':
            st['annex'] += 1
    return True


def _whole(T, root, th, A, lines, off, work, uslug, pk_seen, ext, st):
    """A file holding the whole act: split with the engine's splitter; the lines before the first chunk are
    a preamble; one chunk or none -> the whole file is one provision."""
    bp = lambda i: len(A) if i >= len(lines) else off[i]
    md = sum(1 for ln in lines if ln.startswith("#")) >= 3
    try:
        ch = provision_chunks(split_text(lines, first_line=1, md_only=md)) or []
    except Exception:            # noqa: BLE001 - the splitter is outside this module; fall back to one node
        ch = []
    st["whole"] += 1
    if uslug.startswith('2:af-dab-') and _dab_layout(
            T, root, th, A, lines, off, work, uslug, pk_seen, ext, st):
        return
    if uslug.startswith('2:af-moj-') and len(ch) < 2:
        # A terminal isolated page counter wrapped in directional marks.
        last = next((i for i in reversed(range(len(lines))) if lines[i].strip()), 0)
        if last >= 2 and not lines[last - 1].strip() and re.fullmatch(
                r' {10,}[\u202a\u202b]{1,2}[0-9]{1,4}\u202c{1,2}\s*', lines[last]):
            _provision(T, root, th, A, 0, bp(last), None, work, uslug, ext['file'], pk_seen, dict(ext))
            T.add('note', root, th, *trim(A, bp(last), len(A)), ext=dict(ext, role='page_number'))
            return
    # a series of articles printed twice line for line: the article lines are the split, whatever the
    # splitter gives (it reads both printings as provisions)
    if len(ch) >= 2:
        ser = _article_lines(lines, 0)
        if ser and _repeated_series(lines, ser) and \
                _whole_by_lines(T, root, th, A, lines, off, work, uslug, pk_seen, ext, st):
            return
    if (len(ch) < 2 or _reiki(uslug)) and _whole_by_lines(T, root, th, A, lines, off, work, uslug, pk_seen, ext, st):
        return
    if len(ch) < 2:
        if uslug == 'l:tr':
            from . import council
            if council.write(T, root, th, A, lines, off, work, uslug, pk_seen, ext, st, whole=True):
                return
        end, parts = _execution(lines, 0, len(lines), uslug)
        order = _order_start(lines, end) if uslug == '2:lv-vestnesis-split' else None
        body = 0
        if order:
            date, subject, body = order
            c = T.add('preamble', root, th, *trim(A, 0, bp(body)), ord_source='contents_list', ext=dict(ext))
            _line_children(T, c, th, A, lines[:body], off, bp(body), {
                0: ('heading', 'title'), date: ('note', 'issue_date'), subject: ('heading', 'subject')})
            st['preamble'] += 1
        pv = _provision(T, root, th, A, bp(body), bp(end), None, work, uslug, ext["file"], pk_seen,
                        dict(ext, whole_text=True))
        if pv and uslug == '2:cr-gaceta':
            _policy_headings(T, pv, th, A, lines, off, end)
        if end < len(lines):
            _emit_execution(T, root, th, A, lines, off, end, len(lines), parts, ext)
        return
    # the splitter's first body chunk is not article 1 although the lines before it open articles 1, 2, ...
    # in order (Madde 1- ... Madde 6- held in its preamble chunk): the article lines are the split
    fb = next((c for c in ch if not str((c.get("path") or [""])[0]).startswith("pre")), None)
    if fb is not None and _num(((fb.get("path") or [""])[0])) != 1:
        lead = _article_lines(lines, 0, fb["line_start"] - 1)
        # no article line before the first body chunk: nothing for the lines to add, the splitter stands
        if lead and [_num(c[1][0]) for c in lead] == list(range(1, len(lead) + 1)) and \
                _whole_by_lines(T, root, th, A, lines, off, work, uslug, pk_seen, ext, st):
            st["article_lines_over_splitter"] = st.get("article_lines_over_splitter", 0) + 1
            return
    a0 = ch[0]["line_start"] - 1
    if trim(A, 0, bp(a0)):
        if _blocks_node(T, "preamble", root, th, A, lines, off, 0, a0, dict(ext)):
            st["preamble"] += 1
    quoted = set(_quoted_lines(lines))
    for k, c in enumerate(ch):
        a = c["line_start"] - 1
        b = ch[k + 1]["line_start"] - 1 if k + 1 < len(ch) else len(lines)
        cp = c.get("path") or []
        if cp and str(cp[0]).startswith("pre"):
            # the splitter's own preamble chunk: a preamble node, never a provision
            if trim(A, bp(a), bp(b)) and _blocks_node(T, "preamble", root, th, A, lines, off, a, b, dict(ext)):
                st["preamble"] += 1
            continue
        lab = c.get("label_raw")
        path = ext["file"] + "#" + "/".join(cp or [str(k + 1)])
        stop, parts = _execution(lines, a, b, uslug) if b == len(lines) else (b, [])
        # Whole instruments have the same layout as article files at the
        # splitter's internal boundaries. Keep its provision path unchanged.
        body_end, hrs = _heading_tail(A, lines, off, a, stop, quoted)
        _provision(T, root, th, A, bp(a), bp(body_end), (None, lab) if lab else None, work, uslug, path, pk_seen,
                   dict(ext, path=c.get("path")))
        _emit_headings(T, root, th, hrs, ext, st)
        if stop < b:
            _emit_execution(T, root, th, A, lines, off, stop, b, parts, ext)


# a supplementary-provisions heading: 附則 / 付則, optionally naming the amending act in brackets, optionally
# marked 抄 (excerpt) after the bracket: "附 則(昭和31年教委規則第7号)抄"
SUPPL = re.compile(r"^[\s#*]*(附|付)[ \t\u3000]*則[ \t\u3000]*([（(][^）)]*[）)])?[ \t\u3000]*(?:抄[ \t\u3000]*)?$")
# an annex heading line: 別表, 別記, 様式 or 第N号様式, with its number (第N号), branch numbers (の2) and
# sub-forms (甲乙), several joined by から/及び/並びに/、/・ (…まで), then an optional bracket and an optional
# 削除 when the line records a deletion ("第25号様式から第27号様式まで", "第39号様式(第77条)　削除")
_ANX_N = "[0-9０-９一二三四五六七八九十百]+"
_ANX_ITEM = ("(?:別表|別記様式|別記|様式|第" + _ANX_N + "号様式)(?:第?" + _ANX_N + "号?)?(?:の" + _ANX_N + ")*"
             "[甲乙丙丁戊]*")
ANNEX_LINE = re.compile(r"^[\s#*]*" + _ANX_ITEM + "(?:(?:から|及び|並びに|、|・)" + _ANX_ITEM + ")*(?:まで)?"
                        r"[ \t\u3000]*([（(][^）)]*[）)])?[ \t\u3000]*(?:削除)?[ \t\u3000]*$")
# a structural heading printed at the foot of an article file (the next chapter's heading and its title
# line, as in cr-gaceta article files; the title may run over two lines, as in ar-b article files): it is
# not part of the article
STRUCT_PREFIX = (r"^[\s#*]*(CAP[IÍ]TULO|T[IÍ]TULO|SECCI[OÓ]N|LIBRO|TITLE|CHAPTER|SECTION|PART)[ \t]+"
                         r"([IVXLCDM]+|[0-9]+|[ÚU]NICO|PRIMERO|SEGUNDO|TERCERO|ONE|TWO|THREE)\b")
STRUCT_HEAD = re.compile(STRUCT_PREFIX + r"[^\n]{0,80}$")
# the same heading in mixed case ("Sección V", "Title II"): only when the line holds the heading word and its
# number alone, so that a sentence starting with a reference ("Título II de esta ley.") is not taken
STRUCT_HEAD_MIXED = re.compile(r"^[\s#*]*(Cap[ií]tulo|T[ií]tulo|Secci[oó]n|Libro|Title|Chapter|Part)[ \t]+"
                               r"([IVXLCDM]+|[0-9]+|[ÚU]nico|Primero|Segundo|Tercero)[ \t]*[.:]?[ \t*]*$")
SENTENCE_END = re.compile(r"[.;:,]\s*$")
CJK_SENTENCE = re.compile(r"[。；：，;:]")


def _cjk_head(line):
    """A CJK structural heading line ("第二章　公平竞争", "第四章”稅款的交納、退補", "第一节"): a part, chapter or
    division designation at the line start, then nothing, or a space or quote and a short title that
    ends no sentence."""
    lab = labels.line_label(line)
    if not lab or labels.unit_of(lab[0]) not in ("chap", "div", "part") or not lab[1].startswith("第"):
        return False
    t = line.strip(" \t\u3000#*\n")
    if not t.startswith(lab[1]):
        return False
    rest = t[len(lab[1]):]
    if rest and rest[0] not in " \t\u3000\u201d\u201c\"":
        return False
    return len(rest) <= 40 and not CJK_SENTENCE.search(rest)


# Confirm the place/office and the beginning of a date, not just the name of
# a building. A wrap between 'dos' and 'Bandeirantes' is joined for matching
# only. The shared closing test sees the same line as these confirmations.
CLOSING = re.compile(r"^[\s#*]*(Pal[aá]cio dos Bandeirantes,? +(?:(?:aos )?[0-9]|na data da assinatura digital\b)|"
                     r"Dada en la Sala de Sesiones\b|Ministru prezidents [A-ZĀČĒĢĪĶĻŅŠŪŽ]\.|"
                     r"IN WITNESS WHEREOF\b|Publ[ií]quese\b|Comun[ií]quese\b|Pal[aá]cio do Gov[eê�]rno\b|"
                     r"Assembl[eé]ia Legislativa do Estado de S[aã]o Paulo, aos\b)")
TRAILING = DEFAULT_TRAILING + trailing_for('pt', 'es') + (
    'Ministru prezidents', 'Assembleia Legislativa', 'Assembléia Legislativa',
    'Palácio do', 'Palacio do', 'Palacio dos', 'Publiquese', 'Comuniquese',
)
BR_APPENDIX = re.compile(r"Anexos?(?:\s*(?:[IVXLCDM]+|[0-9]+))?(?:\s+\(NR\))?$", re.I)
BR_CORRECTION = re.compile(r"\(?Retifica[çc](?:[ãa]o|[õo]es)\b", re.I)
LV_APPENDIX = re.compile(r"(?:\d+\.\s*)?Pielikums|LĪGUMS|Apstiprināt[asi]", re.I)


LV_OFFICE = re.compile(r'(?:Ministru prezidents|Valsts prezidents|Ministru prezidenta vietā\s*[-–—].{0,90}|'
                       r'\w+ ministrs, Ministru prezidenta biedrs|Latvijas Republikas .{1,48} priekšsēdētājs)'
                       r'\s+[A-ZĀČĒĢĪĶĻŅŠŪŽ]\.')


def _order_start(lines, end):
    """Cabinet or prime minister's order: designation, dateline/protocol,
    subject (sometimes wrapped), then operative text. Never close at the opening date."""
    top = ' '.join(x.strip() for x in lines[:min(3, end)])
    if not re.match(r'Ministru (?:kabineta|prezidenta) (?:rīkojums|noteikumi)\b', top):
        return 0
    for i in range(1, min(4, end - 2)):
        j = i + 1
        t = lines[i].strip()
        if t == 'Rīgā':
            t += ' ' + lines[j].strip()
            j += 1
        if not re.match(r'(?:\(prot\..{1,48}\) )?Rīgā \d{4}\.\s*gada\b', t):
            continue
        if re.match(r'\s*(?:\(prot\.|\d+\.\s*§\))', lines[j], re.I):
            j += 1
        subject = j
        # One subject line; a lower-case continuation belongs to the title.
        if j + 1 >= end or not lines[j].strip():
            return 0
        j += 1
        if lines[j].lstrip()[:1].islower() or lines[j - 1].strip() == 'Par':
            j += 1
        return (i, subject, j) if any(x.strip() for x in lines[j:end]) else None
    return 0


def _decree_officers(lines, i, end):
    """Some decrees have no palace/date. Require the completed effective
    article, uppercase signer line and two mixed-case signers together."""
    if i + 2 >= end or not lines[i].isupper() or not re.search(
            r'\bEste decreto entra em vigor\b.*\.\s*$', lines[i - 1]):
        return False
    for j in range(i, i + 3):
        words = lines[j].split()
        if not 2 <= len(words) <= 10 or not all(w.isalpha() for w in words):
            return False
        if j > i and (lines[j].isupper() or any(not (w.istitle() or w in ('da', 'de', 'dos', 'do', 'das', 'e'))
                                               for w in words)):
            return False
    return True


def _dateline(lines, first, i, end):
    """An isolated terminal date after a completed sentence, not a date within it.
    The text export can leave the document's closing tag on its own line."""
    t = lines[i].strip()
    if t.startswith('San José, ') and '.—' in t and len(t) <= 320:
        date, _, signer = t.partition('.—')
        rest = [x.strip() for x in lines[i + 1:end] if x.strip()]
        # An officer's name may wrap onto the publication ticket line.
        ticket = len(rest) == 1 and re.fullmatch(
            r'(?:[^.—]{1,90}\.—)?\d vez\.—(?:O\. C\. Nº \d+\.—)?\(\d+\)\.', rest[0])
        if signer.strip() and (not rest or ticket):
            end = i + 1  # no subsequent body beyond the validated ticket
            t = date.replace(', 1º de ', ', 1 de ') + '.'
    if not t.endswith('.') or not re.search(r' de[l]? \d{4}\.$', t):
        return False
    if any(x.strip() and not re.fullmatch(r'<[^>]*</body>', x.strip()) for x in lines[i + 1:end]):
        return False
    prev = next((x.strip() for x in reversed(lines[first:i]) if x.strip()), '')
    if not prev.endswith('.'):
        return False
    # Same month grammar with and without a place. Test a synthetic prefix
    # only for a bare day; both forms must match the entire line.
    date = re.sub(r' del (\d{4})\.$', r' de \1.', t)
    if date[0].isdigit():
        date = 'Lugar, ' + date
    return place_date_line(date, ('es',))


def _attachments(lines, i, end, quoted, lv):
    """(First line, first body line, container kind) after an execution.
    A second printing with its own enactment was already separated upstream.
    Corrections and tables here are attachments, not new articles of the act."""
    parts = []
    published = False
    for j in range(i + 1, end):
        if j in quoted:
            continue
        t = lines[j].strip(' \t#*\r\n')
        if lv:
            if LV_APPENDIX.fullmatch(t):
                parts.append((j, j + 1, 'annex'))
            continue
        nxt = lines[j + 1].strip() if j + 1 < end else ''
        if BR_PUBLISHED.match(t):
            published = True
        elif BR_APPENDIX.fullmatch(t):
            parts.append((j, j + 1, 'annex'))
        elif published and BR_TITLE.match(t) and not t.lower().endswith('.pdf'):
            parts.append((j, j + 1, 'carried'))
        elif published and t in ('LEI', 'DECRETO', 'RESOLUÇÃO') and BR_TITLE.match(t + ' ' + nxt):
            parts.append((j, j + 2, 'carried'))
        elif published and place_date_line(t, ('pt',)) and re.match(r'CC[- ]ATL\b', nxt):
            parts.append((j, j + 1, 'carried'))
        elif BR_CORRECTION.match(t) and (not parts or parts[-1][2] == 'annex'):
            parts.append((j, j + 1, 'carried'))
    return parts


def _execution(lines, first, end, unit):
    """An execution and its distinct attached documents or corrections. Bound
    the officers' block separately, not the length of the attachments."""
    if unit in ('2:cn-gongbao-split', 'l:cr', '2:cr-gaceta'):
        last = next((i for i in range(end-1, first, -1) if lines[i].strip()), None)
        if last is not None:
            t = lines[last].strip()
            if unit == '2:cn-gongbao-split':
                if CN_DATE_LINE.match(t) and (start := _cn_signed(lines, first, last)) is not None:
                    return start, []
            elif t == 'Acuerdo definitivamente aprobado.' and last > first+1 and (
                    lines[last-1].strip() == 'Publíquese en el Diario Oficial La Gaceta.'):
                return last-1, []
            elif (re.fullmatch(r'(?:[^.;:]{1,80},\s*)?Alcalde(?:sa)? Municipal\.[—–-]', t) or
                  re.fullmatch(r'[^.;:,]{2,36}, [^.;:,]{2,36}, \d{1,2} de [a-z]+ del? \d{4}\.', t)):
                if last > first+1 and lines[last-1].strip().startswith('Publíquese. Rige '):
                    return last-1, []
                return last, []
    quoted = set(_quoted_lines(lines[:end]))
    for i in range(first + 1, end):
        if i in quoted:
            continue
        t = lines[i].strip(' \t#*\r\n')
        if unit in ('l:cr', '2:cr-gaceta') and _dateline(lines, first, i, end):
            return i, []
        if t in ('Palácio dos', 'Palacio dos') and i + 1 < end:
            t += ' ' + lines[i + 1].strip()
        lv = unit == '2:lv-vestnesis-split'
        office = False
        if lv and t.startswith(('Ministru', 'Latvijas Republikas', 'Valsts prezidents', 'Likums')) or (
                lv and 'Ministru prezidenta biedrs' in t):
            joined = ' '.join(x.strip() for x in lines[i:min(i + 3, end)])
            office = LV_OFFICE.match(joined) or re.match(
                r'Likums .{0,40}pieņemts \d{4}\..{1,40} Valsts prezidents [A-ZĀČĒĢĪĶĻŅŠŪŽ]\.', joined)
        if unit == 's:br-sp':
            if re.match(r'Pal[aá�]cio do Gov[eê�]rno\b', t, re.I):
                t = 'Palácio do Governo'
            office = _decree_officers(lines, i, end)
        if not office and not CLOSING.match(t):
            continue
        pair = ('\n' + t).encode()
        trailing = TRAILING + (t,) if office else TRAILING
        if close_span(pair, 0, len(pair), headings=(), trailing=trailing, strip_md=True)[1] != 'trailing':
            continue
        parts = []
        if office or t.startswith(('Palácio', 'Palacio', 'Assembl', 'Ministru')):
            parts = _attachments(lines, i, end, quoted, lv or t.startswith('Ministru'))
        stop = parts[0][0] if parts else end
        rest = [x for x in lines[i:stop] if x.strip()]
        limit = 50 if any(BR_PUBLISHED.match(x) for x in rest) else 15
        if len(rest) <= limit and sum(map(len, rest)) <= limit * 100 and not any(TOC_LINE.match(x) for x in rest) \
                and not any(labels.text_label(x.strip()) for x in rest[1:]):
            return i, parts
    return end, []


def _emit_execution(T, parent, th, A, lines, off, start, end, parts, ext):
    bp = lambda i: len(A) if i >= len(lines) else off[i]
    r = trim(A, bp(start), bp(parts[0][0] if parts else end))
    if r:
        T.add('signature', parent, th, r[0], r[1], ord_source='contents_list', ext=dict(ext, role='closing_formula'))
    for k, (a, title_end, kind) in enumerate(parts):
        b = parts[k + 1][0] if k + 1 < len(parts) else end
        c = _head_container(T, kind, parent, th, A, lines, off, a, b,
                            dict(ext, role='attached_document'), head_end=title_end)
        body = trim(A, bp(title_end), bp(b))
        if c and body:
            _attachment_body(T, c, th, A, body)


ORD_HEAD = tuple(map(re.compile, headings_for('es_ord', default=False)))


def _ordinal_heading(line):
    return any(p.fullmatch(line.strip(' \t#*-\r\n')) for p in ORD_HEAD)


# Only at the start of a split article file, not an arbitrary line in the body.
FILE_DIV = re.compile(r'^(?:Se[çc][ãa]o|Subse[çc][ãa]o|Disposi[çc][õo]es Transit[óo]rias)\b', re.I)
MUNI_FORMULA = re.compile(r'^(?:RESUELVE|ACUERDA|DECRETA|POR TANTO)\s*[:,;.]?$', re.I)


def _division_title(t):
    t = t.strip(' \t#*-\r\n')
    return (bool(FILE_DIV.match(t) or re.fullmatch(r'SECCI[ÓO]N [A-Z]', t)) or _ordinal_heading(t) or
            _ordinal_heading(re.split(r':|\s+[-–—]\s+', t, maxsplit=1)[0]))


def _file_opening(lines, first, unit, name):
    """A caption, possibly stacked, or an entire municipal preamble above
    a single printed article. Require agreement with the split-file address.
    A reform quoting other articles instead is handled within its own body."""
    br = unit == 's:br-sp'
    if not br and unit != 'l:cr':
        return None
    m = re.fullmatch(r'(?:art|adt)-(\d+)' if br else r'articulo-(\d+)', stem_of(name))
    if not m:
        return None
    num = int(m[1])
    if br:
        run = _br_articles(lines, first, len(lines))
        if not run or run[0][1] != num:
            return None
        body = run[0][0]
        if not all(x.lstrip().startswith('#') or not x.strip() for x in lines[first:body]):
            return None
    else:
        quoted = set(_quoted_lines(lines))
        body = next((i for i in range(first + 1, len(lines)) if i not in quoted and
                     (lb := labels.line_label(lines[i])) and lb[0] == 'art:%d' % num and
                     not ES_REF.match(lines[i].strip()[len(lb[1]):]) and not LEADER.search(lines[i])), None)
        if body is None and num == 1:
            body = next((i for i in range(first+1, len(lines)) if i not in quoted and
                         re.match(r'[ÚU]nico\.[—-] ', lines[i], re.I) and lines[i-1].rstrip().endswith(':')), None)
        if body is None and num == 1 and lines[first].startswith('MUNICIPALIDAD DE '):
            body = next((i for i in range(first+1, len(lines)) if i not in quoted and re.match(
                r'El Concejo Municipal de .{1,60} en uso de sus facultades y atribuciones dispone ', lines[i])), None)
        if body is None and _division_title(lines[first]):
            body = next((i for i in range(first + 1, min(first + 4, len(lines))) if i not in quoted and
                         addresses.plural_article(num, lines[i]) and not LEADER.search(lines[i])), None)
        if body is None and num == 1 and any('CERTIFICACIÓN' in t for t in lines[first:]):
            body = next((i for i in range(first + 1, len(lines)) if
                         re.match(r'Acuerdo \d+[°º]?[—-]', lines[i]) and
                         any(_division_title(t) for t in lines[max(first, i-3):i])), None)
        if body is None:
            return None
    if body <= first:
        return None
    heads = [i for i in range(first, body) if _division_title(lines[i]) and
             (not lines[i].lstrip().startswith('- ') or lines[i].rstrip().endswith(' -'))]
    if not br:
        # A chapter of recitals is not a multi-page caption of the operative part.
        for i, j in zip(heads, heads[1:] + [body]):
            if sum(bool(t.strip()) for t in lines[i:j]) > 3:
                heads = [h for h in heads if h >= j]
    if not heads and (br or (body - first <= 3 and num != 1 and
                             all(len(t) <= 150 and not SENTENCE_END.search(t.strip()) for t in lines[first:body]))):
        heads = [first]
    return heads + [body]


def _municipal_intro(T, root, th, A, lines, off, end, ext):
    """Recitals and enacting words often run together without blank lines."""
    r = trim(A, 0, off[end])
    if not r:
        return
    c = T.add('preamble', root, th, *r, ord_source='contents_list', ext=dict(ext, role='preamble'))
    starts = []
    cert = False
    for i in range(end):
        t = lines[i].strip()
        if not t:
            continue
        if re.fullmatch(r'CERT-\d+-\d{4}', t):
            cert = True
        if t == 'CERTIFICA:':
            cert = False
        kd = ('enacting_words' if MUNI_FORMULA.fullmatch(t) or t == 'CERTIFICA:' else
              'note' if cert else
              'heading' if t.isupper() and len(t) <= 130 else 'note')
        if not starts or starts[-1][1] != kd or not lines[i-1].strip() or kd == 'enacting_words' or _division_title(t) or (
                kd == 'heading' and lines[i-1].startswith('MUNICIPALIDAD DE ')) or (
                kd == 'note' and labels.line_label(t)):
            starts.append((i, kd))
    for (i, kd), (j, _) in zip(starts, starts[1:] + [(end, '')]):
        role = 'title' if kd == 'heading' else 'preamble_words'
        if kd == 'heading' and _division_title(lines[i]):
            role = 'division'
        T.add(kd, c, th, *trim(A, off[i], off[j]), ext={'role': role})


def _last_content(lines):
    return next((i for i in reversed(range(len(lines))) if lines[i].strip()), -1)


def _adopting(lines):
    return bool(lines and re.fullmatch(r'HAS ADOPTED THIS (DECISION|REGULATION|DIRECTIVE):', lines[_last_content(lines)].strip()))


def _recital_fragment(T, root, th, A, lines, off, first, ext):
    adoption = _last_content(lines)
    if first + 2 > adoption or not EN_REF.match(' '.join(lines[first:first+2])):
        return False
    start, end = trim(A, 0, len(A))
    c = T.add('preamble', root, th, start, end, ext=dict(ext, role='recital_file'))
    T.add('note', c, th, *trim(A, start, off[adoption]), ext={'role': 'preamble_words'})
    T.add('enacting_words', c, th, off[adoption], end)
    return True


def _embedded(T, parent, th, A, lines, off, a, b, stop, unit, lab, name):
    """Intra-member numbering under one provision. Do not mint the quoted
    article numbers again as independent addresses of the amending act."""
    starts = []
    if unit == '2:eu':
        if not lab or b - a < 4 or not any(re.match(r'\(\d+\) Articles? \d+.* (?:amended|replaced|deleted|inserted)\b', t) for t in lines[a+1:b]):
            return
        for i in range(a + 1, b):
            t = lines[i].strip()
            m = re.match(r'\(\d+\) ', t)
            if m:
                starts.append((i, 'amendment_item', m[0].strip()))
            elif starts and re.fullmatch(r"['‘]?Article \d+[a-z]{0,2}", t):
                starts.append((i, 'replacement_text', t.lstrip("'‘")))
    elif unit == '2:cr-gaceta':
        for i in range(a+1, b):
            m = re.match(r'(Artículo \d+[º°])[—-]Vigencia\.', lines[i])
            if m:
                starts.append((i, 'effective_date', m[1]))
    elif unit == 's:us-tx':
        if not any('Compact' in t and 'reads as follows:' in t for t in lines[a:min(a+5, b)]):
            return
        for i in range(a+1, b):
            m = re.match(r'(SECTION (\d+))\. [A-Z]', lines[i])
            if m and lines[i].isupper():
                if int(m[2]) != len(starts)+1:
                    return
                starts.append((i, 'compact_section', m[1]))
        if len(starts) < 2:
            return
    elif unit == 'l:cr' and lines[a].startswith('MUNICIPALIDAD ') and 'DOCUMENTO CONEXO' in lines[a:a+8]:
        # A separate cover and an opening caption on an unnumbered publication.
        i = a
        while i < min(b, a+25) and off[i] < stop:
            j = i+1
            if lines[i].strip().isupper() and len(lines[i]) < 120:
                while j < b and off[j] < stop and lines[j-1].endswith(' Y') and lines[j].isupper():
                    j += 1
                T.add('heading', parent, th, *trim(A, off[i], min(stop, off[j] if j < len(lines) else stop)),
                      ext={'role': 'title'})
            if lines[i].strip() == 'PRESENTACIÓN':
                break
            i = j
    elif unit == 'l:cr' and re.match(r'[ÚU]nico\.[—-] Se reform', lines[a], re.I):
        for i in range(a+1, b):
            m = re.match(r'["“]?(Artículo \d+)\.[—-]', lines[i])
            if m:
                starts.append((i, 'replacement_text', m[1]))
            if starts and lines[i].startswith('Rige a partir de'):
                stop = min(stop, off[i])
                b = i
                break
    elif unit == 's:ar-b' and re.search(r'quedarán redactados de la siguiente forma:', lines[a], re.I):
        for i in range(a+1, b):
            m = re.match(r'["“](Artículo \d+):', lines[i])
            if m:
                starts.append((i, 'replacement_text', m[1]))
    elif unit == 's:ar-b':
        for i in range(a+1, b-2):
            m = re.match(r'(ARTIULO \d+)\.-', lines[i+2])
            if m and off[i+2] < stop and AR_DIV.fullmatch(lines[i].strip()):
                T.add('heading', parent, th, *trim(A, off[i], off[i+2]), ext={'role': 'division'})
                starts.append((i+2, 'embedded_article', m[1]))
                break
    elif lab:
        if name.endswith('-transitorio.md'):
            starts = [(i, 'embedded_article', lb[1]) for i, lb in _article_lines(lines, a+1, end=b)]
        elif lab[0].startswith('art:'):
            for i in range(a + 1, b):
                m = re.match(r'(Artículo \d+(?:\.\d+|[º°]))[—-]', lines[i])
                if m and labels.line_label(lines[i]) == lab:
                    starts.append((i, 'article_part', m[1]))
    else:
        cuts = _article_lines(lines, a, end=b, least=1)
        if cuts and cuts[0][0] > a and _amended_text(lines, a, cuts):
            starts = [(i, 'replacement_text', lb[1]) for i, lb in cuts]
    starts = [s for s in starts if off[s[0]] < stop]
    for (i, role, label), (j, _, _) in zip(starts, starts[1:] + [(b, '', '')]):
        end = min(off[j] if j < len(lines) else len(A), stop)
        starts_at = end
        if unit in ('l:cr', 's:ar-b'):
            # A replacement chapter between consecutive quoted articles.
            head = next((h for h in range(max(i+1, j-3), j) if off[h] < end and
                         (_division_title(lines[h]) or AR_DIV.fullmatch(lines[h].strip()))), None)
            if head is not None:
                starts_at = off[head]
        T.add('paragraph', parent, th, *trim(A, off[i], starts_at), label_raw=label, label_source='text',
              ext={'role': role})
        if starts_at < end:
            T.add('heading', parent, th, *trim(A, starts_at, end), ext={'role': 'replacement_heading'})


def _leading_heading(lines, i0):
    """Starts of stacked heading blocks and the terminating article, or None."""
    if not _ordinal_heading(lines[i0]):
        return None
    heads = [i0]
    title = 0
    for i in range(i0 + 1, len(lines)):
        t = lines[i].strip()
        if not t:
            continue
        if _ordinal_heading(t):
            heads.append(i)
            title = 0
            continue
        lb = labels.line_label(t)
        if lb:
            return heads + [i] if labels.unit_of(lb[0]) == "art" else None
        title += 1
        if title > 2 or len(t) > 120 or (not t.isupper() and SENTENCE_END.search(t)):
            return None
    return None


# The shared test rejects a reference wrapped inside a sentence. Include local
# chapter words and ordinal numbers absent from the multilingual set.
EXTRA_HEAD = headings_for('es_ord', 'us_cfr', default=False)
HEADINGS = headings_for('es_ord', 'us_cfr') + (STRUCT_PREFIX, STRUCT_HEAD_MIXED)


def _heading_tail(A, lines, off, first, end, quoted=None):
    if quoted is None:
        quoted = set(_quoted_lines(lines[:end]))
    spans = []
    while True:
        hd = _trailing_heading(lines, first, end, quoted)
        if hd is None:
            return end, spans[::-1]
        r = trim(A, off[hd], len(A) if end >= len(lines) else off[end])
        if r:
            spans.append(r)
        end = hd


def _emit_headings(T, root, th, hrs, ext, st):
    for start, end in hrs:
        T.add('heading', root, th, start, end, ord_source='contents_list',
              ext=dict(ext, role='structural_heading_following'))
        st['trailing_heading'] = st.get('trailing_heading', 0) + 1


def _trailing_heading(lines, first, end, quoted=None):
    """The line index where a trailing structural heading (heading line, then at most two title lines that
    do not end a sentence) starts within lines (first, end), or None."""
    nb = [i for i in range(first + 1, end) if lines[i].strip()]
    if quoted is None:
        quoted = set(_quoted_lines(lines[:end]))
    for k in (1, 2, 3):
        if len(nb) < k or nb[-k] in quoted:
            continue
        h = lines[nb[-k]]
        # A compact CJK title has no space after its chapter number.
        # Require a detached final line, not a cross-reference in prose.
        if (k == 1 and not lines[nb[-1]-1].strip() and
                re.fullmatch(r'第[一二三四五六七八九十百]+[章節节](?!的|所|第|規定|规定)[\u3400-\u9fff、]{2,40}', h.strip()) and
                not re.search(r'适用|適用|規定|规定|参见|參見', h)):
            return nb[-1]
        if k == 2 and re.fullmatch(r'Section [A-Z]', h.strip()) and any(
                re.fullmatch(r'TITLE [IVXLCDM]+', lines[t].strip()) for t in nb[-5:-2]) and not SENTENCE_END.search(lines[nb[-1]]):
            return nb[-2]
        cjk = _cjk_head(h)
        extra = any(re.match(p, h.strip(' #*\t\r\n')) for p in EXTRA_HEAD)
        if not cjk and (not (extra or STRUCT_HEAD.match(h) or STRUCT_HEAD_MIXED.match(h)) or labels.text_label(h.strip())):
            continue
        if not cjk:
            pair = (lines[nb[-k] - 1] + "\n" + h).encode()
            if close_span(pair, 0, len(pair), headings=HEADINGS, trailing=TRAILING, strip_md=True)[1] != "heading":
                continue
        tail = [lines[i].strip() for i in nb[len(nb) - k + 1:]]
        if any(re.match(r'["“]Artículo \d+:', t) for t in tail):
            continue
        if all(len(t) <= 200 and not labels.text_label(t) and not SENTENCE_END.search(t) and
               not (cjk and (len(t) > 40 or CJK_SENTENCE.search(t))) for t in tail):
            return nb[-k]
    return None


CAPTION = re.compile(r"^[ \t\u3000]*[（(][^）)]*[）)][ \t\u3000]*$")
# an amendment note printed in brackets ("(平19規則78・一部改正)", "(一部改正〔平成12年教委規則17号〕)"): it records
# the history of the text before it and is never a caption
AMEND_NOTE = re.compile(r"〔|^[（(](?:全部改正|一部改正|追加|削除|全改|旧)|"
                        r"(?:明|大|昭|平|令)[0-9０-９元]+(?:年)?[^)）]{0,6}?(?:条例|規則|訓令|告示|規程|要綱|訓|告|達|規|条)[0-9０-９]")


def is_caption(line):
    """A caption line: the whole line is one bracket pair (with brackets nested inside it, as in
    "(指定自立訓練(機能訓練)を行う場合の従業者の配置の基準)") that is not an amendment note."""
    t = line.strip(" \t\u3000\u00a0")
    if len(t) < 3 or t[0] not in "（(" or t[-1] not in "）)":
        return False
    d = 0
    for k, ch in enumerate(t):
        d += ch in "（("
        d -= ch in "）)"
        if d < 0 or (d == 0 and k < len(t) - 1):
            return False
    return d == 0 and not AMEND_NOTE.search(t)


# A printed reference may have the same display depth as a real article,
# including its own Markdown heading and a second, unmarked copy in a cell.
_BRANCH = re.compile(r'の([0-9%s]{1,12})(?![0-9%s])' % (labels.KN, labels.KN))
_TABLE_TITLE = re.compile(r'別表第' + _N + r'(?:の' + _N + r')*　')
_TABLE_OPEN = re.compile(r'次の表の(?:左|上)欄.*(?:中欄.*(?:右|下)欄|(?:右|下)欄.*読み替)')
_AMEND_OPEN = re.compile(r'一部を、?次の(?:ように|とおり)改正する。$')
_AMEND_LINK = re.compile(r'(?:第' + _N + r'[項号](?:の' + _N + r')?[ァ-ヿ]?)*(?:中|を|の(?:次|前|見出し)|に次)')
_INSERT_BODY = re.compile(r'次の(?:ように|' + _N + r'条を)(?:改める|加える)。$')


def _jp_embedded(lines, a, b):
    """Table cells and targets in a partial revision cannot set the article
    counter. Scope to this main/division/supplement slice. End at a caption
    or an operative line, not at a blank between cells or before a target.
    """
    table = revision = insert = False
    for i in range(a, b):
        t = lines[i].strip()
        if not t:
            continue
        if '欄' in t and _TABLE_OPEN.search(t):
            table = True
            continue
        if '改正する。' in t and _AMEND_OPEN.search(t):
            revision, table = True, False
            continue
        if not (table or revision):
            continue
        if is_caption(t):
            table = revision = insert = False
            continue
        if revision and '次の' in t and _INSERT_BODY.search(t):
            insert = True
        lab = labels.line_label(t)
        if not lab or not lab[0].startswith('art:'):
            continue
        rest = t.partition(lab[1])[2].strip()
        if not rest:
            nxt = next((lines[j].strip() for j in range(i+1, min(b, i+5)) if lines[j].strip()), '')
            rest = nxt.removeprefix(lab[1]).strip()
        if table:
            # Multi-column cells may themselves contain a sentence. A
            # single operative sentence or a joint deletion resumes text.
            # An inline table citation can have a spaced title. Its gap
            # is not a column boundary (keep any other column gaps).
            if '削除' not in rest and (not rest.endswith('。') or '　' in _TABLE_TITLE.sub('', rest)):
                yield i
                continue
            table = False
        if revision:
            if insert or _AMEND_LINK.match(rest):
                yield i
                insert = False
                continue
            revision = False


def _article_lines(lines, a0, end=None, least=2, points=False, reiki=False):
    """0-based lines in [a0, end) that open an article (第N条 and the like): article designations whose
    numbers rise strictly and are not repeated; fewer than `least` -> none. With points=True the
    designations read are numbered points (一、 二、), used only where no article designation is found."""
    out, seen, last = [], set(), None
    limit = len(lines) if end is None else end
    embedded = set(_jp_embedded(lines, a0, limit)) if reiki else ()
    for i in range(a0, limit):
        if i in embedded:
            continue
        if points:
            lab = labels.point_label(lines[i])
        else:
            lab = labels.line_label(lines[i])
            if not lab and reiki:
                # In Japanese article designations 百 has implicit coefficient one.
                raw = labels.LEAD.sub('', lines[i], count=1)
                if raw.startswith('第百'):
                    prefix = '第一百一十' if raw.startswith('第百十') else '第一百'
                    used = 3 if raw.startswith('第百十') else 2
                    norm = labels.line_label(prefix + raw[used:])
                    if norm and norm[0].startswith('art:'):
                        lab = norm[0], raw[:used] + norm[1][len(prefix):]
            if not lab or labels.unit_of(lab[0]) != "art":
                continue
            # an article opens with its designation followed by a space or the line's end; a line such as
            # 第38条第1項第1号 (a table cell or a continued reference) does not open one
            rest = lines[i][labels.LEAD.match(lines[i]).end():]
            rest = rest[rest.find(lab[1]) + len(lab[1]):] if lab[1] in rest else ""
            if reiki and 'の' in lab[1]:
                # Repeat the branch suffix without changing adjacent reference
                # words or truncating the label at its first inserted article.
                while extra := _BRANCH.match(rest):
                    number = labels.kan(extra[1])
                    if number is None:
                        break
                    lab = lab[0] + '-' + str(number), lab[1] + extra[0]
                    rest = rest[extra.end():]
                if rest.startswith(('の規定', 'の適用', 'の次', 'の見出し')):
                    continue
            # A bare article citation next to a form in a register row
            # cannot advance the article counter past the next real article.
            if (reiki and not rest.strip() and i + 1 < len(lines) and
                    _FORM_LABEL.match(lines[i + 1]) and '様式' in lines[i + 1] and
                    any(lines[j].strip() == '様式' and _COLUMN_TITLE.fullmatch(lines[j - 1].strip())
                        for j in range(max(a0 + 1, i - 6), i))):
                continue
            if rest and not JOINT.match(rest) and (rest[0] in REF_CONT_WORD or REF_CHAIN.match(rest)):
                continue
            if LEADER.search(lines[i]) or ES_REF.match(rest) or EN_REF.match(lines[i]):
                continue
        if not lab:
            continue
        # branch articles (第14条の2 after 第14条) rise too
        k, n = lab[0], (_num(lab[0]) if points else _art_order(lab[0]))
        if k in seen or n is None or (last is not None and n <= last):
            continue
        out.append((i, lab))
        seen.add(k)
        last = n
    return out if len(out) >= least else []


def _repeated_series(lines, cuts):
    """A file that prints its series of articles twice, line for line (a council's adopted decree and the
    committee report's copy of it): (the line after the last article of the first printing, the line where
    the second printing opens), else None. It applies only when the articles run 1, 2, 3 ... from 1, the
    first article's line is printed again after the last article, and every line of the first printing
    is equal to the line at the same place in the second. The last article ends with its first paragraph
    (its designation line and, when that line holds the designation alone, the paragraph below it): where
    it ends is not printed, and the words after it are kept as a note of their own."""
    if len(cuts) < 2 or [_num(c[1][0]) for c in cuts] != list(range(1, len(cuts) + 1)):
        return None
    i1, last = cuts[0][0], cuts[-1][0]
    i2 = next((i for i in range(last + 1, len(lines)) if lines[i] == lines[i1]), None)
    if i2 is None:
        return None
    j = last + 1
    if _heading_only(lines[last], cuts[-1][1]):
        while j < i2 and not lines[j].strip():
            j += 1
    while j < i2 and lines[j].strip():
        j += 1
    n = j - i1
    if i2 + n > len(lines) or any(lines[i1 + k] != lines[i2 + k] for k in range(n)):
        return None
    return j, i2


CJK = re.compile(r"[\u3040-\u30ff\u3400-\u9fff]")


def _heading_only(line, lab):
    """True when an article line carries only its designation ("###### Artículo 100.", "## 第十条")."""
    t = labels.LEAD.sub("", line, count=1)
    k = t.find(lab[1]) if lab and lab[1] else -1
    rest = t[k + len(lab[1]):] if k >= 0 else t
    return not rest.strip(" \t\u3000.．。:：-–—")


def _amended_text(lines, b0, cuts):
    """A file whose text before its first article line speaks of amending (AMEND_LEAD) and whose article
    numbers do not run 1, 2, 3 ... from 1: the instrument amends another and its article lines are the
    amended text it carries (articles 3, 6, 7 of the amended act), not its own provisions."""
    lead = "\n".join(lines[b0:cuts[0][0]])
    if not AMEND_LEAD.search(lead):
        return False
    nums = [_num(c[1][0]) for c in cuts]
    return nums != list(range(1, len(nums) + 1))


def _captioned(lines, cuts, lo):
    """A cut moves up to the caption above the article (a line wholly in brackets, (目的)), so the caption
    is the article's own; an amendment note in brackets stays with the text before it; never above lo or
    onto an earlier cut. A caption in Chinese or Japanese script may stand apart from its article by up
    to two blank lines (Markdown "(目的)", "", "## 第十条"); other scripts keep the one-line rule. A bracket
    line that is the only text of an article printed as a bare designation is that article's body
    ("###### Artículo 100.", "", "(DEROGADO, D.O. 1 DE ENERO DE 2013)"), never the next one's caption."""
    out, prev, plab = [], lo - 1, None
    for i, lab in cuts:
        c = i - 1
        while c > prev and c >= lo and c >= i - 3 and not lines[c].strip():
            c -= 1
        ok = c > prev and c >= lo
        if ok and c < i - 1:
            ok = bool(CJK.search(lines[c])) and is_caption(lines[c])
        elif ok:
            ok = is_caption(lines[c]) if CJK.search(lines[c]) else bool(CAPTION.match(lines[c]))
        if ok and plab is not None and _heading_only(lines[prev], plab) and \
                not any(lines[k].strip() for k in range(prev + 1, c)):
            ok = False
        out.append((c if ok else i, lab))
        prev, plab = i, lab
    return out


def _tail_breaks(lines, first, last):
    """Lines after the body that open supplementary provisions (附則, with the amending act in brackets
    or bare) or an annex (別表, 様式第N号 ...): [(line, 'suppl' | 'annex')]."""
    sup = [i for i in range(first + 1, len(lines)) if SUPPL.match(lines[i])]
    ann = [i for i in range(last + 1, len(lines)) if ANNEX_LINE.match(lines[i])]
    return sorted([(i, "suppl") for i in sup] + [(i, "annex") for i in ann if i > last])


def _head_container(T, kind, parent, th, A, lines, off, a, b, ext, *, head_end=None):
    """A container over [a, b) with an initial heading, by default its first line."""
    bp = lambda i: len(A) if i >= len(lines) else off[i]
    r, h = trim(A, bp(a), bp(b)), trim(A, bp(a), bp(head_end if head_end is not None else a + 1))
    if not r or not h:
        return None
    c = T.add(kind, parent, th, r[0], r[1], ord_source="contents_list", ext=ext)
    T.add("heading", c, th, h[0], h[1], ext={"role": "title"})
    return c


def _reiki(unit):
    return unit.startswith(('s:jp-', 'l:jp-', '2:jp-'))


_ERA_DATE = r'(?:昭和|平成|令和|大正|明治)(?:元|' + _ANX_N + ')年' + _ANX_N + '月' + _ANX_N + '日'
_ENACTMENT = r'(?:規則|条例|訓令)第' + _ANX_N + '号'
# A printed extract starts its own address series even without 附則. Keep
# the same two groups as SUPPL, with group two naming the carried text.
_EXCERPT = re.compile(r'^[\s#*]*()([（(]' + _ERA_DATE + _ENACTMENT +
                      r'(?:抄[）)]|[）)]\s*抄)|○[^。\n]{1,150}[（(]抄[）)])\s*$')


def _reiki_suppl(line):
    # A dated excerpt (抄) can stand alone between two supplementary acts.
    n = r'[\d一二三四五六七八九十百千〇]+'
    excerpt = re.match(
        rf'^[\s#*]*()([（(](?:昭和|平成|令和|大正|明治)(?:元|{n})年{n}月{n}日'
        rf'(?:規則|条例|訓令)第{n}号(?:抄[）)]|[）)]\s*抄))\s*$', line)
    if excerpt:
        return excerpt
    # The issuing authority may print its department in inner parentheses.
    return SUPPL.match(line) or _EXCERPT.match(line) or re.match(
        r'^[\s#*]*(附|付)\s*則\s*([（(][^()（）]*[（(][^()（）]*[）)][^()（）]*[）)])\s*(?:抄\s*)?$', line)


# A complete printed designation, before decorations such as （第２条関係）.
# The number may precede the form type (別記第１号様式), and a dash in a
# table number is significant. Capture the source spelling, not a folded key.
_FORM_NUMBER = r'第?' + _ANX_N + r'号?'
_FORM_LABEL = re.compile(
    r'^[\s#*]*(?:file_download(?=(?:別記)?様式第))?(?P<open>[（(])?(?P<label>(?:[附付]\s*則\s*)?'
    r'(?:(?:別記)?第' + _ANX_N + r'号様式|(?:別紙様式|別記様式|様式|別表|別紙|別図|別記)(?:' +
    _FORM_NUMBER + r')?)(?:[の－―-]' + _ANX_N + r')*[甲乙丙丁戊]*)')
_FORM_DECORATION = re.compile(r'\s*[（(][^()（）\n]{1,96}[）)]')
_FORM_REGISTER = re.compile(r'^[\s#*]*○?(?:別記)?様式(?:一覧表?|目次)\s*$')
_FORM_DELETION = re.compile(r'(?:及び|から)[附付]則別表' + _FORM_NUMBER + r'(?:まで)?\s*削除')


def _form(line):
    if ANNEX_LINE.match(line):
        return True
    m = _FORM_LABEL.match(line)
    if not m:
        return False
    suffix = line[m.end():].rstrip()
    if m['open']:
        # （様式） is an article caption, （様式第１号） is a designation.
        if not suffix.startswith(('）', ')')) or m['label'] == '様式':
            return False
        suffix = suffix[1:]
    if _FORM_DELETION.fullmatch(suffix):
        return True
    # A restriction within a closed pair can itself contain a full stop.
    decorated = False
    while p := _FORM_DECORATION.match(suffix):
        decorated = True
        suffix = suffix[p.end():]
    title = suffix.strip()
    if title in ('', '略', '省略', '［省略］', '削除'):
        return True
    if not (m['open'] or decorated or suffix[0].isspace()):
        return False
    # A reference or the target of an amendment is not an attachment.
    return (not title.startswith(('の', 'に', 'を', 'は', '及び')) and not title.endswith('中')
            and bool(re.fullmatch(r'[^。、「」\n]{1,80}|[^。「」\n]{1,80}表', title)))


def _register_row(lines, i):
    line = lines[i]
    if '様式' not in line and not line.lstrip().startswith(('(別紙)', '（別紙）')):
        return False
    if '関係' in line or '省略' in line:
        return False
    # A form may follow the list immediately, with the same designation
    # as a row in the list. Look past change notes, never past another row.
    for j in range(i + 1, min(i + 6, len(lines))):
        nxt = lines[j].strip()
        if not nxt or (_FORM_DECORATION.fullmatch(nxt) and not _FORM_LABEL.match(nxt)):
            continue
        return not nxt.startswith('画像')
    return True


_CELL_FORM = re.compile(r'(?:別記)?様式第' + _ANX_N + '号(?:の' + _ANX_N + ')*')
_CELL_REF = re.compile(r'別表第' + _ANX_N + r'\s+' + _ANX_N)
_COLUMN_TITLE = re.compile(r'(?:[一-鿿ぁ-ん]{1,12}の)?(?:名称|種類)|文書名|様式名|区分|'
                           r'(?:提出書類及び)?添付書類名?|(?:提出)?書類')
_REGISTER_END = re.compile(r'^[\s#*]*第' + _ANX_N + r'条(?:の' + _ANX_N + r')*\s+\S')


def _title_cell(line):
    # A register cell is a short noun phrase. Images, amendment notes and
    # the unprinted-form convention do not establish a parallel column.
    return (0 < len(line) <= 96 and not line.startswith(('画像', '略', '省略', '削除',
            'file_download', '〔', '（', '(', '附則', '付則', '#')) and
            not re.match(r'第' + _ANX_N + r'条', line) and
            not _FORM_LABEL.match(line) and '。' not in line and bool(re.search('[一-鿿]', line)))


def _table_cells(lines, start):
    """Mark references before choosing the first attachment boundary.

    A title followed by a bare form number repeats down the right column
    of a flattened table. Some registers instead print the number on the
    left and repeat the forms as downloads. Require linked pairs, not just
    adjacent designations, and leave the first real leaf outside the run.
    """
    cells = set()
    run = []

    def flush():
        if len(run) < 2:
            return
        first, last = run[0], run[-1]
        # A separate linked form list confirms left-column numbers.
        if (last + 2 < len(lines) and _title_cell(lines[last + 1].strip()) and
                lines[last + 2].strip().startswith('file_download' + lines[first].strip())):
            cells.update(run)
        elif (first > start and _title_cell(lines[first - 1].strip()) and
              (len(run) >= 3 or _CELL_REF.fullmatch(lines[first].strip()))):
            cells.update(run)

    for i in range(start, len(lines)):
        line = lines[i].strip()
        if not line.startswith(('様式', '別記様式', '別表')):
            continue
        if line == '様式' and i > start and _COLUMN_TITLE.fullmatch(lines[i - 1].strip()):
            cells.add(i)
        if not (_CELL_FORM.fullmatch(line) or _CELL_REF.fullmatch(line)):
            continue
        if run:
            prev = run[-1]
            if not (2 <= i - prev <= 5 and _title_cell(lines[i - 1].strip()) and
                    bool(_CELL_REF.fullmatch(lines[prev].strip())) == bool(_CELL_REF.fullmatch(line)) and
                    all(not (_form(t) or _reiki_suppl(t) or '。' in _FORM_DECORATION.sub('', t) or
                             t.strip().startswith(('画像', 'file_download', '略', '省略')))
                        for t in lines[prev + 1:i - 1])):
                flush()
                run = []
        run.append(i)
    flush()
    return cells


def _download_register(lines, i):
    # Composite and deleted rows interrupt the title/number pairs. Treat
    # 別記 as the list only if the first link repeats its first form.
    if i + 1 >= len(lines) or not _CELL_FORM.fullmatch(lines[i + 1].strip()):
        return False
    for j in range(i + 2, len(lines)):
        t = lines[j].strip()
        if t.startswith('file_download'):
            m = _FORM_LABEL.match(t)
            return bool(m and m['label'] == lines[i + 1].strip())
        if (t.startswith(('画像', '別表', '別記', '省略')) or _reiki_suppl(t) or
                _REGISTER_END.match(t)):
            break
    return False


def _reiki_tail(lines, start):
    cells = _table_cells(lines, start)
    register = False
    for i in range(start, len(lines)):
        line = lines[i]
        if _reiki_suppl(line):
            register = False
            yield i, 'suppl'
        elif _FORM_REGISTER.match(line):
            register = True
            yield i, 'annex'
        elif line.strip() == '様式番号' or (i in cells and line.strip() == '様式'):
            register = True
        elif register and _REGISTER_END.match(line):
            register = False
        elif i not in cells and _form(line):
            # A numbered form in a list of titles is a row, not a new leaf.
            if register and not line.lstrip().startswith('file_download') and _register_row(lines, i):
                continue
            register = line.strip() == '別記' and _download_register(lines, i)
            yield i, 'annex'


def _paragraphs(lines, a, b, *, supplement=False):
    out = []
    for i in range(a, b):
        # The number and the opening words are printed on the same line.
        # Consecutive isolated numbers in salary grids are not addresses.
        m = re.match(r'^[\s#*]*([１-９1-9][０-９0-9]{0,2})(?=\s+\S|この)', lines[i])
        if not m or not re.search(r'[ぁ-んァ-ン一-鿿]', lines[i][m.end():]):
            continue
        num = int(m[1])
        if out:
            delta = num - int(out[-1][1][1])
            if delta < 1 or (not supplement and delta != 1):
                continue
            if supplement:
                # Extracts (抄) regularly omit intervening points, sometimes
                # printing an omission range. Only the printed prose gets
                # an address. Do not promote a replacement in an amendment.
                prev = next((lines[k].strip() for k in range(i - 1, out[-1][0] - 1, -1)
                             if lines[k].strip()), '')
                if re.search(r'(?:次のように改める|次の[一0-9０-９]*[項号]を加える)。$', prev):
                    continue
                if delta > 1 and not re.search(r'。|省略|条の規定', lines[i][m.end():]):
                    continue
        out.append((i, ('pt:' + str(num), m[1])))
    return out


def _resume_supplements(lines, tail):
    """Find returns to the same numbered supplement across embedded tables.

    Require both a caption and an operative amending formula: even numbers
    followed by sentences can be numbered notes belonging to the grid.
    Only the intervening annexes are nested under the enclosing supplement.
    """
    resume, ends = {}, {}
    start = None
    for k, (i, what) in enumerate(tail):
        if what == 'suppl':
            start = k
            last = None
            continue
        if (what != 'annex' or start is None or
                not re.match(r'^[\s#*（(]*[附付]\s*則\s*別表', lines[i])):
            start = None
            continue
        end = tail[k + 1][0] if k + 1 < len(tail) else len(lines)
        for j in range(i + 1, end - 1):
            if not re.fullmatch(r'\s*[（(][^。()（）]{1,100}(?:一部|全部)改正[）)]\s*', lines[j]):
                continue
            m = re.match(r'\s*([１-９1-9][０-９0-9]{0,2})\s+[^。]+を次のように改正する。', lines[j + 1])
            if not m:
                continue
            if last is None:
                pts = _paragraphs(lines, tail[start][0] + 1, tail[start + 1][0], supplement=True)
                last = int(pts[-1][1][1]) if pts else 0
            if last and int(m[1]) > last:
                resume[k] = j
                ends[start] = end
                last = int(_paragraphs(lines, j, end, supplement=True)[-1][1][1])
                break
    return resume, ends


def _articles_into(T, parent, th, A, lines, off, a, b, work, uslug, pk_seen, ext, path, least=1):
    """Provisions of lines [a, b) cut at article lines (a bracketed caption above an article is its own);
    text before the first article, or the whole range when no article is printed, is one provision."""
    bp = lambda i: len(A) if i >= len(lines) else off[i]
    jp = _reiki(uslug)
    heads = _body_heads(lines, a, b) if jp else []
    if heads:
        # A supplement may have its own series of divisions and articles.
        n = 0
        for k, (i, lab) in enumerate([(a - 1, None)] + heads):
            j = heads[k][0] if k < len(heads) else b
            target = parent if not lab else _head_container(
                T, 'division', parent, th, A, lines, off, i, j, dict(ext, label_raw=lab[1]))
            if target and lab:
                target.update(label_raw=lab[1], label_source='text')
            if target and j > i + 1:
                n += _articles_into(T, target, th, A, lines, off, i + 1, j, work, uslug, pk_seen,
                                    ext, path + (lab[0] + '/' if lab else ''), least)
        return n
    cuts = _article_lines(lines, a, b, least=least, reiki=jp)
    if jp:
        # An operative paragraph sequence can itself carry an amended article or
        # an article table. Those are not the addresses of the supplement.
        pts = _paragraphs(lines, a, b, supplement=ext.get("part") == "supplementary")
        if pts and (not cuts or pts[0][0] < cuts[0][0]):
            cuts = pts
    cuts = _captioned(lines, cuts, a)
    if not cuts or trim(A, bp(a), bp(cuts[0][0])):
        cuts = [(a, None)] + cuts
    n = 0
    for k, (i, lb) in enumerate(cuts):
        j = cuts[k + 1][0] if k + 1 < len(cuts) else b
        key = path + (lb[0] if lb else "text")
        if _provision(T, parent, th, A, bp(i), bp(j), lb, work, uslug, key, pk_seen,
                      dict(ext, split_basis="article_lines")):
            n += 1
    return n



def _whole_by_lines(T, root, th, A, lines, off, work, uslug, pk_seen, ext, st, prefix=""):
    """Fallback when the engine's splitter gives fewer than two chunks, and the route of a file that holds
    a whole act in a folder of such files: split at lines that open an article (or, where none is
    printed, at numbered points 一、 二、). A front matter block (a first line "---" up to the next "---")
    is a note, never body; the text between it and the first article is a preamble. The body ends at the
    first supplementary-provisions line (附則) or annex line (別表, 様式第N号) after its last article: the
    first bare 附則 is a division of the act's own supplementary provisions, a 附則 naming an amending
    act in brackets is a carried container, an annex line opens an annex; each has its heading line as
    a heading child and its articles as provisions. Returns False when no split applies."""
    bp = lambda i: len(A) if i >= len(lines) else off[i]
    a0 = 0
    if lines and lines[0].strip() == "---":
        j = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
        if j is not None:
            a0 = j + 1
    t, cend = _contents(lines, a0)
    jp = _reiki(uslug)
    if jp and t is None:
        t, cend = _implicit_reiki_contents(lines, a0)
    b0 = cend if t is not None else a0
    unit = "art"
    if jp:
        # Look for the *first* tail heading, not the last article. A supplement can
        # contain the only articles and a table can contain apparent point numbers.
        tail = list(_reiki_tail(lines, b0))
        # An attached agreement is a separate instrument with its own article
        # series, not amended text or part of the final transitional paragraph.
        for i in range(b0, len(lines)):
            if re.fullmatch(r'[\s#*]*[^。、「」]{1,60}付属協定書\s*', lines[i]) and any(
                    re.match(r'^[\s#*]*第[一1１]条\s', line) for line in lines[i + 1:i + 5]):
                tail.append((i, 'agreement'))
            elif (i > b0 and re.fullmatch(r'\s*[―─—]{3,}\s*', lines[i - 1])
                  and re.fullmatch(r'\s*○[^。、「」]{1,90}(?:条例|規則)[（(]抄[）)]\s*', lines[i])
                  and any(re.match(r'^[\s#*]*第[\d一二三四五六七八九十百]+条\s', line)
                          for line in lines[i + 1:i + 6])):
                # With an explicit divider the title belongs to the same
                # annex heading, not a second, adjacent carried provision.
                tail = [entry for entry in tail if entry[0] != i]
                tail.append((i - 1, 'excerpt'))
        tail.sort()
        stop = tail[0][0] if tail else len(lines)
        cuts = _article_lines(lines, b0, stop, least=1, reiki=True)
        if not cuts:
            cuts, unit = _paragraphs(lines, b0, stop), 'pt'
        if not cuts and not tail:
            return False
        if not cuts:
            # Keep unnumbered operative text distinct from title and metadata.
            first = next((i for i in range(b0, stop) if lines[i].strip().endswith('。')), None)
            if first is not None:
                cuts = [(first, ('text', ''))]
    else:
        # after a printed contents block a single article is enough: the block shows where the body opens
        cuts = _article_lines(lines, b0, least=1 if t is not None else 2)
        if not cuts:
            cuts, unit = _article_lines(lines, b0, points=True), "pt"
        if not cuts:
            return False
        first = cuts[0][0]
        sup = next((i for i in range(first + 1, len(lines)) if SUPPL.match(lines[i])), None)
        if sup is not None:
            cuts = [c for c in cuts if c[0] < sup]
        tail = _tail_breaks(lines, first, cuts[-1][0])
        if tail:
            cuts = [c for c in cuts if c[0] < tail[0][0]]
    if prefix and cuts and not jp and _amended_text(lines, b0, cuts):
        st["amended_text"] = st.get("amended_text", 0) + 1
        return False
    if a0:
        r = trim(A, 0, bp(a0))
        if r:
            T.add("note", root, th, r[0], r[1], ord_source="file_order", ext=dict(ext, role="front_matter"))
    cuts = _captioned(lines, cuts, b0)
    end = tail[0][0] if tail else len(lines)
    rep = _repeated_series(lines, cuts) if cuts and unit == "art" and not tail and not prefix else None
    if rep:
        end = rep[0]
    exec_end = end
    if cuts and not rep and not tail:
        end, parts = _execution(lines, cuts[-1][0], end, uslug)
    heads = _body_heads(lines, b0, end) if unit == "art" else []
    start = min([cuts[0][0] if cuts else end] + [h[0] for h in heads])
    pre_end = t if t is not None else start
    if trim(A, bp(a0), bp(pre_end)):
        if _blocks_node(T, "preamble", root, th, A, lines, off, a0, pre_end, dict(ext)):
            st["preamble"] += 1
    if t is not None:
        # a contents block closed by its last dot-leader entry: the title and opening words printed
        # between it and the body are a preamble of their own
        ce = cend if cend < start and LEADER.search(lines[cend - 1]) else start
        r = trim(A, bp(t), bp(ce))
        if r:
            T.add("note", root, th, r[0], r[1], ord_source="contents_list", ext=dict(ext, role="contents_list"))
            st["toc"] += 1
        if ce < start and trim(A, bp(ce), bp(start)):
            if _blocks_node(T, "preamble", root, th, A, lines, off, ce, start, dict(ext, role="after_contents")):
                st["preamble"] += 1
    ev = sorted([(i, "h", lb) for i, lb in heads] + [(i, "a", lb) for i, lb in cuts])
    stack = []
    for k, (a, what, lb) in enumerate(ev):
        if what == "h":
            r_ = HEAD_RANK[labels.unit_of(lb[0])]
            while stack and stack[-1][0] >= r_:
                stack.pop()
            b = next((x[0] for x in ev[k + 1:] if x[1] == "h" and HEAD_RANK[labels.unit_of(x[2][0])] <= r_), end)
            c = _head_container(T, "division", stack[-1][1] if stack else root, th, A, lines, off, a, b,
                                dict(ext, label_raw=lb[1]))
            if c:
                if jp:
                    c.update(label_raw=lb[1], label_source='text')
                stack.append((r_, c))
                # words printed between the heading line and the next heading or article (an amendment
                # note such as "(令4条23・章名追加)") are a note of the container, never its own words
                nxt = min(ev[k + 1][0] if k + 1 < len(ev) else end, b)
                hn = trim(A, bp(a + 1), bp(nxt))
                if hn:
                    T.add("note", c, th, hn[0], hn[1], ext=dict(ext, role="heading_note"))
            continue
        b = ev[k + 1][0] if k + 1 < len(ev) else end
        _provision(T, stack[-1][1] if stack else root, th, A, bp(a), bp(b), lb if lb[1] else None, work, uslug, prefix + lb[0],
                   pk_seen, dict(ext, split_basis="article_lines" if unit == "art" else "point_lines"))
    st["splits"] += max(0, len(cuts) - 1)
    if end < exec_end:
        _emit_execution(T, root, th, A, lines, off, end, exec_end, parts, ext)
    if rep:
        # the words after the last article, the second printing of the series, the words after it
        cut, i2 = rep
        n = cut - cuts[0][0]
        first, last = trim(A, bp(cuts[0][0]), bp(cut)), None
        for x, y, role in ((cut, i2, "after_articles"), (i2, i2 + n, "repeated_printing"),
                           (i2 + n, len(lines), "after_articles")):
            r = trim(A, bp(x), bp(y))
            if not r:
                continue
            e = dict(ext, role=role)
            if role == "repeated_printing":
                e.update(repeats=[first[0], first[1]], articles=len(cuts), end_basis="last_article_first_paragraph")
            if uslug == 'l:tr' and role == 'after_articles':
                from .council import report_title
                # Notes are not in the words model: keep the intervening text in
                # sibling notes rather than leaving a non-leaf note with no own spans.
                start = x
                for i in range(x, y):
                    title = lines[i].strip()
                    if report_title(title) or title == 'SONUÇ:' or re.fullmatch(
                            r'\d{4} (?:YILI BÜTÇE KARARNAMESİ|MALİ YILI (?:GİDER|GELİR) BÜTÇESİ)', title):
                        if span := trim(A, bp(start), bp(i)):
                            T.add('note', root, th, *span, ord_source='file_order', ext=e.copy())
                        T.add('heading', root, th, *trim(A, bp(i), bp(i+1)), ext=dict(ext, role="title"))
                        start = i+1
                r = trim(A, bp(start), bp(y))
            if r:
                T.add("note", root, th, *r, ord_source="file_order", ext=e)
        st["repeated_printing"] = st.get("repeated_printing", 0) + 1
    nsup = 0
    resume, ends = _resume_supplements(lines, tail) if jp else ({}, {})
    enclosing, until = None, 0
    for k, (a, what) in enumerate(tail):
        b = tail[k + 1][0] if k + 1 < len(tail) else len(lines)
        if what in ('agreement', 'excerpt'):
            title_end = a + (2 if what == 'excerpt' else 1)
            cuts = _article_lines(lines, a + 1, b, least=1, reiki=True)
            if cuts:
                c = _head_container(T, 'annex', root, th, A, lines, off, a, b, dict(ext), head_end=title_end)
                if r := trim(A, bp(title_end), bp(cuts[0][0])):
                    T.add('preamble', c, th, *r, ext=dict(ext))
                _articles_into(T, c, th, A, lines, off, cuts[0][0], b, work, uslug, pk_seen,
                               dict(ext, part=what), prefix + what + ':%d/' % (k + 1))
                st['annex'] += 1
                continue
        if what in ('annex', 'agreement', 'excerpt'):
            part_end = resume.get(k, b)
            c = _head_container(T, "annex", enclosing if a < until else root, th, A, lines, off,
                                a, part_end, dict(ext))
            if jp and c and not _FORM_REGISTER.match(lines[a]) and (m := _FORM_LABEL.match(lines[a])):
                c.update(label_raw=m['label'], label_source='text')
            r = trim(A, bp(a + 1), bp(part_end))
            if c and r:
                T.add("note", c, th, r[0], r[1], ext={"role": "annex_words"})
            if part_end < b:
                _articles_into(T, enclosing, th, A, lines, off, part_end, b, work, uslug, pk_seen,
                               dict(ext, part="supplementary"), "%ssuppl:%d/" % (prefix, nsup))
            st["annex"] += 1
            continue
        m = _reiki_suppl(lines[a]) if jp else SUPPL.match(lines[a])
        x = dict(ext, origin="original") if not m.group(2) else dict(ext, carried_from=m.group(2))
        kind = "division" if not m.group(2) else "carried"
        start = a + 1
        if jp and (m.group(2) or '').startswith('○') and start + 1 < b:
            if re.fullmatch(_ERA_DATE, lines[start].strip()) and re.fullmatch(_ENACTMENT, lines[start + 1].strip()):
                start += 2
        until = ends.get(k, b)
        c = _head_container(T, kind, root, th, A, lines, off, a, until, x, head_end=start)
        enclosing = c
        nsup += 1
        if c and trim(A, bp(start), bp(b)):
            _articles_into(T, c, th, A, lines, off, start, b, work, uslug, pk_seen, dict(ext, part="supplementary"),
                           "%ssuppl:%d/" % (prefix, nsup))
    st["supplementary"] = st.get("supplementary", 0) + nsup
    return True


HEAD_RANK = {"part": 0, "chap": 1, "div": 2, "subdiv": 3}


_ENTRY_RANGE = re.compile(r'[（(]\s*第' + _ANX_N + r'条[^()（）\n。]{0,70}条(?:の' + _ANX_N + r')?\s*[）)]\s*$')


def _implicit_reiki_contents(lines, a0):
    """An uncaptioned range list may end with 付則, before the body even starts.
    Require contiguous entries followed by a repeat of the opening heading
    without its article range. Never search for the repeat through body text.
    """
    start = key = None
    entries = 0
    for i in range(a0, len(lines)):
        line = lines[i].strip(' \t\r\n\u3000#*')
        if not line or re.fullmatch(r'[付附]\s*則', line):
            continue
        lab = labels.line_label(line)
        if not lab:
            if start is not None:
                break
            continue
        unit = labels.unit_of(lab[0])
        if unit not in HEAD_RANK:
            if start is not None or unit == 'art':
                break
            continue
        if start is None:
            m = _ENTRY_RANGE.search(line)
            if not m or not re.match(r'第[一1１][編章節]', line):
                break
            start, key = i, line[:m.start()].rstrip()
        elif line == key:
            if entries >= 2:
                return start, i
            break
        entries += 1
    return None, a0


def _contents(lines, a0):
    """A contents block (目次 line) printed before the first article: (its line, the line after it).
    It runs to the body's repeat of its first entry's part/chapter/section designation, else to the first
    blank line after an entry; (None, a0) when there is none."""
    t = next((i for i in range(a0, len(lines)) if TOC_LINE.match(lines[i])), None)
    if t is None:
        return None, a0
    hit = next((i for i in range(a0, t) if (lambda l: l and labels.unit_of(l[0]) == "art")(labels.line_label(lines[i]))), None)
    if hit is not None:
        return None, a0
    # the first part/chapter/section entry among the first entries (an entry such as 前文 may come first)
    k = next((i for i in range(t + 1, min(t + 4, len(lines)))
              if (lambda l: l and labels.unit_of(l[0]) in HEAD_RANK)(labels.line_label(lines[i]))), None)
    if k is not None:
        lab = labels.line_label(lines[k])
        j = next((i for i in range(k + 1, len(lines)) if (labels.line_label(lines[i]) or (None,))[0] == lab[0]), None)
        if j is not None:
            return t, j
    # entries printed with dot leaders (Artículo 1. Objetivo. ........): the block is their run
    if any(LEADER.search(lines[i]) for i in range(t + 1, min(t + 3, len(lines)))):
        j = next((i for i in range(t + 1, len(lines)) if lines[i].strip() and not LEADER.search(lines[i])), None)
        if j is not None:
            return t, j
    j = next((i for i in range(t + 2, len(lines)) if not lines[i].strip()), None)
    return (t, j) if j is not None else (None, a0)


def _body_heads(lines, a, b):
    """Part, chapter and section lines (第N編, 第N章, 第N節) in the body [a, b)."""
    out = []
    for i in range(a, b):
        lab = labels.line_label(lines[i])
        if not lab:
            sub = re.match(r'^[#*\s]*(第([0-9０-９一二三四五六七八九十百]+)款)(?=\s|$)', lines[i])
            if sub:
                lab = 'subdiv:' + sub[2], sub[1]
        if lab and labels.unit_of(lab[0]) in HEAD_RANK:
            out.append((i, lab))
    return out
