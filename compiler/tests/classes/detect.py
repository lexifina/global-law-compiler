"""Defect-class detectors over built trees (PROTOCOL v3 item 4; CLS1, 18 Dec 2026).

Every defect class that readers logged (ast-wave2/classes/<family>/<class-id>.json) gets one detector here.
A detector reads one built tree (store rows + text) and returns the places where the class shows.
Run over a whole family's built store it gives the class count per country; a fix is confirmed when the
count reaches zero family-wide.  Detectors are measured, not assumed: each class record states the
precision read on a sample of hits and the recall on the instances the readers logged.

    python -m compiler.tests.classes.detect STORE_ROOT [STORE_ROOT ...] --family F [--classes ID,ID]
        [--countries xx,yy] [--procs N] --out OUT.json [--hits HITS.jsonl] [--sample K] [--seed S]

STORE_ROOT is a shard dir or any dir above shard dirs (each holds tables/node.jsonl and blobs/).
OUT.json: per class, per country: trees scanned, documents hit, instances; plus a seeded sample of hits
for precision reading.  HITS.jsonl: every hit (class, country, doc, tree_id, node_key, offset, excerpt).

Library: detect_tree(family, rows, blob, doc=None) -> [(class_id, offset, node_key, excerpt)], used by
the regression fixtures (compiler/tests/classes/test_*.py) on trees built from a minimal source excerpt.
"""
from __future__ import annotations

import collections
import gzip
import io
import json
import os
import random
import re
import sys
import tarfile

END = tuple(".:;!?)]\"'»”’…")
END_AR = END + ("؛", "؟", "،", ".")
BODY = {"paragraph", "note"}
PROV = {"provision"}
ROMAN = r"(?:(?=[IVX])X{0,3}(?:IX|IV|V?I{0,3}))"


# ---------------------------------------------------------------- tree model
class Node:
    __slots__ = ("key", "parent", "kind", "label", "sha", "s", "e", "ord", "kids", "row")

    def __init__(self, r):
        seg = r["segments"][0]
        self.sha = seg[0]
        self.key, self.parent, self.kind = r["node_key"], r.get("parent_key"), r.get("kind", "")
        self.label = (r.get("label_raw") or "").strip()
        self.s, self.e, self.ord, self.kids, self.row = seg[1], seg[2], r.get("ord", 0), [], r


class Tree:
    """One built tree: nodes in document order, own text of each node (its span minus its children's)."""

    def __init__(self, rows, data, doc: str = "", unit: str = ""):
        """data: bytes of the root's text, or blob(sha) -> bytes for trees over several member files."""
        self.tid = rows[0].get("tree_id", "")
        by = {r["node_key"]: Node(r) for r in rows if r.get("segments")}
        self.root = None
        for n in by.values():
            p = by.get(n.parent) if n.parent else None
            if p is None:
                if self.root is None or n.parent is None:
                    self.root = n
            else:
                p.kids.append(n)
        for n in by.values():
            n.kids.sort(key=lambda c: (c.s, c.ord))
        self._blob = data if callable(data) else None
        self._bytes = {}
        self.data = self.bytes_of(self.root.sha) if self._blob else data
        if not self._blob:
            self._bytes[self.root.sha] = data
        ext = (self.root.row.get("ext") or {}) if self.root else {}
        self.unit = unit or ext.get("unit") or ""
        self.doc = doc or ((self.unit + "/" + ext["act"]) if ext.get("act") else (ext.get("file") or self.tid))
        self.cc = country(self.unit or self.doc)
        self.seq = []
        self._walk(self.root)
        self.idx = {n.key: i for i, n in enumerate(self.seq)}
        self._own = {}

    def _walk(self, n):
        if n is None:
            return
        stack = [n]
        while stack:
            x = stack.pop()
            self.seq.append(x)
            stack.extend(reversed(x.kids))

    def bytes_of(self, sha):
        b = self._bytes.get(sha)
        if b is None:
            b = (self._blob(sha) if self._blob else None) or b""
            self._bytes[sha] = b
        return b

    def spans(self, n):
        out, cur = [], n.s
        for c in n.kids:
            if c.sha != n.sha:
                continue
            if c.s > cur:
                out.append((cur, c.s))
            cur = max(cur, c.e)
        if n.e > cur:
            out.append((cur, n.e))
        return out

    def text(self, n) -> str:
        return self.bytes_of(n.sha)[n.s:n.e].decode("utf-8", "replace")

    def own(self, n) -> str:
        t = self._own.get(n.key)
        if t is None:
            d = self.bytes_of(n.sha)
            t = "".join(d[a:b].decode("utf-8", "replace") for a, b in self.spans(n)).strip()
            self._own[n.key] = t
        return t

    def lines(self, n):
        """Own-text lines of n as (byte offset, stripped line), skipping blank lines."""
        out = []
        d = self.bytes_of(n.sha)
        for a, b in self.spans(n):
            pos = a
            for raw in d[a:b].split(b"\n"):
                s = raw.decode("utf-8", "replace").strip()
                if s:
                    out.append((pos + (len(raw) - len(raw.lstrip())), s))
                pos += len(raw) + 1
        return out

    def body_seq(self, kinds=BODY, skip=None):
        """Leaf-most body nodes in document order (kinds), skipping nodes for which skip(node, own) is true."""
        out = []
        for n in self.seq[1:]:
            if n.kind in kinds:
                t = self.own(n)
                if t and not (skip and skip(n, t)):
                    out.append((n, t))
        return out

    def excerpt(self, off, before=60, after=100, sha=None):
        d = self.bytes_of(sha) if sha else self.data
        a, b = max(0, off - before), min(len(d), off + after)
        return d[a:b].decode("utf-8", "replace").replace("\n", " | ")


def country(s: str) -> str:
    s = re.sub(r"^[a-z0-9]:", "", s or "")
    m = re.match(r"([a-z]{2})(?:[-_/]|$)", s)
    return m.group(1) if m else "??"


# ---------------------------------------------------------------- shared detector shapes
def _starts_lower(t):
    for ch in t:
        if ch.isalpha():
            return ch.islower()
        if not (ch in "\"'«“„(" or ch.isspace()):
            return False
    return False


def split_lower(tree, kinds=BODY, end=END, skip=None, folio=None, same_parent=False, sections=None):
    """A body node ending without end punctuation whose next body node starts in lower case (a sentence cut in two).
    sections: only nodes inside one of these container kinds (e.g. the decision's body sections, not header/party)."""
    seq = tree.body_seq(kinds)
    if sections:
        by = {n.key: n for n in tree.seq}

        def inside(n):
            p = by.get(n.parent)
            while p is not None:
                if p.kind in sections:
                    return True
                p = by.get(p.parent)
            return False
        seq = [x for x in seq if inside(x[0])]
    hits = []
    for i, (n, t) in enumerate(seq[:-1]):
        if skip and skip(n, t):
            continue
        if t.endswith(end):
            continue
        j = i + 1
        while folio and j < len(seq) and folio(seq[j][1]):
            j += 1
        if j >= len(seq):
            continue
        m, u = seq[j]
        if same_parent and m.parent != n.parent:
            continue
        if _starts_lower(u):
            hits.append((m.s, m.key, t[-40:] + " || " + u[:60]))
    return hits


def series_lines(tree, n, pat, first_line=False):
    """Own-text lines of n opening with a designation matched by pat (group 1 = number); skips the first line unless first_line."""
    out = []
    for k, (off, s) in enumerate(tree.lines(n)):
        if k == 0 and not first_line:
            continue
        m = pat.match(s)
        if m:
            out.append((off, m.group(1), s))
    return out


PT_PLAIN = re.compile(r"^(?:#{1,6}\s*|\*\*|<p[^>]*>\s*|<b>\s*)?(\d{1,3})\s?[.)]\s*(?:\*\*)?\s*\S")


def _num(x):
    try:
        return int(x)
    except ValueError:
        return roman(x)


def roman(x):
    v = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}
    x = x.upper().strip(".")
    if not x or any(c not in v for c in x):
        return -1
    tot = 0
    for i, c in enumerate(x):
        tot += -v[c] if i + 1 < len(x) and v[x[i + 1]] > v[c] else v[c]
    return tot


def whole_act(tree, pat=PT_PLAIN, kinds=PROV, min_pts=2, max_prov=1):
    """Whole act in one provision: the tree holds at most max_prov provision nodes and one of them holds, in its own
    text, printed designations 1 and 2 (in that order) of a series that the tree does not split."""
    provs = [n for n in tree.seq if n.kind in kinds]
    if not provs or len(provs) > max_prov:
        return []
    hits = []
    for n in provs:
        pts = series_lines(tree, n, pat, first_line=True)
        nums = [_num(p[1]) for p in pts]
        if 1 in nums and 2 in nums[nums.index(1) + 1:] and len(pts) >= min_pts:
            off = pts[nums.index(1)][0]
            hits.append((off, n.key, "%d designations; first %r" % (len(pts), pts[0][2][:50])))
    return hits


def whole_member(tree, pat=PT_PLAIN):
    """A member file (or act) held whole in one unlabelled provision that has no provision/point/paragraph children while
    its own text prints designations 1 and 2: any number of such provisions per tree (year-folder bundles)."""
    hits = []
    for n in tree.seq:
        if n.kind in PROV and not n.label and not any(c.kind in PROV | {"point", "paragraph"} for c in n.kids):
            pts = series_lines(tree, n, pat, first_line=True)
            nums = [_num(p[1]) for p in pts]
            if 1 in nums and 2 in nums[nums.index(1) + 1:]:
                hits.append((pts[nums.index(1)][0], n.key, "%d designations; first %r" % (len(pts), pts[0][2][:50])))
    return hits


def tail_line(tree, kinds, pat, need_next=True, max_tail=2):
    """A node whose own text ENDS with a line matched by pat (a heading of the next unit carried into it)."""
    hits = []
    for i, n in enumerate(tree.seq):
        if n.kind not in kinds:
            continue
        ls = tree.lines(n)
        if len(ls) < 2:
            continue
        for off, s in ls[-max_tail:]:
            if pat.match(s):
                if need_next and not any(m.kind in kinds for m in tree.seq[i + 1:]):
                    break
                hits.append((off, n.key, s[:80]))
                break
    return hits


def inner_line(tree, kinds, pat, skip_first=True, max_hits=50):
    """Own-text lines (not the first) of nodes of kinds matched by pat."""
    hits = []
    for n in tree.seq:
        if n.kind not in kinds:
            continue
        for k, (off, s) in enumerate(tree.lines(n)):
            if skip_first and k == 0:
                continue
            if pat.match(s):
                hits.append((off, n.key, s[:80]))
                if len(hits) >= max_hits:
                    return hits
    return hits


# ---------------------------------------------------------------- class detectors
REG = {}


def detector(cid, family, countries, desc, shape):
    def deco(f):
        REG[cid] = dict(id=cid, family=family, countries=tuple(countries), desc=desc, shape=shape, fn=f)
        return f
    return deco


# --- courts2 (glc-f-courts-2)
FOOT_BR = re.compile(r"^Este documento pode ser acessado no endere[çc]o eletr[ôo]nico")


@detector("courts2/BR-tst-footer-cut", "courts2", ["br"],
          "TST page footer 'Este documento pode ser acessado ...' is its own note node between two parts of one sentence",
          "footer node whose previous body node ends without end punctuation")
