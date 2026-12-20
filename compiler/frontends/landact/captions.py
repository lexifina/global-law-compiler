"""Captions carried at the end of an article (AST wave 2, F5): Montenegro, North Macedonia, Slovakia.

A converted municipal act prints the title of the next part or the caption of the next article on its own
line(s) above that article's heading, and the splitter leaves them at the end of the article before:
'... u ženskom rodu.' / 'II USLOVI I VISINA' / '## Član 4'; '... naknadu.' / 'Rodna senzitivnost' / '## Član 2';
'II. ORGANIZIMI ...' / '1. Këshilli' / 'a) Konstituimi' / '## Neni 9'. They are headings before the next article.

carry_head(A, r, following) -> (start, end) of that caption block at the end of the provision range r, or None.
A front part (preamble) made of such lines only, one of them in capitals or numbered, is a heading as a whole
('STATUT I KOMUNËS ÇAIR' / 'I. DISPOZITAT E PËRGJITHSHME' / '## Neni 1'). The block is at most five short lines (three or more only with a numbered or capitals line) directly before the next article heading; each is a title (a capital
first letter after an optional Roman, Arabic or letter enumerator, no end punctuation, no designation, no
sign-off line); the line before the block ends a sentence (or a blank line separates them); and the
provision keeps text of its own before it."""
from __future__ import annotations

import re

from . import signoff

NEXT = re.compile(r"^\s*#{1,6}\s*\**\s*(?:Član|Члан|Clan|Čl\.|Чл\.|Neni|Nenit|Член|Článok|ČLÁNOK|§)\s*\d")
ENUM = re.compile(r"^(?:(?:[IVXLC]{1,6}|\d{1,2}|[a-zа-ш])(?:\s*[.)]\s*|\s*[-–]\s*|\s+)"
                  r"|(?:dh|gj|ll|nj|rr|sh|th|xh|zh|[çëčćšžđ])\s*[.)]\s*)(?=\S)")   # Albanian letters: 'ç) Tribuna publike'
DESIG = re.compile(r"(?i)^\s*(?:član|члан|clan|čl\.|чл\.|neni|nenit|член|článok|§|príloha|prilog|прилог|aneks)\s*\d")
_END = (".", "!", "?", ":", ";", "”", "“", '"', ")", "»", "«", "’", ",")
_STOP = (".", ";", ",", ":", "!", "?")


def _title(t: str) -> bool:
    s = re.sub(r"\s+", " ", t).strip().strip("*").strip()
    if not s or len(s) > 120 or s.endswith(_STOP) or s.startswith(("-", "•", "–", "*", "(", "„", "“", '"')):
        return False
    if DESIG.match(s) or signoff.kind(s) is not None and signoff.kind(s) not in ("caps", "name", "word"):
        return False
    m = ENUM.match(s)
    body = s[m.end():] if m else s
    body = body.lstrip("-–. ")
    if not body or not body[0].isupper() or re.search(r"\d", body):
        return False
    if s.upper() != s and (len(s.split()) > 8 or not m and s.split()[-1] in _OPEN_WORDS):
        return False                              # nine words or more not in capitals, or a plain line left open
    if s.rstrip("“”\"»’").endswith(_STOP):
        return False                              # a sentence closing a quotation
    return len(re.findall(r"[^\W\d_]{3,}", body)) >= 1


def _cont(t: str, above: str) -> bool:
    """The second line of a numbered or capitals title wrapped over two lines ('IV. Kryerja e punëve sipas parimit
    të' / 'subsidiaritetit'; 'b) Të drejtat dhe obligimet e anëtarëve të' / 'Këshillit.')."""
    s = re.sub(r"\s+", " ", t).strip()
    a = re.sub(r"\s+", " ", above).strip()
    if not s or len(s) > 80 or len(s.split()) > 8 or re.search(r"\d", s) or s.startswith(("-", "•", "(", "„", "“", '"')):
        return False
    if s.rstrip(".").endswith(_STOP) or not _title(a) or a.endswith(_STOP) or not (ENUM.match(a) or a.upper() == a):
        return False
    return bool(re.search(r"[^\W\d_]{3,}", s))


