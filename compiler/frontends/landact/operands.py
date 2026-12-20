"""Amending instructions printed as article headings (AST wave 2, F5): Montenegro, North Macedonia.

A Montenegrin amending decision prints its instruction on a line that starts with the amended act's article
number, and the converter made that line a markdown heading: '## Član 2' (empty) then '## Član 7 mijenja se i
glasi:' and the new wording; '## Član 56 Odluke mijenja se'; '## Neni 58 ndryshohet dhe bëhet:'. Such a line is
the text of the amending article before it, not an article of the act: its number is the amended act's.

operand_heads(lines, chunks) folds a chunk into the article before it where the chunk's heading line goes on
after the number with a lower-case word (a verb or 'stav', 'i 13') or with the amended act's name in the
genitive ('Odluke', 'Statuta', 'Vendimit'). A heading followed by its own capitalised text ('## Član 2 U članu
5 ...') stays an article, and so does a titled heading ('## Član 9 - Naziv').

quoted_articles(lines, chunks) folds the new articles an amending article adds or replaces ('Poslije člana 24
dodaje se novi član koji glasi:' then '## Član 24a' and its wording in quotation marks) into that article: after
an article that ends with the instruction ('... glasi:', 'glase:', 'гласи:', 'bëhet:'), each following article
whose number is not the act's own next one, and that carries a letter suffix, steps back, opens with a
quotation mark, or is the article the instruction names ('6. Článok 10 vrátane nadpisu znie:' then '## Článok 10'). The act's own next article (its number one above the last own one) always stays."""
from __future__ import annotations

import re

HEAD = re.compile(r"^\s*#{1,6}\s*\**\s*(?i:član|члан|clan|čl\.|чл\.|neni|nenit|член)\s*\d{1,3}[a-zа-я]?\.?\s+(?P<rest>\S.*)$")
ACT = re.compile(r"(?:Odluk[eu]|Одлук[еу]|Statuta|Статута|Programa|Програма|Pravilnika|Правилника|Plana|Плана|"
                 r"Vendimit|Statutit|Programit|Rregullores|Ndryshohet|Nryshohet|Shlyhet|Fshihet|Shtohet)\b")


CUE = re.compile(r"(?i)(?:glas[ei]|гласи|гласе|bëhet|bëhen|si vijon|si në vijim|znie|znejú|nasledovne)\s*[:：]\s*$")
NAMED = r"(?i)\b(?:článok|článku|čl\.|član|člana|члан|члана|neni|nenin)\s*%d%s(?![\w])"
OPEN_Q = re.compile(r"^\s*(?:„|,,|“|\"|«|‚‚|»)")
NUM = re.compile(r"^(\d{1,4})([a-zа-я]?)$")


def _art(c):
    p = c.get("path") or []
    m = NUM.match(p[0].split(":", 1)[1].lower().rstrip(".")) if p and p[0].startswith("art:") else None
    return (int(m[1]), m[2]) if m else None


def _last(lines, a, b):
    return next((lines[k].strip() for k in range(min(b, len(lines)) - 1, a - 1, -1) if lines[k].strip()), "")


def _first_text(lines, a, b):
    return next((lines[k] for k in range(a + 1, min(b, len(lines))) if lines[k].strip()), "")


def quoted_articles(lines, chunks):
    out, own, run = [], None, False
    for c in chunks:
        n = _art(c)
        prev = out[-1] if out else None
        if n is not None and prev is not None and own is not None and _art(prev) is not None \
                and prev.get("context") == c.get("context") and n[0] != own + 1 \
                and (run or CUE.search(cue := _last(lines, prev["a"], c["a"]))) \
                and (n[1] or n[0] < own or OPEN_Q.match(_first_text(lines, c["a"], c["b"]))
                     or not run and re.search(NAMED % (n[0], n[1]), cue)):
            out[-1] = dict(prev, b=c["b"])
            run = True
            continue
        run = False
        out.append(c)
        if n is not None:
            own = n[0]
    return out


def _key(t):
    return re.sub(r"\s+", "", t.strip().lstrip("#*").strip().rstrip(".:").lower())


def echoes(lines, chunks):
    """'## §1' / '§1' / '(1) ...' (sk-busovce nariadenie 2019/4-2019): the label printed again under its markdown
    heading opens no second unit. Fold the echo into the heading's chunk where that chunk holds nothing but the
    heading line and the echo line is the same label (spaces and a final stop aside), same path, same context."""
    out = []
    for c in chunks:
        prev = out[-1] if out else None
        if (prev is not None and c.get("path") and c["path"] == prev.get("path") and c.get("context") == prev.get("context")
                and prev["a"] < len(lines) and lines[prev["a"]].lstrip().startswith("#") and c["a"] < len(lines)
                and not any(lines[k].strip() for k in range(prev["a"] + 1, min(c["a"], len(lines))))
                and not lines[c["a"]].lstrip().startswith("#")
                and _key(lines[c["a"]]) == _key(lines[prev["a"]])):
            out[-1] = dict(prev, b=c["b"])
            continue
        out.append(c)
    return out


def operand_heads(lines, chunks):
    out = []
    for c in chunks:
        prev = out[-1] if out else None
        if (prev and c.get("path") and prev.get("path") and c["path"][0].startswith("art:")
                and prev["path"][0].startswith("art:") and prev.get("context") == c.get("context")
                and c["a"] < len(lines)):
            m = HEAD.match(lines[c["a"]])
            if m and (m["rest"][0].islower() or ACT.match(m["rest"])):
                out[-1] = dict(prev, b=c["b"])
                continue
        out.append(c)
    return out
