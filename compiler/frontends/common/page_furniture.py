"""Page furniture printed inside running text, for every adapter (F3, AST wave 2, 18 Dec 2026).

Text sources converted from print (PDF text layers, OCR, markdown made from PDF) keep each page's
number, running head and footer, and the gazette page head, wherever the page broke: often in the
middle of an article ("relating to social and" / "41" / "economic situations").  An adapter that
cuts provisions by their markers leaves those lines inside the provision.  This module finds them
in a whole document, so an adapter can hold each one in its own furniture node (kind `furniture`,
schema/core/06_effect.txt): the tree still covers every byte, and no law text leaves a provision.

Only WHOLE LINES are ever returned, and only lines that are furniture as a whole.  A line that
mixes furniture with other words is left alone.  Every span is the line's non-blank bytes.

    spans(data: bytes) -> list[tuple[int, int, str]]
        (start, end, role) byte spans, sorted; role is "folio" (a page number), "running_head"
        (a running head or footer, a gazette page head) or "initials".  Evidence, all from the document itself:
          folio          "Page 3", "Page 3 of 9", "- 12 -", "Seite 2", "Página 4"; or a bare number
                         on its own line that belongs to a run of page numbers (each next one 1-3
                         higher, two alone exactly 1 higher, at least MIN_GAP bytes apart) where each number kept shows print
                         layout: it cuts a sentence, stands far indented, or is followed by a page gap
                         (two blank lines); a lone bare number only when both cut and gap or indent hold;
                         none where the numbers with print layout go down in more than a fifth of steps
                         (footnote and form numbers that restart on every page); never a number right
                         after a word that takes one ("nach Satz" / "1", "Article" / "5"); never a number in a
                         table read one cell per line (a short cell right above and right below it, one with
                         a figure, and no page gap or indent: LV "līdz 220" / "2" / "līdz 7 1").
          running_head   a short line that repeats (digits aside) at least twice, MIN_GAP bytes
                         apart, standing on its own, and naming a publisher, a gazette, a page, a
                         web site or a postal/telephone address (CUE); or a gazette page head:
                         a gazette name with the page number first or last ("2594 BULLETIN
                         OFFICIEL Nº 7454 ...", "... BULLETIN OFFICIEL 2595") and at most three
                         other words besides issue and date words (never a sentence that names it); or a line that
                         repeats three times and stands next to accepted page numbers; or an OCR
                         variant (NEAR alike, same kind of cue) of an accepted running head.
          initials       (U4, 18 Dec 2026) the hand initials at a page's foot, read by OCR as one or two short
                         "words" ("If", "Af", "À £"): a line of at most two tokens, the first of two or three letters (or
                         "£", "ß", "&"), no digit, never a function word ("Le", "de", "et", "the" ...) or a roman number, with a
                         blank line or the document's end right after it, the line before it complete (ends
                         with ".", ";", "-", ")", "/" or a digit; a list's "a." or an ordinal "º" is never one) and the next text not continuing a
                         sentence (not starting in lower case).  Each page of a scanned Benin decree carries one.
        Never a running head: a line with fewer than two letters, a list item ("- Fax number: ()"; a
        catchword such as "(2) Dalam ..." that repeats the next page's first words may be one), a
        publisher's note where a table is left out ("Vous pouvez consulter le tableau ..."), a source note
        citing a gazette's page ("Retificação - Diário Oficial ..., p. 17"; "Journal officiel ... p. 0048"),
        a table row's label between two figure cells ("0" / "10425 - PRODUCIDO BOLETIN OFICIAL" / "500.000").
        Never furniture: markdown headings, table rows, article/section/chapter/annex labels, a
        YAML front matter block, a line that starts in lower case or ends a sentence (".", ";",
        ","), and any line longer than MAX_LEN characters.
    inside(found, s, e) -> list[(start, end, role)]   the spans of found that lie within [s, e).
    carve(nodes, A, th, child, trim) -> int   hold those lines as furniture children of the provisions of a
        node-row adapter (gazette, repo_prov, landprov); see the function.
"""
from __future__ import annotations

import re
from bisect import bisect_left
from difflib import SequenceMatcher
from typing import Iterable

from .furniture import _MONTHS   # month names: one table for every adapter (test_month_tables_parity)

