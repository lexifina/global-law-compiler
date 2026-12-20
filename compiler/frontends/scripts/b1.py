"""B1 baseline bundle of the non-Latin script family (work/glc/B1.md): one pinned commit, the
eligible inputs, a seeded sample of 2,000, the sample's trees built at that commit, keys from the
identity core, and the builder's own run of the harness checks (a self-test; the verdict is the
verifier's).

  nice -n 10 python -m compiler.frontends.scripts.b1 [--out DIR]

Eligible inputs: every distinct source file named by the lint index (provisions.parquet, column
file) of a census unit that the script matrix (coverage.matrix) gives one designation grammar.
Sealed parts (coe-ecthr) and roots holding SEALED.md are never listed. Sample: random.Random(seed).sample
(eligible, 2000), the harness draw. A drawn id is built when its file is held (it exists under the
unit root), is UTF-8 and is not the source of a tax-effort tree; otherwise it is held: its
source-map row carries tree_id null and the reason (bundle.json "held"). Trees list in id order.

Tree of one file (grammar of its unit, hook.designation per line):
  instrument (root, whole text) with children in file order:
    heading      the text before the first designation (title block), when there is any;
    provision    a line read as a provision designation, up to the next designation;
                 label_raw = the printed designation, label_source "text";
    heading      a line read as a division designation (chapter, part, ...), up to the next one;
    provision    one counted provision for the whole text when no line is read.
Lines read: markdown heading lines when the file has any, else every line."""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import random
import re
import subprocess
import sys
import time
import unicodedata

import pyarrow.parquet as pq

from . import coverage, east, hook, idkeys, ids_bind, labels
from ..common.execution_formula import execution_line
from ..common import page_furniture
from .idkeys import K

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
from glcv import checks  # noqa: E402
from glcv.bundle import Bundle       # noqa: E402

SEED = 20261216
N = 2000
PARSER = "scripts_b1@1"
MEDIA = "text/markdown"
OUT = "/data/lint/ast-store/glc-f-scripts/b1"
UNITS = "/data/lint/ast-store/glc-f-land-act/gen1/UNITS.json"
TAX = "/data/lint/ast-store/glc-f-land-act/inputs/tax_sha.tsv"
INDEX = {"n": "/data/lint/index/", "l": "/data/lint/local/index/", "s": "/data/lint/sub/index/",
         "2": "/data/lint/nat2/index/", "i": "/data/lint/intl/index/"}
HARNESS = "b6b5445439e2c1c2224d4f7f8778266e26e53f19"
BUILDER_HARNESS = HARNESS
SHARD = "sample/s00"
IDS = {"glc-core-id": idkeys.IDS_PIN, "source": "embedded compiler/ids", "key_version": idkeys.KEY_VERSION}
KEY_SPEC = idkeys.KEY_SPEC
SCHEMA = "glc schema core/1"
_SPEC = {}


def spec_digests():
    """The four tree-key digests of this commit (schema, adapter, rules, labels), read once."""
    if not _SPEC:
        _SPEC.update(ids_bind.build_spec(HERE, SCHEMA))
    return dict(_SPEC)
STATED_BASIS = "lint index rows of the file whose last path step is art (independent line parser)"
STATED_CARRIED = "lint index rows of the file with step buchik or a schedule heading 부칙 (one row per block)"
NOT_GRAMMAR = ("per-file", "none", "-", "", None)


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def as_text(data: bytes) -> bytes:
    """C01 replay rule: UTF-8, CR LF and CR to LF, NFC."""
    s = data.decode("utf-8")
    return unicodedata.normalize("NFC", s.replace("\r\n", "\n").replace("\r", "\n")).encode("utf-8")


def rank(seed, path):
    return hashlib.sha256(("%s\0%s" % (seed, path)).encode()).hexdigest()


def list_hash(paths):
    return hashlib.sha256("".join(p + "\n" for p in paths).encode()).hexdigest()


def unit_records(units_json=UNITS):
    try:
        return {u["unit"]: u for u in json.load(open(units_json, encoding="utf-8"))["units"]}
    except (OSError, ValueError, KeyError):
        return {}


def index_dir(unit, rec):
    if rec and rec.get("index"):
        return rec["index"]
    return INDEX[unit[0]] + unit.split(":", 1)[1]


def units(matrix=None, recs=None):
    """[(unit, grammar, root, index dir, unit record)] of the script matrix with a grammar."""
    recs = unit_records() if recs is None else recs
    out = []
    for r in (coverage.matrix() if matrix is None else matrix):
        u, gid, root = r[0], r[3], r[10]
        if gid in NOT_GRAMMAR or any(p in u or p in (root or "") for p in coverage.SEALED_PARTS):
            continue
        if root and os.path.exists(os.path.join(root, "SEALED.md")):
            continue
        out.append((u, gid, root, index_dir(u, recs.get(u)), recs.get(u) or {}))
    return out


CLAIMS = "/data/lint/work/glc"


def claimed(d=CLAIMS, me="glc-f-scripts"):
    """{unit: owner} of the reviewers' split claims (claims-*.tsv: unit TAB owner TAB time) owned by
    another job, and the sha256 of each claims file read. Claimed units are left to their owner."""
    out, shas = {}, {}
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if not (f.startswith("claims-") and f.endswith(".tsv")):
            continue
        with open(os.path.join(d, f), "rb") as fh:
            data = fh.read()
        shas[f] = sha(data)
        for line in data.decode("utf-8").splitlines():
            c = line.split("\t")
            if len(c) >= 2 and c[0] and c[1] != me:
                out.setdefault(c[0], c[1])
    return out, shas


def drop_claimed(us, claims):
    """(units not claimed by another job, gap rows of the claimed ones)."""
    keep = [u for u in us if u[0] not in claims]
    gaps = [{"unit": u[0], "reason": "claimed by " + claims[u[0]]} for u in us if u[0] in claims]
    return keep, gaps


def eligible(us):
    """(sorted "unit TAB file" paths, gaps): distinct index files of each unit."""
    paths, gaps = [], []
    for u, gid, root, idx, _ in us:
        f = os.path.join(idx, "provisions.parquet")
        if not os.path.exists(f) or not root:
            gaps.append({"unit": u, "reason": "no index" if root else "no root", "index": idx})
            continue
        for x in set(pq.read_table(f, columns=["file"]).column("file").to_pylist()):
            if x:
                paths.append(u + "\t" + x)
    paths.sort()
    return paths, gaps


def tax_shas(path=TAX):
    try:
        return {l.split("\t", 1)[0] for l in open(path, encoding="utf-8") if l.strip()}
    except OSError:
        return set()


def unit_meta(idx, rec):
    """commit (META.json corpus_commit, else the unit record), licence, retrieval kind."""
    meta = {}
    try:
        meta = json.load(open(os.path.join(idx, "META.json"), encoding="utf-8"))
    except (OSError, ValueError):
        pass
    commit = meta.get("corpus_commit") or rec.get("corpus_commit") or None
    return {"commit": commit, "licence": rec.get("licence") or meta.get("licence") or "not_recorded",
            "print_derived": bool(rec.get("print_derived")), "repo": meta.get("corpus_repo")}


def index_rows(idx, files):
    """{file: (act id, art rows, supplementary rows)} of the index rows of the given files. A
    supplementary row has step buchik, or is a schedule row whose heading starts with 부칙."""
    t = pq.read_table(os.path.join(idx, "provisions.parquet"), columns=["file", "act_id", "path", "heading"])
    out = {}
    for f, a, p, h in zip(t.column("file").to_pylist(), t.column("act_id").to_pylist(),
                          t.column("path").to_pylist(), t.column("heading").to_pylist()):
        if f in files:
            act, n, k = out.get(f, (a, 0, 0))
            step = str((p or [""])[-1] or "").split(":", 1)[0]
            sup = step == "buchik" or (step == "sch" and "".join((h or "").split()).startswith(SUPPL_KO))
            out[f] = (act, n + (1 if step == "art" else 0), k + (1 if sup else 0))
    return out


SUPPL_KO = "\ubd80\uce59"


def whole_block(data, arts, sup, carried):
    """True when the file is one supplementary block as a whole: the index has one block row and no
    article row for it, the parse found no carried block, and the first non-blank line is a 부칙 heading."""
    if sup != 1 or arts or carried:
        return False
    for line in data.decode("utf-8").splitlines():
        if line.strip():
            return "".join(line.split()).lstrip("#").startswith(SUPPL_KO)
    return False


def _lines(A):
    """[(start, end)] byte spans of the lines of A (end excludes the newline)."""
    out, p = [], 0
    while p < len(A):
        q = A.find(b"\n", p)
        q = len(A) if q < 0 else q
        out.append((p, q))
        p = q + 1
    return out


def _blank(A, a, b):
    return not A[a:b].strip()


# P5: in Tunisia, Morocco and Algeria the Arabic "الفصل" designates the article, not a chapter
# (the index counts these as art rows).
MAGHREB = ("n:tn", "n:ma", "n:dz")
FASL = "\u0627\u0644\u0641\u0635\u0644"


def _maghreb(unit):
    """Unit keys look like n:tn, 2:tn-iort-gazette, l:ma-local-boct, s:dz-...: the country is the
    first word after the level prefix."""
    if not unit or ":" not in unit:
        return False
    cc = unit.split(":", 1)[1].replace("/", "-").replace("_", "-").split("-")[0]
    return cc in ("tn", "ma", "dz")


# Parallel French text in Maghreb gazettes. A bare ordinal in a
# cross-reference ("Article 1er du ...") is not a designation.
_FR_FIRST = re.compile(r"(Art(?:icle)?\.?\s*1er)(?=\s*\.?\s*[—–-])", re.I)
_FR_DATELINE = re.compile(r"\S+ à (?:Alger|Rabat|Tunis),?\s+le\s+(?:\d|Aouel\b)", re.I)


# Maghreb collections whose files carry "## Art. N" lines (Tunisian local gazette, l:tn-local-jocl): the
# collection wrote one line "## Art. N" above each article it found; the printed article opens on the next
# line with its own designation ("الفصل 3 :", "الفصل الثالث", "الفصل : 3", "-الفصل 3-"). There "الفصل" is the
# article, never a chapter (see MAGHREB), so:
#  - the article starts at its printed designation, labelled as printed; the collection's line above it is a
#    heading of its own (reading collection_marker), outside the article's words;
#  - a "## Art. N" line whose next line is a reference ("الفصل 29 منه.", "الفصل 41 من الأمر ...", a sentence
#    running on) opens no article: the line stays with the text it belongs to;
#  - a body line opening with the next article's designation and a separator (the collection missed it) opens
#    that article; a body "الفصل N :" line is never a division heading;
#  - a line that is only an annex heading ("ملحق", "الملحق عدد 2") after the last article opens an annex.
_MG_LEAD = "-_*.ـ–— \t"
_MG_COLON = re.compile(FASL + r"\s*[:\-\u2013\u2014]\s*([0-9٠-٩]{1,3})(?![0-9٠-٩])")
_MG_SOLE = re.compile(r"(?:ال)?فصل\s+(?:ال)?وحيد")
_MG_CITE = re.compile(r"^\s*(?:\(\s*[0-9٠-٩]{1,3}\s*\)\s*)?(?:مكرر\s+)?"
                      r"(?:من|منه|منها|و|أو|إلى|الى|ب)(?:\s|[.,،]|$)")
_MG_SEP = re.compile(r"^\s*(?:\(\s*[0-9٠-٩]{1,3}\s*\)\s*|[)(جديد\s]{0,12})?[:\-–—.]|^\s*$")
_MG_ANNEX = re.compile(r"^[\s#*\-_.]*(?:ال)?ملحق(?:\s+(?:عدد|رقم)\s*([0-9٠-٩]{1,3}))?\s*[:.]?\s*$")
_MG_END = (".", ":", "؛", ";", "!", "؟", "?")
_MG_HEAD = re.compile(r"^\s*##\s+Art\.\s*([0-9]{1,4})\s*$")


_MG_PUNCT = re.compile(r"[:\-\u2013\u2014]")
_MG_MARKS = re.compile(r"[\u064b-\u0652\u0640]")   # harakat, shadda, sukun, tatweel


def _mg_desig(gid, t):
    """As _mg_desig1, read without the vowel marks ("الفصل الثّاني"); the raw designation is the printed one."""
    d = _mg_desig1(gid, t)
    if d is not None or not _MG_MARKS.search(t):
        return d
    keep = [i for i, c in enumerate(t) if not _MG_MARKS.match(c)]
    d = _mg_desig1(gid, "".join(t[i] for i in keep))
    if d is None:
        return None
    raw, num, rest, k = d
    a, b = keep[k], keep[k + len(raw) - 1] + 1
    while b < len(t) and _MG_MARKS.match(t[b]):
        b += 1
    return t[a:b], num, t[b:], a


def _mg_desig1(gid, t):
    """(raw, label or None, rest, offset of raw in t) when the line opens with a printed "الفصل" designation."""
    s = t.rstrip()
    k = len(s) - len(s.lstrip(_MG_LEAD))
    s2 = s[k:]
    cut = 0
    if s2.startswith(FASL[2:] + " ") and not _MG_SOLE.match(s2):
        s2, cut = FASL + s2[len(FASL[2:]):], 2   # the article word printed without its article ("فصل الأول")
    if not s2.startswith(FASL) or s2.startswith(FASL + "ين"):   # الفصلين: two articles cited
        return None
    dbl = re.match(FASL + r"\s+(\u0627)\u0627\u0644", s2)
    if dbl and not cut:   # "الفصل االثاني": the ordinal's alif printed twice
        d = _mg_desig(gid, s2[:dbl.start(1)] + s2[dbl.end(1):])
        if d is not None and d[1] is not None:
            return s2[:len(d[0]) + 1], d[1], d[2], k
    m = _MG_COLON.match(s2)
    if m:
        return s2[cut:m.end()], labels.num(m.group(1)), s2[m.end():], k
    m = _MG_SOLE.match(s2)
    if m:
        return s2[cut:m.end()], None, s2[m.end():], k
    lab = hook.designation(gid, s2)
    if lab is None or not lab.label or not s2.startswith(lab.raw):
        return None
    return lab.raw[cut:], lab.label, s2[len(lab.raw):], k


