# detector-id: notes engine: 6d35a6181f9246b2e363139efb373cac4e68733c
# From our linting engine, wording.py. It needs the rest of the engine to run.
"""Wording and outdated faults on one provision's text (ports textscan/text_detectors, currency_scan, notes_scan and
... faults.py words).

extraWord        a word printed twice ('of of', 'the the')
punctuation      the parentheses of the provision do not balance
figureSlip       number words and figures disagree ('thirty (40) days'); a date that cannot exist (31 February); a
                 weekday that does not fall on the date given
staleName        an amount in a currency that has since been withdrawn or redenominated
expired          a deadline that has passed and is still worded as binding (basis: reading)
failedAmendment  (and others) the publisher's own note says an amendment could not be made, a reference is wrong ...
"""
from __future__ import annotations

import re
from datetime import date

import regex

from lawlint.detectors.common import fault

FOOTNOTE = re.compile(r"(?m)<sup>[^<]{0,12}</sup>\)?|^\s*\*+\)|^\s*\d{1,3}[a-z]?\)(?=\s*(?:[A-ZČŘŠŽÚÁÍÉ§]|Čl|čl|zákon|vyhláš|nařízení))")
CLOSE_LEAD = re.compile(r"(?m)^\s*(?:[-*>]\s+)*[^\W_]{1,3}\)|(?<![\w(])[^\W\d_]\)")   # 'a)' / '1)' designations
DOUBLE = regex.compile(r"(?<![\w'’\-])(\p{L}{1,30})\s+\1(?![\w'’\-])", regex.I)
_FIG = {}


def _fig_rx(pack):
    if pack.lang not in _FIG:
        ws = sorted(list(pack.num_words) + list(pack.num_scales), key=len, reverse=True)
        if not ws:
            _FIG[pack.lang] = None
        else:
            W = "|".join(regex.escape(w) for w in ws)
            J = "|".join(regex.escape(j) for j in pack.num_joiners) or "(?!)"
            words = rf"(?:{W})(?:(?:\s*-\s*|,?\s+)(?:(?:{J})(?:\s*-\s*|\s+))?(?:{W}))*"
            _FIG[pack.lang] = (regex.compile(rf"(?<!\w)({words})\s*\((\d[\d,.\s]*\d|\d)\)", regex.I),
                               regex.compile(rf"(?<![\w.,])(\d[\d,.]*\d|\d)\s*\(({words})\)", regex.I))
    return _FIG[pack.lang]


def _digits_value(s):
    s = re.sub(r"\s", "", s)
    if re.fullmatch(r"\d{1,3}(?:[,.]\d{3})+", s):
        return int(re.sub(r"[,.]", "", s))
    if s.isdigit():
        return int(s)
    return None


def parens_unbalanced(cs, strict=True):
    """a ')' with none open (strict), or one left open; quoted words are skipped (... parensUnbalanced)."""
    q, d = None, 0
    straight_ok = cs.count('"') % 2 == 0      # an unpaired straight quote would swallow the rest
    for c in cs:
        if q is not None:
            if c in q:
                q = None
            continue
        if c == "“":
            q = "”"
        elif c == "„":
            q = "“”"                   # Czech, German, Polish: „…“ or „…”
        elif c == "«":
            q = "»"
        elif c == "»":
            q = "«"                    # German »…«
        elif c == '"' and straight_ok:
            q = '"'
        elif c == "(":
            d += 1
        elif c == ")":
            if d == 0:
                if strict:
                    return True
                continue
            d -= 1
    return d != 0


def _line_of(text, pos):
    a = text.rfind("\n", 0, pos) + 1
    b = text.find("\n", pos)
    line = text[a: len(text) if b < 0 else b]
    if len(line) > 300:
        s = max(a, pos - 150)
        return text[s:s + 300]
    return line