MIN_GAP = 300          # bytes between two members of one page run / two copies of one running head
MAX_LEN = 160          # characters: a running head is short
INDENT = 8             # leading spaces of a centred page number
CELL = 24              # characters: a table cell read as a line of its own is short
NEAR = 0.85            # similarity of an OCR variant to an accepted running head

_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "0123456789" * 2)
_EXPLICIT = re.compile(
    r"^(?:[-–—]\s*\d{1,4}\s*[-–—]|"
    r"(?:page|pg\.|p[áa]gina|pagina|seite|strona|str\.|стр\.?|oldal|sayfa|halaman|pagină)\s*\d{1,4}"
    r"(?:\s*(?:/|de|of|von|из|z|din|dari|sur|di)\s*\d{1,4})?)$", re.I)
_BARE = re.compile(r"^\d{1,4}$")
_HEAD_NUM = re.compile(r"^(\d{1,5})\s+\S|\S\s+(\d{1,5})$")
_MDH = re.compile(r"^#{1,6}\s")
_LABEL = re.compile(
    r"^(?:\**\s*)(?:art(?:icle|icolo|ículo|igo|ikel|ykuł|\.)?|§|section|sec\.|chapter|part|title|titre|"
    r"título|capítulo|chapitre|annex|annexe|anexo|schedule|appendix|rule|regulation|clause|"
    r"článek|čl\.|члан|статья|стаття|madde|pasal|điều|bab|kapitel|abschnitt|teil|hoofdstuk|"
    r"المادة|مادة|الفصل|الباب)\b", re.I)
_CUE = re.compile(
    r"(?:www\.|https?://|\bsite\s*:|\bt[ée]l\.?\s*:|\btel\.\s*\+?\d|\bfax\b|e-?mail\s*:|\bb\.\s?p\.?\s*:?\s*\d|\bbp\s*:\s*\d|"
    r"p\.\s?o\.\s?box|bulletin officiel|official gazette|gazette officielle|journal officiel|"
    r"bolet[ií]n oficial|di[áa]rio oficial|gaceta oficial|gazzetta ufficiale|amtsblatt|dziennik urz[ęe]dowy|"
    r"monitorul oficial|national legislation|unofficial translation|government printer|printed by|"
    r"©|copyright|\bpage\s+\d|p[áa]gina\s+\d|seite\s+\d|الجريدة الرسمية)", re.I)
_GAZETTE = re.compile(
    r"(?:bulletin officiel|official gazette|gazette officielle|journal officiel|bolet[ií]n oficial|"
    r"di[áa]rio oficial|gaceta oficial|gazzetta ufficiale|amtsblatt|dziennik urz[ęe]dowy|monitorul oficial|"
    r"government gazette|الجريدة الرسمية)", re.I)
_WORD = re.compile(r"[^\W\d_]{2,}")
# words a gazette page head carries besides the gazette's name: issue, part, date (months, ordinal suffixes)
_HEAD_SKIP = re.compile(
    r"^(?:no|nr|nº|n°|vol|part|parte|partie|teil|series|serie|série|extraordinary|extraordinaire|extraordinaria|"
    r"supplement|supplément|suplemento|page|pages|página|seite|of|de|du|la|le|des|the|del|di|der|da|do|"
    r"st|nd|rd|th|er|ème|issue|année|year|año|ano|jahrgang|anno|"
    r"moharrem|safar|rabii|joumada|rajab|chaabane|ramadan|chaoual|kaada|hija|hijja|"
    + "|".join(_MONTHS[k] for k in ("en", "fr", "es", "pt", "de", "it", "nl", "pl", "hu")) + r")$", re.I)
_TWO_LETTERS = re.compile(r"[^\W\d_].*[^\W\d_]")
_ITEM = re.compile(r"^(?:[-–—•*·▪]\s|\(?[a-z0-9]{1,3}[.)]\s)", re.I)
# editorial notes printed where a table or figure is left out: not law text, but no page furniture either
_NOTE = re.compile(r"^(?:Vous pouvez consulter|Voir (?:le|la|les) (?:tableau|image|fac-similé)|You can (?:see|consult)|"
                   r"Puede consultar|Veja (?:a|o) (?:tabela|imagem))", re.I)