def _mg_next(A, ls, i):
    j = i + 1
    while j < len(ls) and _blank(A, *ls[j]):
        j += 1
    return j


def _mg_prev_text(A, ls, i):
    j = i - 1
    while j >= 0 and _blank(A, *ls[j]):
        j -= 1
    return _text(A, *ls[j]).strip() if j >= 0 else ""


def _maghreb_articles(gid, A, ls, marks):
    """Marks of a Maghreb file with "## Art. N" lines read as above (see the comment)."""
    idx = {a: i for i, (a, _) in enumerate(ls)}
    heads = {}
    for a, b, lab in marks:
        if lab.kind == "provision" and _MG_HEAD.match(_text(A, a, b)):
            heads[a] = lab
    if not heads:
        return _mg_closing(A, ls, _mg_inline(gid, A, ls, marks))
    out, used = [], set()
    for a, b, lab in marks:
        if lab.kind == "division" and _mg_desig(gid, _text(A, a, b)) is not None and a not in heads:
            continue          # a body "الفصل N :" line is an article, read below
        if a not in heads:
            out.append((a, b, lab))
            continue
        i = idx.get(a)
        j = _mg_next(A, ls, i) if i is not None else len(ls)
        d = _mg_desig(gid, _text(A, *ls[j])) if j < len(ls) else None
        if d is not None and not (_MG_PUNCT.search(d[0]) or _MG_SEP.match(d[2])) and _MG_CITE.match(d[2]):
            continue          # a reference ("الفصل 29 منه."): no article opens here
        if d is None:
            out.append((a, b, lab))
            continue
        raw, num, _rest, k = d
        ja, jb = ls[j]
        used.add(ja)
        out.append((a, b, labels.Label("heading", "marker", "", _text(A, a, b).strip())))
        out.append((ja, jb,
                    labels.Label("provision", "art", num or lab.label, raw)))
    out.sort(key=lambda m: m[0])
    # body lines that open the next article
    starts = {m[0] for m in out}
    add = []
    for i, (a, b) in enumerate(ls):
        if a in starts or a in used or a in heads:
            continue
        t = _text(A, a, b)
        d = _mg_desig(gid, t)
        if d is None or d[1] is None:
            continue
        raw, num, rest, k = d
        if not (_MG_PUNCT.search(raw) or _MG_SEP.match(rest)) and (_MG_CITE.match(rest) or not _mg_prev_text(A, ls, i).endswith(_MG_END)):
            continue
        before = [m for m in out + add if m[0] < a and m[2].kind == "provision"]
        want = 1
        if before:
            try:
                want = int(labels.to_ascii_digits(str(before[-1][2].label))) + 1
            except (TypeError, ValueError):
                continue
        after = [m for m in out if m[0] > a and m[2].kind == "provision"]
        try:
            got = int(labels.to_ascii_digits(str(num)))
            top = int(labels.to_ascii_digits(str(after[0][2].label))) if after else None
        except (TypeError, ValueError):
            continue
        if not (got == want or (top is not None and want < got < top)):
            continue
        if not before and not any(m[2].kind == "provision" for m in out if m[0] > a):
            continue
        add.append((a, b, labels.Label("provision", "art", num, raw)))
        add.sort(key=lambda m: m[0])
    out = sorted(out + add, key=lambda m: m[0])
    out = _mg_inline(gid, A, ls, out)
    # an annex heading line after the last article
    lastp = max((m[0] for m in out if m[2].kind == "provision"), default=None)
    if lastp is not None:
        starts = {m[0] for m in out}
        for a, b in ls:
            if a <= lastp or a in starts:
                continue
            m = _MG_ANNEX.match(_text(A, a, b))
            if m:
                out.append((a, b, labels.Label("annex", "ann", m.group(1) or "", _text(A, a, b).strip())))
                break
        out.sort(key=lambda m: m[0])
    return _mg_closing(A, ls, out)


# A line that opens the next article after a sentence end inside a line ("... تاريخ فتح المناظرة.الفصل 4 :يجب"):
# the article designation follows a sentence-final mark, a separator follows it, and its number is the next one.
_MG_INLINE = re.compile(r"(?<=[.\u060c:)\u061b])\s*[-_]?(?=" + FASL + r")")


def _mg_inline(gid, A, ls, marks):
    provs = [m for m in marks if m[2].kind == "provision"]
    if not provs:
        return marks
    add = []
    for i, (a, b, lab) in enumerate(marks):
        if lab.kind != "provision":
            continue
        end = marks[i + 1][0] if i + 1 < len(marks) else len(A)
        try:
            cur = int(labels.to_ascii_digits(str(lab.label)))
        except (TypeError, ValueError):
            continue
        nxt = [m for m in marks[i + 1:] if m[2].kind == "provision"]
        try:
            top = int(labels.to_ascii_digits(str(nxt[0][2].label))) if nxt else None
        except (TypeError, ValueError):
            top = None
        for x, y in ls:
            if y <= a or x >= end:
                continue
            t = _text(A, x, y)
            for m in _MG_INLINE.finditer(t):
                if not t[:m.start()].strip():
                    continue          # a line start is read by the line rules
                d = _mg_desig(gid, t[m.end():])
                if d is None or d[1] is None or not (_MG_PUNCT.search(d[0]) or _MG_SEP.match(d[2])) or not d[2].strip(" :-\u2013\u2014"):
                    continue
                try:
                    n = int(labels.to_ascii_digits(str(d[1])))
                except (TypeError, ValueError):
                    continue
                # the next number, or one between this article and the next one read (all of them run on)
                if not (n == cur + 1 or (top is not None and cur < n < top)):
                    continue
                pos = x + len(t[:m.end()].encode("utf-8"))
                if pos <= a:
                    continue
                add.append((pos, y, labels.Label("provision", "art", d[1], d[0])))
                cur = n
    return sorted(marks + add, key=lambda m: m[0]) if add else marks


# The signing block after the last article: the place and date ("البطان في: ......", "حرر ب..."), the office
# ("رئيس بلدية ...", "المكلف بتسيير شؤون البلدية", "الكاتب العام") and the signer's name, short lines to the end
# of the file or to the annex.
_MG_T = r"(?:رئيس(?:ة)?|نائب رئيس|الرئيس(?:ة)?|المكلف(?:ة)?\s*بتسيير|الكاتب(?:ة)?\s+العام(?:ة)?|عن رئيس)"
_MG_R = r"(?:\s*[^.:\u060c\u061b]{0,50})?"
# an office title alone on its line, or two run together ("الكاتب العام ،المكلّف بتسيير شؤون البلدية"), with an
# optional comma at the end ("الكاتب العام،"); read without vowel marks
_MG_OFFICE = re.compile("^" + _MG_T + _MG_R + "(?:[\\s\u060c,]+" + _MG_T + _MG_R + ")?[\u060c,]?\\s*$")
_MG_PLACE = re.compile(r"^(?:\u062d\u0631\u0631\s|[\u0621-\u064a ]{2,30}\s\u0641\u064a\s*:?\s*(?:[0-9\u0660-\u0669]|\.{2,}|$))")
_MG_NOTSIGN = re.compile(r"\u0645\u0643\u0644\u0641(?:\u0629)?\s+\u0628\u062a\u0646\u0641\u064a\u0630|\u064a\u0646\u0634\u0631|\u0627\u0644\u0641\u0635\u0644|بتنفيذ|مكلفون|مكلفان|بالسلك|بسلك")


def _mg_closing(A, ls, marks):
    provs = [m for m in marks if m[2].kind == "provision"]
    if any(m[2].kind == "signature" for m in marks):
        return marks
    start = provs[-1][1] if provs else _front_end(A)
    stop = min([m[0] for m in marks if m[0] >= start and m[2].kind == "annex"] or [len(A)])
    lines = [(a, b, _text(A, a, b).strip()) for a, b in ls if a >= start and b <= stop and not _blank(A, a, b)]
    for i, (a, b, t) in enumerate(lines):
        rest = lines[i:]
        if len(rest) > 8:
            continue
        tn = _MG_MARKS.sub("", t)
        if not (_MG_OFFICE.match(tn) or (_MG_PLACE.match(tn) and "مؤرخ" not in tn)) or _MG_NOTSIGN.search(tn):
            continue
        if any(len(z) > 70 or _MG_NOTSIGN.search(z) for _, _, z in rest):
            continue
        if not provs and i == 0:
            return marks      # nothing of the act's own words before it
        return sorted(marks + [(a, b, labels.Label("signature", "closing", "", ""))], key=lambda m: m[0])
    return marks


def _front_end(A):
    """Offset just past a YAML front matter block ("---" ... "---") that opens the file, else 0."""
    if not A.startswith(b"---\n"):
        return 0
    k = A.find(b"\n---\n", 3)
    if k < 0:
        k2 = A.find(b"\n---", 3)
        return len(A) if k2 >= 0 and k2 + 4 == len(A) else 0
    return k + 5


def _mk_gaps(A, ls, marks):
    """A dotted article number on a line of its own between consecutive articles.
    Retain the exact printed form; neither a running reference nor an isolated
    citation is sufficient to create an article.
    """
    j = 0
    gaps = {}
    for a, b in ls:
        while j < len(marks) and marks[j][0] < a:
            j += 1
        if not j or j == len(marks) or a == marks[j][0]:
            continue
        raw = _text(A, a, b).strip().lstrip("#").strip()
        dot = re.fullmatch(r"Член\.\s*([1-9][0-9]{0,4})", raw, re.I)
        if dot:
            number = int(dot[1])
            left, right = marks[j-1][2], marks[j][2]
            if (left.step == right.step == "art" and left.label == str(number - 1)
                    and right.label == str(number + 1)):
                gap = (a, b, labels.Label("provision", "art", dot[1], raw))
                gaps.setdefault(j, []).append(gap)
    added = [g[0] for g in gaps.values() if len(g) == 1]
    return sorted(marks + added, key=lambda m: m[0])


def read_marks(gid, A, unit=None, fname=None):
    """[(line start, Label)] of the lines read as designations, in file order. Markdown heading
    lines when the file has any, else every line. fname (the held file path) lets a one-article
    file keep only the article it is named after."""
    ls = _lines(A)
    if gid in east.GIDS:
        out = east.marks(gid, A, ls, unit)
        if gid == JA:
            toc = _ja_toc(A, ls)
            out = _ja_captions(A, ls, [m for m in out if m[0] not in toc])
        out = _quoted(gid, A, ls, out)
        return _per_article(fname, out) if fname else out
    if gid == FA:
        sole = _fa_sole(A, ls)
        if sole is not None:
            return [sole]
    if gid and gid.startswith("ar-") and _maghreb(unit):
        sole = _sole_article(A, ls)
        if sole is not None:
            return [sole]
    heads = [(a, b) for a, b in ls if A[a:b].lstrip().startswith(b"#")]
    out = []
    french = gid and gid.startswith("ar-") and _maghreb(unit)
    for a, b in (heads or ls):
        try:
            line = A[a:b].decode("utf-8")
        except UnicodeDecodeError:
            continue
        lab = hook.designation(gid, line)
        if french:
            txt = line.lstrip("# \t")
            first = _FR_FIRST.match(txt)
            if first:
                lab = labels.Label("provision", "art", "1", first[1])
            elif out and execution_line(txt, ("fr",)) and _FR_DATELINE.match(txt):
                out.append((a, b, labels.Label("signature", "closing", "", "")))
                continue
        if (lab is not None and lab.step == "chp" and gid and gid.startswith("ar-")
                and _maghreb(unit) and line.lstrip("# \t").startswith(FASL)):
            lab = lab._replace(kind="provision", step="art")
        if lab is not None and (lab.kind in ("provision", "division")
                                or (lab.kind == "carried" and gid in CARRIED_GIDS)):
            out.append((a, b, lab))
    if heads and gid in BODY_ART_GIDS:
        # a "#" line the collection set on a wrapped sentence ("## άρθρο 7.2, να επισημάνει ..."): the
        # designation in lower case running on with a comma or lower-case words is a reference, not an article
        out = [m for m in out if not (m[2].kind == "provision" and _ba_reference(_text(A, m[0], m[1]), m[2]))]
    if heads and not any(lab.kind == "provision" for _, _, lab in out):
        # Headings carry only divisions (for example a chapter heading over a one-article file):
        # the article designations are then in body lines.
        hs = set(heads)
        body = [m for m in (_body_mark(gid, A, a, b) for a, b in ls if (a, b) not in hs) if m]
        out = sorted(out + body, key=lambda m: m[0])
    if heads:
        out = _body_divisions(gid, A, ls, set(heads), out)
        out = _body_articles(gid, A, ls, set(heads), out)
    if gid and gid.endswith("-Cyrl/1"):
        if gid == "mk-Cyrl/1":
            out = _mk_gaps(A, ls, out)
        out = _cy_captions(A, ls, out)
        out = sorted(out + _cy_annexes(gid, A, ls, {m[0] for m in out}), key=lambda m: m[0])
    if gid == 'ka-Geor/1':
        out = _ge_bridge(A, ls, out)
    out = _quoted(gid, A, ls, out)
    if fname:
        out = _per_article(fname, out)
    if gid and gid.startswith("ar-") and _maghreb(unit):
        out = _maghreb_articles(gid, A, ls, out) if heads else _mg_closing(A, ls, _mg_inline(gid, A, ls, out))
    return _closing_marks(gid, A, ls, _section_marks(gid, out))