def _c2_br_footer(tree):
    seq = tree.body_seq()
    hits = []
    for i, (n, t) in enumerate(seq):
        if FOOT_BR.match(t) and 0 < i < len(seq) - 1:
            p, pt = seq[i - 1]
            if not pt.endswith(END) and not FOOT_BR.match(pt):
                hits.append((n.s, n.key, pt[-40:] + " || " + seq[i + 1][1][:40]))
    return hits


CAPS_TAIL = re.compile(r"[A-ZÀ-Ý0-9 .,/-]{12,}$")


@detector("courts2/BR-ementa-caption-cut", "courts2", ["br"],
          "ementa caption run cut at a line break: the caption's tail (capitals) opens the next note node",
          "note ending in a capitals run without end punctuation, next note opens in capitals")
def _c2_br_ementa(tree):
    seq = tree.body_seq({"note"})
    hits = []
    for (n, t), (m, u) in zip(seq, seq[1:]):
        if FOOT_BR.match(t) or FOOT_BR.match(u):
            continue
        last = t.splitlines()[-1].strip()
        if not t.endswith(END) and CAPS_TAIL.search(last) and re.match(r"[A-ZÀ-Ý]{3,}[A-ZÀ-Ý ]{3,}", u):
            hits.append((m.s, m.key, last[-40:] + " || " + u[:40]))
    return hits


@detector("courts2/TR-hard-wrap-split", "courts2", ["tr"],
          "paragraph cut at a hard line wrap mid-sentence: next body node finishes the sentence",
          "split_lower over paragraph/note nodes (V14 C1)")
def _c2_tr(tree):
    return split_lower(tree)


# --- courts (glc-f-courts)
@detector("courts/NL-CH-blank-line-split", "courts", ["nl", "ch"],
          "printed paragraph split mid-sentence at a blank line the held text puts inside it (FIXED FX5 ec4fcdab)",
          "split_lower over paragraph nodes inside facts/reasoning/operative_part/opinion")
def _co_nlch(tree):
    return split_lower(tree, kinds={"paragraph"}, sections={"facts", "reasoning", "operative_part", "opinion"})


LABEL_ONLY = re.compile(r"^(?:\d{1,2}(?:\.\d{1,2}){0,3}\.?|[A-Z]\.|[IVX]{1,4}\.)$")


@detector("courts/label-only-node", "courts", ["nl", "ch", "br", "cz"],
          "printed paragraph number held alone in its own node, its text in the next node (FIXED FX5 ec4fcdab)",
          "paragraph/note whose whole own text is a number label")
def _co_labelonly(tree):
    return [(n.s, n.key, t) for n, t in tree.body_seq() if LABEL_ONLY.match(t)]


NL_BODY_SECS = {"facts", "reasoning", "operative_part", "annex"}
NL_OPEN_END = re.compile(r"(?<![^\W\d_])(?:de|het|een|van|en|of|in|op|te|ter|ten|voor|met|aan|door|bij|dat|die|om|tot|"
                         r"naar|als|uit|over|onder|tegen|tussen|volgens|zoals|sinds|dit|deze|wordt|worden|werd|is|was|"
                         r"heeft|hebben|kan|moet|zal|zou)$")
NL_ITEM = re.compile(r"(?:\d{1,3}[ \t\xa0]?[°º]|\(?(?:[a-z]|[ivx]{1,4}|\d{1,3})[.)][ \t\xa0]|[-–•*][ \t\xa0]"
                     r"|\((?:[a-z]|[ivx]{1,4}|\d{1,3})\.?\)[ \t\xa0]|[\[(](?:…|\.\.\.)[\])])")
NL_NUM = re.compile(r"\d{1,3}(?:\.\d{1,3}){0,4}\.?$")


def _nl_in(tree, secs):
    by = {n.key: n for n in tree.seq}

    def sec(n):
        p = by.get(n.parent)
        while p is not None:
            if p.kind in secs:
                return p.kind
            p = by.get(p.parent)
        return None
    return sec


@detector("courts/NL-split-open-word", "courts", ["nl"],
          "printed sentence cut across two body nodes after a word that never ends a Dutch sentence "
          "('op grond van de' | 'Algemene Ouderdomswet'; nl-still-open-after-fx5-round; FX14)",
          "paragraph in facts/reasoning/operative_part/annex whose last line ends in a Dutch article, preposition or "
          "auxiliary without end punctuation, followed by a paragraph of the same parent that is no list item")
def _co_nl_open(tree):
    sec = _nl_in(tree, NL_BODY_SECS)
    seq = [x for x in tree.body_seq({"paragraph"}) if sec(x[0])]
    hits = []
    for (n, t), (m, u) in zip(seq, seq[1:]):
        last = t.splitlines()[-1].strip()
        if m.parent != n.parent or t.endswith(END) or "\t" in last or NL_ITEM.match(u):
            continue
        if NL_OPEN_END.search(last):
            hits.append((m.s, m.key, t[-40:] + " || " + u[:60]))
    return hits


@detector("courts/NL-caption-paragraph", "courts", ["nl"],
          "caption printed on its own line inside the facts or reasons typed as a body paragraph "
          "('Beoordeling onderzoeksrapport'; ACC5 multi-census-miss-section-ground-captions, V38; FX14)",
          "unlabelled paragraph in facts/reasoning: one line of 3-80 chars, at most 10 words, no end punctuation, "
          "upper-case start, after a sentence end or a heading, before a numbered paragraph of the same parent")
def _co_nl_caption(tree):
    hits = []
    for par in tree.seq:
        kids = [k for k in par.kids if k.kind in ("paragraph", "heading")]
        if not kids or par.kind not in ("facts", "reasoning"):
            continue
        for i, n in enumerate(kids[:-1]):
            if n.kind != "paragraph" or n.label:
                continue
            w = tree.own(n)
            if (not 3 <= len(w) <= 80 or "\n" in w or "\t" in w or w.endswith(END + (",",))
                    or len(w.split()) > 10 or not w[:1].isupper() or NL_OPEN_END.search(w)):
                continue
            m = kids[i + 1]
            if m.kind != "paragraph" or not (m.label and NL_NUM.match(m.label)):
                continue
            if i and kids[i - 1].kind == "paragraph" and not tree.own(kids[i - 1]).endswith(END):
                continue
            hits.append((n.s, n.key, w))
    return hits


CH_CONS = re.compile(r"^\d{1,2}\.-\s*(?:[a-z]\)\s*)?\S")


@detector("courts/CH-considerations-unsplit", "courts", ["ch"],
          "considerations '2.-', '3.- a)' at a line start open no node (FIXED FX5 ec4fcdab)",
          "inner line of a paragraph matching N.- [a)]")
def _co_ch(tree):
    return inner_line(tree, {"paragraph"}, CH_CONS)


FR_OP = re.compile(r"^(?:D\s?[EÉ]\s?C\s?I\s?D\s?E\s*:?|Article\s+(?:1er|ler|1|premier)\s*[:.\-–])", re.I)


@detector("courts/FR-operative-missing", "courts", ["fr"],
          "operative part not recognised: 'DECIDE' / 'Article 1er' lines held in the last reasoning paragraph",
          "tree with no operative_part and a DECIDE/Article 1er line inside a body node")
def _co_fr_op(tree):
    if any(n.kind == "operative_part" for n in tree.seq):
        return []
    return inner_line(tree, {"paragraph", "reasoning", "facts", "note"}, FR_OP, max_hits=1)


ROM_LINE = re.compile(r"^" + ROMAN + r"\.$")


@detector("courts/CZ-next-roman-inside", "courts", ["cz"],
          "next Roman section line ('II.', 'V.' alone on a line) held in the previous section's paragraph",
          "inner own-text line that is only a Roman numeral")
def _co_cz_rom(tree):
    return [h for h in inner_line(tree, {"paragraph", "reasoning", "facts", "header"}, ROM_LINE) if h[2] != "."]


CZ_FALSE_ROM = re.compile(r"^(?:" + ROMAN + r")\.\s*(?:senát|ÚS|Ústavní|odst|zák|Sb|část)", re.I)


@detector("courts/CZ-roman-false-label", "courts", ["cz"],
          "Roman numeral that is no designation ('II. senát', 'sp. zn. III. ÚS', 'čl. I. Ústavního zákona') opens a labelled paragraph",
          "labelled node whose label is Roman and whose text after it continues a name/citation, or which starts mid-line")
def _co_cz_false(tree):
    hits = []
    for n in tree.seq:
        if n.kind in BODY and n.label and roman(n.label.rstrip(".")) > 0:
            t = tree.own(n)
            midline = n.s > 0 and tree.data[n.s - 1:n.s] not in (b"\n", b"")
            if CZ_FALSE_ROM.match(t) or midline:
                hits.append((n.s, n.key, ("midline " if midline else "") + t[:50]))
    return hits


# --- p6courts
FR_CAPTION = re.compile(r"^Sur (?:le|la|les|l['’]|ce|ces|un|une)\b.{0,250}:\s*$")


@detector("p6courts/FR-ground-caption-in-header", "p6courts", ["fr"],
          "ground caption ('Sur le grief :') held in the header node; the reasoning starts without its caption",
          "caption line as the last own line of the header, or a heading child of the header")
def _p6_fr_caption(tree):
    hits = []
    for n in tree.seq:
        if n.kind == "header":
            ls = tree.lines(n)
            if ls and FR_CAPTION.match(ls[-1][1]):
                hits.append((ls[-1][0], n.key, ls[-1][1][:60]))
            for c in n.kids:
                if c.kind == "heading" and FR_CAPTION.match(tree.text(c).strip()):
                    hits.append((c.s, c.key, tree.text(c).strip()[:60]))
    return hits


FR_HOLDING = re.compile(r"Qu['’]en statuant ainsi|PAR CES MOTIFS|Vu (?:les? |l['’])articles?|a violé", re.I)


@detector("p6courts/FR-reasoning-caption-only", "p6courts", ["fr"],
          "reasoning node holds only its caption; the Court's reasoning and holding are typed facts",
          "facts node starting after a reasoning node and holding 'Qu'en statuant ainsi'/'a violé'/'Vu l'article'")
def _p6_fr_facts(tree):
    hits = []
    reas = [n for n in tree.seq if n.kind == "reasoning"]
    if not reas:
        return hits
    r0 = min(n.s for n in reas)
    for n in tree.seq:
        if n.kind == "facts" and n.s > r0:
            m = FR_HOLDING.search(tree.text(n))
            if m:
                hits.append((n.s + len(tree.text(n)[:m.start()].encode()), n.key, m.group(0)))
    return hits


PL_PARA = re.compile(r"^(\d{1,3})\.\s+[A-ZŁŚŻŹĆÓĘĄŃ]")
PL_HIER = re.compile(r"^(\d{1,2}\.\d{1,2}(?:\.\d{1,2})?)\.?\s+\S")


@detector("p6courts/PL-own-numbered-paragraphs-unlabelled", "p6courts", ["pl"],
          "the decision's own numbered paragraphs 1., 2., ... carry no label",
          "unlabelled paragraphs opening '1. X' and '2. X' (capital) in one tree")