def carry_head(A: bytes, r, following: str, preamble=False):
    if not NEXT.match(following):
        return None
    s0, e0 = r
    try:
        text = A[s0:e0].decode("utf-8")
    except UnicodeDecodeError:
        return None
    rows, pos = [], s0
    for ln in text.split("\n"):
        if ln.strip():
            rows.append((pos, ln))
        pos += len(ln.encode("utf-8")) + 1
    k = len(rows)
    while k > 0 and len(rows) - k < 5 and (_title(rows[k - 1][1]) or k >= 2 and _cont(rows[k - 1][1], rows[k - 2][1])):
        k -= 1
    while k < len(rows) and not _title(rows[k][1]):
        k += 1                                    # a block opens on a title line, never on a continuation
    if preamble and k == 0:                       # a front part of titles only: the act's title and first part
        block = [re.sub(r"\s+", " ", t).strip() for _, t in rows]
        return (rows[0][0], e0) if any(ENUM.match(t) or t.upper() == t for t in block) else None
    for k in range(max(k, 2), len(rows)):          # the longest detached block; the label line and text stay
        block = [re.sub(r"\s+", " ", t).strip() for _, t in rows[k:]]
        if len(block) > 2 and not any(ENUM.match(t) or t.upper() == t for t in block):
            continue                              # three or more plain lines: not a part title with its sections
        prev_off, prev = rows[k - 1]
        if DESIG.match(prev.strip().lstrip("#*").strip()):
            # the title printed under its own designation line goes with it: a part over '## §' units
            # ('## Článok 2' / 'Pôsobnosť Mesta Zvolen ...' / '## §3'); otherwise both stay
            if not (prev.lstrip().startswith("#") and k >= 3 and following.lstrip("# ").startswith("§")
                    and not prev.lstrip("# ").startswith("§")):
                return None
            k -= 1
            prev_off, prev = rows[k - 1]
        blank = A[prev_off:rows[k][0]].count(b"\n") >= 2
        if blank or prev.strip().endswith(_END):
            return rows[k][0], e0
    return None                                   # nothing carried, or a wrapped sentence going on


# Words a caption never ends on: articles, prepositions and conjunctions (Albanian, Montenegrin, Slovak).
_OPEN_WORDS = {"e", "të", "së", "në", "me", "për", "dhe", "i", "nga", "ose", "si", "që", "u", "na", "za", "od", "da",
               "se", "sa", "iz", "o", "koji", "koja", "koje", "kojim", "a", "v", "vo", "so", "z", "zo", "k", "ku",
               "pre", "do", "ktorým", "ktorá", "ktoré", "alebo", "ako", "и", "у", "на", "за", "од", "да", "се", "са"}


def continues(A: bytes, h, e: int) -> bool:
    """A first line after the label that a sentence goes on from ('Selia e Komunës së Gostivarit është në qytetin e'
    / 'Gostivarit, bulevardi ...'; 'Me këtë statut të Komunës së Gostivarit' / '(në tekstin e mëtutjeshëm: ...'):
    it ends on an article, preposition or conjunction, or the next line follows with no blank line and opens a
    parenthesis. Not a caption."""
    t = A[h[0]:h[1]].decode("utf-8", "replace").strip()
    words = t.split()
    if words and words[-1] in _OPEN_WORDS:
        return True
    nl = A.find(b"\n", h[1], e)
    if nl < 0:
        return False
    rest = A[nl + 1:e].decode("utf-8", "replace")
    first = rest.lstrip(" ").split(" ", 1)[0]
    return rest.lstrip(" ")[:1] == "(" or (rest[:1] not in ("", "\n") and first.endswith(",") and len(first) > 2)