# Scripts whose body lines may carry a division heading although the file marks other headings
# with "#": a body line "ГЛАВА II", "РАЗДЕЛ V", "ΚΕΦΑΛΑΙΟ Β’", "ΚΕΦΑΛΑΙΟ Γ: ...", "الفصل الثاني"
# opens a division when the designation starts the line and is the whole line or is followed by a
# title that is set off (".", ":", "-", "\u2019", "\u0384", a title in capitals) and does not end
# with a comma or semicolon. A designation running on into lowercase text is a cross-reference.
BODY_DIV_GIDS = ("ru-Cyrl/1", "uk-Cyrl/1", "sr-Cyrl/1", "bg-Cyrl/1", "mk-Cyrl/1", "be-Cyrl/1",
                 "ky-Cyrl/1", "kk-Cyrl/1", "tg-Cyrl/1", "mn-Cyrl/1", "el-Grek/1", "ar-Arab/1", "ka-Geor/1")
BODY_DIV_SEP = (".", ":", "-", "\u2013", "\u2014", "\u2019", "\u0384", "\u0374", "\u00b4", "'")


def _body_div_ok(gid, line, lab):
    s = line.strip()
    if len(s) > 160 or not s.startswith(lab.raw) or s.endswith((",", ";", "\u060c", "\u061b")):
        return False
    rest = s[len(lab.raw):]
    core = rest.lstrip("".join(BODY_DIV_SEP)).strip()
    if not core:
        return True
    if rest[:1] not in BODY_DIV_SEP and not rest[:1].isspace():
        return False
    if gid.startswith("ar-"):
        return rest.lstrip()[:1] in BODY_DIV_SEP
    if rest.lstrip()[:1] not in BODY_DIV_SEP:
        letters = [c for c in core if c.isalpha()]
        return bool(letters) and all(c.isupper() for c in letters)
    first = next((c for c in core if c.isalpha() or c.isdigit()), "")
    return not first.islower() and not core.endswith(".")


def _body_divisions(gid, A, ls, heads, marks):
    """Add body lines that are division headings (see BODY_DIV_GIDS) to the marks of a file whose
    headings are "#" lines. A body line repeating the label of the division mark just before it
    (the heading printed again under its "#" line) stays in that division."""
    if gid not in BODY_DIV_GIDS:
        return marks
    taken = {m[0] for m in marks}
    add = []
    for a, b in ls:
        if (a, b) in heads or a in taken:
            continue
        line = _text(A, a, b)
        if not line.strip() or line.lstrip().startswith(("#", "\u00ab", '"', "\u201e", "\u201c")):
            continue
        lab = hook.designation(gid, line)
        if lab is None or lab.kind != "division" or not _body_div_ok(gid, line, lab):
            continue
        prev = [m for m in marks if m[0] < a]
        if prev and prev[-1][2].kind == "division" and prev[-1][2].label == lab.label \
                and prev[-1][2].step == lab.step:
            continue
        add.append((a, b, lab))
    if not add:
        return marks
    marks = sorted(marks + add, key=lambda m: m[0])
    return _body_paragraphs(gid, A, ls, heads, marks, {m[0] for m in add})


# Greek files whose "#" lines carry some articles: a body line that opens with the next article's designation
# ("ΑΡΘΡΟ 9: ΠΡΟΥΠΟΘΕΣΕΙΣ", "Άρθρο12. Τήρηση Αρχείου") opens that article when a separator or a capitalised
# title follows and its number lies between the articles read around it (a table of contents line, with its
# leader dots, or a reference "Άρθρο 7 του ν. 3463/2006" never does).
BODY_ART_GIDS = ("el-Grek/1",)
_BA_TOC = re.compile(r"(?:\.{4,}|\u2026{2,}|_{4,}|\u2026\s*\.{2,})\s*\d{0,4}\s*$")
_BA_LEAD = re.compile(r"^\d+")


def _ba_num(lab):
    m = _BA_LEAD.match(str(lab.label or ""))
    return int(m.group(0)) if m else None


def _ba_reference(line, lab):
    t = line.strip().lstrip("#* \t")
    if not t.startswith(lab.raw) or not t[:1].islower():
        return False
    rest = t[len(lab.raw):]
    return bool(re.match(r"^(?:[.,]\d+)*\s*[,;]|^(?:[.,]\d+)*\s+[^\W\d_]*[a-z\u03ac-\u03ce]", rest))


def _body_articles(gid, A, ls, heads, marks):
    if gid not in BODY_ART_GIDS or not any(m[2].kind == "provision" for m in marks):
        return marks
    taken = {m[0] for m in marks}
    out = list(marks)
    for a, b in ls:
        if (a, b) in heads or a in taken:
            continue
        line = _text(A, a, b)
        t = line.strip().lstrip("#* \t")
        if not t or t[:1] in "\u00ab\"\u201e\u201c" or _BA_TOC.search(t):
            continue
        lab = hook.designation(gid, line)
        if lab is None or lab.kind != "provision" or lab.step != "art" or not t.startswith(lab.raw):
            continue
        rest = t[len(lab.raw):]
        r2 = rest.lstrip(" .:-\u2013\u2014\t")
        sep = rest[:1] in ".:-\u2013\u2014" or rest.lstrip()[:1] in ".:-\u2013\u2014"
        if r2 and not (r2[0].isupper() or (sep and not r2[0].islower())):
            continue
        n = _ba_num(lab)
        if n is None:
            continue
        before = [m for m in out if m[0] < a and m[2].kind == "provision"]
        after = [m for m in out if m[0] > a and m[2].kind == "provision"]
        p = _ba_num(before[-1][2]) if before else None
        q = _ba_num(after[0][2]) if after else None
        if p is None or n <= p:
            continue
        if (q is None and n != p + 1) or (q is not None and n >= q):
            continue
        out.append((a, b, lab))
        out.sort(key=lambda m: m[0])
    return out


def _body_paragraphs(gid, A, ls, heads, marks, opened):
    """Within a division opened from a body line (Bulgarian "ДОПЪЛНИТЕЛНИ РАЗПОРЕДБИ",
    "ПРЕХОДНИ И ЗАКЛЮЧИТЕЛНИ РАЗПОРЕДБИ"), the provisions are body lines "§ N." up to the next
    mark: they are read as provisions as well."""
    if not gid.endswith("-Cyrl/1"):
        return marks
    starts = [m[0] for m in marks]
    add = []
    for i, (a0, b0, lab0) in enumerate(marks):
        if a0 not in opened:
            continue
        end = starts[i + 1] if i + 1 < len(starts) else len(A)
        for a, b in ls:
            if a < b0 or a >= end or (a, b) in heads:
                continue
            m = _body_mark(gid, A, a, b)
            if m is None or m[2].step != "par":
                continue
            t = _text(A, a, b).lstrip()
            if t.startswith(m[2].raw) and t[len(m[2].raw):].startswith("."):
                add.append(m)
    return sorted(marks + add, key=lambda m: m[0]) if add else marks


def _text(A, a, b):
    return A[a:b].decode("utf-8", "replace")


# Cyrillic (Serbian) codes print an article caption on its own line just before "Члан N": the
# provision starts at the caption. A caption is short, has no closing punctuation, does not open
# with a number or ")" and is not an all-capital division name.
def _cy_caption_ok(t):
    if not t or len(t) > 80 or t.startswith("#") or t[0].isdigit() or t[0] in ")-*\u2013\u00ab\u201e\"":
        return False
    if t[-1] in ".:;,\u00bb\u201c\"":
        return False
    # A repeated chapter heading is still part of that heading.
    if re.match(r'(?i)(?:глава|раздел|боб|главаи|розділ)\s+([0-9]+|[IVX]+)\b', t):
        return False
    letters = [c for c in t if c.isalpha()]
    return bool(letters) and t.upper() != t


def _cy_captions(A, ls, marks):
    starts = {a: i for i, (a, _) in enumerate(ls)}
    prev_end = 0
    out = []
    for a, b, lab in marks:
        i = starts.get(a)
        if lab.kind == "provision" and i is not None:
            j = i - 1
            while j >= 0 and not A[ls[j][0]:ls[j][1]].strip():
                j -= 1
            if j >= 0 and ls[j][0] >= prev_end and _cy_caption_ok(_text(A, ls[j][0], ls[j][1]).strip()):
                a = ls[j][0]
        out.append((a, b, lab))
        prev_end = b
    return out


# Cyrillic-script acts print an annex heading on a line of its own: "Приложение № 2" (ru, bg),
# "Додаток 11" (uk), "Дадатак 1" (be), "Прилог 3" (sr, mk), "Қосымша" (kk), "Тиркеме" (ky),
# "Замима" (tg), with or without a number, often followed by "к ..." / "до ..." naming the act it
# belongs to (on the same line or the next). Upper-case and spaced forms are the same heading. The
# line must open with the word: "согласно приложению 1" inside a sentence is not read.
CY_ANNEX = re.compile(
    "^(?P<w>\u041f\u0440\u0438\u043b\u043e\u0436\u0435\u043d\u0438\u0435|\u041f\u0420\u0418\u041b\u041e\u0416\u0415\u041d\u0418\u0415|"
    "\u0414\u043e\u0434\u0430\u0442\u043e\u043a|\u0414\u041e\u0414\u0410\u0422\u041e\u041a|"
    "\u0414\u0430\u0434\u0430\u0442\u0430\u043a|\u0414\u0410\u0414\u0410\u0422\u0410\u041a|"
    "\u041f\u0440\u0438\u043b\u043e\u0433|\u041f\u0420\u0418\u041b\u041e\u0413|"
    "\u049a\u043e\u0441\u044b\u043c\u0448\u0430|\u049a\u041e\u0421\u042b\u041c\u0428\u0410|"
    "\u0422\u0438\u0440\u043a\u0435\u043c\u0435|\u0422\u0418\u0420\u041a\u0415\u041c\u0415|"
    "\u0417\u0430\u043c\u0438\u043c\u0430|\u0417\u0410\u041c\u0418\u041c\u0410)"
    "(?:\\s*(?:[\u2116N]\\s*)?(?P<n>\\d+(?:[.\\-]\\d+)*)(?P<y>[\u0430-\u044f](?![\u0400-\u04ff]))?)?"
    "(?P<t>\\s+(?:\u043a|\u0434\u043e|\u043a\u044a\u043c|\u043a\u043e\u043d|\u0443\u0437|\u0434\u0430)\\s.*)?$")


def _cy_annexes(gid, A, ls, taken):
    """[(a, b, Label)] annex heading lines of a Cyrillic-script file (see CY_ANNEX)."""
    out = []
    for a, b in ls:
        if a in taken:
            continue
        t = labels.clean(_text(A, a, b)).lstrip("#").strip()
        m = CY_ANNEX.match(t)
        if not m or (m.group("t") and (len(t) > 160 or t.endswith((".", ";")))):
            continue
        raw = (m.group("w") + t[m.end("w"):m.end("y") if m.group("y") else m.end("n")]) if m.group("n") else m.group("w")
        if A.find(raw.encode(), a, b) < 0:
            raw = m.group("w")
        lab = (m.group("n") or "") + (m.group("y") or "")
        out.append((a, b, labels.Label("annex", "ann", labels.escape(lab), raw)))
    return out


# Words an amending act uses after "Član N" when it names the article it changes ("Član 13
# mijenja se i glasi:"): such a line is a reference, not the designation of an article.
AMEND_CY = re.compile(r"(?i)\b(mijenja|menja|glasi|bri[sš]e|dodaje|stav|\u043c\u0438\u0458\u0435\u045a\u0430|"
                      r"\u043c\u0435\u045a\u0430|\u0433\u043b\u0430\u0441\u0438|\u0431\u0440\u0438\u0448\u0435|"
                      r"\u0434\u043e\u0434\u0430\u0458\u0435|\u0441\u0442\u0430\u0432)\b")
QOPEN, QCLOSE = "\u00ab", "\u00bb"


def _next_opens(A, ls, b):
    """True when the next non-blank line after byte b opens with \u00ab."""
    for a2, b2 in ls:
        if a2 >= b:
            t = _text(A, a2, b2).strip().lstrip("#").strip()
            if t:
                return t.startswith(QOPEN)
    return False


def _quoted(gid, A, ls, marks):
    """Drop the marks that are words quoted by the act: lines from one whose text opens with « up to
    the line that ends with » (an inserted article), and, in Cyrillic-script codes, an article line
    that runs on with the words of an amendment."""
    inside, cur, depth = set(), None, 0
    for a, b in ls:
        t = _text(A, a, b).strip().lstrip("#").strip()
        bal = t.count(QOPEN) - t.count(QCLOSE)
        if cur is None and t.startswith(QOPEN):
            if bal <= 0 and not (t.endswith(QCLOSE) or t.endswith(QCLOSE + ".")):
                continue  # a quotation opened and closed within the line (a quoted name) runs on no further
            cur, depth = [], 0
        if cur is not None:
            cur.append(a)
            depth += bal
            if depth <= 0 or t.endswith(QCLOSE) or t.endswith(QCLOSE + "."):
                if depth <= 0:
                    inside.update(cur)  # only a closed quotation counts
                cur, depth = None, 0
    out = []
    for a, b, lab in marks:
        if lab.kind == "provision" and (a in inside or _text(A, a, b).strip().lstrip("#").strip().startswith(QOPEN)):
            line_in = True
        else:
            line_in = False
        if line_in:
            continue
        if gid and gid.endswith("-Cyrl/1") and lab.kind == "provision":
            t = _text(A, a, b).strip().lstrip("#").strip()
            raw = (lab.raw or "").strip()
            k = t.find(raw) if raw else -1
            if k >= 0 and AMEND_CY.search(t[k + len(raw):]):
                continue
        if gid == "el-Grek/1" and lab.kind == "provision":
            # "Άρθρο 24: «(+25,00 €)»" or "Άρθρο 24:" then a line opening with «: the article that an
            # amending decision changes, followed by the new words, not an article of this act
            t = _text(A, a, b).strip().lstrip("#").strip()
            raw = (lab.raw or "").strip()
            k = t.find(raw) if raw else -1
            rest = t[k + len(raw):].strip() if k >= 0 else ""
            if re.match(r'(?i)του\s+ν\.\s*\d+/\d+', rest):
                continue
            if rest.startswith(":") and (rest[1:].strip().startswith(QOPEN) or
                                         (not rest[1:].strip() and _next_opens(A, ls, b))):
                continue
        out.append((a, b, lab))
    return out