def _p6_pl_num(tree):
    ps = [(n, PL_PARA.match(t)) for n, t in tree.body_seq({"paragraph"}) if not n.label]
    ps = [(n, int(m.group(1))) for n, m in ps if m]
    nums = [k for _, k in ps]
    if 1 in nums and 2 in nums:
        return [(n.s, n.key, "para %d" % k) for n, k in ps]
    return []


@detector("p6courts/PL-hier-points-unlabelled", "p6courts", ["pl"],
          "hierarchical points N.M without labels", "unlabelled paragraph opening N.M[.]")
def _p6_pl_hier(tree):
    return [(n.s, n.key, t[:30]) for n, t in tree.body_seq({"paragraph"}) if not n.label and PL_HIER.match(t)]


@detector("p6courts/PL-decimal-rubric-paragraph", "p6courts", ["pl"],
          "decimal section rubric 'N. <caption>' typed paragraph although N.1 follows (FLAG-20332)",
          "short unlabelled paragraph 'N. Caption' whose next body node opens 'N.1'")
def _p6_pl_rubric(tree):
    seq = tree.body_seq({"paragraph", "heading"})
    hits = []
    for (n, t), (m, u) in zip(seq, seq[1:]):
        g = PL_PARA.match(t)
        if n.kind == "paragraph" and g and len(t) <= 160 and "\n" not in t and u.startswith(g.group(1) + ".1"):
            hits.append((n.s, n.key, t[:60]))
    return hits


@detector("p6courts/PL-line-break-split", "p6courts", ["pl"],
          "one sentence split over several paragraph nodes at the held text's line breaks", "split_lower")
def _p6_pl_split(tree):
    return split_lower(tree, kinds={"paragraph"})


NL_RUNIN = re.compile(r"(?:(?<=[.;:)])|(?<=[.;:)] ))\s*(\d{1,2}\.\d{1,2}(?:\.\d{1,2})?)\.?\s+(?=[A-Z(])")


@detector("p6courts/NL-run-in-rechtsoverwegingen", "p6courts", ["nl"],
          "run-in numbered rechtsoverwegingen (3.2, 3.3 ...) held inside the paragraph node of the first one",
          "paragraph opening N.M that holds a later N.M' after a sentence end")
def _p6_nl(tree):
    hits = []
    for n, t in tree.body_seq({"paragraph"}):
        m0 = re.match(r"^(\d{1,2})\.(\d{1,2})", t)
        if not m0:
            continue
        for m in NL_RUNIN.finditer(t, 8):
            a, b = m.group(1).split(".")[:2]
            if a == m0.group(1) and int(b) > int(m0.group(2)):
                hits.append((n.s, n.key, m.group(1)))
                break
    return hits


# --- courts_repo
@detector("courts_repo/IN-one-line-per-paragraph", "courts_repo", ["in"],
          "one printed line = one paragraph node: the paragraph ends mid-sentence and the next node finishes it",
          "split_lower over paragraph nodes")
def _cr_in(tree):
    return split_lower(tree, kinds={"paragraph"})


IN_STAMP = re.compile(r"^(?:\d{1,4}|Page \d+ of \d+|\d{4}:[A-Z]{2,8}:\d{1,6}(?:-[A-Z]{1,4})?|Neutral Citation.{0,40})$")


@detector("courts_repo/IN-stamp-paragraph", "courts_repo", ["in"],
          "page number and neutral-citation stamp lines held as paragraph nodes", "paragraph whose own text is a stamp")
def _cr_in_stamp(tree):
    return [(n.s, n.key, t) for n, t in tree.body_seq({"paragraph"}) if IN_STAMP.match(t)]


def _dup_labels(tree, kinds):
    hits = []
    for n in tree.seq:
        seen = {}
        for c in n.kids:
            if c.kind in kinds and c.label:
                k = re.sub(r"[\s.()]+", "", c.label).lower()
                if k in seen:
                    hits.append((c.s, c.key, c.label))
                seen[k] = c
    return hits


@detector("courts_repo/IN-dup-paragraph-label", "courts_repo", ["in"],
          "wrapped line opening with a number read as a numbered paragraph (duplicate paragraph numbers)",
          "two sibling paragraphs with the same label")
def _cr_in_dup(tree):
    return _dup_labels(tree, {"paragraph"})


AR_DIGITS = re.compile(r"^[\d٠-٩\-–—\s/]{1,8}$")


@detector("courts_repo/LB-mid-sentence", "courts_repo", ["lb"],
          "paragraph node ends mid-sentence, the next node finishes it",
          "paragraph not ending in end punctuation (Latin or Arabic) followed by a paragraph that opens with a word, not a number/heading")
def _cr_lb(tree):
    seq = tree.body_seq({"paragraph"})
    hits = []
    for (n, t), (m, u) in zip(seq, seq[1:]):
        if t.endswith(END_AR) or AR_DIGITS.match(t) or len(t) < 25:
            continue
        if re.match(r"^[\d٠-٩(\-–—•*#]|^(?:أولا|ثانيا|ثالثا|لذلك|بناء|وبعد|و?حيث|و?بما|و?لما|وعليه|وبالتالي|لهذه|ل?ما كان|في|على)", u) \
                or not re.search(r"[\u0600-\u06ff]", t[-20:]):
            continue
        hits.append((m.s, m.key, t[-30:] + " || " + u[:30]))
    return hits


@detector("courts_repo/LB-folio-split", "courts_repo", ["lb"],
          "page number line ends a paragraph node, the sentence continues in the next (folio split)",
          "body node whose own text is a bare page number between two body nodes, the previous not ending a sentence")
def _cr_lb_folio(tree):
    seq = tree.body_seq()
    hits = []
    for i in range(1, len(seq) - 1):
        n, t = seq[i]
        if AR_DIGITS.match(t) and any(ch.isdigit() for ch in t) and not seq[i - 1][1].endswith(END_AR):
            hits.append((n.s, n.key, seq[i - 1][1][-30:] + " |" + t + "| " + seq[i + 1][1][:30]))
    # page number as the last own line of a paragraph whose next paragraph continues
    for (n, t), (m, u) in zip(tree.body_seq({"paragraph"}), tree.body_seq({"paragraph"})[1:]):
        ls = t.splitlines()
        if len(ls) >= 2 and AR_DIGITS.match(ls[-1].strip()) and any(ch.isdigit() for ch in ls[-1]) \
                and not ls[-2].strip().endswith(END_AR):
            hits.append((m.s, m.key, ls[-2][-30:] + " |" + ls[-1].strip() + "| " + u[:30]))
    return hits


# --- whole act in one provision (gazette, land-act, landprov, scripts)
PT_UZ = re.compile(r"^(?:#{1,6}\s*)?(\d{1,3})(?:\s*-\s*(?:modda|модда)|\s*[.)])\s*\S", re.I)
PT_UZ_DOT = re.compile(r"^(?:#{1,6}\s*)?(\d{1,3})(?:\s*-\s*(?:modda|модда)|\.)\s*\S", re.I)
PT_BD = re.compile(r"^(?:#{1,6}\s*)?(\d{1,3}|[০-৯]{1,3})\s*[।.]\s*\S")
PT_BA = re.compile(r"^(?:#{1,6}\s*)?(" + ROMAN + r"|\d{1,3})\s*[.)]?\s*$|^(?:#{1,6}\s*)?(?:Члан|Član)\s+(\d{1,3})\.?")


def _whole(pat=PT_PLAIN):
    def f(tree):
        return whole_act(tree, pat)
    return f


def _bd_num(tree):
    t = str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")
    pat = re.compile(PT_BD.pattern)
    provs = [n for n in tree.seq if n.kind in PROV]
    if not provs or len(provs) > 1:
        return []
    n = provs[0]
    pts = [(o, m.group(1).translate(t), s) for o, s in tree.lines(n) for m in [pat.match(s)] if m]
    nums = [int(p[1]) for p in pts]
    if 1 in nums and 2 in nums[nums.index(1) + 1:]:
        return [(pts[nums.index(1)][0], n.key, "%d sections" % len(pts))]
    return []


def _ba_whole(tree):
    provs = [n for n in tree.seq if n.kind in PROV]
    if not provs or len(provs) > 1:
        return []
    n = provs[0]
    pts = []
    for o, s in tree.lines(n):
        m = PT_BA.match(s)
        if m:
            pts.append((o, m.group(1) or m.group(2), s))
    nums = [_num(p[1]) for p in pts]
    if 1 in nums and 2 in nums[nums.index(1) + 1:]:
        return [(pts[nums.index(1)][0], n.key, "%d points/articles" % len(pts))]
    return []


for _cid, _fam, _ccs, _desc, _fn in [
    ("gazette/LV-whole-regulation-one-provision", "gazette", ["lv"], "whole regulation in one provision text while the source prints >= 2 points", _whole()),
    ("gazette/UA-whole-resolution-one-provision", "gazette", ["ua"], "whole resolution in one provision text (points 1..n, signer, attachment)", _whole()),
    ("gazette/AZ-whole-decree-one-provision", "gazette", ["az"], "whole decree/decision in one unlabelled provision while the source prints >= 2 points", _whole()),
    ("gazette/UZ-whole-act-one-provision", "gazette", ["uz"], "whole act in one unlabelled provision; decrees print points 1.-N.", _whole(PT_UZ_DOT)),
    ("land-act/UZ-whole-act-one-provision", "land-act", ["uz"], "whole act in one unlabelled provision (points / N-modda articles)", _whole(PT_UZ)),
    ("land-act/TM-whole-act-one-provision", "land-act", ["tm"], "whole act in one unlabelled provision: numbered points 1. ... not split", _whole()),
    ("land-act/BD-whole-act-one-provision", "land-act", ["bd"], "bdlaws markdown (### heading + 'N।' sections) not split: whole act in one provision", _bd_num),
    ("landprov/LT-whole-act-one-provision", "landprov", ["lt"], "whole municipal act held in one provision node (points, PATVIRTINTA, SKYRIUS inside)", lambda t: whole_member(t)),
    ("landprov/UZ-whole-file-one-provision", "landprov", ["uz"], "member file held whole in one unlabelled provision (points, chapters, annexes unsplit)", lambda t: whole_member(t, PT_UZ)),
    ("scripts/BA-whole-decision-one-provision", "scripts", ["ba"], "whole decision in one provision (Roman points ## I, ## II ... inside)", _ba_whole),
]:
    detector(_cid, _fam, _ccs, _desc, "whole_act: <= 1 provision node whose own text holds printed designations 1 and 2")(_fn)


# --- gazette, other
TH_CH = re.compile(r"^หมวด\s*[๐-๙\d]+(?!.*สายที่)(?:\s+\S.{0,80})?$")


@detector("gazette/TH-chapter-in-provision", "gazette", ["th"],
          "chapter heading (หมวด N + caption) left inside the preceding provision or preamble",
          "inner own-text line of a provision/preamble opening หมวด N")
def _gz_th(tree):
    return inner_line(tree, {"provision", "preamble", "paragraph"}, TH_CH)


@detector("gazette/UZ-page-number-in-provision", "gazette", ["uz"],
          "page number lines and the publication footnote inside the provision",
          "inner own-text line of a provision that is a bare 1-4 digit number or the 'Ушбу Қонун ... эълон қилинган' footnote")
def _gz_uz_page(tree):
    return inner_line(tree, PROV, re.compile(r"^(?:\d{1,4}|\*\s*Ушбу .{0,80}эълон қилинган.*)$"))


