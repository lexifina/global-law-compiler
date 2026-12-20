# detector-id: wording,figures,numbering,outdated,names,refs,notes,eu engine: 6d35a6181f9246b2e363139efb373cac4e68733c
# From our linting engine, common.py. It needs the rest of the engine to run.
"""Shared pieces of the detectors: index I/O, a provision's designation structure, fault rows (SPEC.md)."""
from __future__ import annotations

import hashlib
import json
import os
import re
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

from lawlint.grammars.loader import label_style, label_value, norm_label, roman_val

INDEX = Path(os.environ.get("LAWLINT_INDEX", "/data/lint/index"))
RESULTS = Path(os.environ.get("LAWLINT_RESULTS", "/data/lint/results"))
VERSION = "0.1"
AS_OF = os.environ.get("LAWLINT_AS_OF") or date.today().isoformat()

# path codes (index provisions.path "code:label"): numbered units vs containers. Codes not listed fall back to "the first
# element with a digit in its label that is not a container".
TOP_CODES = {"art", "article", "sec", "section_en", "s", "reg", "rule", "par", "paragraf", "§", "artikel", "articol",
             "clanek", "článek", "cl", "čl", "clen", "člen", "clan", "član", "madde", "artigo", "articulo", "artículo",
             "articolo", "artykul", "cikk", "pykala", "pants", "straipsnis", "arthro", "statya", "neni", "nen", "item_top", "a",
             "clanak"}
CONTAINERS = {"part", "chapter", "chap", "ch", "title", "tit", "book", "division", "div", "subdivision", "subdiv", "hlava",
              "dil", "díl", "cast", "část", "oddil", "oddíl", "pododdil", "titlu", "capitol", "sectiunea", "secţiunea",
              "secțiunea", "subsectiunea", "livre", "titre", "chapitre", "section", "sous-section", "paragraphe",
              "subsection_fr", "partie", "teil", "abschnitt", "unterabschnitt", "kapitel", "buch", "titel", "glava",
              "poglavje", "razdel", "dio", "odjeljak", "pododjeljak", "rozdzial", "dzial", "oddzial", "libro", "titulo",
              "capitulo", "seccion", "subseccion", "heading", "group", "pt_container", "hl", "kap", "abs_container"}
SERIES = {"ann", "app", "annex", "annexe", "anexa", "anexo", "anhang", "anlage", "schedule", "sch", "appendix", "priloha", "příloha",
          "prilog", "priloga", "aneks", "zalacznik", "table", "form", "ek", "da", "dt", "df", "dd", "transitional",
          "disposicion", "disposición", "supplementary", "protocol", "annex_part"}
TERM = re.compile(r'["“‘«„]([^"”’»“\n]{2,60})["”’»“]')
TERM_HINT = re.compile(r'["“‘«„][^"”’»“\n]{2,60}["”’»“]\s*,?\s*(?:means|includes|has the meaning|shall mean|se rozumí|'
                       r'înseamnă|reprezintă|s\'entend|désigne|bezeichnet|ist|significa|entende-se|oznacza|pomeni|znači)', re.I)
INLINE_LAB = re.compile(r"\(\s*([0-9]{1,3}[A-Za-z]{0,2}|[a-z]{1,4}|[A-Z]{1,2})\s*\)|(?<![\w(])([a-z]|[0-9]{1,3})\)")
NONBODY_CODES = {"pre", "preamble", "preambul", "preambula", "sig", "signature", "podpis", "visa", "title", "titl", "heading",
                 "ingress", "schluss", "long-title", "short-title", "formula", "intro", "hyrj", "ann", "annex", "sch",
                 "schedule", "anexa", "anexo", "anhang", "anlage", "priloha", "prilog", "app", "appendix", "nota", "note"}
ODD_CODES = {"legiarti", "unknown", "unnumbered", "item_unknown"}   # units the index holds without their printed number
HEADPFX = re.compile(r"^\s*(?:#+\s*)?(?:§{1,2}|Art(?:ikel|icle|ículo|igo|icolo|\.)?|Section|Sec\.|Článek|Čl\.|Član|Член|Чл\.|Neni)\s*"
                     r"\d+\w*\.?\s*(?:[-–—:]\s*)?(?=\(\s*\w{1,4}\s*\))", re.I)