# a page cited after a publication's name ("Retificação - Diário Oficial Executivo I 27/04/1994, p. 1"): a source note
_CITED = re.compile(r"(?:^|[\s,(])(?:p|pp|pág|págs|pag|pg)\.\s*\d", re.I)
_FIGURE = re.compile(r"^\d[\d.,\s]*$")      # an amount cell ("0", "500.000", "1 234,50")
_LINK = re.compile(r"\]\((?:https?:)?//|<https?://")   # a cited source with its link (BE "(1)<DCFR [..](https://..)>")
_REF_END = re.compile(
    r"(?:^|[\s(])(?:satz|absatz|abs|art|artikel|nr|nummer|no|nos|section|sec|sections|article|articles|paragraph|para|"
    r"ziffer|punkt|buchstabe|anlage|annex|schedule|rule|regulation|chapter|kapitel|teil|part|seite|page|pages|p|pp|"
    r"item|clause|alinéa|al|point|ust|ustęp|pkt|lit|čl|odst|stavak|članak|artículo|artigo|inciso|número|nº|n°|"
    r"nr\.?)\.?$|[§№#]$", re.I)
_END = tuple(".;,:")
# Latin letters only: in Korean, Chinese, Arabic ... a whole clause can be two short words ("특례를 둔다.")
_INITIALS = re.compile(r"^(?:[A-Za-zÀ-ÖØ-öø-ÿ]{2,3}|[£ß&])[.,]?(?:\s+(?:[A-Za-zÀ-ÖØ-öø-ÿ]{1,3}|[£ß&])[.,]?)?$")
_FUNCTION = {"le", "la", "les", "l", "de", "du", "des", "un", "une", "et", "en", "au", "aux", "à", "a", "ce", "se", "sa",
             "son", "ses", "par", "pour", "sur", "il", "ils", "elle", "on", "ne", "pas", "qui", "que", "est", "the",
             "an", "of", "to", "in", "and", "or", "for", "by", "on", "is", "be", "el", "los", "las", "lo", "y", "o",
             "e", "ou", "ni", "etc", "mais", "da", "do", "dos", "das", "der", "die", "das", "und", "von", "zu", "art", "no", "nr", "n",
             # Latin ordinal adverbs of inserted articles ("Art. 3" / "bis."), never initials
             "bis", "ter", "quater", "quinquies", "sexies", "septies", "octies", "novies", "nonies", "decies"}
_SENT_END = tuple(".:;!?)]»\"”’。")


def _lines(data: bytes):
    """(start, end, text) of each line; start/end are the line's non-blank bytes (end=start if blank)."""
    out = []
    p, n = 0, len(data)
    while p <= n:
        q = data.find(b"\n", p)
        q = n if q < 0 else q
        raw = data[p:q]
        s = p + (len(raw) - len(raw.lstrip(b" \t\f\r\v")))
        e = p + len(raw.rstrip(b" \t\f\r\v"))
        t = data[s:e].decode("utf-8", "replace") if e > s else ""
        ind = len(raw) - len(raw.lstrip(b" \t"))
        out.append((s, max(s, e), t, ind, b"\f" in raw))
        p = q + 1
    return out


def _front_end(L) -> int:
    """First line after a leading YAML front matter block ('---' ... '---'), else 0."""
    if not L or L[0][2] != "---":
        return 0
    for i in range(1, min(len(L), 400)):
        if L[i][2] in ("---", "..."):
            return i + 1
    return 0


_SPACED = re.compile(r"(?<=\b\w) (?=\w\b)")


def _protected(t: str) -> bool:
    # a letter-spaced label ("A r t i c l e  45") is a label too
    return bool(_MDH.match(t) or t.startswith("|") or _LABEL.match(t) or _LABEL.match(_SPACED.sub("", t)))


def _prev_nb(L, i, skip):
    j = i - 1
    while j >= 0 and (not L[j][2] or j in skip):
        j -= 1
    return j


def _next_nb(L, i, skip):
    j = i + 1
    while j < len(L) and (not L[j][2] or j in skip):
        j += 1
    return j