LETTER_ANNEX = re.compile(r"^(?:#{1,6}\s*)?A N N E X E(?: [A-Z0-9IVX]{1,4})?\s*$")


@detector("gazette/FR-letter-spaced-annex", "gazette", ["fr"],
          "letter-spaced annex caption 'A N N E X E' split from its wrapper: an empty annex, then a second unlabelled annex",
          "unlabelled annex whose first two own lines hold a letter-spaced 'A N N E X E' caption, or an empty 'Annexe' wrapper followed by such an annex")
def _gz_fr_annex(tree):
    hits = []
    for n in tree.seq:
        if n.kind != "annex":
            continue
        ls = tree.lines(n)
        first = [x for x in ls[:2] if LETTER_ANNEX.match(x[1])]
        if first and not n.label:
            hits.append((first[0][0], n.key, first[0][1]))
        elif ls and len(ls) == 1 and not n.kids and re.match(r"^#*\s*(?:Article )?Annexe\s*$", ls[0][1], re.I):
            i = tree.idx[n.key]
            nxt = next((m for m in tree.seq[i + 1:] if m.kind not in ("heading",)), None)
            nl = tree.lines(nxt)[:2] if nxt is not None else []
            if any(LETTER_ANNEX.match(x[1]) or re.match(r"^#*\s*ANNEXE\b", x[1]) for x in nl):
                hits.append((ls[0][0], n.key, "empty " + ls[0][1] + " then " + nl[-1][1][:30]))
    return hits


@detector("gazette/FR-dup-annex-label", "gazette", ["fr"],
          "two sibling annexes on one address ('ANNEXE' and 'ANNEXE 1' both ann:1)",
          "two sibling annex nodes whose labels normalise equal (empty label counts as 1)")
def _gz_fr_dup(tree):
    hits = []
    for n in tree.seq:
        seen = set()
        for c in n.kids:
            if c.kind == "annex" and (len(tree.lines(c)) >= 2 or c.kids):  # empty wrappers are the letter-spaced class
                k = re.sub(r"[\s.]+", "", c.label).lower() or "1"
                if k in seen:
                    hits.append((c.s, c.key, c.label or "(no label)"))
                seen.add(k)
    return hits


@detector("gazette/FR-table-cell-article", "gazette", ["fr"],
          "table cells 'Article N |' read as provisions", "labelled provision whose first own line holds a table cell bar")
def _gz_fr_cell(tree):
    hits = []
    for n in tree.seq:
        if n.kind in PROV and n.label:
            ls = tree.lines(n)
            if ls and "|" in ls[0][1]:
                hits.append((n.s, n.key, ls[0][1][:60]))
    return hits


# --- land-act, other
BR_ART = re.compile(r"^(?:#{1,6}\s*)?ART(?:IGO)?\.?\s*(\d{1,3})\s*[º°o]?", re.I)


@detector("land-act/BR-articles-unsplit", "land-act", ["br"],
          "articles printed '## ART.1º' unsplit: whole act in one unlabelled provision",
          "one provision holding two printed article designations (Art. N) as own lines")
def _la_br_art(tree):
    hits = []
    for n in tree.seq:
        if n.kind in PROV:
            pts = series_lines(tree, n, BR_ART, first_line=True)
            if len({p[1] for p in pts}) >= 2:
                hits.append((pts[1][0], n.key, pts[1][2][:50]))
    return hits


WF_CHAP = re.compile(r"^(?:#{1,6}\s*)?(?:Chapitre|CHAPITRE|Titre|TITRE|Section|SECTION)\s+(?:[IVX]+|\d+|premier|1er)\b")


@detector("land-act/WF-chapter-in-preamble", "land-act", ["wf", "nc", "pf"],
          "first chapter heading after the operative formula (ADOPTE / ARRÊTE) held at the end of the preamble",
          "preamble whose last own line is a Chapitre/Titre heading")
def _la_wf(tree):
    return tail_line(tree, {"preamble"}, WF_CHAP, need_next=False, max_tail=1)


PL_HEAD = re.compile(r"^Dziennik Urzędowy(?:\s+Województwa\s+\S+(?:\s+\S+)?)?(?:\s+Nr\s+\d+.*)?\s*$"
                     r"|^Województwa\s+[A-ZŁŚŻ]?[a-ząćęłńóśźż]+(?:\s+[a-ząćęłńóśźż]+)?\s+Nr\s+\d+"
                     r"|^[–-]\s*\d{1,4}\s*[–-]\s*Poz\.\s*\d+\s*$")


@detector("land-act/PL-gazette-running-head", "land-act", ["pl"],
          "whole gazette issue held as one document: running heads 'Dziennik Urzędowy ... Poz. M' inside provisions",
          "own-text line of a provision/division/annex that is a gazette running head")
def _la_pl(tree):
    return inner_line(tree, {"provision", "division", "annex", "paragraph", "point"}, PL_HEAD, skip_first=False)


# --- landprov, other
US_CAP = re.compile(r"^(?:TITLE|Title|PART|Part|SUBTITLE|Subtitle)\s+(?:[IVXLC]+|\d+)\s*[—–-]")


@detector("landprov/US-next-caption-tail", "landprov", ["us"],
          "title/subtitle/part side caption of the NEXT unit held as the last line of the previous provision",
          "provision whose last own line is a 'Title II—' / 'Part II—' caption, with a later provision in the tree")
def _lp_us(tree):
    return tail_line(tree, PROV, US_CAP, need_next=True, max_tail=1)


US_SIDE = re.compile(r"\d+ Stat\. \d+|U\. ?S\. ?C\.|\b(?:Post|Ante), p\. \d+")


@detector("landprov/US-sidenote-provision", "landprov", ["us"],
          "false unlabelled provision made only of side notes (caption, side note, citation notes)",
          "unlabelled provision of <= 6 short lines (< 70 chars), one of them a citation note")
def _lp_us_side(tree):
    hits = []
    for n in tree.seq:
        if n.kind in PROV and not n.label:
            ls = tree.lines(n)
            if 1 <= len(ls) <= 6 and all(len(s) < 70 for _, s in ls) and any(US_SIDE.search(s) for _, s in ls):
                hits.append((n.s, n.key, " / ".join(s for _, s in ls)[:80]))
    return hits


LV_CHAP = re.compile(r"^" + ROMAN + r"\.\s+[A-ZĀČĒĢĪĶĻŅŠŪŽ][^.]{3,120}$")


@detector("landprov/LV-next-chapter-tail", "landprov", ["lv"],
          "next chapter heading held as the last line of the previous provision", "provision whose last own line is 'II. Caption'")
def _lp_lv(tree):
    return tail_line(tree, PROV, LV_CHAP, need_next=True, max_tail=1)


@detector("landprov/LV-table-rows-as-provisions", "landprov", ["lv"],
          "annex table rows (pipe-cell lines) held as provisions", "provision whose first own line is a table row (ends with '|')")
def _lp_lv_rows(tree):
    hits = []
    for n in tree.seq:
        if n.kind in PROV:
            ls = tree.lines(n)
            if ls and ls[0][1].rstrip().endswith("|"):
                hits.append((n.s, n.key, ls[0][1][:60]))
    return hits


# --- repo_prov
MN_CHAP = re.compile(r"^(?:#{1,6}\s*)?[А-ЯӨҮЁа-яөүё]+(?:дугаар|дүгээр|дугаар|дүгаар|ДУГААР|ДҮГЭЭР)\s+(?:бүлэг|БҮЛЭГ)\s*$|^(?:#{1,6}\s*)?[А-ЯӨҮЁ]+\s+БҮЛЭГ\s*$")


@detector("repo_prov/MN-next-chapter-tail", "repo_prov", ["mn"],
          "ordinal chapter line + caption (+ /...нэмсэн./ note) of the next chapter left at the end of the previous chapter's last article",
          "provision with an own line (after its first) that is an ordinal chapter heading 'N-дугаар бүлэг'")
def _rp_mn(tree):
    return inner_line(tree, PROV, MN_CHAP)


MN_ART = re.compile(r"^(?:#{1,6}\s*)?(\d{1,3}(?:\.\d{1,2})?)\s*(?:дугаар|дүгээр|дугаар|дүгаар)\s+зүйл")


@detector("repo_prov/MN-second-article-inside", "repo_prov", ["mn"],
          "second article heading inside an article file held in the first provision",
          "provision with an own line (after its first) opening 'N дүгээр зүйл'")
def _rp_mn_art(tree):
    return inner_line(tree, PROV, MN_ART)


# --- scripts
@detector("scripts/TW-front-matter-in-provision", "scripts", ["tw"],
          "no designation read: one whole_file provision from byte 0 holds the YAML front matter (title, official_url, dates)",
          "provision starting at byte 0 whose own text opens with '---' front matter")
def _sc_tw(tree):
    hits = []
    for n in tree.seq:
        if n.kind in PROV and n.s == 0:
            t = tree.own(n)
            if t.startswith("---") and re.search(r"^(?:title|official_url):", t, re.M):
                hits.append((0, n.key, t[:40]))
    return hits


@detector("scripts/TW-attachment-in-last-article", "scripts", ["tw"],
          "attachment after the last article held inside it (file line '....pdf' and the table below it)",
          "provision with an own line (after its first) ending '.pdf'")
def _sc_tw_att(tree):
    return inner_line(tree, PROV | {"paragraph", "point"}, re.compile(r"^.{0,120}\.(?:pdf|PDF|docx?|xlsx?|odt)\s*$"), max_hits=1)


BA_TITLE = re.compile(r"^(?:#{1,6}\s*)?(?:Члан|Član)\s+\d")


@detector("scripts/BA-title-ends-early", "scripts", ["ba"],
          "title block ends one line early: the title's last line opens 'Члан 1' (label line second)",
          "labelled provision 'Члан N' whose first own line is not the label line")
def _sc_ba_title(tree):
    provs = [n for n in tree.seq if n.kind in PROV and re.match(r"(?:Члан|Član)", n.label)]
    if not provs:
        return []
    n = provs[0]  # the title block ends one line early: only the act's first article is in scope
    ls = tree.lines(n)
    if len(ls) >= 2 and not BA_TITLE.match(ls[0][1]) and BA_TITLE.match(ls[1][1]):
        return [(n.s, n.key, ls[0][1][:50])]
    return []


BA_CHAP = re.compile(r"^" + ROMAN + r"\.?\s+[А-ЯЂЈЉЊЋЏČĆŽŠĐ][А-ЯЂЈЉЊЋЏA-ZČĆŽŠĐ ,\-]{4,}$")


@detector("scripts/BA-unmarked-chapter-tail", "scripts", ["ba"],
          "unmarked chapter line (Roman numeral + capitals caption, no '#') left at the end of the previous article",
          "provision whose own lines (after the first) hold a Roman + capitals line, with a later provision")
def _sc_ba_chap(tree):
    return [h for h in inner_line(tree, PROV, BA_CHAP)]


@detector("scripts/BA-masthead-in-provision", "scripts", ["ba"],
          "gazette masthead / page number inside a provision", "provision own line with 'Службени гласник' / 'Страна N' / 'БРОЈ N/YYYY'")
def _sc_ba_mast(tree):
    return inner_line(tree, PROV, BA_MAST, skip_first=False)