UNIT_HEAD = re.compile(r"^\s*#*\s*\d+[A-Za-z]{0,2}\.\s+[^\W\d_][^\n]{0,60}(?<![.:;,—–-])\s*$")
LINE_NUM = re.compile(r"(?m)^\s*(?:[-*>]\s+)?(\d{1,4})\.\s")       # '549. ...': a numbered paragraph printed
QUOTE_OPEN = re.compile(r'^\s*[“"‘«„]')
LEAD = [  # (wrap, regex): a designation at the start of a line
    ("()", re.compile(r"^\s*(?:[-*>]\s+)*\(\s*([0-9]{1,3}[A-Za-z]{0,2}|[a-z]{1,4}|[A-Z]{1,2})\s*\)(?!(?:bis|ter|quater|quinquies|sexies|septies|octies|novies|nonies|decies)\b)\s*")),
    (")", re.compile(r"^\s*(?:[-*>]\s+)*([0-9]{1,3}|[a-z]{1,3})\)\s+")),
    (".", re.compile(r"^\s*(?:[-*>]\s+)*([0-9]{1,3})\.\s+(?=\S)(?!\d)")),
    ("°", re.compile(r"^\s*(?:[-*>]\s+)*([0-9]{1,3})\s?[°º]\s*")),
]


def sha16(*parts) -> str:
    return hashlib.sha1("\x1f".join(str(p) for p in parts).encode("utf-8")).hexdigest()[:16]


def read_meta(cc: str) -> dict:
    p = INDEX / cc / "META.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def read_acts(cc: str) -> dict:
    """acts.parquet, with index/<cc>/status.parquet (lane L13, official status) preferred where confidence >= 0.9."""
    t = pq.read_table(INDEX / cc / "acts.parquet")
    acts = {r["act_id"]: r for r in t.to_pylist()}
    sp = INDEX / cc / "status.parquet"
    if sp.exists():
        for r in pq.read_table(sp).to_pylist():
            a = acts.get(r.get("act_id"))
            if a is not None and (r.get("confidence") or 0) >= 0.9 and r.get("status"):
                a["status"] = r["status"]
                a["status_source"] = "official"
                if r.get("in_force_to"):
                    a["in_force_to"] = r["in_force_to"]
                if r.get("in_force_from") and not a.get("in_force_from"):
                    a["in_force_from"] = r["in_force_from"]
    return acts


def read_quality(cc: str) -> dict:
    """index/<cc>/quality.parquet (lane L6) overrides provisions.quality where present: {prov_id: (quality, score)}."""
    p = INDEX / cc / "quality.parquet"
    if not p.exists():
        return {}
    t = pq.read_table(p, columns=["prov_id", "quality", "quality_score"])
    return {a: (b, c) for a, b, c in zip(*(t.column(i).to_pylist() for i in range(3)))}


PROV_COLS = ["prov_id", "act_id", "seq", "path", "label_raw", "heading", "text", "in_force_from", "in_force_to", "file",
             "line_start", "line_end", "quality", "quality_score"]


def iter_act_bundles(cc: str, batch_rows: int = 50_000):
    """(act_id, [rows]) in seq order. Reads provisions.parquet in batches; when the file is not grouped by act it is
    sorted first (polars)."""
    path = INDEX / cc / "provisions.parquet"
    pf = pq.ParquetFile(path)
    cols = [c for c in PROV_COLS if c in pf.schema_arrow.names]
    # grouped? act_id never reappears after another act started
    seen, last, grouped = set(), None, True
    for b in pf.iter_batches(batch_size=200_000, columns=["act_id"]):
        for a in b.column(0).to_pylist():
            if a != last:
                if a in seen:
                    grouped = False
                    break
                seen.add(a)
                last = a
        if not grouped:
            break
    if grouped:
        batches = pf.iter_batches(batch_size=batch_rows, columns=cols)
    else:
        import polars as pl
        df = pl.read_parquet(path, columns=cols).sort(["act_id", "seq"])
        batches = df.to_arrow().to_batches(max_chunksize=batch_rows)
    qual = read_quality(cc)
    cur, rows = None, []
    for b in batches:
        for r in b.to_pylist():
            if qual and r["prov_id"] in qual:
                r["quality"], r["quality_score"] = qual[r["prov_id"]]
            if r["act_id"] != cur:
                if rows:
                    yield cur, sorted(rows, key=lambda x: (x.get("seq") is None, x.get("seq")))
                cur, rows = r["act_id"], []
            rows.append(r)
    if rows:
        yield cur, sorted(rows, key=lambda x: (x.get("seq") is None, x.get("seq")))


