"""Parity of private month-name tables with common/furniture._MONTHS (coach, 16 Dec 19:30Z).

Several adapters keep their own month alternations (courts, p6courts, pl_prov, multilang).
A table that drops one month silently misses dates in closing lines and case references
(the Italian list in multilang drops "novembre"; it is harmless there only because the
French list in the same alternation carries the same word). This test reads each adapter's
source text, finds every month run that starts with a January name, and checks that the run
holds all twelve months of each language it opens, as listed in furniture._MONTHS.
Spelling variants (Jänner, setiembre) are not required. Runs are found in the source text,
so no adapter is imported.
"""
from __future__ import annotations

import pathlib
import re

import pytest

from compiler.frontends.common import furniture

ROOT = pathlib.Path(__file__).resolve().parents[2] / "frontends"
VARIANTS = {"jänner", "setiembre"}
LATIN_LANGS = ("it", "pl", "hu", "pt", "es", "de", "fr", "en", "nl", "ru", "uk")
MONTHS = {k: [w.lower() for w in furniture._MONTHS[k].split("|")] for k in LATIN_LANGS}
REQUIRED = {k: set(v) - VARIANTS for k, v in MONTHS.items()}
ALL = set().union(*MONTHS.values())
JANUARY = {v[0]: k for k, v in MONTHS.items()}
_JAN_RE = re.compile(r"(?<![^\W\d_])(" + "|".join(sorted(JANUARY, key=len, reverse=True)) + r")(?![^\W\d_])", re.I)
_CONCAT = re.compile(r"""["']\s*\n\s*r?["']""")          # adjacent string literals across lines
_UESC = re.compile(r"\\u([0-9a-fA-F]{4})")


def _source(path: pathlib.Path) -> str:
    t = _CONCAT.sub("", path.read_text(encoding="utf-8"))
    return _UESC.sub(lambda m: chr(int(m.group(1), 16)), t)


def month_runs(text: str):
    """(line, tokens) for each run of month words joined by | or spaces that starts at a January."""
    pos = 0
    while (m := _JAN_RE.search(text, pos)):
        seg = re.match(r"[^\W\d_](?:[^\W\d_]|[| ])*", text[m.start():]).group(0)
        toks = [w.lower() for w in re.split(r"[| ]+", seg) if w]
        run = []
        for w in toks:                       # stop at the first word that is no month name
            if w not in ALL:
                break
            run.append(w)
        if len(run) >= 6:
            yield text.count("\n", 0, m.start()) + 1, run
        pos = m.start() + max(1, len(seg))


# Known gaps, harmless today, to fix by the owner (then the xfail turns into a pass).
KNOWN = {
    ("multilang/adapter.py", ("it",)): "Italian block lacks novembre; matched only because the French block "
                                       "before it has the same word (multilang owner: use furniture._MONTHS)",
}

FILES = sorted(p for p in ROOT.glob("*/*.py")
               if p.name != "furniture.py" and _JAN_RE.search(p.read_text(encoding="utf-8")))
RUNS = [(p.relative_to(ROOT).as_posix(), ln, run) for p in FILES for ln, run in month_runs(_source(p))]


def test_runs_found():
    # courts (de fr it pt nl), p6courts (de), pl_prov (pl), multilang (de+fr+it): at least these
    assert len(RUNS) >= 8, RUNS


@pytest.mark.parametrize("where,line,run", RUNS, ids=[f"{w}:{l}" for w, l, _ in RUNS])
def test_run_complete(where, line, run):
    missing = {}
    starts = [i for i, w in enumerate(run) if w in JANUARY] + [len(run)]
    for a, b in zip(starts, starts[1:]):  # each language block, from its January to the next
        k = JANUARY[run[a]]
        if REQUIRED[k] - set(run[a:b]):
            missing[k] = sorted(REQUIRED[k] - set(run[a:b]))
    reason = KNOWN.get((where, tuple(sorted(missing))))
    if reason:
        pytest.xfail(reason)
    assert not missing, f"{where}:{line} month table lacks {missing}; use common/furniture._MONTHS"


def test_month_runs_finder():
    t = 'x = r"(?:gennaio|febbraio|marzo|aprile|maggio|giugno|luglio|agosto|settembre|ottobre|dicembre)"'
    (_, run), = month_runs(t)
    assert REQUIRED["it"] - set(run) == {"novembre"}
    t2 = '"stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia"'
    (_, run2), = month_runs(t2)
    assert set(run2) == REQUIRED["pl"]