BA_MAST = re.compile(r"^(?:\d{1,4}\s+)?(?:СЛУЖБЕНИ ГЛАСНИК|Службени гласник|Službeni glasnik|SLUŽBENI GLASNIK)(?![^\n]*(?:број|бр\.|broj|br\.|[(„“\"]))[^\n]{0,60}$"
                     r"|^Страна\s+\d+\.?(?:\s+(?:СЛУЖБЕНИ ГЛАСНИК|Службени гласник).{0,60})?$|^ГОДИНА\s+[IVXL]+.{0,40}БРОЈ\s+\d+")


AM_DEC = re.compile(r"^\d{1,3}(?:[.․]\d{1,3})+[.․]?$")


@detector("scripts/AM-quoted-operand-split", "scripts", ["am"],
          "quoted operand of an amending sub-point split into top-level nodes at the operand's printed numbers",
          "labelled X.Y. node whose previous sibling's own text leaves a « quotation open")
def _sc_am(tree):
    hits = []
    for n in tree.seq:
        prev = None
        for c in n.kids:
            if prev is not None and c.label and AM_DEC.match(c.label.strip()):
                pt = tree.own(prev)
                if pt.endswith("«") or pt.count("«") > pt.count("»"):
                    hits.append((c.s, c.key, c.label))
            prev = c
    return hits


# ---------------------------------------------------------------- store scan
# --- courts2: TRIAGE1 triage classes (PROTOCOL-V4 V4.1 rule 6; TRIAGE1, 18 Dec 2026).  Positive and negative
# fixtures: frozen pack/sample trees in fixtures/trees (test_triage1_trees.py).
C2_SEC = {"facts", "reasoning", "operative_part", "opinion"}
C2_LOW = "a-zà-ÿčćžšđçğıöşü"
C2_UP = "A-ZÀ-ÝČĆŽŠĐÇĞİÖŞÜ"


def _c2_seq(tree, kinds=("paragraph", "note", "heading", "party", "signature")):
    return [(n, t) for n, t in ((n, tree.own(n)) for n in tree.seq[1:] if n.kind in kinds) if t]


def _c2_anc(tree):
    by = {n.key: n for n in tree.seq}

    def f(n):
        out, p = set(), by.get(n.parent)
        while p is not None:
            out.add(p.kind)
            p = by.get(p.parent)
        return out
    return f


def _c2_lines(t):
    return [x.strip() for x in t.splitlines() if x.strip()]


def _c2_open(t):
    return not t.rstrip().endswith(END)


def _c2_caps(s, min_letters=4):
    letters = [c for c in s if c.isalpha()]
    return len(letters) >= min_letters and not any(c.islower() for c in letters)


SPACED = re.compile(r"^(?:\w\s){3,}\w?\s*:?$")
HR_OPER = re.compile(r"^(?:presudio|presudili|riješio|riješili|rješio|odlučio|odlučili)\s+(?:je|su)(?:\s+i\s+(?:riješio|rješio|riješili)\s+(?:je|su))?\s*:?\s*$")


# HR: continuation starting with a digit or capital opens a node mid-sentence (page header / wrap not rejoined)
HR_FOLIO = re.compile(r"^.{0,30}\b\d{1,5}/\d{2,4}(?:-\d{1,3})?\s*$|^\d{1,3}$")
HR_ABBR = re.compile(r"(?:\b(?:čl|st|toč|t|br|al|podst|odl)\.|\b(?:čl|st|toč)\.\s*\d{1,3}\.)$")
HR_DAY = re.compile(r"\b(?:od|do|dana)\s+\d{1,2}\.$")
HR_ACR = re.compile(r"^[" + C2_UP + r"]{2,6}(?:-[" + C2_LOW + r"]+)?\s+[" + C2_LOW + r"]")
HR_LIST = re.compile(r"^(\d{1,2})([.)/])\s+\S")


@detector("courts2/HR-capstart-continuation", "courts2", ["hr"],
          "sentence running onto a line that starts with a digit or a capital/acronym (date rest, article number, "
          "amount, ZNG/ZPP) after a page break or wrap opens a new paragraph node mid-sentence",
          "paragraph ending open (or on čl./st. N./a date day) whose next paragraph (past running-header notes) "
          "opens with a digit or an acronym + lower-case word")
def _c2_hr_cont(tree):
    seq = [(n, t) for n, t in _c2_seq(tree, ("paragraph", "note", "heading")) if n.kind != "heading" or True]
    hits = []
    for i, (n, t) in enumerate(seq):
        if n.kind != "paragraph" or len(t) < 30:
            continue
        j = i + 1
        while j < len(seq) and seq[j][0].kind == "note" and HR_FOLIO.match(seq[j][1]):
            j += 1
        if j >= len(seq) or seq[j][0].kind != "paragraph":
            continue
        m, u = seq[j]
        last = t.rstrip()
        lm = HR_LIST.match(u)
        if HR_DAY.search(last) and re.match(r"\d{1,2}\.\s*\d{4}\b", u):
            ok = True
        elif HR_ABBR.search(last):
            ok = bool(u[:1].isdigit() or HR_ACR.match(u))
        elif _c2_open(last) and (last[-1:].isalnum() or last.endswith(",")):
            if lm:
                k = int(lm.group(1))
                ok = k > 1 and re.search(r"\s%d%s\s" % (k - 1, re.escape(lm.group(2))), t) is not None
            else:
                ok = bool((u[:1].isdigit() and not re.match(r"[IVX]+\.\s", u)) or HR_ACR.match(u))
        else:
            ok = False
        if ok:
            hits.append((m.s, m.key, t[-40:] + " || " + u[:60]))
    return hits


# HR+TR: a separate source line (heading, article label, first quoted item, sentence tail) merged into the node before
ART_LINE = re.compile(r"^[\"“]?(?:čl\.|[Čč]lanak|MADDE|Madde)\s*\d+\.?\s*[–-]?\s*$")
QITEM = re.compile(r"^[\"“]\s*(?:\(\d{1,2}\)|\d{1,2}\))\s")
NEXT_ITEM = re.compile(r"^[\"“]?\s*(?:\(\d{1,2}\)|\d{1,2}\))\s")
MARK = re.compile(r"^(?:[-–](?=\s)|[ivx]{1,4}\.(?=\s)|[a-zç]\)|\d{1,2}[.)-](?=\s)|Bölüm\s+\d+\b)")


def _mark(s):
    m = MARK.match(s)
    if not m:
        return None
    g = m.group(0)
    return re.sub(r"\d+", "9", re.sub(r"^[ivx]+", "i", re.sub(r"^[a-zç]\)", "a)", g)))


@detector("courts2/HRTR-overjoin-separate-line", "courts2", ["hr", "tr"],
          "a separate source line merged into the node before: a (spaced or capitals) heading or an article label "
          "line, the first quoted list item whose later items are own nodes, or a sentence tail glued onto the last "
          "list item",
          "own lines (not the first) of a body node: heading/article-label/operative-formula (presudio je:) line; quoted '1)'/'(1)' "
          "line before a node opening with the next item; last list item (same marker as the items before) + a "
          "lower-case tail line")
def _c2_overjoin(tree):
    seq = _c2_seq(tree, ("paragraph", "note"))
    hits = []
    for i, (n, t) in enumerate(seq):
        ls = tree.lines(n)
        if len(ls) < 2:
            continue
        hit = None
        for k in range(1, len(ls)):
            off, s = ls[k]
            prev = ls[k - 1][1]
            art = ART_LINE.match(s) and (TR_MADDE.match(s) or not _c2_open(prev) or _c2_caps(prev, 6))
            if (SPACED.match(s) and len(s) >= 7) or art or HR_OPER.match(s) or \
                    (_c2_caps(s, 10) and len(s.split()) >= 3 and _c2_open(prev) and not s.endswith(",")):
                hit = (off, prev[-40:] + " || " + s[:60])
                break
            if QITEM.match(s) and any(NEXT_ITEM.match(x[1]) for x in seq[i + 1:i + 7]):
                hit = (off, prev[-40:] + " || " + s[:60])
                break
        if hit is None and i >= 2:
            mk = _mark(ls[0][1])
            if mk and len(ls[0][1]) < 100:
                prev = seq[max(0, i - 8):i]
                run = sum(1 for p, pt in prev if _mark(pt) == mk and len(_c2_lines(pt)) == 1 and p.parent == n.parent)
                if run >= 2 and _mark(prev[-1][1]) == mk:
                    for off, s in ls[1:]:
                        if s[:1].islower() and not _mark(s):
                            hit = (off, ls[0][1][-40:] + " || " + s[:60])
                            break
        if hit:
            hits.append((hit[0], n.key, hit[1]))
    return hits


# TR: sentence running through a quoted regulation cut at each quoted line
TR_MADDE = re.compile(r"^[\"“]?\s*(?:MADDE|Madde)\s+\d+")
TR_TAIL = re.compile(r"^(?:[" + C2_LOW + r"]|[Mm]addeler)")


@detector("courts2/TR-sentence-through-quoted-regulation", "courts2", ["tr"],
          "sentence running through quoted regulation lines cut at each line: lead-in, quoted title/MADDE lines and "
          "the lower-case tail are separate nodes",
          "node opening lower case (or 'Maddelerinin') after up to 8 quoted/MADDE nodes (one at least MADDE) that "
          "follow a lead-in ending open or with a comma")
def _c2_tr_quote(tree):
    seq = _c2_seq(tree, ("paragraph", "note", "heading"))
    hits = []
    for i, (m, u) in enumerate(seq):
        if i < 2 or not TR_TAIL.match(u):
            continue
        j, madde = i - 1, 0
        while j > 0 and i - j <= 8 and (TR_MADDE.match(seq[j][1]) or seq[j][1][:1] in "\"“" or seq[j][0].kind == "heading"):
            madde += bool(TR_MADDE.match(seq[j][1]))
            j -= 1
        if madde and j < i - 1:
            lead = seq[j][1].rstrip()
            if _c2_open(lead) or lead.endswith(","):
                hits.append((m.s, m.key, lead[-40:] + " || " + u[:60]))
    return hits


NOSP = re.compile(r"^[a-zçğıöşü]\)(?=[" + C2_UP + C2_LOW + r"])")


@detector("courts2/TR-list-labels-no-space", "courts2", ["tr"],
          "list labels written without a space ('a)Hizmet', 'b)Daha') not split: the items held in one node",
          "a body node with two or more own lines opening 'x)' + a letter")
def _c2_tr_nosp(tree):
    hits = []
    for n, t in _c2_seq(tree, ("paragraph", "note")):
        ls = [(o, s) for o, s in tree.lines(n) if NOSP.match(s)]
        if len(ls) >= 2:
            hits.append((ls[1][0], n.key, ls[0][1][:40] + " || " + ls[1][1][:40]))
    return hits


TR_ROLE = r"(?:DAVACI(?:LAR)?|DAVALI(?:LAR)?|TEMYİZ\s+EDEN(?:LER)?|KARŞI\s+TARAF|VEKİL(?:İ|LERİ)|MÜDAHİL\w*|İSTEMDE\s+BULUNAN\w*|İSTEMİNDE\s+BULUNAN\w*)"
TR_PARTY_LINE = re.compile(r"^(?:\d+\s*-\s*)?\(?" + TR_ROLE + r"\)?(?:\s*\([^)]*\))?\s*:\s*\S|^\d+\s*-\s*\(\s*(?:DAVACI|DAVALI)\w*\s*\)\s*\S")


