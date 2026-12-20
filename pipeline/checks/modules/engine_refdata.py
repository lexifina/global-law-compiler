# detector-id: names,eu engine: 6d35a6181f9246b2e363139efb373cac4e68733c
# From our linting engine, refdata.py. It needs the rest of the engine to run.
"""Faults from the reference tables (SPEC v0.3, /data/lint/ref):

refToInactive   an EU act cited that is repealed or expired (ref/eu/acts.parquet via lawlint.ref.eu_cite; status unknown
                is never flagged)
wrongReference  an EU act cited under the wrong type ('Verordnung (EU) 2019/944' for Directive (EU) 2019/944)
staleName       a body named by a name it no longer bears (ref/names/<cc>.csv, high-confidence rows only)
Withdrawn currencies from ref/currencies.csv join the packs' own (wording.currency_hits).
"""
from __future__ import annotations

import csv
import os
import re
from datetime import date
from pathlib import Path

import regex

from lawlint.detectors.common import fault

REF = Path(os.environ.get("LAWLINT_REF", "/data/lint/ref"))
EU_TITLE = re.compile(r"(?i)(?:Aufhebung|Änderung|repealing|amending|abrogeant|modifiant|derogación|derogan|modificación|"
                      r"modifican|revoga|altera|abrogazione|abroga|modifica|zrušení|změně|zrušení|abrogarea|modificarea|"
                      r"uchylenia|zmiany|razveljavitvi|spremembi|stavljanju\s+izvan\s+snage|izmjeni|отмяна|изменение|"
                      r"κατάργηση|τροποποίηση|intrekking|wijziging|ophævelse|ændring|upphävande|ändring)\w*\s+(?:der|des|of|de|des|del|la|"
                      r"le|les|delle|della|dei|da|do|das|dos|směrnic|nařízení|dyrektyw|rozporządze|директив|регламент|των|της|van|af)?\W*"
                      r"(?:\w+\W+){0,14}$")
KIND_NAME = {"R": "regulation", "L": "directive", "D": "decision"}
_cache = {}


def _line(text, pos):
    a = text.rfind("\n", 0, pos) + 1
    b = text.find("\n", pos)
    line = text[a: len(text) if b < 0 else b]
    return line if len(line) <= 300 else text[max(a, pos - 150): max(a, pos - 150) + 300]


def names(cc):
    """[(compiled regex of the old names, {old_lower: (old, new, date, source)})] for a country, high confidence."""
    if ("names", cc) not in _cache:
        rows = []
        p = REF / "names" / f"{cc}.csv"
        if p.exists():
            with open(p, encoding="utf-8", newline="") as fh:
                rows = [r for r in csv.DictReader(fh) if (r.get("confidence") or "").lower() == "high" and r.get("old_name")]
        rx, info = None, {}
        if rows:
            for r in rows:
                info[r["old_name"].strip().casefold()] = (r["old_name"].strip(), r["new_name"].strip(), str(r["date"]), r.get("source"))
            alts = sorted((regex.escape(k) for k in info), key=len, reverse=True)
            rx = regex.compile(r"(?<!\w)(?:" + "|".join(alts) + r")(?!\w)", regex.I)
        _cache[("names", cc)] = (rx, info)
    return _cache[("names", cc)]


def currencies(cc):
    """ref/currencies.csv rows of a country as pack-style currency entries."""
    if ("cur", cc) not in _cache:
        out = []
        p = REF / "currencies.csv"
        if p.exists():
            with open(p, encoding="utf-8", newline="") as fh:
                for r in csv.DictReader(fh):
                    if (r.get("country") or "").lower() != cc or not r.get("names") or not r.get("withdrawn_on"):
                        continue
                    # short abbreviations ('L.', 'S', 'F') name acts and pages as often as money: left out
                    words = [w for w in r["names"].split("|") if w and (len(w.strip(".")) >= 3 or not w.strip(".").isalpha())]
                    if not words:
                        continue
                    try:
                        wd = date.fromisoformat(r["withdrawn_on"][:10])
                    except ValueError:
                        continue
                    body = "|".join(regex.escape(w) for w in sorted(words, key=len, reverse=True))
                    out.append(dict(code=r["currency"], name=r.get("currency_name") or r["currency"], cc=[cc], withdrawn=wd,
                                    replaced_by=r.get("replaced_by"), note=f"replaced by {r.get('replaced_by')} at {r.get('rate')}"
                                    if r.get("rate") else None, rx=regex.compile(r"(?<!\w)(?:" + body + r")(?!\w)")))
        _cache[("cur", cc)] = out
    return _cache[("cur", cc)]


