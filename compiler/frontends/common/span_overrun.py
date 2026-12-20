"""Pre-emit check: a provision span ends before the next heading, signature block or source note.

The B1 verdicts of 16 Dec 11:02-11:38Z (gazette 97fb0e62, f-pdf a2390ed3, repo-act fdb1c892,
p9 2c682a12, courts-repo f4698ade) fail B1.3 and B1.7 for one recurring reason: a leaf provision's
extent runs on into matter that is not its own, i.e. the next division heading (FR "TITRE II",
DE "Abschnitt 2"), the closing formula and signatures ("Fait à Paris, le ...", "Záró rendelkezések"
then signatures, CZ "v. r." lines) or an editorial source note (US DC "Source:", "History:",
"[FR Doc. ...]"). span_close (cut) and furniture (signatures) already exist; this module is the
CHECK built from them, to run over every leaf before emit and before freezing a B1 sample.

Interface (stable):
    overruns(data, leaves, *, headings=DEFAULT_HEADINGS, trailing=None, langs=None,
             notes=SOURCE_NOTES, signatures=True) -> list[Overrun]
        data    source bytes (utf-8)
        leaves  iterable of (start, end) or (start, end, label): leaf PROVISION spans only
                (not the heading, signature, furniture or note nodes themselves)
        headings  division-heading patterns (use heading_sets.headings_for(lang))
        trailing  words that open trailing matter (default span_close.DEFAULT_TRAILING
                  + furniture.trailing_for(*langs))
        notes     line prefixes of editorial source notes
    Overrun(index, label, start, end, cut, reason, line)
        [cut, end) is the part of the leaf that belongs to another node; reason is
        "heading", "trailing", "caption", "signature", "rule" or "note"; line is the first such line.
        "rule": a rule line ("---") followed by matter that is neither signer matter nor layout
        (e.g. the next document's agency header, a notes block, an unrecognised closing): review.
    summary(found) -> dict   counts by reason

A finding is fixed in the adapter by ending the provision at `cut` and giving [cut, end) to a
heading, signature, note or furniture node (or marking it unparsed): bytes are never dropped,
so B1.2 (exact source) and B1.3 (no text in two nodes) still hold.
"""
from __future__ import annotations

from collections import Counter
from typing import Iterable, NamedTuple, Optional, Sequence

from .span_close import DEFAULT_HEADINGS, DEFAULT_TRAILING, close_span
import re

from .furniture import place_date_line, rule_line, sign_line, signature_start, signer_marks, trailing_for

# A rule line ("---") opens a signature block only when signer matter follows it. Fixed-width
# tables and gazette page headers also follow rule lines (DE Bundesgesetzblatt tax tables:
# "bei einem   monatlichen   Familien-"; "Nr. 53 - Tag der Ausgabe: Bonn, den ...").
_COLUMNS = re.compile(r"\S {3,}\S")
PAGE_HEADERS: tuple[str, ...] = ("Bundesgesetzblatt", "Tag der Ausgabe", "Journal officiel", "Amtsblatt")
# signer matter after a rule line: closing formulae ("Fait le 15 juin 2011."), "Rendu public le",
# or an initial and surname ("J. Toubon", "R. BADINTER")
_CLOSERS: tuple[str, ...] = DEFAULT_TRAILING + trailing_for("fr", "it", "es", "de", "pl", "hu", "pt") + (
    "Rendu public le", "Délibéré", "Délibérée")
_INITIAL_NAME = re.compile(r"^(?:[A-ZÉ][a-z]?\.[ -]?){1,3}[A-ZÉ][\w'-]+$")

SOURCE_NOTES: tuple[str, ...] = (
    "Source:", "SOURCE:", "History:", "HISTORY:", "Credits:", "[FR Doc.", "Editorial Note:",
    "Fuente:", "Fonte:", "Quelle:", "Source :", "Historique :",
    # IL Reshumot passage note under a rule line ("* התקבל בכנסת ביום ..."): note, not signature
    "* התקבל בכנסת", "**Notes**",
)