@detector("courts2/TR-party-line-heading", "courts2", ["tr"],
          "party line in capitals (role label + redacted name, or '2- (DAVACI) ...') coded as a heading",
          "heading node whose own text is a TR party line with content after the role")
def _c2_tr_party_head(tree):
    return [(n.s, n.key, t[:80]) for n, t in _c2_seq(tree, ("heading",)) if TR_PARTY_LINE.match(t)]


TR_REQ = re.compile(r"^İSTEM(?:LER)?İN[_\s]+KONUSU\s*:")


@detector("courts2/TR-request-statement-in-header", "courts2", ["tr"],
          "request statement line (İSTEMLERİN_KONUSU / İSTEMİN KONUSU :) left in the header part instead of facts",
          "node opening with the request label inside a header container")
def _c2_tr_req(tree):
    anc = _c2_anc(tree)
    return [(n.s, n.key, t[:80]) for n, t in _c2_seq(tree, ("paragraph", "note", "heading", "party"))
            if TR_REQ.match(t) and "header" in anc(n)]


TR_ROLE_ANY = re.compile(TR_ROLE + r"[^:\n]{0,40}:\s*\S|^\d+\s*-\s*\S")
TR_HDR_FIELD = re.compile(r"^(?:T\.\s?C\.|D\s?A\s?N|ESAS|Esas|KARAR|Karar|İSTEM|TÜRK\s+MİLLETİ|DANIŞTAY|Danıştay|DAVANIN|"
                          r"YARGILAMA|DÜŞÜNCE|TETKİK|ÖZET|SAVUNMA|\d+\s*-)")


@detector("courts2/TR-party-name-continuation", "courts2", ["tr"],
          "second line of a party name or of a VEKİLLERİ counsel list held as its own header node",
          "header node after a party/role line that carries no role label, number or header field and no colon "
          "early in the line")
def _c2_tr_party_cont(tree):
    anc = _c2_anc(tree)
    seq = [(n, t) for n, t in _c2_seq(tree, ("paragraph", "note", "heading", "party")) if "header" in anc(n)]
    hits = []
    for (p, pt), (m, u) in zip(seq, seq[1:]):
        if not TR_ROLE_ANY.search(_c2_lines(pt)[-1]) or TR_ROLE_ANY.search(u) or TR_HDR_FIELD.match(u):
            continue
        if ":" in u[:40] or len(u) > 200 or not any(c.isalpha() for c in u) or _c2_caps(u, 4) and len(u.split()) <= 4:
            continue
        if re.match(r"^(?:\(|…|\.\.\.|Av\b|[" + C2_UP + r"])", u):
            hits.append((m.s, m.key, pt[-40:] + " || " + u[:60]))
    return hits


@detector("courts2/HR-operative-caps-heading", "courts2", ["hr"],
          "operative verb printed in capitals on its own line (OSLOBAĐA OD OPTUŽBE, IZVANREDNO UBLAŽAVA) coded as a "
          "heading that splits the operative sentence",
          "capitals heading between a body node ending open and/or a body node opening lower case")
def _c2_hr_caps(tree):
    seq = _c2_seq(tree, ("paragraph", "note", "heading"))
    hits = []
    for i in range(1, len(seq) - 1):
        h, t = seq[i]
        if h.kind != "heading" or not _c2_caps(t, 6) or SPACED.match(t) or len(t) > 80:
            continue
        p, pt = seq[i - 1]
        m, u = seq[i + 1]
        if p.kind == "heading" or m.kind == "heading":
            continue
        if (_c2_open(pt) and len(pt) > 30) or _starts_lower(u):
            hits.append((h.s, h.key, pt[-40:] + " || " + t + " || " + u[:40]))
    return hits


# HR: a reasoning sub-heading (a topic phrase on its own line with no end stop: "U odnosu na reviziju tuženika glede
# dosuđene naknade štete ...") typed paragraph instead of heading (R-HR triage b9eb6681, draw 8).
HR_CASENO = re.compile(r"^[A-ZČĆŽŠĐ][\w-]{0,6}\.?(?:-[\w]+)?\s*\d{1,5}/\d{2,4}")
HR_SUBHEAD_NOT = re.compile(r"(?:\b(?:v\.?\s?r|dr|mr|sc|prof|čl|st|toč|t|br|al|god|tj|npr|i dr|itd)\.?|\d[\d.,/]*\.?|-|–|,)$", re.I)


@detector("courts2/HR-subheading-typed-paragraph", "courts2", ["hr"],
          "reasoning sub-heading (a short topic phrase on its own line without an end stop, e.g. 'U odnosu na reviziju "
          "tuženika glede ...') typed paragraph instead of heading",
          "one-line paragraph under reasoning, 3+ words and at most 200 characters, opening with a capital, ending "
          "without . ; : ! ? , (a parenthesis may close it), not on an abbreviation or number; the body node before it "
          "ends closed and the paragraph after it (40+ characters, not a case number) opens with a capital word; no "
          "'je'/'su' clause, no '=' signature field")
def _c2_hr_subhead(tree):
    seq = _c2_seq(tree, ("paragraph", "note", "heading", "signature"))
    anc = _c2_anc(tree)
    hits = []
    for i in range(1, len(seq) - 1):
        n, t = seq[i]
        s = t.strip()
        if n.kind != "paragraph" or "\n" in s or not (12 <= len(s) <= 200) or len(s.split()) < 3:
            continue
        if not s[:1].isupper() or "reasoning" not in anc(n):
            continue
        if s.endswith((".", ";", ":", "!", "?", ",", "…", "\"", "“", "”", "'", "»")) or HR_SUBHEAD_NOT.search(s):
            continue
        if "=" in s or re.search(r"\s(?:je|su)\s", s):  # e-signature footer field; a clause, not a topic phrase
            continue
        p, pt = seq[i - 1]
        m, u = seq[i + 1]
        if p.kind not in ("paragraph", "heading") or _c2_open(pt):
            continue
        if m.kind != "paragraph" or len(u) < 40 or not u[:1].isupper() or HR_ACR.match(u) or HR_CASENO.match(u):
            continue
        hits.append((n.s, n.key, pt[-30:] + " || " + s[:90] + " || " + u[:40]))
    return hits


# HR: a running case-number page header ("I Kž 158/91", "Rev 1962/92-2") typed paragraph (counted as body text) instead
# of note (R-HR triage 591bf18a, draw 2).
HR_RUNHEAD = re.compile(r"^(?:[IVX]{1,4}\s+)?[A-ZČĆŽŠĐ][\wčćžšđ-]{0,8}\.?(?:-[\w]{1,4})?\s*\d{1,6}/\d{2,4}(?:-\d{1,3})?\.?$")


@detector("courts2/HR-running-header-typed-paragraph", "courts2", ["hr"],
          "running case-number page header (I Kž 158/91, Rev 1962/92-2) between body text typed paragraph (counted) "
          "instead of note",
          "paragraph under facts/reasoning/operative part whose whole text is a case number of at most 30 characters")
def _c2_hr_runhead(tree):
    anc = _c2_anc(tree)
    hits = []
    for n, t in _c2_seq(tree, ("paragraph",)):
        s = t.strip()
        if len(s) <= 30 and HR_RUNHEAD.match(s) and anc(n) & {"facts", "reasoning", "operative_part"}:
            hits.append((n.s, n.key, s))
    return hits


# TR: hard-wrap cut where the wrapped line starts with a capital, digit, '(' or an ellipsis
TR_NONFINAL = re.compile(r"(?:\s(?:ve|veya|ile|ya|da|de|ki|olan|ilişkin|göre|ait|ilgili|sayılı|tarihli|ölçekli|için|gibi|kadar|"
                         r"nolu|bu|her|ise|olarak|tarih)|['’](?:n?[ıiuü]n)|[a-zçğıöşü]{2,}n[ıiuü]n|[a-zçğıöşü]{3,}(?:lı|li|lu|lü)|"
                         r"\d|\s[A-ZÇĞİÖŞÜ][A-ZÇĞİÖŞÜa-zçğıöşü]*)$")


@detector("courts2/TR-hard-wrap-split-capstart", "courts2", ["tr"],
          "paragraph cut at a hard line wrap mid-sentence where the wrapped line opens with a capital, a digit, '(' "
          "or an ellipsis (the lower-case case is TR-hard-wrap-split)",
          "body paragraph (40+ chars, last line not capitals) ending on a word that cannot end a TR sentence (ve, ile, "
          "sayılı, a genitive, a -lı adjective, a number, a proper noun); next paragraph in the same section opening "
          "capital/digit/(/… and not a list label")
def _c2_tr_cap(tree):
    anc = _c2_anc(tree)
    seq = [(n, t) for n, t in _c2_seq(tree, ("paragraph",)) if anc(n) & C2_SEC]
    hits = []
    for (n, t), (m, u) in zip(seq, seq[1:]):
        last = _c2_lines(t)[-1]
        if len(t) < 40 or _c2_caps(last, 4) or not TR_NONFINAL.search(last):
            continue
        ws = [w for w in last.split() if w[:1].isalpha()]
        if ws and sum(w[:1].isupper() for w in ws) >= 0.6 * len(ws):
            continue
        if n.parent != m.parent or _starts_lower(u) or re.match(r"^(?:\d{1,2}[.)-]|[a-zç]\))\s", u):
            continue
        if re.match(r"^(?:[" + C2_UP + r"0-9(]|…|\.\.\.)", u) and not re.match(r"^\d{1,2}[.)-]\s", u):
            hits.append((m.s, m.key, last[-40:] + " || " + u[:60]))
    return hits


# --- BR (TST) classes from the 476fe95d fresh draw
BR_VISTOS_END = re.compile(r"(?:\bn\.?\s*[º°o]\s*(?:TST-)?|\bTST-|\b(?:e\s+(?:é|são)\s+)?(?:EMBARGAD[OA]S?|EMBARGANTES?|AGRAVAD[OA]S?|"
                           r"AGRAVANTES?|RECORRID[OA]S?|RECORRENTES?|Agravad[oa]s?|Agravantes?|Recorrid[oa]s?|Recorrentes?|"
                           r"Embargad[oa]s?|Embargantes?))$")


@detector("courts2/BR-vistos-sentence-cut", "courts2", ["br"],
          "'Vistos, relatados e discutidos' sentence cut at the blank lines around the case number and each party",
          "body node ending on 'nº'/'TST-' or on a party role word (EMBARGADO, Agravado ...) with a next node")
def _c2_br_vistos(tree):
    seq = _c2_seq(tree, ("paragraph", "note", "party"))
    return [(m.s, m.key, t[-40:] + " || " + u[:40]) for (n, t), (m, u) in zip(seq, seq[1:])
            if BR_VISTOS_END.search(t.rstrip())]


@detector("courts2/BR-styled-term-cut", "courts2", ["br"],
          "a styled term (in vigilando, per relationem, a quo) or an opening quote ends the node mid-sentence; the "
          "next node starts with '. ...' or the quoted text",
          "next body node opening with punctuation + space, or a node ending on an opening quote")
def _c2_br_styled(tree):
    seq = _c2_seq(tree, ("paragraph", "note"))
    hits = []
    for (n, t), (m, u) in zip(seq, seq[1:]):
        if re.match(r"^[.,;:]\s+\S", u) or re.search(r"(?:^|[\s(:])[\"“]$", t.rstrip()):
            hits.append((m.s, m.key, t[-40:] + " || " + u[:40]))
    return hits