# ------------------------------------------------------------------------------------------------ paths
def split_el(el: str):
    code, _, lab = str(el).partition(":")
    if not _:
        return "", code
    return code.lower(), re.sub(r"~\d+$", "", lab)      # 'sec:1~2': the index's second unit printed '1'



def top_pos(path) -> int | None:
    path = list(path or [])
    hits = [i for i, el in enumerate(path) if split_el(el)[0] in TOP_CODES]
    if hits:
        return hits[-1]                       # '§ 13' inside 'Artikel 3': the paragraph is the unit
    for i, el in enumerate(path):
        code, lab = split_el(el)
        if code not in CONTAINERS and code not in SERIES and re.search(r"\d", lab):
            return i
    return None


def series_key(path, tp) -> tuple:
    """containers that start a separately numbered series (an annex, a schedule, a transitional block)."""
    out = []
    for el in list(path or [])[:tp]:
        code, lab = split_el(el)
        if code in SERIES or code in TOP_CODES or any(code.startswith(s) for s in ("annex", "anex", "sched", "append", "prilo", "anhang", "anlage", "disp")):
            out.append(el)
    return tuple(out)


def render_path(path, tp=None) -> str:
    path = list(path or [])
    if tp is None:
        tp = top_pos(path) or 0
    els = path[tp:] if tp < len(path) else path
    if not els:
        return ""
    code, lab = split_el(els[0])
    s = f"{code} {lab}".strip()
    for el in els[1:]:
        s += f"({split_el(el)[1]})"
    return s


# ------------------------------------------------------------------------------------------------ structure
@dataclass
class Desig:
    line: int
    wrap: str
    label: str           # normalised
    style: str
    value: int | None
    path: tuple          # labels from the outermost list down to this one


@dataclass
class Structure:
    desigs: list = field(default_factory=list)
    gaps: list = field(default_factory=list)      # (before Desig, skipped label, after Desig)
    dups: list = field(default_factory=list)      # (first Desig, second Desig)
    tuples: set = field(default_factory=set)       # every designation path


def _styles(lab: str, wrap: str):
    if re.fullmatch(r"\d+[A-Za-z]{0,2}", lab):
        return ["num"]
    if re.fullmatch(r"[ivxl]+", lab) and roman_val(lab):
        return ["lower", "roman"] if len(lab) == 1 else ["roman", "lower"] if len(set(lab)) > 1 or lab in ("ii", "iii") else ["roman"]
    if re.fullmatch(r"[a-z]{1,3}", lab):
        return ["lower"]
    if re.fullmatch(r"[A-Z]{1,2}", lab):
        return ["upper"]
    return []


def _val(lab: str, style: str):
    if style == "num":
        m = re.match(r"\d+", lab)
        return int(m.group(0)) if m and lab.isdigit() else None
    return label_value(lab.lower() if style != "upper" else lab, style if style != "upper" else "lower")