def rule_opens_signature(lines: Sequence[str], k: int, langs: Optional[Sequence[str]] = None,
                         look: int = 3) -> bool:
    """lines[k] is a rule line: True if a signer, place-date or a short "Le président,"-style
    line follows within `look` non-blank lines, and no fixed-width columns or page header do."""
    nxt = [t for t in lines[k + 1:] if t.strip()][:look]
    if not nxt:
        return False
    for t in nxt:
        if _COLUMNS.search(t.strip()) or any(h in t for h in PAGE_HEADERS):
            return False
    for t in nxt:
        u = t.strip()
        if (sign_line(u) or place_date_line(u, langs) or (len(u) <= 60 and u.endswith(","))
                or u.startswith(_CLOSERS + signer_marks(*(langs or ())))
                or bool(_INITIAL_NAME.match(u))):
            return True
    return False


def rule_is_layout(lines: Sequence[str], k: int, look: int = 3) -> bool:
    """lines[k] is a rule line: True if what follows is the provision's own layout (fixed-width
    table columns), a gazette page header, or nothing; such a rule line is not an overrun."""
    nxt = [t for t in lines[k + 1:] if t.strip()][:look]
    return not nxt or any(_COLUMNS.search(t.strip()) or any(h in t for h in PAGE_HEADERS) for t in nxt)


class Overrun(NamedTuple):
    index: int
    label: Optional[str]
    start: int
    end: int
    cut: int
    reason: str
    line: str


def _lines(data: bytes, a: int, b: int):
    out, pos = [], a
    while pos < b:
        nl = data.find(b"\n", pos, b)
        le = b if nl < 0 else nl
        out.append((pos, le))
        pos = le + 1
    return out


def _dec(data: bytes, a: int, b: int) -> str:
    return data[a:b].decode("utf-8", "replace").rstrip("\r").lstrip(" \t\u3000")


def _rule_before(data: bytes, s: int, cut: int) -> int:
    """A note under a rule line ("__________" then "* התקבל בכנסת ...") takes the rule line too."""
    prev = [(a, b) for a, b in _lines(data, s, cut) if _dec(data, a, b).strip()]
    if prev and rule_line(_dec(data, *prev[-1])):
        return prev[-1][0]
    return cut


def _first_text(data: bytes, cut: int, end: int) -> Optional[str]:
    for a, b in _lines(data, cut, end):
        t = _dec(data, a, b)
        if t.strip():
            return t[:120]
    return None


def overruns(data: bytes, leaves: Iterable, *, headings: Sequence = DEFAULT_HEADINGS,
             trailing: Optional[Sequence[str]] = None, langs: Optional[Sequence[str]] = None,
             notes: Sequence[str] = SOURCE_NOTES, signatures: bool = True) -> list[Overrun]:
    tr = tuple(trailing) if trailing is not None else DEFAULT_TRAILING + trailing_for(*(langs or ()))
    tr = tr + tuple(notes)
    found: list[Overrun] = []
    for i, n in enumerate(leaves):
        s, e = int(n[0]), int(n[1])
        lab = n[2] if len(n) > 2 else None
        cut, why = close_span(data, s, e, headings=headings, trailing=tr)
        if why == "trailing":
            t = _first_text(data, cut, e) or ""
            if any(t.startswith(p) for p in notes):
                why = "note"
                cut = _rule_before(data, s, cut)
        if why is None and signatures:
            ls = _lines(data, s, e)
            k = signature_start([_dec(data, a, b) for a, b in ls], 0, len(ls), langs=langs)
            if k is not None and k > 0:
                tl = [_dec(data, a, b) for a, b in ls]
                if not rule_line(tl[k]) or rule_opens_signature(tl, k, langs):
                    cut, why = ls[k][0], "signature"
                elif not rule_is_layout(tl, k):
                    cut, why = ls[k][0], "rule"
        if why is None:
            continue
        t = _first_text(data, cut, e)
        if t is None:
            continue  # only blank lines after the cut: not an overrun
        found.append(Overrun(i, lab, s, e, cut, why, t))
    return found


def summary(found: Iterable[Overrun]) -> dict:
    return dict(Counter(f.reason for f in found))