@detector("courts2/BR-citation-turma-cut", "courts2", ["br"],
          "citation cut where the italic chamber name (Nª Turma) starts a new node",
          "body node opening with 'Nª Turma' / 'N.ª Turma' / 'ª Turma'")
def _c2_br_turma(tree):
    seq = _c2_seq(tree, ("paragraph", "note", "heading"))
    return [(m.s, m.key, t[-40:] + " || " + u[:40]) for (n, t), (m, u) in zip(seq, seq[1:])
            if re.match(r"^(?:\d{1,2}\s*\.?\s*)?[ªº]\s*Turma\b", u)]


BR_ABBR = re.compile(r"\b(?:inc|incs|art|arts|C|c|Eg|eg|Des|Conv|Rel|Min|fl|fls|al|par)\.$")


@detector("courts2/BR-abbreviation-wrap-cut", "courts2", ["br"],
          "line wrap after an abbreviation (inc., art., do C., Eg., Rel. Des.) treated as a sentence end: the "
          "continuation opens a new node",
          "body node ending on a non-final abbreviation, next body node in the same container")
def _c2_br_abbr(tree):
    seq = _c2_seq(tree, ("paragraph", "note"))
    return [(m.s, m.key, t[-40:] + " || " + u[:40]) for (n, t), (m, u) in zip(seq, seq[1:])
            if BR_ABBR.search(t.rstrip()) and n.parent == m.parent]


BR_NUM_ALONE = re.compile(r"^(?:\d{1,2}|[IVX]{1,5})\s*[.\-–]?$")
BR_NUM_TAIL = re.compile(r"\S\s*[.;]\s+(?:\d{1,2}|[IVX]{1,5})\s*[.\-–]$")


@detector("courts2/BR-ementa-numeral-split", "courts2", ["br"],
          "ementa item numeral (1., 2., I.) split from its item: alone as a node or left at the end of the item before",
          "node whose own text is only a numeral, or ends '. N.' with the item text in the next node (V/O/T/O "
          "letters excluded)")
def _c2_br_num(tree):
    seq = _c2_seq(tree, ("paragraph", "note", "heading"))
    hits = []
    for i, (n, t) in enumerate(seq[:-1]):
        u = seq[i + 1][1]
        if BR_NUM_ALONE.match(t) and not (len(u) == 1 or (i and len(seq[i - 1][1]) == 1)):
            hits.append((n.s, n.key, t + " || " + u[:40]))
        elif BR_NUM_TAIL.search(t.rstrip()) and not BR_NUM_ALONE.match(u):
            hits.append((seq[i + 1][0].s, seq[i + 1][0].key, t[-40:] + " || " + u[:40]))
    return hits


@detector("courts2/BR-lone-dash-line-cut", "courts2", ["br"],
          "a line holding only a dash ends the node mid-sentence",
          "body node whose last own line is a lone dash, with a next body node")
def _c2_br_dash(tree):
    seq = _c2_seq(tree, ("paragraph", "note", "heading"))
    return [(m.s, m.key, t[-40:] + " || " + u[:40]) for (n, t), (m, u) in zip(seq, seq[1:])
            if _c2_lines(t)[-1] in ("-", "–", "—")]


@detector("courts2/BR-heading-merged-into-paragraph", "courts2", ["br"],
          "section headings merged into paragraphs (PRESSUPOSTOS EXTRÍNSECOS + 'Recurso tempestivo.') and the "
          "letter-spaced V O T O held as one-letter paragraph nodes",
          "paragraph with a capitals heading line (not the last) followed by a sentence line; or 3+ consecutive "
          "one-letter body nodes")
def _c2_br_headmerge(tree):
    seq = _c2_seq(tree, ("paragraph", "note", "heading"))
    hits = []
    i = 0
    while i < len(seq):
        j = i
        while j < len(seq) and len(seq[j][1]) == 1 and seq[j][1].isalpha():
            j += 1
        if j - i >= 3:
            hits.append((seq[i][0].s, seq[i][0].key, "".join(x[1] for x in seq[i:j])))
            i = j
            continue
        i += 1
    for n, t in seq:
        if n.kind != "paragraph":
            continue
        ls = tree.lines(n)
        for k in range(len(ls) - 1):
            s, nx = ls[k][1], ls[k + 1][1]
            if _c2_caps(s, 8) and len(s.split()) >= 2 and not s.endswith((",", "-", "–")) and \
                    re.match(r"^[" + C2_UP + r"][" + C2_LOW + r"]+\b", nx):
                hits.append((ls[k][0], n.key, s[:40] + " || " + nx[:40]))
                break
    return hits


@detector("courts2/BR-esignature-footer-in-paragraph", "courts2", ["br"],
          "e-signature footer ('Assinado eletronicamente por ... Juntado em') held inside a body paragraph",
          "paragraph/note with an 'Assinado eletronicamente por' line and other own text")
def _c2_br_esig(tree):
    hits = []
    for n, t in _c2_seq(tree, ("paragraph", "note")):
        ls = tree.lines(n)
        f = [(o, s) for o, s in ls if re.match(r"^Assinado eletronicamente por", s)]
        if f and len(ls) > len(f) + sum(1 for _, s in ls if s.startswith(("Juntado em", "Num.", "Documento"))):
            hits.append((f[0][0], n.key, f[0][1][:60]))
    return hits


BR_CAPS_RUN = re.compile(r"^[" + C2_UP + r"\d][" + C2_UP + r"\d ,.()/º°ª§-]{6,}")


@detector("courts2/BR-ementa-caption-cut-2", "courts2", ["br"],
          "ementa caption run cut (476fe95d variants): pieces typed heading, cut at dashes/wraps, or the office code "
          "(GMXXX/..) merged with the caption",
          "note/heading ending in an open capitals line (or ' -') whose next note/heading opens in capitals, one "
          "of them a heading; or an office-code line followed by caption lines in one node")
def _c2_br_ementa2(tree):
    seq = _c2_seq(tree, ("note", "heading"))
    hits = []
    for (n, t), (m, u) in zip(seq, seq[1:]):
        last = _c2_lines(t)[-1]
        if "heading" in (n.kind, m.kind) and _c2_caps(last, 8) and (_c2_open(last) or last.endswith((" -", " –"))) \
                and BR_CAPS_RUN.match(u) and _c2_caps(u.split(".")[0], 4):
            hits.append((m.s, m.key, last[-40:] + " || " + u[:40]))
    for n, t in seq:
        ls = _c2_lines(t)
        if len(ls) >= 2 and re.match(r"^GM[A-Z]{2,5}\s*/", ls[0]) and _c2_caps(ls[1], 10):
            hits.append((n.s, n.key, ls[0][:20] + " || " + ls[1][:40]))
    return hits


# --- courts2 TR: R-TR triage classes (PROTOCOL-V4 V4.1 rule 6; R-TR, 18 Dec 2026; sample draws at 476fe95d, e34ff1f3).
# Frozen-tree fixtures: fixtures/trees/tr-r476-NN / tr-re34-NN (test_rtr_trees.py).
def _rtr_norm(t):
    return t.translate({0x130: "I", 0x131: "i"}).upper()


RTR_ROLE = (r"(?:(?:KANUN\s+YARARINA\s+)?TEMYIZ\s+EDEN(?:LER)?(?:\s+VE\s+KARŞI\s+TARAF|\s+TARAF(?:LAR)?)?|KARŞI\s+TARAF(?:LAR)?|"
            r"(?:DIĞER\s+)?DAVA(?:CI|LI)(?:LAR)?|"
            r"(?:(?:KARAR\s+DÜZELTME|TEMYIZ|YÜRÜTMENIN\s+DURDURULMASI|ITIRAZ)\s+)?ISTEMINDE\s+BULUNAN(?:LAR)?(?:\s+TARAF(?:LAR)?)?|"
            r"ISTEMDE\s+BULUNAN(?:LAR)?|ITIRAZ\s+EDEN(?:LER)?|"
            r"(?:KARARIN\s+DÜZELTILMESINI\s+)?ISTEYEN(?:LER)?(?:\s+TARAF(?:LAR)?)?|"
            r"(?:DAVA(?:CI|LI)\s+YANINDA\s+)?MÜDAHIL(?:LER)?)")
RTR_ROLE_LINE = re.compile(r"^(?:\d+\s*-\s*)?(?:" + RTR_ROLE + r"\s*(?:\([^)]{0,40}\))?|\(\s*" + RTR_ROLE + r"\s*\))\s*:")
RTR_ROLE_BARE = re.compile(r"^" + RTR_ROLE + r"\s*$")
RTR_NUM = re.compile(r"^\d{1,2}\s*[-.)]\s*\S")
RTR_ONE = re.compile(r"(?:^|[\s:])1\s*[-.)]\s*\S")


def _rtr_header(tree, kinds):
    anc = _c2_anc(tree)
    return [(n, t) for n, t in _c2_seq(tree, kinds) if "header" in anc(n)]


@detector("courts2/TR-party-role-line-not-party", "courts2", ["tr"],
          "party role line (TEMYİZ EDEN, KARŞI TARAF, DAVACI/DAVALI(LAR), DİĞER DAVALILAR, [KARAR DÜZELTME / TEMYİZ] "
          "İSTEMİNDE BULUNAN, DAVALI YANINDA MÜDAHİL; capitals or mixed case, name present or blanked) coded as a note "
          "or paragraph (or a heading with nothing after the colon) instead of a party, or the role label alone on a node "
          "(label split over two header lines); also TEMYİZ EDEN TARAFLAR, Kanun Yararına Temyiz Eden, KARARIN "
          "DÜZELTİLMESİNİ İSTEYEN, (DAVALILAR) :",
          "header note/paragraph/heading node whose own text opens with a TR party role label and a colon (headings with "
          "content after the colon are TR-party-line-heading), or is a bare role label")
def _rtr_role_note(tree):
    hits = []
    for n, t in _rtr_header(tree, ("note", "paragraph", "heading")):
        u = _rtr_norm(t)
        if RTR_ROLE_BARE.match(u) or (RTR_ROLE_LINE.match(u) and not (n.kind == "heading" and TR_PARTY_LINE.match(t))):
            hits.append((n.s, n.key, t[:80]))
    return hits


@detector("courts2/TR-numbered-party-list-item-own-node", "courts2", ["tr"],
          "numbered multi-party list ('DAVALILAR : 1- ... / 2- ... / 3- ...'): items 2-, 3-, ... held as their own "
          "note/heading/paragraph nodes instead of in the party",
          "header non-party node opening 'N-' whose previous non-counsel header node holds item 1- or another N- item")
def _rtr_num_party(tree):
    seq = [(n, t) for n, t in _rtr_header(tree, ("note", "heading", "paragraph", "party"))
           if not _rtr_norm(t).startswith("VEKIL")]
    hits = []
    for (p, pt), (m, u) in zip(seq, seq[1:]):
        if m.kind != "party" and RTR_NUM.match(u) and (RTR_ONE.search(pt) or RTR_NUM.match(pt)):
            hits.append((m.s, m.key, pt[-40:] + " || " + u[:60]))
    return hits