# A held file named after one article (.../art-022.md, статья-11-1.md, clan-7.md) holds that
# article; other article designations in it are words of the article (references, inserted text).
PER_ART = re.compile(r"(?:^|[-_/])(?:art|\u0441\u0442\u0430\u0442\u044c\u044f|clan|\u0447\u043b\u0430\u043d)"
                     r"[-_]?(\d+(?:-\d+)?)(?:\.[A-Za-z0-9]+)?$", re.I)


def _num_key(s):
    parts = re.findall(r"\d+", str(s or ""))
    return tuple(int(p) for p in parts) if parts else None


def _per_article(fname, marks):
    m = PER_ART.search(unicodedata.normalize("NFC", os.path.basename(str(fname))))
    if not m:
        return marks
    want = _num_key(m.group(1))
    provs = [x for x in marks if x[2].kind == "provision"]
    if len(provs) < 2 or not any(_num_key(l.label) == want for _, _, l in provs):
        return marks
    kept, out = False, []
    for a, b, lab in marks:
        if lab.kind == "provision":
            if _num_key(lab.label) == want and not kept:
                kept = True
            else:
                lab = lab._replace(kind="paragraph")
        out.append((a, b, lab))
    return out


# Persian: a one-article act prints "ماده واحده" (sole article), with a space, a zero-width
# non-joiner or no gap; any "ماده N" line before it is the title naming the amended article,
# and any after it is the words it inserts.
FA = "fa-Arab/1"
FA_SOLE = re.compile("^\u0645\u0627\u062f\u0647[ \t\u200c]*\u0648\u0627\u062d\u062f\u0647")


def _fa_sole(A, ls):
    for a, b in ls:
        line = unicodedata.normalize("NFC", _text(A, a, b)).lstrip("# \t")
        m = FA_SOLE.match(line)
        if m:
            return (a, b, labels.Label("provision", "art", "1", m.group(0)))
    return None


TOC_JA = "\u76ee\u6b21"


def _ja_toc(A, ls):
    """Line starts of a Japanese table of contents: the lines after a 目次 line that are division
    or 附則 entries, up to the first entry that repeats (the body's first heading)."""
    out = set()
    for i, (a, b) in enumerate(ls):
        if "".join(_text(A, a, b).strip().lstrip("#").split()) != TOC_JA:
            continue
        # Sections restart within chapters, and chapters within parts.
        # Only a repeat in the same enclosing path signals the body.
        seen, path = set(), []
        ranks = {'pt': 0, 'chp': 1, 'sec': 2, 'subsec': 3, 'div': 4}
        for c, d in ls[i + 1:]:
            t = _text(A, c, d).strip().lstrip("#").strip()
            if not t:
                continue
            if ''.join(t.split()) == '前文':
                out.add(c)
                continue
            lab = hook.designation(JA, re.sub(r'^[附付]\s*則', SUPPL_JA, t))
            if lab is None:
                break
            if lab.kind == "division":
                rank = ranks.get(lab.step, 0)
                while path and path[-1][0] >= rank:
                    path.pop()
                path.append((rank, lab.step, lab.label))
                key = tuple(path)
            elif lab.kind == 'provision' and re.fullmatch(
                    r'\s*[(（][^。]{1,140}[)）]」?', t[len(lab.raw):]):
                # Council rules can list the individual article captions
                # within each section. A sentence is not an entry.
                key = (lab.step, lab.label)
            elif lab.kind == "carried" and t.startswith(("附", "付")):
                out.add(c)
                break
            else:
                break
            if key in seen:
                break
            seen.add(key)
            out.add(c)
        break
    return out


JA = "ja-Jpan/1"
SUPPL_JA = "\u9644\u5247"
SHO = "\u6284"


CAPTION = re.compile(r"^[\uff08(][^()\uff08\uff09]*[\u3040-\u30ff\u4e00-\u9fff][^()\uff08\uff09]*[)\uff09]$")


def _ja_captions(A, ls, marks):
    """A caption line （…） just before an article designation (blank lines aside) is the article's
    caption: the provision starts at the caption, so the previous provision or the title block
    ends before it."""
    starts = {a: i for i, (a, _) in enumerate(ls)}
    prev_end = 0
    out = []
    for a, b, lab in marks:
        i = starts.get(a)
        if lab.kind == "provision" and i is not None:
            j = i - 1
            while j >= 0 and not A[ls[j][0]:ls[j][1]].strip():
                j -= 1
            if j >= 0 and ls[j][0] >= prev_end:
                try:
                    cap = A[ls[j][0]:ls[j][1]].decode("utf-8").strip()
                except UnicodeDecodeError:
                    cap = ""
                if CAPTION.match(cap) and not re.search(r'・(?:一部改正|追加|全改|旧第|繰下|繰上)', cap):
                    a = ls[j][0]
        out.append((a, b, lab))
        prev_end = b
    return out


# Korean supplementary provisions (부칙) are printed inside the act they amended: each block is the
# words of another instrument and is built as a carried subtree (the index counts it as one row).
CARRIED_GIDS = ("ko-Kore/1",)
# A Maghreb act with one article prints "فصل وحيد" (sole article); any later "الفصل N" lines are
# the words it inserts into another act.
SOLE = ("\u0641\u0635\u0644 \u0648\u062d\u064a\u062f", "\u0627\u0644\u0641\u0635\u0644 \u0627\u0644\u0648\u062d\u064a\u062f")


def _sole_article(A, ls):
    """(a, b, Label art:1) when the first non-blank line opens with the sole-article words, else None."""
    for a, b in ls:
        if _blank(A, a, b):
            continue
        try:
            line = unicodedata.normalize("NFC", A[a:b].decode("utf-8")).lstrip("# \t")
        except UnicodeDecodeError:
            return None
        for w in SOLE:
            if line.startswith(w):
                return (a, b, labels.Label("provision", "art", "1", w))
        return None
    return None


def _section_marks(gid, marks):
    """In Cyrillic-script codes whose files carry article designations, a line "§ N" is a
    subdivision heading (параграф) inside a chapter, not a provision."""
    # Bulgarian acts number the provisions of their additional, transitional and final parts
    # "§ N." (54 of the 98 held Bulgarian files have such body lines): there they are provisions.
    if not (gid and gid.endswith("-Cyrl/1")) or gid == "bg-Cyrl/1" or not any(l.kind == "provision" and l.step == "art" for _, _, l in marks):
        return marks
    return [(a, b, l._replace(kind="division", step="subchp")) if l.kind == "provision" and l.step == "par"
            and (l.raw or "").lstrip().startswith("\u00a7") else (a, b, l) for a, b, l in marks]


CJK_SPACE = (" ", "\t", "\u3000")


def _body_mark(gid, A, a, b):
    """(a, b, Label) of a body line that opens with an article designation, else None. In Chinese
    and Japanese text a designation that is a cross-reference runs straight on ("第三条の規定"),
    so there it must be followed by a space or end the line."""
    try:
        line = A[a:b].decode("utf-8")
    except UnicodeDecodeError:
        return None
    lab = hook.designation(gid, line)
    if lab is None or lab.kind != "provision":
        return None
    if gid.startswith(("ja-", "zh-")):
        s = line.lstrip()
        rest = s[len(lab.raw):] if s.startswith(lab.raw) else None
        if rest is None or (rest.strip() and not rest.startswith(CJK_SPACE)):
            return None
    return (a, b, lab)


def build_tree(out, rec, data):
    """Append the rows of one file to out (dict of tables plus _blobs). rec: unit, file, act, gid,
    root, commit, licence, retrieved_at, print_derived. Returns (tree_id, stats)."""
    add = lambda t, r: out.setdefault(t, []).append(r)
    blobs = out.setdefault("_blobs", {})
    h = sha(data)
    if h not in blobs:
        blobs[h] = data
        add("source", dict(source_sha256=h, bytes=len(data)))
    rev = rec["commit"] or rec["retrieved_at"]
    aid = "acq:" + sha("|".join((h, rec["unit"], rec["file"], rev)).encode())[:16]
    acq = dict(acquisition_id=aid, source_sha256=h, media_type=MEDIA, holding=rec["unit"], path=rec["file"],
               robots_state="not_recorded", licence=rec["licence"], authority="third_party",
               retrieved_from="file:" + os.path.join(rec["root"], rec["file"]))
    if rec["commit"]:
        acq["commit"] = rec["commit"]
    else:
        acq["retrieved_at"] = rec["retrieved_at"]
        acq["ext"] = {"retrieved_at_basis": "file modification time on the holding server"}
    add("acquisition", acq)
    A = as_text(data)
    th = sha(A)
    texts = out.setdefault("_texts", set())
    if th not in texts:
        texts.add(th)
        blobs[th] = A
        t = dict(text_sha256=th, acquisition=aid, source_sha256=h, extractor=PARSER,
                 offset_unit="utf8-bytes", method="as_received")
        if A != data:
            t["ext"] = {"normalised": True, "offsets_into": "text"}
        add("text", t)
    # Hashed identifiers must be NFC (IDENTITY.md); some held folder names (Myanmar) are not.
    # The address is the NFC form; the acquisition path stays exactly as held.
    work = unicodedata.normalize("NFC", "w:" + rec["unit"] + "/" + str(rec["act"]))
    expr, file_id = "current", rec["unit"] + "/" + rec["file"]
    rend = K.rendition_key(expr, ids_bind.FORMAT, [(th, ids_bind.recipe(rec["file"]))])
    add("rendition", dict(rendition_id=rend, work=work, expression=expr, text=th))
    digests = ids_bind.file_spec(spec_digests(), rec["file"])
    tid = K.tree_key(work, expr, rend, digests)
    add("tree", dict(tree_id=tid, acquisition=aid, rendition=rend, work=work, origin="built", first_run="b1-scripts",
                     build_spec={"expression": expr, "digests": digests, "grammar": rec["gid"], "file": file_id}))
    return tid, A, th, work


# A numbered item opens a line with its printed number: "1.", "10.Text", "2\u2024" (Armenian one dot
# leader, U+2024) or "3\u0589" (Armenian full stop), or a multi-level number "1.1.", "1.3.1.", "5.10 ".
# The same convention in other scripts: fullwidth full stop U+FF0E ("\uff11\uff0e", Chinese), Myanmar
# section mark U+104B ("\u1041\u104b") and danda U+0964 ("\u09e7\u0964", Bengali); digits of any script.
# A date ("04.01.2024", "03.08.2004);") is not an item number, nor is "1)" (a sub-item).
ITEM_STOP = ".\u2024\u0589\uff0e\u104b\u0964"
ITEM = re.compile(r"^(\s*)(\d+(?:[" + ITEM_STOP + r"]\d+)*)([" + ITEM_STOP + r"]?)(\s*)(\S?)")
ITEM_DATE = re.compile(r"^(?:\d{1,2}[" + ITEM_STOP + r"]\d{1,2}[" + ITEM_STOP + r"]\d{2,4}|\d{3,4}["
                       + ITEM_STOP + r"]\d{1,2}[" + ITEM_STOP + r"]\d{1,2})$")


def _item_label(t):
    """The printed item number at the start of line t ("1.", "2\u2024", "1.3.1.", "5.10"), or None."""
    m = ITEM.match(t)
    if not m or not m.group(5):
        return None
    num, stop, gap, nxt = m.group(2), m.group(3), m.group(4), m.group(5)
    if ITEM_DATE.match(num):
        return None
    if stop:
        if not gap and stop == '.':
            # A letter subscript after the number, not the first letter of
            # an unspaced sentence. Preserve a printed I even in noisy text.
            suffix = t[m.start(5):]
            if re.match(r'[а-яіїё]\.\s+\S', suffix):
                return num + '.' + suffix[:2]
            if '.' in num and re.match(r'I\s+\S', suffix):
                return num + '.I'
        return num + stop
    # no closing stop: a multi-level number, a space, then a word ("5.10 Text")
    # A lowercase word after it is a wrapped cross-reference ("пункте 2.9 и\n2.13 настоящего"), not an item.
    if any(c in num for c in ITEM_STOP) and gap and nxt.isalpha() and not nxt.islower():
        return num
    return None


def _item_norm(raw):
    """The normal label of a printed item number: ASCII digits, \".\" between levels, no closing stop."""
    out = []
    for c in raw:
        if c in ITEM_STOP:
            out.append(".")
        elif c.isdecimal():
            out.append(str(unicodedata.decimal(c)))
        else:
            out.append(c)
    return "".join(out).rstrip(".)")


_LADDER = re.compile(r'^(\d{1,2}\.\d{1,2}\.)([89]|[1-9][0-9])\.\s*[^\W\d_]')


MD_ITEM = re.compile(r"^#{2,6}\s+(.*)")


