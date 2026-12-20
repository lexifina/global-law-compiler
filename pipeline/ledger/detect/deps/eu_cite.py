"""Find EU act citations in a national text and resolve them to CELEX numbers and status.

    from lawlint.ref import eu_cite
    for m in eu_cite.find(text, "cs"):            # resolve=True by default
        m["start"], m["end"], m["raw"], m["form"], m["celex"], m["status"], m["in_force_to"], m["found"]

form: act (kind word + number), list (number with tag, no kind word), hu (number first), celex, oj, treaty.
found: the CELEX is in ref/eu/acts.parquet. status/in_force_to/repealed_by come from that table.
Forms are read from ref/eu/cite_forms.yaml (see its header for the resolution rule).
"""
import functools
import re

import yaml

REF = "/data/lint/ref/eu"
_TREATY_CELEX = {"TEU": "12016M", "TFEU": "12016E", "CHARTER": "12016P"}


def _alt(words, stem=False):
    ws = sorted({w for w in words if w}, key=len, reverse=True)
    parts = []
    for w in ws:
        p = re.escape(w).replace(r"\ ", r"\s+")
        parts.append(p + (r"\w*" if stem else ""))
    return "(?:" + "|".join(parts) + ")" if parts else "(?!)"


@functools.lru_cache(maxsize=None)
def forms():
    return yaml.safe_load(open(f"{REF}/cite_forms.yaml", encoding="utf-8"))


@functools.lru_cache(maxsize=None)
def _compiled(lang):
    F = forms()
    L = F["languages"][lang]
    ins = F.get("insert_max", 7)
    kinds = {k: _alt(v, stem=True) for k, v in L["kinds"].items()}
    # framework decision before decision: the longer phrase wins in the alternation
    pre = r"\w*?" if L.get("compound") else ""
    kind_groups = "|".join(f"(?P<k_{k}>{pre}{kinds[k]})" for k in ["framework_decision", "regulation", "directive", "decision"] if k in kinds)
    any_kind = "(?:" + "|".join(kinds.values()) + ")"
    # a text may use another language's tag (Uredba 1606/2002/EC in Slovenian, Direktīvas 96/26/EC in Latvian):
    # every language's tags are accepted, its own first
    tag_words = [w for v in L["tags"].values() for w in v] + [w for L2 in F["languages"].values() for v in L2["tags"].values() for w in v]
    tag = _alt(tag_words) + r"(?!\w)"
    tags1 = rf"\((?P<tag1>{tag}(?:\s*,\s*{tag})*)\)"
    tags2 = rf"/(?P<tag2>{tag}(?:\s*,\s*{tag})*)"
    no = "(?i:" + _alt(L.get("number_words") or []) + ")"
    num = r"(?P<a>\d{1,4})\s?/\s?(?P<b>\d{1,4})(?![\d/]\d)"
    word = rf"(?:\s+(?![^\s]*?(?i:{any_kind}))(?![^\s]*\d)[^\s.;:()\[\]]+)"
    pats = []
    if L.get("order") == "number_first":
        pats.append(("hu", rf"(?<![\w/])(?:{tags1}\s*)?{num}(?:{tags2})?{word}{{0,4}}?\s+(?i:{kind_groups})"))
    else:
        pats.append(("act", rf"(?<!\w)(?i:{kind_groups}){word}{{0,{ins}}}?\s*(?:{tags1}\s*)?(?:(?P<no>{no})\s*)?{num}(?:{tags2})?"))
    pats.append(("list", rf"(?<![\w/]){tags1}\s*(?:(?P<no>{no})\s*)?{num}(?:{tags2})?"))
    pats.append(("list", rf"(?<![\w/]){num}{tags2}"))
    out = [(f, re.compile(p)) for f, p in pats]
    out.append(("celex", re.compile(F["celex_pattern"])))
    if L.get("oj"):
        out.append(("oj", re.compile(L["oj"])))
    tre = []
    for key, names in (L.get("treaties") or {}).items():
        tre.append(f"(?P<t_{key}>{_alt(names)})")
    if tre:
        out.append(("treaty", re.compile(r"(?<!\w)(?:" + "|".join(tre) + r")(?!\w)")))
    return out


