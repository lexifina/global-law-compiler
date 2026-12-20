"""Printed item numbers at the start of a line ("1.", "2\u2024", "3\u0589", "1.3.1.", "5.10 Text").

First version: the rule of glc-f-scripts scripts/b1.py:616-640 (_item_label, ITEM, ITEM_DATE, main at
256a8e9b), generalised so the closing stop is a parameter. With the default stops the result is the
same as that function on every line (compiler/tests/common/test_item_label.py checks it against a
verbatim copy). Several frontends recognise numbered items with a stop set of their own
(pdffam/adapter.py END_PUNCT, repo_prov/heading.py END_PUNCT, scripts/labels.py END_BN): this module
gives one rule for the number and its stop; each family still chooses its stop set.

Interface (stable):
    STOPS_DEFAULT   ".\u2024\u0589": ASCII full stop, one dot leader, Armenian full stop
    STOPS_WIDE      STOPS_DEFAULT plus U+0964 (danda), U+3002 (ideographic full stop),
                    U+06D4 (Arabic full stop), U+FF0E (fullwidth full stop). Opt-in only.
    item_label(line, stops=STOPS_DEFAULT) -> str | None
        The printed number with its stop ("1.", "2\u2024") or a multi-level number with no closing
        stop that is followed by a space and a letter ("5.10 Text"); None otherwise.
        A day.month.year date ("04.01.2024") is never an item number; nor is "1)" or a bare "7".
    items(lines, stops=STOPS_DEFAULT, minimum=2) -> list[(index, label)]
        The numbered items of a sequence of lines, or [] when fewer than `minimum` are found.
Digits are any Unicode decimal digits (str.isdecimal), as in the source rule. No keys, no spans:
the caller maps a line to its byte offsets.
"""
from __future__ import annotations

import re
from functools import lru_cache

STOPS_DEFAULT = ".\u2024\u0589"
STOPS_WIDE = STOPS_DEFAULT + "\u0964\u3002\u06d4\uff0e"


@lru_cache(maxsize=32)
def _rules(stops: str):
    s = re.escape(stops)
    item = re.compile(r"^(\s*)(\d+(?:[" + s + r"]\d+)*)([" + s + r"]?)(\s*)(\S?)")
    date = re.compile(r"^\d{1,2}[" + s + r"]\d{1,2}[" + s + r"]\d{2,4}$")
    return item, date


def item_label(line: str, stops: str = STOPS_DEFAULT):
    """The printed item number at the start of `line`, or None (see the module docstring)."""
    item, date = _rules(stops)
    m = item.match(line)
    if not m or not m.group(5):
        return None
    num, stop, gap, nxt = m.group(2), m.group(3), m.group(4), m.group(5)
    if date.match(num):
        return None
    if stop:
        return num + stop
    if any(c in num for c in stops) and gap and nxt.isalpha():
        return num
    return None


def items(lines, stops: str = STOPS_DEFAULT, minimum: int = 2):
    """[(index, label)] of the numbered items among `lines`, or [] when fewer than `minimum`."""
    out = [(i, lab) for i, t in enumerate(lines) if (lab := item_label(t, stops)) is not None]
    return out if len(out) >= minimum else []