def _items(A, *, armenian=False, md_paren=False):
    """A numbered clause may itself be a heading. A number printed alone above
    its numbered text is a display copy of that label, not a second clause."""
    st = []
    display = None
    has_heading = False
    ladder = pending = None
    for a, b in _lines(A):
        line = _text(A, a, b).strip()
        if not line:
            continue
        md = MD_ITEM.match(line)
        t = md[1] if md else line
        # Buffer a bare display only until the next nonempty line. An
        # exact inline repeat is one event, starting at the display. A
        # standalone date-like display still breaks the run.
        if pending:
            x, copy = pending
            pending = None
            if not md and t.startswith(copy) and _LADDER.match(t):
                a, md = x, True
            else:
                ladder = None
                if _item_label(copy + ' X') == copy:
                    st.append((x, copy))
                    has_heading = True
        if md and _LADDER.fullmatch(t + ' X'):
            pending = (a, t)
            display = None
            continue
        lab = _item_label(t)
        if armenian and (item := re.match(r'((?:\d{1,3}[.․])?\d{1,3}\))\s+\S', t)):
            lab = item[1]
        if md_paren and md and lab is None and (item := re.match(r'(\d{1,3}\))\s+\S', t)):
            lab = item[1]   # a sub-point the collection marked "## 1) ..." (Russian and Kyrgyz local acts)
        # A.B.10. alone can be a date; recover it only on a run starting
        # with unequivocal A.B.8. and A.B.9. siblings. A gap ends the run.
        if rung := _LADDER.match(t):
            prefix, number = rung[1], int(rung[2])
            if (ladder and ladder[:2] == (prefix, number - 1) and a - ladder[2] <= 16384):
                lab = prefix + rung[2] + '.'
                ladder = prefix, number, a
            else:
                ladder = (prefix, number, a) if number == 8 else None
        elif ladder and (lab or md or re.match(r'\d+\.', t)):
            # A long clause can have its own children (including displayed
            # numbers), or a wrapped full-year citation. Neither is a new
            # subject. Keep the sibling check strict across that material.
            parent = ladder[0] + str(ladder[1]) + '.'
            if not (re.match(r'\d{1,3}(?:\)|\.(?!\d))', t)
                    or (t.startswith(parent) and t[len(parent):len(parent)+1].isdecimal())
                    or (not md and re.match(r'\d{1,2}\.\d{1,2}\.\d{4}\b', t))):
                ladder = None
        bare = False
        if md and not lab and t[-1:] in ITEM_STOP and _item_label(t + " X") == t:
            lab = t
            bare = True
        if lab is not None and (md or display != _item_norm(lab)):
            st.append((a, lab))
            has_heading |= bool(md)
        display = _item_norm(lab) if bare else None
    if pending and _item_label(pending[1] + ' X') == pending[1]:
        st.append(pending)
        has_heading = True
    if armenian and len(st) == 1 and st[0][1] in ('1.', '1․'):
        if 'ՈՐՈՇՈՒՄ' in ''.join(_text(A, 0, st[0][0]).split()):
            return st
    return st if len(st) >= 2 or has_heading else []


# A municipal decision and the rules attached to it can use different
# numbering systems. Split the execution block at the office title, not at
# the last date (or at a mention of the office in the operative sentence).
_OFFICE = re.compile(
    r"^(?:Глава|ПРЕДСЕДАТЕЛЬ|Председатель(?:ствующий)?|Мэр|Вице-мэр|Руководитель|Начальник|Төрага|"
    r"(?:Первый )?[зЗ]аместитель (?:[гГ]лавы|[пП]редседателя|[мМ]эра|[рР]уководителя)|(?:Временно )?[Ии]сполняющ\w*|"
    r"Управляющий делами|Руководитель [аА]ппарата|Секретарь (?:[сС]овета|[пП]оселкового|[сС]ельского)|"
    r"(?:Вр\.\s*)?[Ии]\.\s*о\.)(?:\s|$)")
_APPROVAL = re.compile(r"Утвержден[аоы]?|Приложение\s*[-№]?\s*\d+(?:\s*\(\w+\))?", re.I)
_GE_ANN = re.compile(r"(?:,,|„)?დანართი(?:\s*№?\s*(\d+))?\.?")
_LOCAL = {"ru-Cyrl/1", "ky-Cyrl/1", "hy-Armn/1", "ka-Geor/1"}
_MD_PAREN = {"ru-Cyrl/1", "ky-Cyrl/1"}


_AM_ANN = re.compile(r"Հավելված(?:\s+(?:N\s*)?([0-9]+))?")
_AM_OFFICE = re.compile(r"(?:ՓՈԽ)?ՎԱՐՉԱՊԵՏ(?:\s|$)")


def _end_formula(gid, A, ls, marks):
    """Bounded execution lines after the final article. A number on its own
    or a reference in the body is insufficient."""
    if not marks or marks[-1][2].kind != 'provision':
        return marks
    lines = [(a, b, _text(A, a, b).strip()) for a, b in ls[-24:] if a >= marks[-1][1] and A[a:b].strip()]
    for i, (a, b, t) in enumerate(lines):
        if len(lines)-i > 8 or not i:
            continue
        if gid == 'sr-Cyrl/1':
            if not re.match(r'^(?:[IVX]+/\d+\s+)?Број:\s*\d[\d-]*/\d{2,4}\b', t):
                continue
        else:
            if (i + 2 != len(lines) or not re.match(r'^صدر في:\s*\d', t)
                    or not re.match(r'^الموافق:\s*\d', lines[-1][2])):
                continue
            if i >= 4 and [x[2] for x in lines[i-2:i]] == ['رئيس مجلس النواب', 'مجلس النواب']:
                a = lines[i-2][0]
                if re.fullmatch(r'[ء-ي ]{2,45}', lines[i-3][2]) and lines[i-4][2].endswith('.'):
                    a = lines[i-3][0]
        return marks + [(a, b, labels.Label('signature', 'closing', '', ''))]
    return marks


def _closing_marks(gid, A, ls, marks):
    if gid in {'ar-Arab/1', 'sr-Cyrl/1'}:
        return _end_formula(gid, A, ls, marks)
    if gid not in _LOCAL:
        return marks
    # Stop at an existing designation. A signature can precede an annex,
    # and must never own its approval heading or the first chapter of it.
    taken = {m[0] for m in marks}
    lines = [(a, b, _text(A, a, b).strip().lstrip('#').strip())
             for a, b in ls if A[a:b].strip()]
    extra = []
    body = False
    for i, (a, b, t) in enumerate(lines):
        if a in taken or _item_label(t):
            body = True
            continue
        if len(t) > 160:
            continue
        if gid == 'ka-Geor/1':
            # The final place, promulgation date and register number may be
            # followed by figure captions, not part of the signing formula.
            if (body and 3 <= len(lines) - i <= 5 and re.fullmatch(r'[ა-ჰ. ]{2,40},', t)
                    and re.fullmatch(r'\d{4} წლის \d{1,2} [ა-ჰ]+', lines[i + 1][2])
                    and re.fullmatch(r'№\s*\d\S*', lines[i + 2][2])
                    and all(z.endswith((' დროშა', ' გერბი')) for _, _, z in lines[i + 3:])
                    and not any(x in taken for x, _, _ in lines[i + 1:])):
                extra.append((a, b, labels.Label('signature', 'closing', '', '')))
                extra.extend((x, y, labels.Label('heading', 'caption', '', ''))
                             for x, y, _ in lines[i + 3:])
                break
            m = _GE_ANN.fullmatch(t)
            if m:
                extra.append((a, b, labels.Label('annex', 'ann', m[1] or '', t)))
                continue
            signer = (t.endswith(('საკრებულოს თავმჯდომარე', 'თავმჯდომარის მოვალეობის შემსრულებელი',
                                  'საკრებულოს თავმჯდომარის პირველი მოადგილე')) or
                      t == 'აჭარის ავტონომიური რესპუბლიკის მთავრობის თავმჯდომარე' or
                      (t.replace('\u00ad', '') == 'აჭარის ავტონომიური რესპუბლიკის' and i + 1 < len(lines) and
                       lines[i + 1][2].startswith(('მთავრობის თავმჯდომარე', 'უმაღლესი საბჭოს თავმჯდომარე'))))
        elif gid == 'hy-Armn/1':
            ann = _AM_ANN.fullmatch(t)
            if ann:
                extra.append((a, b, labels.Label('annex', 'ann', ann[1] or '', t)))
                continue
            office = bool(_AM_OFFICE.match(t) and any(
                z == 'Երևան' for _, _, z in lines[i+1:i+4]))
            state = 'ՀԱՅԱՍՏԱՆԻ ՀԱՆՐԱՊԵՏՈՒԹՅԱՆ'
            signer = (t.startswith('ԵՐԵՎԱՆԻ ՔԱՂԱՔԱՊԵՏ') or
                      (t.startswith(state) and any(
                          _AM_OFFICE.match(z) for _, _, z in lines[i+1:i+3])) or
                      (office and i > 0 and not lines[i-1][2].startswith(state)))
            if signer and i > 0 and not (extra and extra[-1][2].kind == 'signature'):
                body = True
        else:
            # an office title may run on over the next lines ("Заместитель Руководителя Аппарата,")
            signer = (_OFFICE.match(t) and not t.endswith((';', ':', '.'))
                      and (not t.endswith(',') or (i + 1 < len(lines) and lines[i + 1][0] not in taken
                                                   and not _item_label(lines[i + 1][2])))
                      and not re.match(r"Глава\s+(?:\d|[XVI]+\b)", t))
        if not signer or not body:
            continue
        # Only a short remaining block of signer, date, place or file number.
        for j in range(i + 1, min(len(lines), i + 8) + 1):
            if j == len(lines) or lines[j][0] in taken:
                break
            x, y, title = lines[j]
            if ((gid == 'ka-Geor/1' and _GE_ANN.fullmatch(title)) or
                    (gid == 'hy-Armn/1' and _AM_ANN.fullmatch(title))):
                break
            if gid.endswith('-Cyrl/1') and _APPROVAL.fullmatch(title):
                extra.append((x, y, labels.Label('annex', 'ann', '', title)))
                break
            if _item_label(title) or len(title) > 170:
                signer = False
                break
        else:
            signer = False
        if signer:
            extra.append((a, b, labels.Label('signature', 'closing', '', '')))
            body = False
    return sorted(marks + extra, key=lambda m: m[0])


def _title_only(A):
    """True when the file's text is one line or only # heading lines."""
    ls = [A[a:b].strip() for a, b in _lines(A) if A[a:b].strip()]
    return len(ls) == 1 or all(x.startswith(b"#") for x in ls)


def _ja_supp_paras(A, b, end):
    """[(start, end, printed number)] paragraphs of the words under a 附則 heading: split at numbered items
    (１　..., 二　...), a caption line （…） joining the item after it; else one paragraph."""
    ls = [(b+c, b+d) for c, d in _lines(A[b:end]) if not _blank(A, b+c, b+d)]
    if not ls:
        return []
    cuts = []
    direct_list = False
    for i, (c, d) in enumerate(ls):
        t = east.japanese_field(A, c, end, _text(A, c, d))
        item = east.read_japanese_item(t)
        if not item:
            continue
        if t.startswith(('(', '（', '-')):
            # The supplementary list can start without a paragraph level,
            # then return to explicit paragraphs. Do not consume later subitems.
            if i == 0:
                direct_list = True
            if direct_list:
                cuts.append((c, item))
            continue
        direct_list = False
        if i > 0 and CAPTION.match(_text(A, *ls[i - 1]).strip()) and (not cuts or cuts[-1][0] < ls[i - 1][0]):
            cuts.append((ls[i - 1][0], item))
        else:
            cuts.append((c, item))
    s0 = ls[0][0]
    if not cuts or cuts[0][0] != s0:
        cuts = [(s0, None)] + cuts
    out = []
    for k, (c, raw) in enumerate(cuts):
        e = cuts[k + 1][0] if k + 1 < len(cuts) else end
        while e > c and A[e - 1:e] in (b" ", b"\n", b"\t", b"\r"):
            e -= 1
        out.append((c, e, raw))
    return out


def _ja_exhibit(A, marks, i):
    """An attached instrument with a separate title and numbering from article 1."""
    a, b, lab = marks[i]
    if not (lab.step == "form" or lab.raw.startswith(("別記", "別紙"))):
        return False
    if "省略" in A[a:b].decode("utf-8", "ignore"):
        return False
    # A chapter between the title and the caption does not break the scope.
    j = i + 1
    while j < len(marks) and marks[j][2].kind == "division" and marks[j][2].step != "suppl":
        j += 1
    if j >= len(marks) or marks[j][2].kind != "provision" or marks[j][2].label != "1":
        return False
    prefix = A[b:min(marks[i + 1][0], b + 4096)].decode("utf-8", "ignore").strip()
    if not prefix or re.search(r"改正前|改正後|一覧表|[|\t]", prefix):
        return False
    title = "".join(prefix.splitlines()[0].lstrip("#").split())
    return len(title) >= 3 and not re.search(r"[、。]|^第.+条|^[（(]", title)


def _ja_inline_form(A, a, b, lab):
    if lab.kind != "annex" or lab.step != "form":
        return False
    # A replacement in an amending article does not end its supplement.
    return (re.search(r"削除|省略", A[a:b].decode("utf-8", "ignore")) and
            re.search(r"様式[^。\n]{0,30}を次のように改める。$",
                      A[max(0, a - 240):a].decode("utf-8", "ignore").rstrip()))


