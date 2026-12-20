"""Provision labels for the Estonian git corpus (pilot P2).

Rule 4: keep the exact printed label; the canonical form is NFC with ASCII
digits and superscripts written as _N (54\u00b2 -> 54_2). Ranges are written
A..B. A label that cannot be read is None (unknown), never guessed.
"""
from __future__ import annotations

import re
import unicodedata

SUP = {"\u2070": "0", "\u00b9": "1", "\u00b2": "2", "\u00b3": "3", "\u2074": "4",
       "\u2075": "5", "\u2076": "6", "\u2077": "7", "\u2078": "8", "\u2079": "9"}
SUPCLS = "".join(SUP)
_NUM = r"(\d+)([" + SUPCLS + r"]*)"
# A single heading is "# \u00a7 N." optionally followed by a title, or a bare
# "# \u00a7 N" with nothing after it. Anything else after the number (a letter
# suffix, a stray digit, an untitled word) is unknown, never the bare number
# (FLAG-7, FLAG-10110).
_HEAD_ONE = re.compile(r"^#\s*(?P<lab>\u00a7\s*" + _NUM + r")(?:\.(?:\s+(?P<title>\S.*))?)?\s*$")
# A range "# \u00a7 A[.] \u2013 [\u00a7] B[.]" with or without a title.
_HEAD_RANGE = re.compile(r"^#\s*(?P<lab>\u00a7\s*" + _NUM + r"\.?\s*[\u2013\u2014-]\s*(?:\u00a7\s*)?"
                         + _NUM + r")(?:\.(?:\s+(?P<title>\S.*))?)?\s*$")
_DASH_TAIL = re.compile(r"^[\u2013\u2014-]\s*(?:\u00a7\s*)?\d")
_FILE = re.compile(r"^para-(\d+)(?:b(\d+))?(?:-(\d+))?\.md$")
PREAMBLE = "pre"


def _num(digits: str, sup: str) -> str:
    out = str(int(digits))
    if sup:
        out += "_" + "".join(SUP[c] for c in sup)
    return out


def canon(raw: str) -> str | None:
    """Canonical key part for a printed label such as 38u00b9 or 20u201324."""
    if raw is None:
        return None
    s = unicodedata.normalize("NFC", raw).strip()
    s = re.sub(r"^\u00a7\s*", "", s)
    m = re.fullmatch(_NUM + r"\.?\s*(?:[\u2013\u2014-]\s*(?:\u00a7\s*)?" + _NUM + r"\.?)?", s)
    if not m:
        if s.lower().startswith("preambul"):
            return PREAMBLE
        return None
    a = _num(m.group(1), m.group(2))
    if m.group(3):
        return a + ".." + _num(m.group(3), m.group(4))
    return a


def parse_heading(line: str) -> dict:
    """Read the first line of a provision file. Returns label (printed),
    key (canonical or None) and title (may be empty)."""
    line = unicodedata.normalize("NFC", line.rstrip("\r\n"))
    m = _HEAD_RANGE.match(line)
    if m:
        a = _num(m.group(2), m.group(3)); b = _num(m.group(4), m.group(5))
        return {"label": m.group("lab"), "key": a + ".." + b,
                "title": (m.group("title") or "").strip(), "form": "range"}
    m = _HEAD_ONE.match(line)
    if m:
        title = (m.group("title") or "").strip()
        if _DASH_TAIL.match(title):  # a malformed range: do not key the first number
            return {"label": line.lstrip("#").strip(), "key": None, "title": "", "form": "unknown"}
        printed = m.group("lab")  # exact slice of the input (FLAG-10106)
        return {"label": printed, "key": _num(m.group(2), m.group(3)),
                "title": title, "form": "single"}
    body = line.lstrip("#").strip()
    if body.lower().startswith("preambul"):
        return {"label": body, "key": PREAMBLE, "title": "", "form": "preamble"}
    return {"label": body or None, "key": None, "title": "", "form": "unknown"}


def parse_filename(name: str) -> str | None:
    """Key implied by the file name (para-006b1.md -> 6_1, para-20-24.md -> 20..24).
    File names are paths: a label from them is a path-based label only."""
    if name == "preambul.md":
        return PREAMBLE
    m = _FILE.match(name)
    if not m:
        return None
    a = str(int(m.group(1)))
    if m.group(2):
        a += "_" + str(int(m.group(2)))
    if m.group(3):
        a += ".." + str(int(m.group(3)))
    return a


def label(first_line: str, name: str | None, use_path: bool) -> tuple[str | None, str]:
    """Resolve a provision key. Blind mode reads the heading only. With paths,
    the heading wins when readable; the file name fills only unreadable
    headings, and the result says which source it came from."""
    h = parse_heading(first_line)
    if h["key"] is not None:
        return h["key"], "heading"
    if use_path and name:
        k = parse_filename(name)
        if k is not None:
            return k, "path"
    return None, "unknown"