@functools.lru_cache(maxsize=None)
def acts():
    import pyarrow.parquet as pq
    t = pq.read_table(f"{REF}/acts.parquet", columns=["celex", "status", "in_force_to", "repealed_by", "title"]).to_pylist()
    return {r["celex"]: r for r in t}


def _year(s):
    y = int(s)
    if len(s) == 2:  # 95/46/EC -> 1995; Nr. 1072/09 -> 2009
        y += 1900 if y >= 52 else 2000
    return y if 1952 <= y <= 2030 and len(s) in (2, 4) else None


def _reading(kind, a, b, has_no):
    if has_no:
        return b, a
    if kind == "regulation" and not (len(a) == 4 and 2015 <= int(a) <= 2030):
        return b, a
    return a, b


def resolve(kind, a, b, has_no):
    """CELEX for one numbered citation; returns (celex, found, order_swapped)."""
    letters = {"regulation": "R", "directive": "L", "decision": "D", "framework_decision": "F"}
    lets = [letters[kind]] if kind in letters else ["L", "D", "R"]
    y0, n0 = _reading(kind, a, b, has_no)
    readings = [(y0, n0, False), (n0, y0, True)]
    try:
        A = acts()
    except Exception:  # table not built: give the rule's reading only
        A = {}
    first = None
    for ys, ns, swapped in readings:
        y = _year(ys)
        if y is None or not ns.isdigit():
            continue
        for let in lets:
            c = f"3{y}{let}{int(ns):04d}"
            if first is None and not swapped:
                first = c
            if c in A:
                return c, True, swapped
    return first, False, False


def find(text, lang, resolve_=True):
    """lang: one language code, or a list of them (a corpus that holds texts in several languages)."""
    langs = [lang] if isinstance(lang, str) else list(lang)
    langs = [l for l in langs if l in forms()["languages"]]
    if not langs:
        return []
    hits = []
    for form, rx in (x for l in langs for x in _compiled(l)):
        for m in rx.finditer(text):
            g = m.groupdict()
            h = {"start": m.start(), "end": m.end(), "raw": m.group(0), "form": form}
            if form in ("act", "list", "hu"):
                if not (g.get("tag1") or g.get("tag2")):
                    continue
                kind = next((k[2:] for k, v in g.items() if k.startswith("k_") and v), None)
                h.update(kind=kind, a=g["a"], b=g["b"], has_no=bool(g.get("no")),
                         tags=g.get("tag1") or g.get("tag2"))
                if resolve_:
                    h["celex"], h["found"], h["order_swapped"] = resolve(kind, g["a"], g["b"], bool(g.get("no")))
            elif form == "celex":
                h["kind"], h["celex"] = None, g["celex"]
                h["found"] = g["celex"] in acts() if resolve_ else None
            elif form == "treaty":
                key = next(k[2:] for k, v in g.items() if k.startswith("t_") and v)
                h["kind"], h["celex"], h["treaty"] = "treaty", _TREATY_CELEX[key], key
                h["found"] = True
            else:
                h["kind"], h["celex"], h["found"] = None, None, None
            hits.append(h)
    # overlapping hits: longest wins, then leftmost (same rule as the grammar packs)
    hits.sort(key=lambda h: (-(h["end"] - h["start"]), h["start"]))
    kept, taken = [], []
    for h in hits:
        if any(h["start"] < e and s < h["end"] for s, e in taken):
            continue
        kept.append(h)
        taken.append((h["start"], h["end"]))
    kept.sort(key=lambda h: h["start"])
    if resolve_:
        A = acts()
        for h in kept:
            r = A.get(h.get("celex") or "")
            h["status"] = r["status"] if r else None
            h["in_force_to"] = r["in_force_to"] if r else None
            h["repealed_by"] = list(r["repealed_by"] or []) if r else []
    return kept