def _ja_instructions(A, end, root, child):
    """An amending rule can give operative directions before quoting a replacement article."""
    if 'を次のように改正する。'.encode() not in A[:end]:
        return False
    target = re.compile(rf'^第{east.NUM}条(?:の{east.NUM})*(?:の?見出し|を(?:削|第|次)|中|[（(]|第{east.NUM}項)')
    cuts = []
    for pos, line in east._parts(A, 0, end):
        t = line.strip()
        if not cuts:
            if t.endswith('を次のように改正する。'):
                cuts.append(pos)
        elif target.match(t):
            cuts.append(pos)
    if len(cuts) < 2:
        return False
    if cuts[0] and not _blank(A, 0, cuts[0]):
        child('heading', root, 0, cuts[0], label_source='counted', ext={'reading': 'title_block'})
    for a, b in zip(cuts, cuts[1:] + [end]):
        child('paragraph', root, a, b, label_source='counted', ext={'reading': 'amending_instruction'})
    return True


def _ja_front(A, end, root, child):
    """Preserve the printed index separately from both title and body.

    Its entries point at articles and divisions; they do not introduce
    another address for them. Retain literal text, including ranges.
    """
    ls = _lines(A[:end])
    toc = _ja_toc(A, ls)
    if not toc:
        return False
    start = next(a for a, b in ls if ''.join(_text(A, a, b).strip().lstrip('#').split()) == TOC_JA)
    if not _blank(A, 0, start):
        child('heading', root, 0, start, label_source='counted', ext={'reading': 'title_block'})
    last = max(toc)
    stop = next(b for a, b in ls if a == last)
    host = child('division', root, start, stop, label_source='counted', ext={'reading': 'contents'})
    child('heading', host, start, min(toc), label_source='counted', ext={'reading': 'contents_heading'})
    for a, b in ls:
        if a in toc:
            child('paragraph', host, a, b, label_source='counted', ext={'reading': 'contents_entry'})
    if not _blank(A, stop, end):
        child('paragraph', root, stop, end, label_source='counted', ext={'reading': 'preliminary_text'})
    return True


_PAGE_NUMBER = re.compile(rb'\f[ \t]*[0-9]{1,3}[ \t\r]*(?=\n|$)')
_GE_LETTER = re.compile(r'([ა-ჰ](?:\.[ა-ჰ]\.?)?\))(?=\s*\S)')


def _ge_levels(A, a, end, cuts):
    """Numbered paragraphs, lettered lists and dotted subletters in the same article."""
    letters = []
    for pos, line in east._parts(A, a, end):
        if num := re.match(r'##+\s+(\d{1,3}\))\s+\S', line.lstrip()):
            cuts.append((pos, 0, num[1], num[1][:-1]))
        elif m := _GE_LETTER.match(line.lstrip().lstrip('#').lstrip()):
            raw = m[1]
            letters.append((pos, 2 if '.' in raw else 1, raw, raw.rstrip(').')))
    if len(letters) < 2 and not cuts:
        return cuts
    return sorted(cuts + letters)


_GE_ART = re.compile(r'(?P<open>„|,,|«)?(?P<raw>მუხლი\s*(?P<num>\d+(?:\u200b\d+)?))(?=\s*\.|$)')


def _ge_bridge(A, ls, marks):
    """A joined designation in a markdown gap, bracketed by host ordinals."""
    prev, extra, i = None, [], 0
    for a, b in ls:
        while i < len(marks) and marks[i][0] <= a:
            prev = marks[i][2]
            i += 1
        if i == len(marks) or (i and marks[i-1][0] == a):
            continue
        line = _text(A, a, b).strip().lstrip('#').strip()
        if marks[i][2].kind == 'provision' and (ch := re.fullmatch(
                r'(თავი\s+([IVXL]+\d*))(?:\.\s+.+)?', line)):
            extra.append((a, b, labels.Label('division', 'chp', ch[2], ch[1])))
            continue
        if not prev or prev.kind != 'provision':
            continue
        if line.startswith('მუხლი') and (m := _GE_ART.match(line)) and len(m['num']) <= 9 and m['num'].isdecimal():
            n, after = int(m['num']), marks[i][2]
            if prev.label == str(n - 1) and after.kind == 'provision' and after.label == str(n + 1):
                extra.append((a, b, labels.Label('provision', 'art', str(n), m['raw'])))
    return sorted(marks + extra, key=lambda m: m[0])


_AM_FORM = re.compile(r'«?Ձև\s*(?:N|№)?\s*\d+(?:[.․]\d+)*')
_AM_STANDALONE = re.compile(r'«?(?:(?:[IVX]+|\d+)[.․]\s*)?(?:ՑԱՆԿ|ԿԱՆՈՆԱԿԱՐԳ|ՀԱՅՏ)')


def _replacement_lines(gid, data):
    """Titles printed inside replacements, not additional articles of the host."""
    last, group = '', None
    for a, b in _lines(data):
        if group and _PAGE_NUMBER.fullmatch(data, a, b):
            continue
        t = _text(data, a, b).strip().lstrip('#').strip()
        if not t:
            continue
        if gid == 'ka-Geor/1':
            m = _GE_ART.match(t)
            if re.fullmatch(r'ნაწილი\s+[IVX]+', t):
                yield a, b, t, t.split()[-1]
            if m and (m['open'] or last.endswith('რედაქციით:')):
                yield a, b, m['raw'], m['num'].replace('\u200b', '_')
        else:
            caps = t.isupper() and len(re.findall('[Ա-Ֆ]', t)) >= 4
            compact = ''.join(t.split())
            # A form caption can start after the form number, a table label
            # or an isolated opening mark. Grid cells and codes are also
            # uppercase, so require lexical or layout evidence.
            form = (compact in ('ԴԻՄՈՒՄ', 'ՁԵՎ', 'ՀԱՇՎԱՌՄԱՆՑՈՒՑԱԿ', 'ՎԻՐԱՀԱՏԱՐԱՆ') or
                    re.fullmatch(r'«Աղյուսակ\s+\d+', t) or
                    re.fullmatch(r'[Ա-Ֆ ]+ԿԱԲԻՆԵՏ \(կետ .+\)', t) or
                    (caps and not re.search(r'\d', t) and
                     (t.endswith(('ԿԱԲԻՆԵՏ', 'ՍԵՆՅԱԿ', 'ՀԱԳԵՑՎԱԾՈՒԹՅՈՒՆ', 'ՄԱՏՅԱՆ', 'ՔԱՐՏ')) or
                      t.startswith(('ԹԱՆԿԱՐԺԵՔ ', 'ՊԵՏԱԿԱՆ ՄԱՐՄԻՆՆԵՐ', 'ՀՀ ')) or
                      ('ՆՊԱՏԱԿՈՎ' in t or 'ՀՈՐԱՏԱՆՑՔԻ ՀՈՐԱՏՄԱՆ' in t) or last == '«')))
            title = (form or _AM_FORM.fullmatch(t) or _AM_STANDALONE.fullmatch(''.join(t.split())) or
                     (caps and t.startswith('«') and not re.match(r'«\d+\)', t)))
            if group and (not (caps or form) or compact in ('ՄՆԱՑՈՐԴ', 'ՄՈՒՏՔ') or t.startswith('«') and title):
                yield (*group, '', '')
                group = None
            if title or group:
                group = (group[0] if group else a, b)
        last = t
    if group:
        yield (*group, '', '')


def _replacement_headings(rows, gid, A, tid, child):
    """Split only the owner's own segment. A later numbered child or the next
    host designation is an absolute bound on both caption and quoted prose.
    """
    indexed = {n['node_key']: n for n in rows}
    size = len(rows)
    for n in rows[:size]:
        if n['kind'] not in ('paragraph', 'subparagraph', 'point', 'provision', 'annex'):
            continue
        th, start, end, role = n['segments'][0]
        data = A[start:end]
        if gid == 'ka-Geor/1' and not any(x.encode() in data for x in ('მუხლი', 'ნაწილი')):
            continue
        titles = [(start+a, start+b, raw, lab) for a, b, raw, lab in _replacement_lines(gid, data)
                  if data[:a].strip()]
        if not titles:
            continue
        first = titles[0][0]
        if n['kind'] == 'annex':
            if any(x['parent_key'] == n['node_key'] for x in rows):
                continue
            host = n
            child('heading', host, start, first, label_source='counted', ext={'reading': 'attachment_title'})
        elif n['kind'] == 'provision' or role:
            host = n
            n['segments'][0][2:] = [first, 'lead_in']
        else:
            host = indexed[n['parent_key']]
            n['segments'][0][2] = first
        for j, (a, b, raw, label) in enumerate(titles):
            info = {'reading': 'replacement_title'}
            if label:
                info.update(step='part' if raw.startswith('ნაწილი') else 'art', label=label)
            child('heading', host, a, b, ext=info, **east.printed(raw, A, a, b))
            stop = titles[j+1][0] if j+1 < len(titles) else end
            if A[b:stop].strip():
                child('paragraph', host, b, stop, ext={'reading': 'block_text'}, label_source='counted')


_DASH_PAGE = re.compile(r'(?m)^[ \t]*(—|-) *\d{1,3} *\1[ \t\r]*$'.encode())


def _folios(rows, A, tid, child, *, dash=False):
    """Keep a wrapped clause one continuous reading but remove printed page counters
    from its words. Furniture is a sibling even for headings, which cannot have children.
    Ordinals and occurrence keys are computed over the expanded sibling stream.
    """
    indexed = {n['node_key']: n for n in rows}
    parents = {n['parent_key'] for n in rows}
    size = len(rows)
    for n in rows[:size]:
        if n['node_key'] in parents or len(n['segments']) != 1:
            continue
        th, a, b, role = n['segments'][0]
        if role or (not dash and b'\f' not in A[a:b]):
            continue
        pages = list((_DASH_PAGE if dash else _PAGE_NUMBER).finditer(A, a, b))
        if not pages:
            continue
        parts = []
        for f in pages:
            if f.start() > a:
                parts.append([th, a, f.start(), None])
            a = f.end()
        if a < b:
            parts.append([th, a, b, None])
        if not parts:
            n.update(kind='furniture', label_source='counted', ext={'reading': 'folio'})
            continue
        n['segments'] = parts
        for f in pages:
            child('furniture', indexed[n['parent_key']], *f.span(), label_source='counted',
                  ext={'reading': 'folio'})


def _page_lines(rows, A, tid, child):
    """Page numbers and running heads common/page_furniture.py finds in the whole text (whole lines) leave a
    provision's or paragraph's words as _folios removes printed counters: a sibling furniture node each, the
    words around them one continuous reading. Only lines with the node's own words before and after them."""
    found = [f for f in page_furniture.spans(A) if f[2] in ("folio", "running_head")]
    if not found:
        return
    indexed = {n['node_key']: n for n in rows}
    parents = {n['parent_key'] for n in rows}
    for n in rows[:len(rows)]:
        if n['node_key'] in parents or len(n['segments']) != 1 or n['kind'] not in ('provision', 'paragraph'):
            continue
        th, a, b, role = n['segments'][0]
        if role:
            continue
        fs = [f for f in page_furniture.inside(found, a, b) if A[a:f[0]].strip() and A[f[1]:b].strip()]
        if not fs:
            continue
        parts, p = [], a
        for s0, e0, _r in fs:
            if s0 > p:
                parts.append([th, p, s0, None])
            p = e0
        if p < b:
            parts.append([th, p, b, None])
        n['segments'] = parts
        for s0, e0, r in fs:
            child('furniture', indexed[n['parent_key']], s0, e0, label_source='counted', ext={'reading': r})


def _mg_marker_lines(rows, A, tid, child):
    """A collection line "## Art. N" that opened no article (it stands above a reference, see _maghreb_articles)
    leaves the words of the node it falls in, as _page_lines does for folios: a sibling furniture node
    (reading collection_marker), the words around it one continuous reading."""
    found = []
    for a, b in _lines(A):
        if _MG_HEAD.match(_text(A, a, b)):
            found.append((a, b))
    if not found:
        return
    starts = {n['segments'][0][1] for n in rows if n['segments']}
    indexed = {n['node_key']: n for n in rows}
    parents = {n['parent_key'] for n in rows}
    for n in rows[:len(rows)]:
        if n['node_key'] in parents or len(n['segments']) != 1 or n['kind'] not in ('provision', 'paragraph', 'heading'):
            continue
        th, a, b, role = n['segments'][0]
        if role:
            continue
        fs = [(s0, e0) for s0, e0 in found if a < s0 and e0 <= b and s0 not in starts
              and A[a:s0].strip() and A[e0:b].strip()]
        if not fs:
            continue
        parts, p = [], a
        for s0, e0 in fs:
            if s0 > p:
                parts.append([th, p, s0, None])
            p = e0
        if p < b:
            parts.append([th, p, b, None])
        n['segments'] = parts
        for s0, e0 in fs:
            child('furniture', indexed[n['parent_key']], s0, e0, label_source='counted',
                  ext={'reading': 'collection_marker'})


def _reorder(rows, tid):
    indexed = {n['node_key']: n for n in rows}
    rows.sort(key=lambda n: n['segments'][0][1])  # stable: ancestors before descendants
    paths, counts = {}, {}
    for n in rows:
        old, pk = n['node_key'], n['parent_key']
        if pk is None:
            paths[old] = []
            continue
        counts[pk] = counts.get(pk, 0) + 1
        path = paths[pk] + [counts[pk]]
        paths[old] = path
        n.update(node_key=K.node_key(tid, path), parent_key=indexed[pk]['node_key'], ord=path[-1])


def _el_rows(data, items):
    """Quoted clauses and fee grids among ordinary decimal paragraphs.
    In a flattened grid the amount column can precede the first row label.
    """
    last, table, more = '', False, []
    for a, b in _lines(data):
        line = _text(data, a, b).strip()
        if not line:
            continue
        if last.endswith(':') and (m := re.match(r'«\s*(\d+\.)\s+[Α-ΩΆΈΉΊΌΎΏ]', line)):
            more.append((a, m[1]))
        if re.fullmatch(r'ΔΡΑΣΤΗΡΙΟΤΗΤΑ\s+ΠΟΣΟ\s+ΠΑΡΑΤΗΡΗΣΕΙΣ', line):
            more.append((a, None))
            table = True
        elif table and (m := re.match(r'(?:•\s*)?(\d+[α-ω]\.)\s+\S', line)):
            more.append((a, m[1]))
        elif line.startswith('##'):
            table = False
        last = line
    return sorted(items + more)