def parse_structure(lines) -> Structure:
    """the designations printed at the start of lines ('(1)', '(a)', '(i)', 'a)', '1.', '1°') as nested lists; gaps
    ('(2)' then '(4)') and duplicates (two '(b)' in one list). Lines inside quotations (amending text) are skipped."""
    st = Structure()
    stack = []   # open lists: dict(wrap, style, last Desig)
    for i, line in enumerate(lines):
        if QUOTE_OPEN.match(line):
            continue
        if i == 0 and UNIT_HEAD.match(line):
            continue                                   # the unit's own heading ('4. Fees', '# 145. Major transactions')
        h = HEADPFX.match(line)
        if h and h.end() < len(line):
            line = line[h.end():]
        for wrap, rx in LEAD:
            m = rx.match(line)
            if m:
                break
        else:
            continue
        raw = m.group(1)
        lab = raw
        cands = _styles(lab, wrap)
        if not cands:
            continue
        placed = None
        # continue the deepest open list it fits (same wrap and style, value after or equal to the last)
        for k in range(len(stack) - 1, -1, -1):
            L = stack[k]
            if L["wrap"] != wrap:
                continue
            for s in cands:
                if s != L["style"]:
                    continue
                v = _val(lab, s)
                lv = L["last"].value
                if v is None or lv is None:
                    continue
                if v == lv and s == "lower" and "roman" in cands and _val(lab, "roman") == 1:
                    continue                           # '(i)' after '(i)': a Roman list under the letter, not a second (i)
                if v == lv + 1 or v == lv or (lv + 1 < v <= lv + 3):
                    placed = (k, s, v)
                    break
            if placed:
                break
            # a list can only be continued if it is the deepest one with this wrap and style; an outer list with a value
            # far off is not ours
        if placed is None:
            # a new list starts at 1 / a / i; one that starts mid-way and fits no open list is noise (a wrapped
            # citation, a page number)
            s = next((c for c in cands if _val(lab, c) == 1), None)
            if s is None:
                if cands == ["num"] and not any(L["style"] == "num" and L["wrap"] == wrap for L in stack):
                    # '(3)' with no numbered list open (the unit's first line holds '(1)' inline): the outer list
                    stack.clear()
                    v = _val(lab, "num")
                    if v is None:
                        continue
                    d = Desig(i, wrap, norm_label(lab), "num", v, (norm_label(lab),))
                    stack.append({"wrap": wrap, "style": "num", "last": d, "first": None})
                    st.desigs.append(d)
                    st.tuples.add(d.path)
                continue
            v = 1
            if stack and stack[-1]["wrap"] == wrap and stack[-1]["style"] == s and stack[-1].get("first") is not None:
                L = stack[-1]
                prev_line = next((lines[j] for j in range(i - 1, -1, -1) if lines[j].strip()), "")
                if False and any(rx.match(prev_line) for _, rx in LEAD):   # restarts are second lists
                    # a list that starts again at (a) with no parent designation between: two (a)
                    d = Desig(i, wrap, norm_label(lab), s, v, L["first"].path)
                    st.dups.append((L["first"], d))
                    L["last"] = d
                    st.desigs.append(d)
                    continue
            parent = stack[-1]["last"].path if stack else ()
            d = Desig(i, wrap, norm_label(lab), s, v, parent + (norm_label(lab),))
            stack.append({"wrap": wrap, "style": s, "last": d, "first": d})
            st.desigs.append(d)
            st.tuples.add(d.path)
            continue
        k, s, v = placed
        del stack[k + 1:]
        L = stack[k]
        prev = L["last"]
        parent = prev.path[:-1]
        d = Desig(i, wrap, norm_label(lab), s, v, parent + (norm_label(lab),))
        if v == prev.value:
            st.dups.append((prev, d))
        elif v > prev.value + 1:
            for sv in range(prev.value + 1, v):
                st.gaps.append((prev, _label_of(sv, s), d))
        L["last"] = d
        st.desigs.append(d)
        st.tuples.add(d.path)
    return st