def currency_hits(pack, text, cc=None):
    out = []
    W = "|".join(regex.escape(w) for w in list(pack.num_words) + list(pack.num_scales)) or "(?!)"
    amount_before = regex.compile(rf"(?:\d[\d,.' ]*|(?:(?:{W})[\s-]+(?:and\s+)?)+)\s*$", regex.I)
    own = {c.get("code") for c in pack.currencies}
    from lawlint.detectors.refdata import currencies as ref_currencies
    for c in list(pack.currencies) + ([x for x in ref_currencies(cc) if x["code"] not in own] if cc else []):
        if cc and c.get("cc") and cc not in c["cc"]:
            continue
        for m in c["rx"].finditer(text):
            if m.group(0) in ("¢", "£") or m.group(0).startswith("£"):
                if not re.match(r"\s?\d", text[m.end():m.end() + 3]) and not amount_before.search(text[max(0, m.start() - 40):m.start()]):
                    continue
            elif not (amount_before.search(text[max(0, m.start() - 60):m.start()]) or re.match(r"\s?\d", text[m.end():m.end() + 3])):
                continue
            out.append({"name": c["name"], "start": m.start(), "end": m.end(), "c": c})
    return out


def wording_faults(row, act, pack, ctx) -> list:
    text = row.get("text") or ""
    out, meta, cc = [], ctx["meta"], ctx["cc"]
    if not text.strip():
        return out
    body = ctx.get("main_body", True)
    # ---- publisher's own notes
    for rx, kind in pack.flags:
        m = rx.search(text)
        if m:
            out.append(fault(kind, row, act, _line_of(text, m.start()), f"the published text notes: '{m.group(0)}'",
                             {"note": m.group(0)}, "notes", basis="reading", meta=meta, cc=cc))
    return out


def outdated_faults(row, act, pack, ctx) -> list:
    text = row.get("text") or ""
    out, meta, cc, as_of = [], ctx["meta"], ctx["cc"], ctx["as_of"]
    if not text.strip():
        return out
    # ---- staleName: withdrawn currencies
    pdate = str(row.get("in_force_from") or (act or {}).get("date_enacted") or (act or {}).get("in_force_from") or "")[:10]
    if not pdate and (act or {}).get("year"):
        pdate = f"{act['year']}-01-01"
    seen = set()
    for h in currency_hits(pack, text, cc):
        c = h["c"]
        wd = c.get("withdrawn")
        if not wd or wd.isoformat() > as_of or c["name"] in seen:
            continue
        line = _line_of(text, h["start"])
        if c.get("scope") == "text_before":
            if not pdate or pdate >= wd.isoformat():
                continue
        elif re.search(r"€|\beuro", line, re.I):
            continue
        if pack.hist_rx and pack.hist_rx.search(line):
            continue
        seen.add(c["name"])
        note = f" ({c['note']})" if c.get("note") else ""
        out.append(fault("staleName", row, act, line,
                         f"states an amount in {c['name']}, which ceased on {wd.isoformat()}{note}",
                         {"currency": c["name"], "withdrawn": wd.isoformat(), "replaced_by": c.get("replaced_by"),
                          "text_date": pdate}, "outdated", meta=meta, cc=cc))
    # ---- expired deadlines (reading)
    duty_rx = pack.duty_rx
    if duty_rx and pack.deadline_rx:
        for s, e, dt, raw, wd in pack.date_hits(text):
            if dt is None or dt.isoformat() >= as_of:
                continue
            pre = text[max(0, s - 40):s]
            m = pack.deadline_rx.search(pre)
            if not m or pre[m.end():].strip(" ,the") != "":
                continue
            line = _line_of(text, s)
            if not duty_rx.search(line) or (pack.hist_rx and pack.hist_rx.search(line)):
                continue
            if row.get("in_force_from") and str(row["in_force_from"])[:10] > dt.isoformat():
                continue
            out.append(fault("expired", row, act, line, f"a deadline of {raw}, passed, still worded as binding",
                             {"date": dt.isoformat(), "phrase": m.group(0)}, "outdated", basis="reading", meta=meta, cc=cc))
    return out