def _eu():
    if "eu" not in _cache:
        try:
            from lawlint.ref import eu_cite
            _cache["eu"] = (eu_cite, eu_cite.acts())
        except Exception:
            _cache["eu"] = (None, {})
    return _cache["eu"]


def eu_faults(row, act, pack, ctx) -> list:
    text = row.get("text") or ""
    eu_cite, acts = _eu()
    if eu_cite is None or not text:
        return []
    out, meta, cc, as_of = [], ctx["meta"], ctx["cc"], ctx["as_of"]
    try:
        hits = eu_cite.find(text, pack.lang)
    except Exception:
        return []
    for h in hits:
        line = _line(text, h["start"])
        if (pack.note_rx and pack.note_rx.search(line)) or (pack.hist_rx and pack.hist_rx.search(line)) or \
                (pack.amend_rx and pack.amend_rx.search(line)):
            continue
        if EU_TITLE.search(text[max(0, h["start"] - 80):h["start"]]):
            continue                                   # named inside an EU act's title ('... repealing Directive ...')
        celex = h.get("celex") or ""
        if h.get("found") and h.get("status") in ("repealed", "expired") and h.get("in_force_to") \
                and str(h["in_force_to"])[:10] <= as_of:
            from lawlint.detectors.refs import eu_keep      # L15: operative text, family switch, repeal age
            if not eu_keep(row, act, h, pack, ctx):
                continue
            by = ", ".join(h.get("repealed_by") or [])
            out.append(fault("refToInactive", row, act, line,
                             f"cites {h['raw']}, which is {h['status']} since {str(h['in_force_to'])[:10]}"
                             + (f" (replaced by CELEX {by})" if by else ""),
                             {"celex": celex, "status": h["status"], "in_force_to": str(h["in_force_to"])[:10],
                              "repealed_by": h.get("repealed_by"), "raw": h["raw"]}, "eu", target_citation=f"CELEX {celex}",
                             meta=meta, cc=cc))
        elif not h.get("found") and h.get("form") == "act" and len(celex) >= 7 and celex[5] in KIND_NAME:
            for k in KIND_NAME:
                alt = celex[:5] + k + celex[6:]
                if k != celex[5] and alt in acts:
                    out.append(fault("wrongReference", row, act, line,
                                     f"'{h['raw']}' names a {KIND_NAME[celex[5]]}, but EU act {h.get('a')}/{h.get('b')} "
                                     f"is a {KIND_NAME[k]}", {"cited_celex": celex, "actual_celex": alt, "raw": h["raw"]},
                                     "eu", target_citation=f"CELEX {alt}", meta=meta, cc=cc))
                    break
    return out


def name_faults(row, act, ctx) -> list:
    rx, info = names(ctx["cc"])
    text = row.get("text") or ""
    if rx is None or not text:
        return []
    out, seen = [], set()
    for m in rx.finditer(text):
        old, new, when, src = info.get(m.group(0).casefold(), (None,) * 4)
        if old is None or old in seen or not when or str(when)[:10] > ctx["as_of"]:
            continue
        if new and new.casefold() in text.casefold():
            continue                                   # the new name is printed too: a transition clause
        seen.add(old)
        out.append(fault("staleName", row, act, _line(text, m.start()),
                         f"names '{m.group(0)}', a body renamed '{new}' ({when})",
                         {"old_name": old, "new_name": new, "date": when, "source": src}, "names", meta=ctx["meta"],
                         cc=ctx["cc"]))
    return out