def _in_table(L, i) -> bool:
    """A short cell right above and right below the line (no blank line between), one of them holding a
    figure: a table read one cell per line (LV "līdz 220" / "2" / "līdz 7 1"), where a cell cuts no sentence."""
    if i < 1 or i + 1 >= len(L):
        return False
    a, b = L[i - 1][2], L[i + 1][2]
    return bool(a and b and len(a) <= CELL and len(b) <= CELL
                and (any(c.isdigit() for c in a) or any(c.isdigit() for c in b)))


def _in_row(L, i) -> bool:
    """A figure cell right above and right below the line: a table row's label ("0" / "10425 - PRODUCIDO BOLETIN
    OFICIAL" / "500.000"), never a running head."""
    return 0 < i < len(L) - 1 and bool(_FIGURE.match(L[i - 1][2]) and _FIGURE.match(L[i + 1][2]))


def _cuts_sentence(L, i, skip) -> bool:
    a, b = _prev_nb(L, i, skip), _next_nb(L, i, skip)
    if a < 0 or b >= len(L):
        return False
    pt, nt = L[a][2], L[b][2]
    return (pt.endswith("-") or not pt.endswith(_SENT_END)) and nt[:1].islower()


def _page_gap(L, i) -> bool:
    """Two blank lines after the number (the page break), or one after and two before. A number with
    blank lines only before it and words right after it is a footnote's number, not a page's."""
    after = i + 2 < len(L) and not L[i + 1][2] and not L[i + 2][2]
    both = i + 1 < len(L) and not L[i + 1][2] and i >= 2 and not L[i - 1][2] and not L[i - 2][2]
    return after or both


def _standalone(L, i, ok) -> bool:
    """Blank line or another furniture line (or the edge) on both sides."""
    a, b = i - 1, i + 1
    left = a < 0 or not L[a][2] or a in ok
    right = b >= len(L) or not L[b][2] or b in ok
    return left and right


