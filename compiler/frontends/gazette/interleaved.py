"""Provision anchors in text layers whose two columns are interleaved line by line.

The words of two columns alternate within lines, so a provision's text is not contiguous. What can be
read mechanically is where each provision starts: a column cell (cells are separated by three or more
spaces) that is exactly a provision designation ("§ 12a", "Artikel 3"). Each distinct number is one
provision; its node starts at the first such cell in the body (after the last cell numbered 1, which
ends the contents list) or, failing that, at its first cell anywhere. The words between two anchors
belong to the provision only in part (quality parse_partial).
"""
import re

CELL = re.compile(r"\S+(?:[ \t]{1,2}\S+)*")          # words separated by at most two spaces
ANCHOR = re.compile(r"(§|Artikel|Art\.)\s*(\d{1,3})(?:\s?([a-z]))?\.?")
# a cell read as 'Artikels' / '§ s' where the digit 8 was read as the letter s (a common reading of 8)
ANCHOR_S = re.compile(r"(§|Artikel)\s*s\.?")
# the notice before a published agreement names the article by which it entered into force, on a line of
# its own: '... ist nach seinem' / 'Artikel 6' / 'am 7. Mai 2003 in Kraft getreten'. That line is a
# reference, not a provision start.
REF_BEFORE = re.compile(r"\b(?:nach|gemäß)\s+(?:seinem|ihrem)\s*$")
REF_AFTER = re.compile(r"\s*(?:am \d|mit Ablauf|in Kraft)")


def _entry_reference(lines, i):
    return (i > 0 and i + 1 < len(lines) and REF_BEFORE.search(lines[i - 1].rstrip()) is not None
            and REF_AFTER.match(lines[i + 1]) is not None)


def _cells(line):
    for m in CELL.finditer(line):
        yield m.start(), m.group(0)


def _key(num):
    m = re.match(r"(\d+)([a-z]?)", num)
    return int(m.group(1)), m.group(2)


def _run(hits, sym):
    """How many distinct numbers of this symbol form a run from 1 (steps of at most 2, since one number
    can be unread): the symbol whose numbers run from the start is the document's own; the other one
    occurs in quoted amended text."""
    nums = sorted({_key(h[2])[0] for h in hits if h[1] == sym})
    if not nums or nums[0] > 2:
        return 0
    n, prev = 1, nums[0]
    for x in nums[1:]:
        if x - prev > 2:
            break
        n, prev = n + 1, x
    return n


def anchors(text: str, start_line: int = 0):
    """Anchors [(char_offset, symbol, number)] in text order, one per distinct number, for the symbol whose
    numbers run from 1 (§ or Artikel; ties go to the symbol used most). Lines before start_line are not read."""
    lines = text.split("\n")
    off, hits, s_hits = 0, [], []
    for i, ln in enumerate(lines):
        if i >= start_line:
            for c0, cell in _cells(ln):
                m = ANCHOR.fullmatch(cell)
                if m and cell == ln.strip() and _entry_reference(lines, i):
                    continue
                if m:
                    sym = "Artikel" if m.group(1) != "§" else "§"
                    hits.append((off + c0, sym, m.group(2) + (m.group(3) or "")))
                elif ANCHOR_S.fullmatch(cell):
                    s_hits.append((off + c0, "Artikel" if not cell.startswith("§") else "§"))
        off += len(ln) + 1
    if not hits:
        return []
    sym = max(("§", "Artikel"), key=lambda y: (_run(hits, y), sum(1 for h in hits if h[1] == y)))
    hs = [h for h in hits if h[1] == sym]
    ones = [h[0] for h in hs if h[2] == "1"]
    body = ones[-1] if ones else hs[0][0]
    first = {}
    for h in hs:                                  # first cell in the body
        if h[0] >= body:
            first.setdefault(h[2], h)
    for h in hs:                                  # else first cell anywhere
        first.setdefault(h[2], h)
    nums = {_key(n)[0] for n in first}
    for pos, sy in s_hits:                        # 's' for 8: only where 8 is the one missing number between
        if sy == sym and 8 not in nums and 7 in nums and 9 in nums and pos >= body:   # its neighbours
            first["8"] = (pos, sym, "8")
            nums.add(8)
            break
    return sorted(first.values())