def nodes(out, tid, A, th, marks, rec, work):
    """Node rows of one tree: the instrument, a counted heading for any title block before the first
    designation, then one node per designation line up to the next one (provision or heading)."""
    qual = "print_derived" if rec.get("print_derived") else "ok"
    rows, nxt, seen = [], {}, {}

    def child(kind, parent, s0, e0, **kw):
        pk = parent["node_key"] if parent else None
        p = (parent["_p"] if parent else []) + [nxt.get(pk, 0) + 1]
        nxt[pk] = p[-1]
        n = dict(tree_id=tid, node_key=K.node_key(tid, p[1:]), parent_key=pk, ord=p[-1], ord_source="file_order",
                 kind=kind, segments=[[th, s0, e0, None]], basis="file_layout", state_printed="text",
                 quality=qual, _p=p)
        n.update(kw)
        rows.append(n)
        return n

    def trim(a, b):
        while b > a and A[b - 1:b] in (b" ", b"\n", b"\t", b"\r"):
            b -= 1
        return b

    def local_items(parent, a, end):
        if rec.get("gid") not in _LOCAL:
            return
        cuts = [(a + pos, 0, raw, _item_norm(raw)) for pos, raw in
                _items(A[a:end], armenian=rec.get("gid") == "hy-Armn/1", md_paren=rec.get("gid") in _MD_PAREN)]
        if rec.get('gid') == 'ka-Geor/1':
            cuts = _ge_levels(A, a, end, cuts)
        if parent["kind"] == "annex" and cuts:
            # A structured attachment is a container, not an owner of
            # lead-in words. Its title is a child alongside the clauses.
            first = cuts[0][0]
            child("heading", parent, a, first, label_source="counted", ext={"reading": "attachment_title"})
            east._nest(A, first, end, parent, child, cuts, block=True)
        else:
            east._nest(A, a, end, parent, child, cuts)

    def local_annex(lab, a, b, end):
        n = child("annex", root, a, end, ext={"step": lab.step, "label": lab.label},
                  **east.printed(lab.raw, A, a, b))
        local_items(n, a, end)

    root = child("instrument", None, 0, len(A), label_source="counted",
                 ext={"unit": rec["unit"], "act": str(rec["act"]), "file": rec["file"]})
    provs = carried = inner = 0
    if A.strip():
        # Annex headings alone (no designation): the act's text before the first annex is read as
        # before (numbered items or one provision), then one annex node per heading.
        only_ann = bool(marks) and all(m[2].kind in ("annex", "signature") for m in marks)
        lim = marks[0][0] if marks else len(A)
        items = (_items(A[:lim], armenian=rec.get("gid") == "hy-Armn/1", md_paren=rec.get("gid") in _MD_PAREN)
                 if not marks or only_ann or rec.get("gid") in _LOCAL else [])
        if marks and not only_ann and not any(A[a:a+64].lstrip().startswith(b"##") for a, _ in items):
            items = []
        fm = _front_end(A)
        if fm and (fm >= lim or _blank(A, fm, lim)):
            fm = 0
        if only_ann and not items and not _blank(A, 0, lim):
            if fm:
                # the collection's front matter (title, URL, dates) is not the act's words
                child("heading", root, 0, trim(0, fm), label_source="counted", ext={"reading": "front_matter"})
            child("provision", root, fm, trim(fm, lim), label_source="counted", ext={"reading": "whole_file"})
            provs = 1
        if only_ann and not items:
            pass
        elif not marks and not items and _title_only(A):
            child("heading", root, 0, trim(0, len(A)), label_source="counted", ext={"reading": "title_only"})
        elif items:
            if rec.get('gid') == 'el-Grek/1':
                items = _el_rows(A[:lim], items)
            # No designations, but numbered items: a title block, then one paragraph per item.
            if not _blank(A, 0, items[0][0]):
                child("heading", root, 0, trim(0, items[0][0]), label_source="counted", ext={"reading": "title_block"})
            for k, (s0, raw) in enumerate(items):
                e0 = items[k + 1][0] if k + 1 < len(items) else lim
                if raw is None:
                    stop = trim(s0, e0)
                    br = A.find(b'\n', s0, stop)
                    child('heading', root, s0, br if br > s0 else stop, label_source='counted',
                          ext={'reading': 'column_titles'})
                    if br > s0 and A[br:stop].strip():
                        child('paragraph', root, br, stop, label_source='counted', ext={'reading': 'amount'})
                    continue
                lab = _item_norm(raw)
                kw = dict(label_source="counted")
                if raw.encode("utf-8") in A[s0:e0]:
                    kw = dict(label_source="text", label_raw=raw)
                child("paragraph", root, s0, trim(s0, e0), ext={"reading": "numbered_item", "label": lab}, **kw)
        elif not marks:
            if fm:
                child("heading", root, 0, trim(0, fm), label_source="counted", ext={"reading": "front_matter"})
            child("provision", root, fm, len(A), label_source="counted", ext={"reading": "whole_file"})
            provs = 1
        if only_ann:
            for i, (a, b, lab) in enumerate(marks):
                end = marks[i + 1][0] if i + 1 < len(marks) else len(A)
                if lab.kind == "signature":
                    child("signature", root, a, trim(a, end), label_source="counted")
                    continue
                local_annex(lab, a, b, trim(a, end))
        elif marks:
            if not items and not _blank(A, 0, marks[0][0]) and not (
                    rec.get('gid') == JA and (
                        (TOC_JA[0].encode() in A[:marks[0][0]] and _ja_front(A, marks[0][0], root, child))
                        or _ja_instructions(A, marks[0][0], root, child))):
                child("heading", root, 0, marks[0][0], label_source="counted", ext={"reading": "title_block"})
            inline = ({a for a, b, lab in marks if _ja_inline_form(A, a, b, lab)}
                      if rec.get("gid") == JA else set())
            cends = [m[0] for m in marks if (m[0] not in inline and m[2].kind in ("carried", "annex")) or
                     (m[2].step == "suppl" and rec.get("gid") == JA)] + [len(A)]
            host, blk, bend, ci = root, "", len(A), 0
            scope, bare = "", 0
            for i, (a, b, lab) in enumerate(marks):
                end = marks[i + 1][0] if i + 1 < len(marks) else len(A)
                if lab.kind == "signature":
                    parent = host if rec.get("gid") == east.HANS else root
                    child("signature", parent, a, trim(a, end), label_source="counted")
                    continue
                ext = {"step": lab.step, "label": lab.label}
                if lab.kind == "annex":
                    if a in inline:
                        child("annex", host, a, end, ext=ext, **east.printed(lab.raw, A, a, b))
                        continue
                    ci += 1
                    host, blk, scope = root, "", ""
                    if ((rec.get("gid") == east.HANS and lab.raw.startswith("附件")) or
                            (rec.get("gid") == JA and _ja_exhibit(A, marks, i))):
                        host = child("annex", root, a, cends[ci], ext=ext, **east.printed(lab.raw, A, a, b))
                        if end < cends[ci]:
                            child("heading", host, a, end, label_source="counted", ext={"reading": "attachment_title"})
                        scope = str(lab.step) + ":" + (str(lab.label) or "#" + str(ci)) + "/"
                    else:
                        local_annex(lab, a, b, end)
                    continue
                if lab.kind == "carried":
                    # The block runs to the next supplementary heading or the end of the file.
                    ci += 1
                    bend = cends[ci]
                    raw = (lab.raw or "").strip()
                    kw = dict(label_source="counted")
                    if raw and raw.encode("utf-8") in A[a:bend]:
                        kw = dict(label_source="text", label_raw=raw)
                    ext["origin"] = "supplementary_of_amending_act"
                    host = child("carried", root, a, bend, ext=ext, **kw)
                    blk = str(lab.step) + ":" + (str(lab.label) if lab.label else "#" + str(ci)) + "/"
                    carried += 1
                    hend = end if _blank(A, b, end) else b
                    child("heading", host, a, trim(a, hend) if hend > b else b, label_source="counted",
                          ext={"reading": "supplementary_heading"})
                    if hend == b and not _blank(A, b, end):
                        if rec.get("gid") == east.KO:
                            east.article_levels(east.KO, A, b, end, host, child, block=True)
                        else:
                            child("paragraph", host, b, end, label_source="counted", ext={"reading": "block_text"})
                    continue
                if lab.kind == "provision":
                    kw = dict(label_source="counted", ext=ext)
                    raw = (lab.raw or "").strip()
                    if raw and raw.encode("utf-8") in A[a:end]:
                        kw = dict(label_source="text", label_raw=raw, ext=ext)
                    n = child("provision", host, a, end, **kw)
                    if rec.get("gid") in _LOCAL:
                        local_items(n, a, end)
                    else:
                        east.article_levels(rec.get("gid"), A, a, end, n, child)
                    lk = (blk or scope) + str(lab.step) + ":" + str(lab.label)
                    base = sha((work + "|" + lk).encode())[:20] if (blk or scope) else \
                        sha((work + "|" + str(lab.step) + "|" + str(lab.label)).encode())[:20]
                    ext["label_key"] = lk
                    # The parser never mints a provision key: the resolver does (KEYS_PIN.md).
                    ext["provision_candidate"] = {"work": work, "path": lk, "digest": base}
                    ext["identity_status"] = "pending"
                    first = seen.setdefault(base, n)
                    if first is not n:
                        for x in (first, n):
                            x["ext"]["identity_pending"] = "address_collision"
                    provs += 1
                    inner += 1 if blk else 0
                elif lab.step == "instruction":
                    east.amending_text(A, a, end, host, child)
                elif lab.step in ("item", "item_title"):
                    ext["step"] = "item"
                    n = child("paragraph", host, a, end, ext=ext, **east.printed(lab.raw, A, a, b))
                    if lab.step == "item_title":
                        h = A.index(b"\n", a, b) + 1
                        child("heading", n, h, b, ext={"reading": "item_title"}, label_source="counted")
                        n["segments"][0][2:] = [h, "lead_in"]
                        if not _blank(A, b, end):
                            body = child("subparagraph", n, b, end, label_source="counted", ext={"reading": "block_text"})
                            east.children(A, b, end, body, child)
                    else:
                        east.children(A, a, end, n, child)
                elif lab.step in ("commencement", "notice_body"):
                    child("paragraph", host, a, end, label_source="counted", ext={"reading": lab.step})
                elif lab.kind == "paragraph":
                    # an article designation inside a file held for one other article: carried text
                    ext["reading"] = "carried_text"
                    child("paragraph", host, a, end, label_source="counted", ext=ext)
                elif lab.kind == "division" and lab.step == "suppl" and rec.get("gid", JA) == JA:
                    # Japanese supplementary articles restart the numbering but still
                    # contribute to the article count. Scope the candidate, not the count.
                    bare += int(not lab.label)
                    scope = "suppl:" + (lab.label or "#" + str(bare)) + "/"
                    if rec.get("gid") == JA:
                        ci += 1
                        host = child("division", root, a, cends[ci], ext=dict(ext), **east.printed(lab.raw, A, a, b))
                    child("heading", host, a, trim(a, b), ext=ext, **east.printed(lab.raw, A, a, b))
                    for s0, e0, item in _ja_supp_paras(A, b, end):
                        raw, label = item or (None, None)
                        info = {"reading": "supplementary_text"}
                        if raw:
                            info["label"] = label
                        n = child("paragraph", host, s0, e0, ext=info, **east.printed(raw, A, s0, e0))
                        east.article_levels(JA, A, s0, e0, n, child, supplement=True)
                elif lab.kind == "heading" and lab.step == "marker":
                    # the collection's own line above a Maghreb article (see _maghreb_articles)
                    child("heading", host, a, trim(a, end), label_source="counted",
                          ext={"reading": "collection_marker"})
                else:
                    kw = (east.printed(lab.raw, A, a, b) if rec.get("gid") in east.GIDS or
                          rec.get('gid') == 'ka-Geor/1' else dict(label_source="counted"))
                    # A division title and a sequence of clauses are peers in
                    # the local records. Never treat the whole list as a title.
                    sub = _items(A[a:end], armenian=rec.get("gid") == "hy-Armn/1", md_paren=rec.get("gid") in _MD_PAREN) if rec.get("gid") in _LOCAL else []
                    child("heading", host, a, a + sub[0][0] if sub else end, ext=ext, **kw)
                    for j, (pos, raw) in enumerate(sub):
                        e = a + sub[j + 1][0] if j + 1 < len(sub) else end
                        child("paragraph", host, a + pos, e,
                              ext={"reading": "numbered_item", "label": _item_norm(raw)},
                              **east.printed(raw, A, a + pos, e))
    size = len(rows)
    if rec.get('gid') in {'ka-Geor/1', 'hy-Armn/1'}:
        _replacement_headings(rows, rec['gid'], A, tid, child)
    if rec.get('gid') in {'hy-Armn/1', 'uk-Cyrl/1'} and b'\f' in A:
        _folios(rows, A, tid, child)
    elif rec.get('gid') == east.HANS and ('—'.encode() in A or b'\n-' in A):
        _folios(rows, A, tid, child, dash=True)
    _page_lines(rows, A, tid, child)
    if rec.get("gid", "").startswith("ar-") and _maghreb(rec.get("unit")):
        _mg_marker_lines(rows, A, tid, child)
    if len(rows) != size:
        _reorder(rows, tid)
    for n in rows:
        del n["_p"]
    out.setdefault("node", []).extend(rows)
    for t in out["tree"]:
        if t["tree_id"] == tid:
            t["root_key"] = root["node_key"]
    return dict(nodes=len(rows), provisions=provs - inner, provisions_all=provs, carried=carried)