def _label_of(v: int, style: str) -> str:
    if style == "num":
        return str(v)
    if style == "lower":
        return chr(96 + v) if v <= 26 else chr(96 + (v - 1) % 26 + 1) * ((v - 1) // 26 + 1)
    if style == "upper":
        return chr(64 + v)
    if style == "roman":
        out, n = "", v
        for val, sym in ((1000, "m"), (900, "cm"), (500, "d"), (400, "cd"), (100, "c"), (90, "xc"), (50, "l"), (40, "xl"),
                         (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")):
            while n >= val:
                out += sym
                n -= val
        return out
    return str(v)


def unit_text(rows) -> tuple[str, list]:
    """the text of a numbered unit from its rows (finest held level): each row's label_raw is put back when the text does
    not start with it. Returns (text, [(row index, char start)])."""
    parts, offs, pos = [], [], 0
    for k, r in enumerate(rows):
        t = r.get("text") or ""
        lab = (r.get("label_raw") or "").strip()
        if lab and not t.lstrip().startswith(lab) and k > 0:
            t = f"{lab} {t}"
        offs.append((k, pos))
        parts.append(t)
        pos += len(t) + 1
    return "\n".join(parts), offs


UNIT_FAMILY = {  # pack levels and index path codes that name the same kind of numbered unit
    "sec": "sec", "s": "sec", "section": "sec", "section_en": "sec",
    "art": "art", "a": "art", "article": "art", "artikel": "art", "articol": "art", "clanek": "art", "článek": "art",
    "cl": "art", "čl": "art", "clen": "art", "člen": "art", "clan": "art", "član": "art", "artigo": "art",
    "articulo": "art", "artículo": "art", "articolo": "art", "artykul": "art", "cikk": "art", "arthro": "art",
    "madde": "art", "neni": "art", "straipsnis": "art", "pants": "art", "statya": "art", "clanak": "art",
    "reg": "reg", "regulation": "reg", "rule": "rule", "r": "rule",
    "par": "par", "§": "par", "paragraf": "par", "p": "par",
}
FAMS = {("art",), ("sec",), ("par",), ("reg",), ("rule",)}


def unit_family(code: str) -> str:
    return UNIT_FAMILY.get(str(code).lower(), str(code).lower())


def main_key(st: dict, fam: str | None, label: str):
    """the key of a unit of the act's main series: (('art',), '5') when the act numbers two series, ((), '5') else."""
    if ((), label) in st["tops"]:
        return ((), label)
    if fam:
        return ((fam,), label)
    for k in st["tops"]:
        if k[1] == label and len(k[0]) == 1 and k[0] in FAMS:
            return k
    return ((), label)


def unit_groups(rows):
    """[(key, tp, [rows])] in order: rows grouped by their numbered unit. A row that repeats a unit's own path (the
    index keeps the path and marks the prov_id '~2') starts a second unit with that label."""
    out, latest = [], {}
    for r in rows:
        path = list(r.get("path") or [])
        tp = top_pos(path)
        if tp is None:
            continue
        key = tuple(path[:tp + 1])
        g = latest.get(key)
        if g is None or (len(path) == tp + 1 and g[2] and any(len(x.get("path") or []) == tp + 1 for x in g[2])):
            g = (key, tp, [])
            out.append(g)
            latest[key] = g
        g[2].append(r)
    return out


# ------------------------------------------------------------------------------------------------ act structure (pass 1)
@dataclass
class TopUnit:
    label: str
    code: str
    prov_id: str
    series: tuple
    inactive: bool
    in_force_to: str | None
    tuples: set
    text_head: str
    seq: int
    terms: frozenset = frozenset()
    labs: frozenset = frozenset()      # every '(x)' printed anywhere in the unit
    size: int = 0
    amending: bool = False             # the unit amends another act: its points are not its own structure


def act_struct(act_id, rows, pack, as_of=AS_OF) -> dict:
    """{'tops': {(series, label): [TopUnit...]}, 'codes': set, 'max': int, 'n': int, 'ok': share of ok rows}."""
    tops = defaultdict(list)
    codes = set()
    codes_all = {unit_family(split_el(list(r["path"])[top_pos(r["path"])])[0]) for r in rows
                 if r.get("path") and top_pos(r["path"]) is not None}
    nums = []
    ok = sum(1 for r in rows if (r.get("quality") or "ok") == "ok") / max(1, len(rows))
    for key, tp, grows in unit_groups(rows):
        grp = [(r, tp) for r in grows]
        r0 = grp[0][0]
        code, lab = split_el(key[-1])
        codes.add(code)
        lab_n = norm_label(lab)
        ser = series_key(key, tp)
        text, _ = unit_text([g[0] for g in grp])
        head = text[:300]
        to = r0.get("in_force_to")
        inactive = pack.is_placeholder(text) if len(text) < 600 else False
        if to and str(to)[:10] <= as_of:
            inactive = True
        tuples = set()
        for r, _tp in grp:
            sub = tuple(norm_label(split_el(e)[1]) for e in list(r.get("path") or [])[tp + 1:])
            if sub:
                for k in range(1, len(sub) + 1):
                    tuples.add(sub[:k])
        tuples |= parse_structure(text.split("\n")).tuples
        terms = frozenset(t.strip().lower() for t in TERM.findall(text)[:400]) | {"\x00" + text.lower()} \
            if TERM_HINT.search(text) else frozenset()
        labs = frozenset([norm_label(a or b) for a, b in INLINE_LAB.findall(_cites_out(pack, text))]
                         + LINE_NUM.findall(text))
        kser = ser + (unit_family(code),) if len(codes_all) > 1 else ser
        tops[(kser, lab_n)].append(TopUnit(lab_n, code, r0["prov_id"], kser, inactive, to, tuples, head, r0.get("seq") or 0,
                                          terms, labs, len(text), bool(pack.amend_rx and pack.amend_rx.search(text))))
        if not ser and re.fullmatch(r"\d+", lab_n):
            nums.append(int(lab_n))
    prefixes = {re.match(r"[a-z*]*", lab).group(0) for (ser, lab) in tops if not ser or ser[-1:] in FAMS}
    odd = sum(1 for r in rows if r.get("path") and (split_el(r["path"][0])[0] in ODD_CODES))
    body = [r for r in rows if r.get("path") and split_el(r["path"][0])[0] not in NONBODY_CODES]
    loose = sum(len(r.get("text") or "") for r in body if top_pos(r["path"]) is None)
    whole = sum(len(r.get("text") or "") for r in body) or 1
    if loose / whole > 0.1:
        odd += 1                                      # a tenth of the body is held as unnumbered text
    return {"tops": dict(tops), "codes": codes, "prefixes": prefixes, "odd": odd, "max": max(nums) if nums else 0, "n": sum(len(v) for v in tops.values()), "ok": ok}


def _strip_label(text: str, r0) -> str:
    t = text.strip()
    t = re.sub(r"^#+\s*", "", t)
    lab = (r0.get("label_raw") or "").strip()
    if lab and t.startswith(lab):
        t = t[len(lab):]
    t = re.sub(r"^\s*(?:[§]+|\w{1,12}\.?)\s*[\dA-Za-z]{0,6}[.:\-–—)]*\s*", "", t, count=1) if len(t) < 400 else t
    return t.strip()


_CITE_OUT = {}


def _cites_out(pack, text):
    """the text without '(x)' labels that follow a unit word (those are citations, not the unit's own designations)."""
    rx = _CITE_OUT.get(pack.lang)
    if rx is None:
        import regex
        rx = _CITE_OUT[pack.lang] = regex.compile(
            pack.expand("{{UNITS}}") + r"\s*(?:\(\w{1,4}\)\s*(?:,|and|or|to|-|–)?\s*)+", regex.I | regex.V0)
    return rx.sub(" ", text)


def has_sub(tuples: set, sub: tuple) -> bool:
    """the cited sub-path is printed: its labels appear in order in one held designation path."""
    if not sub:
        return True
    for t in tuples:
        k = 0
        for x in t:
            if k < len(sub) and x == sub[k]:
                k += 1
        if k == len(sub):
            return True
    return False


# ------------------------------------------------------------------------------------------------ faults
FAMILY = {"danglingRef": "reference", "refToInactive": "reference", "wrongReference": "reference",
          "failedAmendment": "reference", "duplicateDesignation": "numbering", "designationGap": "numbering",
          "figureSlip": "wording", "punctuation": "wording", "extraWord": "wording", "expired": "outdated",
          "staleName": "outdated", "heldUnconstitutional": "outdated"}
FAULT_SCHEMA = pa.schema([
    ("id", pa.string()), ("family", pa.string()), ("kind", pa.string()), ("basis", pa.string()),
    ("citation", pa.string()), ("official_url", pa.string()), ("words", pa.string()), ("target_citation", pa.string()),
    ("explanation", pa.string()), ("evidence", pa.string()), ("detector", pa.string()), ("detector_version", pa.string()),
    ("lean_decl", pa.string()), ("as_of", pa.string()), ("corpus_commit", pa.string()), ("second_route", pa.string()),
    ("state", pa.string()), ("publishable", pa.bool_()), ("measured_precision", pa.float64()), ("prov_id", pa.string()), ("act_id", pa.string()), ("file", pa.string()),
    ("line_start", pa.int64()), ("cc", pa.string())])


def fault(kind, row, act, words, explanation, evidence, detector, basis="mechanical", target_citation=None, meta=None,
          cc=""):
    words = words.strip()
    title = (act or {}).get("title") or row["act_id"]
    return {
        "id": sha16(kind, row["prov_id"], words),
        "family": FAMILY[kind], "kind": kind, "basis": basis,
        "citation": f"{title}, {render_path(row.get('path'))}".strip(", "),
        "official_url": (act or {}).get("official_url"),
        "words": words, "target_citation": target_citation, "explanation": explanation,
        "evidence": json.dumps(evidence, ensure_ascii=False, default=str),
        "detector": detector, "detector_version": VERSION, "lean_decl": None, "as_of": AS_OF,
        "corpus_commit": (meta or {}).get("corpus_commit"), "second_route": None, "state": "candidate",
        "prov_id": row["prov_id"], "act_id": row["act_id"], "file": row.get("file"),
        "line_start": row.get("line_start"), "cc": cc,
    }


PRECISION_SOURCES = [RESULTS / "_precision2" / "summary.csv",        # newest first: L10b round 2
                     RESULTS / "_precision" / "L12_summary.csv",
                     RESULTS / "_precision" / "summary.csv"]          # L10 round 1
OFF_KINDS = {"failedAmendment", "wrongReference"}     # off until redesigned


def precision_table() -> dict:
    """(kind, family) -> row of the newest source that has it (same columns in every source)."""
    import csv
    table = {}
    for p in PRECISION_SOURCES:
        if not p.exists():
            continue
        with open(p, encoding="utf-8", newline="") as fh:
            for r in csv.DictReader(fh):
                key = (r.get("kind"), r.get("family"))
                if key not in table:
                    table[key] = dict(r, source=f"{p.parent.name}/{p.name}")
    return table


def gate(cc: str, faults: list):
    """the plan's gate: a kind is publishable in a language family only when at least 30 were judged and its measured
    precision is >= 0.95 (the Wilson interval stays in the table for reporting); otherwise it stays a candidate."""
    fam = None
    try:
        fam = next((r["fam"] for r in json.load(open("/data/lint/work/rows.json")) if r["code"].lower() == cc), None)
    except OSError:
        pass
    table = precision_table()
    for f in faults:
        r = table.get((f["kind"], fam)) or {}
        try:
            judged, lo, p = int(r.get("judged") or 0), float(r.get("wilson95_lo") or 0), float(r["precision"])
        except (KeyError, ValueError):
            judged, lo, p = 0, 0.0, None
        f["measured_precision"] = p
        f["publishable"] = bool(judged >= 30 and p is not None and p >= 0.95)   # at most one wrong in 30


def write_faults(cc: str, faults: list, out: Path | None = None):
    out = out or RESULTS / cc
    out.mkdir(parents=True, exist_ok=True)
    seen, uniq = set(), []
    for f in faults:
        if f["id"] in seen:
            continue
        seen.add(f["id"])
        uniq.append(f)
    uniq = [f for f in uniq if f["kind"] not in OFF_KINDS]
    gate(cc, uniq)
    uniq.sort(key=lambda f: (f["family"], f["kind"], f["act_id"] or "", f["prov_id"]))
    pq.write_table(pa.Table.from_pylist(uniq, schema=FAULT_SCHEMA), out / "faults.parquet")
    with open(out / "faults.jsonl", "w", encoding="utf-8") as fh:
        for f in uniq:
            fh.write(json.dumps(f, ensure_ascii=False) + "\n")
    return len(uniq)


def now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