def spans(data: bytes) -> list[tuple[int, int, str]]:
    L = _lines(data)
    first = _front_end(L)
    folio: dict[int, str] = {}
    # 1. explicit page numbers
    for i in range(first, len(L)):
        t = L[i][2].translate(_DIGITS)
        if t and _EXPLICIT.match(t) and not _protected(t):
            folio[i] = "folio"
    # 2. runs of bare numbers
    bare = [(int(L[i][2].translate(_DIGITS)), i) for i in range(first, len(L))
            if L[i][2] and _BARE.match(L[i][2].translate(_DIGITS))]
    # a number right after a word that takes one ("nach Satz" / "1" / "die ...", "Article" / "5") is the text's
    bare = [(v, i) for v, i in bare if not (i > first and _REF_END.search(L[i - 1][2]))]
    # Page numbers never go down through a document (a number printed at a page's head and foot repeats).
    # Where the bare numbers with print layout go down in more than a fifth of steps (footnote numbers 1, 2, 3
    # on every page, the rows of a form or table), none of them is read as a page number.
    allx = set(folio) | {i for _, i in bare}
    laid = [v for v, i in bare if _cuts_sentence(L, i, allx) or _page_gap(L, i) or L[i][3] >= INDENT or L[i][4]]
    if sum(1 for x, y in zip(laid, laid[1:]) if y < x) * 5 > len(laid):
        bare = []
    chains: list[list[tuple[int, int]]] = []
    for v, i in bare:
        best, step = None, 4
        for c in chains:
            lv, li = c[-1]
            if 1 <= v - lv < step and L[i][0] - L[li][1] >= MIN_GAP:
                best, step = c, v - lv
        if best is not None:
            best.append((v, i))
        else:
            chains.append([(v, i)])
    skip = set(folio)
    for c in chains:
        idx = [i for _, i in c]
        sk = skip | set(idx)
        ev = [(_cuts_sentence(L, i, sk), _page_gap(L, i), L[i][3] >= INDENT or L[i][4]) for i in idx]
        if len(c) >= 2:
            # every number kept shows print layout; at least two do, and one cuts a sentence or is centred;
            # two numbers alone must be consecutive (repoact PL: tariff numbers "1" and "3" in a table)
            keep = [i for i, x in zip(idx, ev) if any(x)]
            vals = {i: v for v, i in c}
            if len(keep) == 2 and vals[keep[1]] - vals[keep[0]] != 1:
                keep = []
            if len(keep) >= 2 and any(x[0] or x[2] for x in ev if any(x)):
                # never a table's number (a short cell right above and below it: "līdz 220" / "2" / "līdz 7 1")
                # whose only print evidence is that "cut": no page gap, no indent; one number left of the run
                # stays only as a lone page number would. Only ever takes numbers out.
                kept = [i for i in keep if not (_in_table(L, i) and not any(ev[idx.index(i)][1:]))]
                if len(kept) == 1:
                    cut, gap, ind = ev[idx.index(kept[0])]
                    if not (vals[kept[0]] >= 2 and cut and (gap or ind)):
                        kept = []
                for i in kept:
                    folio[i] = "folio"
        else:
            cut, gap, ind = ev[0]
            if c[0][0] >= 2 and cut and (gap or ind):
                folio[idx[0]] = "folio"
    # 3. running heads and footers
    key = lambda t: re.sub(r"\s+", " ", re.sub(r"\d+", "#", t.lower())).strip()
    groups: dict[str, list[int]] = {}
    for i in range(first, len(L)):
        t = L[i][2]
        if not t or i in folio or len(t) > MAX_LEN or _protected(t):
            continue
        if t[:1].islower() or (t.endswith(_END) and not t.endswith(("…", "..."))):
            continue
        if (not _TWO_LETTERS.search(t) or (_ITEM.match(t) and not t.endswith(("...", "…"))) or _NOTE.match(t)
                or _LINK.search(t)):
            continue          # a quotation mark, "1.2"; a list item ("- Fax number: ()"); a publisher's note
        groups.setdefault(key(t), []).append(i)
    head: dict[int, str] = {}
    for k, ix in groups.items():
        t0 = L[ix[0]][2]
        gaz = _GAZETTE.search(t0)
        if gaz:
            for i in ix:
                t = L[i][2].translate(_DIGITS)
                g = _GAZETTE.search(t)
                if g is None:                                    # a copy spaced differently ("Dziennik  Urzędowy")
                    continue
                rest = [w for w in _WORD.findall(t[:g.start()] + " " + t[g.end():]) if not _HEAD_SKIP.match(w)]
                if _HEAD_NUM.search(t) and len(rest) <= 3:     # the page head names little but the gazette
                    head[i] = "running_head"
        if len(ix) < 2:
            continue
        spread = all(L[b][0] - L[a][1] >= MIN_GAP for a, b in zip(ix, ix[1:]))
        if not spread:
            continue
        if _CUE.search(t0):
            for i in ix:
                head.setdefault(i, "")
        elif len(ix) >= 3:
            near = sum(1 for i in ix if any(j in folio for j in range(max(0, i - 3), min(len(L), i + 4))))
            if near * 3 >= 2 * len(ix):
                for i in ix:
                    head.setdefault(i, "")
    # an OCR variant of an accepted head that names a publisher or address ("BP : 912 a (RCA)" for
    # "BP : 912 Bangui (RCA)"): same cue, at least NEAR alike, and it too must stand on its own
    known = {key(L[i][2]) for i in head}
    for k, ix in groups.items():
        if len(k) < 20 or not _CUE.search(L[ix[0]][2]) or ix[0] in head:
            continue
        if any(SequenceMatcher(None, k, h).ratio() >= NEAR for h in known if abs(len(h) - len(k)) <= len(k) // 5):
            for i in ix:
                head.setdefault(i, "")
    # never a source note citing a gazette's page ("Retificação - Diário Oficial ..., p. 17") or a table row's label
    # between two figure cells ("0" / "10425 - PRODUCIDO BOLETIN OFICIAL" / "500.000"); only ever takes lines out
    for i in [i for i in head if _CITED.search(L[i][2]) or _in_row(L, i)]:
        del head[i]
    # a cue line must stand on its own (blank lines or other furniture around it)
    ok = set(folio) | set(head)
    changed = True
    while changed:
        changed = False
        for i in [i for i, r in head.items() if r == ""]:
            if not _standalone(L, i, ok):
                del head[i]
                ok.discard(i)
                changed = True
    # 4. page-foot initials (U4): one or two short tokens closing a page, the text around them complete
    ini = []
    for i in range(first, len(L)):
        t = L[i][2]
        if not t or i in folio or i in head or _protected(t) or not _INITIALS.match(t):
            continue
        if any(w.strip(".,").lower() in _FUNCTION or re.fullmatch(r"[IVXLC]+", w.strip(".,")) for w in t.split()):
            continue                                   # a function word, or a roman number (a heading's)
        if i + 1 < len(L) and L[i + 1][2]:
            continue                                   # a page ends right after it: blank line or the end
        a, b = _prev_nb(L, i, set()), _next_nb(L, i, set())
        if a < first or not L[a][2].endswith((".", ";", "-", ")", "/", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0")):
            continue
        if re.search(r"[^\W\d_]-$", L[a][2]):
            continue                                   # a word hyphenated at the line's end goes on here ("Bürgermeis-" / "ter.")
        if b < len(L) and L[b][2][:1].islower():
            continue
        ini.append(i)
    out = [(L[i][0], L[i][1], "folio") for i in folio]
    out += [(L[i][0], L[i][1], "running_head") for i in head]
    out += [(L[i][0], L[i][1], "initials") for i in ini]
    return sorted(out)


def inside(found: Iterable[tuple[int, int, str]], s: int, e: int) -> list[tuple[int, int, str]]:
    found = found if isinstance(found, list) else sorted(found)
    j = bisect_left(found, (s,))
    out = []
    while j < len(found) and found[j][0] < e:
        if found[j][1] <= e:
            out.append(found[j])
        j += 1
    return out


def carve(nodes, A: bytes, th: str, child, trim, roles=("folio", "running_head"), labelled=False,
          unlabelled_explicit=False) -> int:
    """For adapters that keep node rows with [blob, start, end, role] segments and a child(kind, parent, s, e, **kw)
    maker (gazette, repo_prov): each provision with one segment and no children gets the page lines inside it
    (with its own words before and after them) as furniture children; its own words become lead_in / between / closing segments.
    trim(A, s, e) -> (s, e) of the non-blank bytes or None. labelled: only provisions with a printed label.
    unlabelled_explicit: a pass over the unnumbered provisions only (a file held whole as one provision), which
    give up their explicit page lines only ("-2-", "Sayfa 1 / 2", "Page 3 of 9"): never a bare number or a running
    head, whose evidence such a text (tables, forms, publication notes) does not bear (landprov-2 TR, F8). Run
    it after an adapter's own page partition, so that a whole page head found there stays one node.
    Returns the number of furniture nodes made."""
    found = [f for f in spans(A) if f[2] in roles]
    if not found:
        return 0
    explicit = [f for f in found if f[2] == "folio"
                and _EXPLICIT.match(A[f[0]:f[1]].decode("utf-8", "replace").translate(_DIGITS))]
    parents = {x.get("parent_key") for x in nodes}
    made = 0
    for n in list(nodes):
        if n.get("kind") != "provision" or n["node_key"] in parents or len(n.get("segments") or ()) != 1:
            continue
        if n["segments"][0][0] != th:      # a provision of another file of the act
            continue
        pool = found
        if unlabelled_explicit:
            if n.get("label_raw"):
                continue                   # the unlabelled pass: numbered provisions were carved before
            pool = explicit
        elif labelled and not n.get("label_raw"):
            continue                       # labelled=True: a file held whole as one unnumbered provision stays whole
        s0, e0 = n["segments"][0][1], n["segments"][0][2]
        # inside the provision only: its own words before and after (a line closing it stays, so that the
        # provision still spans every child)
        fs = [f for f in inside(pool, s0, e0) if trim(A, s0, f[0]) and trim(A, f[1], e0)]
        if not fs:
            continue
        cuts = [s0] + [x for f in fs for x in f[:2]] + [e0]
        own = []
        for i in range(0, len(cuts), 2):
            if trim(A, cuts[i], cuts[i + 1]):
                own.append([th, cuts[i], cuts[i + 1], "lead_in" if i == 0 else "closing" if i == len(cuts) - 2 else "between"])
        if not own:
            continue
        n["segments"] = own
        for f0, f1, r in fs:
            child("furniture", n, f0, f1, label_source="counted", ext={"role": r})
            made += 1
    return made