def finish(b):
    ix = checks.Index(b)
    for n in ix.nodes:
        n["content_key"] = K.content_key(ix.own_words(n))

    def sk(n):
        parts = [(c["kind"], sk(c)) for c in ix.children.get(n["node_key"], [])]
        n["subtree_key"] = K.subtree_key(n["content_key"], n["kind"], parts, not_read=ids_bind.unread(n))
        return n["subtree_key"]
    for t in b.rows("tree"):
        sk(ix.by_key[t["root_key"]])
    return b


def _ids(root):
    return idkeys.load(root)


def bind_keys(b, ids):
    return ids_bind.bind(b.tables, b.blobs.__getitem__, ids, ids.registry.Registry(), "scripts-b1", spec_digests())


def git_head(path):
    return subprocess.run(["git", "-C", path, "rev-parse", "HEAD"], capture_output=True,
                          check=True, text=True).stdout.strip()


def git_dirty(path):
    """True when tracked files differ from HEAD (untracked files are ignored)."""
    return bool(subprocess.run(["git", "-C", path, "status", "--porcelain", "--untracked-files=no"],
                               capture_output=True, check=True, text=True).stdout.strip())


def source_map(sample, stats, held=()):
    """One row per sampled id: id, unit, shard (store key), tree_id (null when held), path, source hash and,
    where the index states it without carried blocks, stated_provisions (count_kind provision)."""
    rows = []
    for (p, rec, data), s in zip(sample, stats):
        r = dict(id=p, tree_id=s["tree_id"], shard=SHARD, path=os.path.join(rec["root"], rec["file"]), unit=rec["unit"],
                 file=rec["file"], source_sha256=sha(data), route="emit")
        if s.get("stated", 0) > 0 and not s.get("carried") and not s.get("stated_whole_block"):
            r.update(stated_provisions=s["stated"], count_kind="provision")
        rows.append(r)
    for h in held:
        rows.append(dict(id=h["id"], tree_id=None, shard=None, path=h["path"], unit=h["id"].split("\t", 1)[0],
                         file=h["id"].split("\t", 1)[1], source_sha256=h.get("source_sha256"), route="held", reason=h["reason"]))
    rows.sort(key=lambda r: r["id"])
    return rows


def index_basis(stats):
    """Index counts per tree, apart from the printed provisions."""
    return [dict(id=s["id"], tree_id=s["tree_id"], index_articles=s["stated"],
                 index_carried=s.get("stated_carried", 0), basis=STATED_BASIS) for s in stats]


def _w(path, data):
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data if isinstance(data, bytes) else data.encode("utf-8"))
    os.replace(tmp, path)


def iso(t):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t))


def draw(paths, umap, tax, n=N, seed=SEED):
    """random.Random(seed).sample(paths, n) (all when fewer); each drawn id is built or held.
    Returns ([(id, rec, data)] in id order, held rows [{id, reason}])."""
    drawn = random.Random(seed).sample(paths, n) if len(paths) > n else list(paths)
    keep, held = [], []
    for p in drawn:
        u, f = p.split("\t", 1)
        gid, root, idx, urec = umap[u]
        fp = os.path.join(root, f)
        try:
            data = open(fp, "rb").read()
        except OSError:
            held.append({"id": p, "path": fp, "reason": "not held"}); continue
        if sha(data) in tax:
            held.append({"id": p, "path": fp, "reason": "tax profile (the tax effort's trees)", "source_sha256": sha(data)}); continue
        try:
            data.decode("utf-8")
        except UnicodeDecodeError:
            held.append({"id": p, "path": fp, "reason": "not utf-8", "source_sha256": sha(data)}); continue
        m = unit_meta(idx, urec)
        rec = dict(unit=u, file=f, gid=gid, root=root, idx=idx, commit=m["commit"], licence=m["licence"],
                   print_derived=m["print_derived"], retrieved_at=iso(os.path.getmtime(fp)))
        keep.append((p, rec, data))
    keep.sort(key=lambda x: x[0])
    held.sort(key=lambda x: x["id"])
    return keep, held, drawn


def build(sample, commit=None):
    """Bundle of the sampled trees, stated counts and index rows (deterministic).
    commit is the frozen git head written into manifest.commit."""
    byu = {}
    for p, rec, _ in sample:
        byu.setdefault(rec["unit"], set()).add(rec["file"])
    ir = {}
    for p, rec, _ in sample:
        if rec["unit"] not in ir:
            ir[rec["unit"]] = index_rows(rec["idx"], byu[rec["unit"]])
    out, stats, acts = {}, [], {}
    for p, rec, data in sample:
        act, arts, sup = ir[rec["unit"]].get(rec["file"], (None, 0, 0))
        rec = dict(rec, act=act if act is not None else rec["file"])
        tid, A, th, work = build_tree(out, rec, data)
        s = nodes(out, tid, A, th, read_marks(rec["gid"], A, rec["unit"], rec["file"]), rec, work)
        s.update(id=p, tree_id=tid, stated=arts, unit=rec["unit"], grammar=rec["gid"])
        if sup or s["carried"]:
            s["stated_carried"] = sup
        if whole_block(data, arts, sup, s["carried"]):
            # the file is itself the one supplementary block the index counts (a buchik-* file):
            # there is no carried subtree inside it, so no carried count is stated for the tree
            s["stated_whole_block"] = True
            sup = 0
        stats.append(s)
        if sup > 0:
            out.setdefault("stated_count", []).append(
                dict(tree_id=tid, kind="carried", count=sup, basis=STATED_CARRIED))
        # C03 counts every provision node of the tree, the carried ones too; the index counts only
        # the host's articles, so with carried blocks the article count is compared in stats only.
        if arts > 0 and not s["carried"]:
            out.setdefault("stated_count", []).append(
                dict(tree_id=tid, kind="provision", count=arts, basis=STATED_BASIS))
        a = acts.setdefault(work, dict(act=rec["unit"] + "/" + str(rec["act"]), instrument_id=work,
                                       provisions=0, explanation="sampled files of the act only"))
        a["provisions"] += arts
    out["index_act"] = [acts[k] for k in sorted(acts)]
    blobs = out.pop("_blobs", {})
    out.pop("_texts", None)
    b = Bundle(manifest={"commit": commit, "key_spec": KEY_SPEC, "releasable": False, "run": "b1-scripts", "parser": PARSER,
                         "inventory": sorted(r["source_sha256"] for r in out.get("source", []))},
               tables=out, blobs=blobs)
    return finish(b), stats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--ids", default=idkeys.ROOT_DIR)
    ap.add_argument("--n", type=int, default=N)
    a = ap.parse_args()
    t0 = time.time()
    head = git_head(ROOT)
    dirty = git_dirty(ROOT)
    os.makedirs(a.out, exist_ok=True)
    claims, claim_shas = claimed()
    us, cgaps = drop_claimed(units(), claims)
    umap = {u: (gid, root, idx, rec) for u, gid, root, idx, rec in us}
    paths, gaps = eligible(us)
    gaps = cgaps + gaps
    sample, skipped, drawn = draw(paths, umap, tax_shas(), n=a.n)
    b, stats = build(sample, head)
    trees = os.path.join(a.out, *SHARD.split("/"))
    b.save(trees)
    # second build from the same sample, persisted to its own store and reloaded
    rerun = os.path.join(a.out, "rerun", *SHARD.split("/"))
    build(sample, head)[0].save(rerun)
    b2 = Bundle.load(rerun)
    from glcv import accept
    L = Bundle.load(trees)
    res = checks.run_all(L)
    res = res[0] if isinstance(res, tuple) else res
    self_check = {r["check"]: [r["num"], r["den"], bool(r["ok"])] for r in res}
    bad = {r["check"]: [str(x)[:160] for x in (r["examples"] or [])[:3]] for r in res if not r["ok"]}
    ids = _ids(a.ids)
    k1, k2 = bind_keys(L, ids), bind_keys(b2, ids)
    kk = {"trees": len(k1.tree), "nodes": len(k1.node), "errors": k1.errors, "counts": k1.counts,
          "rerun_tree_keys_equal": k1.tree == k2.tree, "rerun_node_keys_equal": k1.node == k2.node,
          "rerun_bundle_digest_equal": b2.digest() == L.digest()}
    _w(os.path.join(a.out, "keys.jsonl"), "".join(json.dumps({"node_key": nk, **v}, sort_keys=True) + "\n"
                                                  for nk, v in sorted(k1.node.items())))
    pl = accept.planted_row(L, None, scope="live")
    det = accept.determinism(L, b2)
    elig = "".join(p + "\n" for p in paths).encode("utf-8")
    _w(os.path.join(a.out, "eligible.txt.gz"), gzip.compress(elig, mtime=0))
    sp = sorted(drawn)
    smap = source_map(sample, stats, skipped)
    assert sorted(r["id"] for r in smap) == sp
    _w(os.path.join(a.out, "sources.jsonl"), "".join(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n" for r in smap))
    _w(os.path.join(a.out, "index_basis.jsonl"), "".join(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n"
        for r in index_basis(stats)))
    held = gaps + skipped
    _w(os.path.join(a.out, "held.json"), json.dumps({"held": skipped, "unit_gaps": gaps}, indent=1, ensure_ascii=False))
    _w(os.path.join(a.out, "stats.jsonl"), "".join(json.dumps(s, sort_keys=True, ensure_ascii=False) + "\n" for s in stats))
    st = [s for s in stats if s["stated"] > 0]
    eq = [s for s in st if s["provisions"] == s["stated"]]
    exc = [{"id": s["id"], "stated": s["stated"], "tree": s["provisions"], "grammar": s["grammar"]}
           for s in st if s["provisions"] != s["stated"]]
    sc = {"trees": len(stats), "stated": len(st), "equal": len(eq), "ratio": round(len(eq) / max(1, len(st)), 5),
          "basis": STATED_BASIS, "exceptions": exc}
    _w(os.path.join(a.out, "stated_counts.json"), json.dumps(sc, indent=1, ensure_ascii=False))
    by = {}
    for s in stats:
        by.setdefault(s["grammar"], [0, 0])[0] += 1
        by[s["grammar"]][1] += s["provisions"]
    bundle = {
        "job": "glc-f-scripts", "board_item": "glc-f-scripts", "branch": "glc-f-scripts", "stage": "B1",
        "commit": head, "worktree_clean": not dirty, "harness": HARNESS, "builder_harness": BUILDER_HARNESS,
        "identity": IDS["glc-core-id"], "identity_block": IDS, "parser": PARSER,
        "seed": SEED, "eligible": paths, "sample": sp, "store": [SHARD], "rerun_store": "rerun", "source_map": "sources.jsonl",
        "eligible_sha256": list_hash(paths), "eligible_file": "eligible.txt.gz",
        "eligible_method": "distinct files of index provisions.parquet of every coverage.matrix unit with a grammar; "
                           "sealed excluded; units claimed by another job excluded; id = unit TAB file; sorted",
        "eligible_claims": claim_shas, "claimed_units": len(cgaps), "unit_gaps": len(gaps),
        "sample_method": "random.Random(seed).sample(eligible, %d); listed sorted; checked equal to the source-map ids" % a.n,
        "held": skipped, "held_note": "a drawn id that is not held, is a tax act (the tax effort's trees) or is not UTF-8 "
                                     "gets no tree; its source-map row carries tree_id null and the reason",
        "routes": {"emit": len(sample), "held": len(skipped)},
        "source_map_note": "one row per sampled id: id, unit, route, shard (store key), tree_id (null when held), "
                           "source_sha256, path (absolute held file), stated_provisions and count_kind where the index "
                           "states the article count of a file with no carried supplementary blocks",
        "rerun_note": "rerun/sample/s00 is a second build of the same inputs at the same commit on the same host",
        "index_basis": {"path": "index_basis.jsonl", "basis": STATED_BASIS},
        "rerun": {"digest": b2.digest(), "manifest_commit": b2.manifest.get("commit")},
        "trees": {"digest": L.digest(), "manifest_commit": L.manifest.get("commit"),
                  "rows": {t: len(r) for t, r in sorted(L.tables.items())}, "stats": "stats.jsonl", "by_grammar": by},
        "keys": {"path": "keys.jsonl", **kk},
        "counts": {k: sc[k] for k in ("trees", "stated", "equal", "ratio", "basis")},
        "counts_exceptions": len(exc), "counts_detail": "stated_counts.json",
        "planted": {k: pl.get(k) for k in ("status", "value", "den", "measured_on", "not_rejected", "inapplicable")
                    if k in pl} if isinstance(pl, dict) else str(pl),
        "determinism": {k: det.get(k) for k in ("status", "value", "den", "identical_digest")} if isinstance(det, dict) else str(det),
        "self_check": self_check, "self_check_bad": bad,
        "replay": "cd <clone at commit> && nice -n 10 /data/lint/venv/bin/python -m "
                  "compiler.frontends.scripts.b1 --n %d --out <dir>" % a.n,
        "seconds": round(time.time() - t0, 1), "built": iso(time.time()),
        "note": "self_check is the builder's own computation, not a verdict",
    }
    _w(os.path.join(a.out, "bundle.json"), json.dumps(bundle, indent=1, ensure_ascii=False, default=str))
    print(json.dumps({k: bundle[k] for k in ("commit", "routes", "keys", "counts", "planted", "determinism", "self_check_bad")},
                     default=str)[:3500])


if __name__ == "__main__":
    main()