@detector("courts2/TR-counsel-line-overjoins-party", "courts2", ["tr"],
          "counsel line (VEKİLİ / VEKİLLERİ) and the next party line ('(DAVALI YANINDA MÜDAHİL) ...', 'KARŞI TARAF ...') "
          "merged into one header node",
          "header node opening with VEKİL whose later own line opens with a TR party role label")
def _rtr_counsel_join(tree):
    hits = []
    for n, t in _rtr_header(tree, ("note", "paragraph", "heading", "party")):
        ls = _c2_lines(t)
        if len(ls) > 1 and _rtr_norm(ls[0]).startswith("VEKIL") and any(
                RTR_ROLE_LINE.match(_rtr_norm(x)) or re.match(r"^\(\s*" + RTR_ROLE + r"\s*\)", _rtr_norm(x))
                for x in ls[1:]):
            hits.append((n.s, n.key, " / ".join(ls)[:100]))
    return hits


RTR_Q = (("“", "”"), ("''", None), ('"', None))
RTR_TAIL = re.compile(r"^\s*[,.;]?\s*[" + C2_LOW + r"]")


def _rtr_open(t, q):
    o, c = q
    return t.count(o) > t.count(c) if c else t.replace("'''", "''").count(o) % 2 == 1


@detector("courts2/TR-quote-cuts-framing-sentence", "courts2", ["tr"],
          "a quotation (provision, regulation, court passage) running over several source lines cuts its framing "
          "sentence: the node opening the quote and the node closing it ('...\" hükmü yer almaktadır', '\" şeklinde') "
          "are different nodes",
          "body node with an unclosed quote whose closing quote, in a later node within 60, is followed by a "
          "lower-case continuation")
def _rtr_quote(tree):
    anc = _c2_anc(tree)
    seq = [(n, t) for n, t in _c2_seq(tree, ("paragraph", "note", "heading")) if "header" not in anc(n)]
    hits, seen = [], set()
    for o, c in RTR_Q:
        op = None
        for i, (b, bt) in enumerate(seq):
            x = bt.replace("'''", "''")
            if c:
                d = x.count(o) - x.count(c)
                opens, closes = d > 0, d < 0
            else:
                opens = closes = x.count(o) % 2 == 1
            if op is not None and i - op > 60:
                op = None
            if op is None:
                if opens:
                    op = i
                continue
            if closes:
                tail = x[x.rfind(c or o) + len(c or o):]
                if RTR_TAIL.match(tail) and b.key not in seen:
                    seen.add(b.key)
                    hits.append((b.s, b.key, seq[op][1][-40:] + " || " + bt[-60:]))
                op = None
    return hits


def _rtr_shape(t):
    s = t.strip()
    if len(s) > 90 or "\n" in s:
        return None
    letters = [c for c in s if c.isalpha()]
    if s.endswith(":") and letters and sum(c.isupper() for c in letters) >= 0.7 * len(letters) and len(s) <= 80:
        return "capscolon"
    if re.match(r"^\d+\s*-\s*[" + C2_UP + r"]", s) and s[-1] not in ".,;:" and len(s.split()) <= 12:
        return "numtitle"
    return None


@detector("courts2/TR-subheading-typed-paragraph", "courts2", ["tr"],
          "body sub-heading ('MADDİ OLAY ve İLGİLİ MEVZUAT:', '3- Kodlama ...') coded as a paragraph while a sibling "
          "sub-heading of the same shape in the same tree is a heading",
          "body paragraph of heading shape (short capitals line ending ':' or 'N- Title' without end punctuation) "
          "when a heading node of that shape exists in the tree body")
def _rtr_subhead(tree):
    anc = _c2_anc(tree)
    body = [(n, t, _rtr_shape(t)) for n, t in _c2_seq(tree, ("paragraph", "heading")) if "header" not in anc(n)]
    head = {sh for n, t, sh in body if sh and n.kind == "heading"}
    return [(n.s, n.key, t[:80]) for n, t, sh in body if sh in head and n.kind == "paragraph"]



class Blobs:
    def __init__(self, shard):
        self.dir = os.path.join(shard, "blobs")
        self.tar = None

    def __call__(self, sha):
        p = os.path.join(self.dir, sha)
        if os.path.exists(p):
            with open(p, "rb") as f:
                return f.read()
        tp = os.path.join(self.dir, "blobs.tar.gz")
        if os.path.exists(tp):
            if self.tar is None:
                self.tar = {}
                with tarfile.open(tp) as tf:
                    for m in tf.getmembers():
                        if m.isfile():
                            self.tar[os.path.basename(m.name)] = tf.extractfile(m).read()
            return self.tar.get(sha)
        return None


def _open(p):
    if os.path.exists(p):
        return open(p, encoding="utf-8")
    if os.path.exists(p + ".gz"):
        return io.TextIOWrapper(gzip.open(p + ".gz"), encoding="utf-8")
    return None


def iter_trees(shard):
    f = _open(os.path.join(shard, "tables", "node.jsonl"))
    if f is None:
        return
    cur, tid = [], None
    with f:
        for line in f:
            r = json.loads(line)
            if r.get("tree_id") != tid and cur:
                yield cur
                cur = []
            tid = r.get("tree_id")
            cur.append(r)
    if cur:
        yield cur


def doc_ids(shard):
    out = {}
    f = _open(os.path.join(shard, "tables", "decision.jsonl"))
    if f:
        with f:
            for line in f:
                r = json.loads(line)
                out[r["tree_id"]] = (r.get("decision_id") or "", r.get("court_id") or "")
    return out


def shards(root):
    if os.path.exists(os.path.join(root, "tables", "node.jsonl")) or os.path.exists(os.path.join(root, "tables", "node.jsonl.gz")):
        return [root]
    out = []
    root = root.rstrip(os.sep)
    for dp, dns, fns in os.walk(root):
        if any(os.path.exists(os.path.join(dp, "tables", f)) for f in ("node.jsonl", "node.jsonl.gz")):
            out.append(dp)
            dns[:] = []
        elif dp.count(os.sep) - root.count(os.sep) >= 4:
            dns[:] = []
        else:
            dns[:] = [d for d in dns if d not in ("blobs", "tables")]
    return sorted(out)


def classes_for(family, only=None):
    cs = [c for c in REG.values() if c["family"] == family]
    if only:
        cs = [c for c in cs if c["id"] in only or c["id"].split("/", 1)[1] in only]
    return cs


def detect_tree(family, rows, blob, doc="", unit="", only=None, countries=None):
    """All class hits in one tree: [(class_id, offset, node_key, excerpt)]. blob(sha) -> bytes."""
    tree = Tree(rows, blob, doc, unit)
    out = []
    for c in classes_for(family, only):
        if tree.cc not in c["countries"] and not (countries and tree.cc in countries):
            continue
        for off, key, ex in c["fn"](tree) or []:
            out.append((c["id"], off, key, ex))
    return tree, out


def scan_shard(args):
    """Per tree: (tree_id, country, hits).  The aggregator counts each tree id once (stores often hold A and B)."""
    shard, family, only, countries = args
    blob = Blobs(shard)
    ids = doc_ids(shard)
    out = []
    for rows in iter_trees(shard):
        tid = rows[0].get("tree_id", "")
        did, court = ids.get(tid, ("", ""))
        try:
            tree, hs = detect_tree(family, rows, blob, did, court, only, countries)
        except Exception as e:  # a tree the detector cannot read is counted, never skipped silently
            out.append((tid, "??", [dict(cls="ERROR", cc="??", doc=did or tid, tree_id=tid, node_key="", offset=-1,
                                         excerpt=repr(e)[:200], shard=shard)]))
            continue
        if countries and tree.cc not in countries:
            continue
        nodes = {n.key: n for n in tree.seq}
        out.append((tid, tree.cc, [dict(cls=cid, cc=tree.cc, doc=tree.doc, tree_id=tid, node_key=key, offset=off,
                                        excerpt=ex[:200], shard=shard,
                                        context=tree.excerpt(off, sha=nodes[key].sha if key in nodes else None))
                                   for cid, off, key, ex in hs]))
    return out


def main(argv=None):
    import argparse
    from multiprocessing import Pool
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("roots", nargs="+")
    ap.add_argument("--family", required=True)
    ap.add_argument("--classes", default="")
    ap.add_argument("--countries", default="")
    ap.add_argument("--procs", type=int, default=8)
    ap.add_argument("--out", required=True)
    ap.add_argument("--hits", default="")
    ap.add_argument("--sample", type=int, default=30)
    ap.add_argument("--seed", type=int, default=20261218)
    ap.add_argument("--build", default="", help="free text naming the build (commit, store path) for the record")
    a = ap.parse_args(argv)
    only = set(x for x in a.classes.split(",") if x) or None
    ccs = set(x for x in a.countries.split(",") if x) or None
    sh = [s for r in a.roots for s in shards(r)]
    tot = {"trees": collections.Counter(), "docs": collections.Counter(), "inst": collections.Counter(), "errors": 0,
           "dup_trees": 0}
    hits, seen_t = [], set()
    with Pool(a.procs) as pool:
        for res in pool.imap_unordered(scan_shard, [(s, a.family, only, ccs) for s in sh]):
            for tid, cc, hs in res:
                if tid in seen_t:
                    tot["dup_trees"] += 1
                    continue
                seen_t.add(tid)
                if cc == "??" and hs and hs[0]["cls"] == "ERROR":
                    tot["errors"] += 1
                    hits.extend(hs)
                    continue
                tot["trees"][cc] += 1
                for cid in {h["cls"] for h in hs}:
                    tot["docs"][(cid, cc)] += 1
                for h in hs:
                    tot["inst"][(h["cls"], cc)] += 1
                hits.extend(hs)
    rnd = random.Random(a.seed)
    out = {"family": a.family, "build": a.build, "roots": a.roots, "shards": len(sh), "errors": tot["errors"],
           "duplicate_trees_skipped": tot["dup_trees"],
           "trees_by_country": dict(tot["trees"]), "classes": {}}
    for c in classes_for(a.family, only):
        per = {}
        for cc in sorted(set(c["countries"]) | ({k[1] for k in tot["docs"] if k[0] == c["id"]})):
            if tot["trees"].get(cc):
                per[cc] = {"trees": tot["trees"][cc], "docs": tot["docs"].get((c["id"], cc), 0),
                           "instances": tot["inst"].get((c["id"], cc), 0)}
        hs = [h for h in hits if h["cls"] == c["id"]]
        bydoc = {}
        for h in hs:
            bydoc.setdefault(h["doc"], h)
        docs = sorted(bydoc)
        samp = [bydoc[d] for d in rnd.sample(docs, min(a.sample, len(docs)))]
        out["classes"][c["id"]] = {"desc": c["desc"], "shape": c["shape"], "counts": per,
                                   "sample": [{k: h[k] for k in ("doc", "offset", "excerpt", "context")} for h in samp]}
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    if a.hits:
        with open(a.hits, "w", encoding="utf-8") as f:
            for h in hits:
                f.write(json.dumps(h, ensure_ascii=False) + "\n")
    for cid, v in out["classes"].items():
        print(cid, " ".join("%s:%d/%d(%d)" % (cc, x["docs"], x["trees"], x["instances"]) for cc, x in v["counts"].items()))
    print("shards", len(sh), "errors", tot["errors"], "duplicate trees skipped", tot["dup_trees"])


if __name__ == "__main__":
    main()
