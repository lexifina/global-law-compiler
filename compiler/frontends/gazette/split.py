"""Provision split of one gazette item: split_text and _chunk copied verbatim from the lint engine
(lawlint/adapters/core.py at engine commit fc51608, lines 318-432), with one change: the line test
starts_provision is the gazette guard desig.starts_heading (FLAG-10158: number-first designations
followed by a lower-case word are wrapped references, not headings). classify_line, PROV_UNITS and
STRUCT_UNITS come from desig (verbatim engine grammar); split_heading is the engine's (read only)."""
from __future__ import annotations

import os
import re
import sys

try:   # the pinned lint engine (compiler/frontends/LINT_ENGINE_PIN); GLC_LINT_ENGINE overrides it
    from compiler.frontends.lint_engine import engine_on_path
except ImportError:   # imported with compiler/frontends, not the repository root, on sys.path
    from lint_engine import engine_on_path
ENGINE = engine_on_path()
from lawlint.adapters.core import split_heading   # noqa: E402

from .desig import classify_line, PROV_UNITS, STRUCT_UNITS, _TOC_LINE   # noqa: E402
from .desig import starts_heading as starts_provision   # noqa: E402
from .desig import vn_annex_line, vn_division_line   # noqa: E402
from .desig import _TH_ART, _TH_CL   # noqa: E402
from .desig import _VN as _VN_HEAD   # noqa: E402

from ..common.heading_sets import headings_for  # noqa: E402
from ..common.span_close import close_span  # noqa: E402

ENGINE_COMMIT = "fc51608"


# Long opening sentences can exceed the heading-length guard. Require a complete
# printed sequence with two independent starts, not just a citation to an article.
_NATIVE = re.compile(r"^\s*(?:Artículo\s+([1-9][0-9]*)[º°]?\.|MADDE\s+([1-9][0-9]*)-\s+\(1\))\s+\S")


def _native_series(lines):
    hits = [(i, m) for i, line in enumerate(lines) if (m := _NATIVE.match(line))]
    if len(hits) < 3:
        return {}
    found, anchors = {}, 0
    curly = angular = straight = 0
    prev = 0
    for expected, (i, m) in enumerate(hits, 1):
        if m.lastindex != hits[0][1].lastindex or m[m.lastindex] != str(expected):
            return {}
        line = lines[i]
        if _TOC_LINE.search(line) or (i and lines[i - 1].strip()):
            return {}
        for j in range(prev, i):
            t = lines[j]
            curly += t.count('“') - t.count('”')
            angular += t.count('«') - t.count('»')
            straight ^= t.count('"') % 2
        if curly or angular or straight:
            return {}
        prev = i
        c = classify_line(line)
        if c and starts_provision(line, c):
            anchors += 1
        else:
            found[i] = ('art', str(expected), line[m.end(m.lastindex):])
    return found if anchors >= 2 else {}


def _coherent(run) -> bool:
    """Plain section-sign lines form one numbered series: the numbers rise, starting at 1 (or the first number
    seen), with no number twice; quoted or cited lines ('\u00a7 3 gilt entsprechend') rarely do."""
    nums = []
    for _, _, n, _ in run:
        m = re.match(r"^(\d+)", str(n or ""))
        if not m:
            return False
        nums.append(int(m.group(1)))
    return all(b > a for a, b in zip(nums, nums[1:])) and nums[0] <= 2


def _in_toc(lines, i) -> bool:
    """A plain line between two contents entries with dot leaders ('SECTION 3 \u2013 Additional requirements' wrapped
    in a table of contents) is a contents entry too."""
    prev = next((ln for ln in reversed(lines[max(0, i - 3):i]) if ln.strip()), "")
    nxt = next((ln for ln in lines[i + 1:i + 4] if ln.strip()), "")
    return bool(prev and nxt and _TOC_LINE.search(prev) and _TOC_LINE.search(nxt))


_CONGBAO = headings_for('vi', default=False)


def _inline_div(t):
    if not t.startswith(('Mục ', 'MỤC ')) or not re.match(r'^\S+ \d+\. [^«“"]+$', t):
        return False
    raw = ('\n' + t).encode()
    return (t[4:].isupper() and close_span(raw, 0, len(raw), headings=_CONGBAO, trailing=(),
                                          heading_max=250)[1] == 'heading')


def _compact_title(lines, i):
    """Contiguous title between marked articles. Only the first line is
    designated; the last may wrap in sentence case after a comma."""
    raw = ('\n' + lines[i].strip()).encode()
    if close_span(raw, 0, len(raw), headings=_CONGBAO, trailing=())[1] != 'heading':
        return False
    previous = next((s.strip() for s in reversed(lines[max(0, i-10):i]) if s.strip()), '')
    if previous.startswith(('“', '«', '"')) or previous.endswith(':'):
        return False
    if not previous.endswith(('.', ';', '”', ')')) and not previous.isupper():
        return False
    title = []
    for line in lines[i+1:i+13]:
        t = line.strip()
        if not t:
            continue
        if t.startswith('#'):
            c = classify_line(t)
            return bool(title and c and c[0] == 'art' and t.lstrip('# ').startswith(('Điều ', 'ĐIỀU ')))
        if title and _inline_div(t):
            title = [t]
            continue
        if title and vn_division_line(t):
            title.clear()
            continue
        if len(t) > 180 or len(title) >= 5 or t.endswith(('.', ';', ':')):
            return False
        words = t.split()[:2]
        if not t.isupper() and not (not title and len(words) == 2
                                   and all(w.isupper() and len(w) >= 2 for w in words)
                                   or title and title[-1].endswith(',') and t[0].islower()):
            return False
        title.append(t)
    return False


def _bare_div_before_md_article(lines, i) -> bool:
    """A bare Vietnamese division head ('Chương II' alone on its line) whose caption lines in capitals lead to a
    '## Điều N' heading: it opens the division wherever it stands, also after a line the text layer cut off
    mid-sentence ('... hoạt động của' / 'Chương II' / 'LẬP, THẨM ĐỊNH, ...' / '## Điều 3.'; V15 VN class)."""
    m = _VN_HEAD.match(lines[i])
    if not m or m.group("rest").strip(" *") or m.group("sep").strip():
        return False
    caps = 0
    for ln in lines[i + 1:i + 13]:
        t = ln.strip()
        if not t:
            continue
        if t.startswith("#"):
            return caps > 0 and t.lstrip("# ").startswith(("Điều ", "ĐIỀU "))
        if sum(ch.isalpha() for ch in t) >= 3 and t == t.upper():
            caps += 1
            continue
        if caps and (vn_division_line(t) or _inline_div(t)):
            # a section head stacked under the chapter caption ('Chương II' / 'QUY ĐỊNH CỤ THỂ' / 'Mục 1' /
            # 'QUY ĐỊNH VỀ ...' / '## Điều 4.'): both open before the article (FX17, VN chapter-in-article residue)
            caps = 0
            continue
        return False
    return False


def _vn_div_opens_article(lines, i) -> bool:
    """The lines after a plain Vietnamese division head, skipping blank lines, title lines in capitals and further
    division heads ('Chương I' / 'SỬA ĐỔI, BỔ SUNG ...' / 'Mục 1'), reach an article line within 12 lines ('##
    Điều 1.' or a plain 'Điều 1.'): a 'Chương I' or 'Phần 2' inside an annex (a technical regulation, a bidding
    form) opens no article and stays text."""
    for ln in lines[i + 1:i + 13]:
        t = ln.strip()
        if not t:
            continue
        c = classify_line(t)
        if c and c[0] == "art":
            return starts_provision(t, c) or t.startswith("#")
        if c and c[0] in ("chap", "div", "part") and (vn_division_line(t) or _inline_div(t)):
            continue
        if sum(ch.isalpha() for ch in t) >= 3 and t == t.upper() and not t.startswith("#"):
            continue
        return False
    return False


# Quoted commentary following a reference in wrapped Federal Register copy
# ('Section 410 ``is intended ...'). Not a new section or a section title.
QUOTED_SECTION = re.compile(r'^[Ss]ection\s+\d+[a-zA-Z]*(?:\(\w+\))*\s+(?:``|“|")[a-z]')


def _interior_articles(lines, marks):
    """One absent markup token, verified by both neighbours, a title and
    the following numbered paragraph. Match on normalized text only."""
    from unicodedata import normalize
    marked = [(i, int(n)) for i, u, n, _ in marks if u == 'art' and str(n).isdecimal() and
              lines[i].lstrip('# ').startswith('Điều ')]
    for (a, one), (b, three) in zip(marked, marked[1:]):
        if three != one + 2:
            continue
        middle = []
        for i in range(a+1, b-1):
            t = lines[i].strip()
            if not t.startswith('Đi'):
                continue
            t = normalize('NFC', t)
            if not t.startswith(f'Điều {one+1}. ') or not t.split('. ', 1)[1][:1].isupper():
                continue
            if not lines[i-1].rstrip().endswith('.') or not lines[i+1].lstrip().startswith('1. '):
                continue
            c = classify_line(t)
            if c and c[0] == 'art' and not _TOC_LINE.search(t):
                middle.append((i, *c[:3]))
        if len(middle) == 1 and not any('“' in t or '«' in t or 'như sau:' in t for t in lines[a:middle[0][0]]):
            yield middle[0]


def split_text(lines: list[str], first_line: int = 1, md_only: bool = False, allow_one: bool = False):
    """Split a whole act into provisions. Yields dicts: path, label_raw, heading, text, line_start, line_end, context.
    md_only: only markdown heading lines start a provision (layouts that mark every provision with '#').
    allow_one (gazette change): a single provision line splits the text too (an amending notice that adds one
    section: the words before it are a preamble chunk)."""
    marks, plain_art, plain_par = [], [], []
    native = {} if md_only else _native_series(lines)
    for i, ln in enumerate(lines):
        if i in native:
            marks.append((i, *native[i]))
            continue
        is_md = ln.lstrip().startswith("#")
        c = classify_line(ln)
        if not c or _TOC_LINE.search(ln):
            continue
        if md_only and not is_md:
            if c[0] == "art" and starts_provision(ln, c):
                plain_art.append((i, *c[:3]))
            elif c[0] == "par" and ln.lstrip().startswith("\u00a7") and starts_provision(ln, c):
                plain_par.append((i, *c[:3]))
            elif c[0] == "ann" and vn_annex_line(ln) and (i == 0 or not lines[i - 1].strip()):
                # b1r4 (B1.3): a plain Vietnamese annex head after a blank line ('trong\nPhụ lục II.' wrapped)
                marks.append((i, *c[:3]))
            elif (c[0] in ("chap", "div", "part") and (vn_division_line(ln) or _inline_div(ln.strip()))
                  and ((i == 0 or not lines[i - 1].strip()) and i + 1 < len(lines) and not lines[i + 1].strip()
                       and _vn_div_opens_article(lines, i) or _compact_title(lines, i)
                       or _bare_div_before_md_article(lines, i))):
                # B1.7 #22: a plain Vietnamese division head set apart by blank lines ('\nChương IV\n')
                marks.append((i, *c[:3]))
            continue
        if not is_md and (_wrapped(lines, i) or QUOTED_SECTION.match(ln.lstrip())):
            continue
        if not is_md and ln.rstrip().endswith("|"):
            # a flattened table cell ('Article 5-1° |' then '14 |'): a row label, not a provision line (FX3b,
            # gazette class fr-table-cells-article-n-read)
            continue
        if not is_md and _in_toc(lines, i):
            continue
        if md_only or starts_provision(ln, c):
            marks.append((i, *c[:3]))
    if md_only and any(ln.startswith('#') and 'Điều ' in ln for ln in lines):
        marks = sorted(marks + list(_interior_articles(lines, marks)))
    if md_only and len(plain_art) >= 2 and not any(m[1] == "art" for m in marks):
        # '### Section 7' headings over plain 'Article 47.' lines: the headings are structure, the articles provisions
        marks = sorted([(i, "sect-group" if u == "sec" else u, n, r) for i, u, n, r in marks] + plain_art)
        md_only = False
    elif (md_only and not plain_art and len(plain_par) >= 2 and not any(m[1] in PROV_UNITS for m in marks)
          and _coherent(plain_par)):
        # '## Teil 1' headings over plain '\u00a7 1  Geltungsbereich.' lines (FLAG-10257): the headings are
        # structure, the numbered section-sign lines provisions, as with 'Artikel' lines above
        marks = sorted(marks + plain_par)
        md_only = False
    prov_marks = [m for m in marks if m[1] in PROV_UNITS or m[1] in ("ann", "sch")]
    if len(prov_marks) < (1 if allow_one else 2):
        return None
    own = [m for m in prov_marks if m[1] in PROV_UNITS]
    series = len(own) >= 2 and _set_out(lines, own[0]) and len({m[1] for m in own}) == 1 and _coherent(own)
    if allow_one and not series and len(own) < 2 + sum(1 for m in own if not _set_out(lines, m)):
        # (marker screen, cg order-1279-fr) 'Article premier :' set out after 'Arrête :' and then 'Article 2 :',
        # 'Article 3 :' run on after a table or a sentence: one rising series of one unit from 1 is the act's
        # articles even where the later lines are not set apart
        # fewer than two marks: one mark is enough only when its line is set out as a provision line (see
        # _set_out); marks that are not set out are dropped
        drop = {m[0] for m in own if not _set_out(lines, m)}
        marks = [m for m in marks if m[0] not in drop]
        prov_marks = [m for m in prov_marks if m[0] not in drop]
        if not any(m[1] in PROV_UNITS for m in prov_marks):
            return None
    # the provision unit is the most frequent provision unit; others of PROV_UNITS stay inside its text
    from collections import Counter
    cnt = Counter(m[1] for m in prov_marks if m[1] in PROV_UNITS)
    if not cnt:
        return None
    if md_only:
        main = cnt.most_common(1)[0][0]
    else:  # plain text: the highest unit that occurs twice ('§ 1.' lines inside Belgian articles are paragraphs)
        main = next(u for u in ("art", "sec", "reg", "rule", "par", "cl") if cnt.get(u, 0) >= 2 or u == cnt.most_common(1)[0][0])
    starts = [m for m in marks if m[1] in (main, "ann", "sch") or m[1] in STRUCT_UNITS]
    out = []
    ctx: dict[str, str] = {}
    order = ["book", "part", "title", "chap", "div", "subdiv", "sect-group"]
    bounds = [_back(lines, s[0]) for s in starts] + [len(lines)]
    if starts and starts[0][0] > 0:
        pre = lines[:bounds[0]]
        if any(l.strip() for l in pre):
            out.append(_chunk(["pre"], None, None, pre, first_line, [], ))
    in_annex = False
    for k, (i, u, n, rest) in enumerate(starts):
        body = lines[i + 1:bounds[k + 1]]
        if u in STRUCT_UNITS and not in_annex:
            lvl = order.index(u) if u in order else len(order)
            for o in order[lvl:]:
                ctx.pop(o, None)
            ctx[u] = n
            continue
        if u in STRUCT_UNITS:
            out[-1]["_extra"].append((i, bounds[k + 1])); continue
        if u in ("ann", "sch"):
            in_annex = True
        elif in_annex:
            # numbered paragraphs inside an annex stay in the annex
            out[-1]["_extra"].append((i, bounds[k + 1])); continue
        raw = lines[i].strip()
        head = raw.lstrip("#").strip().strip("*").strip()
        lab, hd = split_heading(head)
        is_md = raw.startswith("#")
        rest_s = (rest or "").strip()
        sp = None if (lab or is_md) else _ES_ORD.match(raw)
        if sp:
            # 'Artículo primero.- Las ...', 'ARTICULO UNICO.- Se': the designation ends at '.-'; the words after it
            # are the provision's first line (the engine's split_heading reads numbers only)
            lab, rest_s = raw[:sp.end(1) + 1], sp.group(2)
            c = _chunk([f"{u}:{n}"], lab, None, [rest_s] + body, first_line + i,
                       [f"{o}:{ctx[o]}" for o in order if o in ctx])
            c["line_start"] = first_line + i
            out.append(c)
            continue
        thai = (not is_md and rest_s and (_TH_CL.match(raw) or _TH_ART.match(raw))
                and any("\u0e00" <= ch <= "\u0e7f" for ch in raw[:60]))
        if thai or (not is_md and len(rest_s.strip(" .:-–—*")) > 0
                    and not re.fullmatch(r"[\s.:\-–—*]*\**[^.]{0,80}\**", rest_s)):
            # 'Art. 2. Le bon d'Etat ...': the words after the designation are the provision's first line
            lab = raw[:len(raw) - len(rest_s)].strip().strip("*").strip() if rest_s else lab
            c = _chunk([f"{u}:{n}"], lab or head, None, [rest_s.lstrip(" .:-–—*")] + body, first_line + i,
                       [f"{o}:{ctx[o]}" for o in order if o in ctx])
        else:
            c = _chunk([f"{u}:{n}"], lab or head, (rest_s.strip(" .:-–—*") or None) if rest_s else hd, body,
                       first_line + i + 1, [f"{o}:{ctx[o]}" for o in order if o in ctx])
        c["line_start"] = first_line + i
        out.append(c)
    for c in out:
        for (a, b) in c.pop("_extra", []):
            c["text"] = (c["text"] + "\n" + "\n".join(lines[a:b])).strip("\n")
            c["line_end"] = first_line + b - 1
    return out


# gazette changes (b1r3): a designation line right after a line that ends in a connective is a reference that
# wrapped ('as required by' / 'Sec. 240.15c3-3. Such review'); bare marker lines ('## Article' with no number)
# just before a provision line belong to that provision, not to the one before.
_CONNECTIVE_END = re.compile(r"(?:\b(?:by|in|under|to|of|and|or|see|with|from|at|per|pursuant|section|sections|"
                             r"paragraph|paragraphs|subsection|nach|gemäß|des|der|von|und|oder|de|du|des|et|ou|"
                             r"par|en|del|y|o|conforme)|§|,)\s*$", re.I)
_BARE_MARKER = re.compile(r"^\s*#{1,6}\s*(?:article|artikel|art\.?|artículo|articolo|section|sec\.?|§)\s*$", re.I)


def _wrapped(lines, i) -> bool:
    return i > 0 and bool(lines[i - 1].strip()) and not lines[i - 1].lstrip().startswith("#") and \
        bool(_CONNECTIVE_END.search(lines[i - 1]))


def _back(lines, i) -> int:
    j, k = i, i
    while k > 0 and (not lines[k - 1].strip() or _BARE_MARKER.match(lines[k - 1])):
        k -= 1
        if lines[k].strip():
            j = k
    return j


_BOLD_LINE = re.compile(r"^\s*\*\*([^*]{1,200})\*\*\s*$")


_ES_ORD = re.compile(r"((?:Art[íi]culo|ART[ÍI]CULO)\s+[^\W\d_]+(?:\s+(?:bis|ter|quater|BIS|TER))?)\.-\s*(\S.*)$")


def _chunk(path, label_raw, heading, body, line0, context):
    # trim blank lines, keep words exact; a bold first line is the provision's heading
    a, b = 0, len(body)
    while a < b and not body[a].strip(): a += 1
    if heading is None and a < b and _BOLD_LINE.match(body[a]):
        heading = _BOLD_LINE.match(body[a]).group(1).strip(); a += 1
        while a < b and not body[a].strip(): a += 1
    while b > a and not body[b - 1].strip(): b -= 1
    # b is exclusive. With no body left, stop at the label or heading, not at the next line.
    return {"path": path, "label_raw": label_raw, "heading": heading, "text": "\n".join(body[a:b]),
            "line_start": line0 + a, "line_end": line0 + b - 1, "context": context, "_extra": []}


# ---------------------------------------------------------------- metadata
DATE = r"(\d{4}-\d{2}-\d{2})"
KIND_RX = [
    ("other", r"nález|ruling|judgment|sdělení|oznámení"),
    ("constitution", r"constitu|ustav|grondwet|verfassung|kushtetut|konstitu|bunreacht|宪法|헌법|دستور|قانون-اساسی|"
                     r"σύνταγμα|ústav|alaptorveny|perlembagaan|^ps$|anayasa|sahmanadrutyun|vorfassung"),
    ("code", r"^cod|kodeks|kodek|mecelle|^coip|法典|^code|codigo|código|^kodi|zakonik|zákoník"),
    ("treaty", r"international|treat|traite|tratado|convention|konvent|^accord|acords|agreement|^sbms$|dogovor|ugovor|"
               r"convenis|acordos|^untc|条约"),
    ("decree", r"aktnormativ|decree|decret|décret|decreto|dekret|ukaz|فرامین|مرسوم|ordonnance|ordenanza|decrets-lois|decretos-ley|"
               r"royal-decrees|proclamation|uredba"),
    ("regulation", r"^vendim|udhezim|rregullore|regulat|reglement|reglamento|verordnung|naredba|rendelet|maarus|pravilnik|postanov|subsidiar|"
                   r"statutory-instrument|^si$|^sub$|legal-notice|^rules|مقررات|peraturan|vyhlask|vyhláš|nařízení|directive|"
                   r"instrukt|instrukc|^prakas|^lbk$|bekendtg|^bl$|uredb"),
    ("order", r"^urdh|^order|arrete|arrêté|acuerdo|resolu|hatarozat|^avisos|amending-orders|decision|rozhodnut|^ordin|"
              r"^ordre|^usnes|^nalog|befehl|أوامر|قرار"),
    ("statute", r"\bact|^acts|^law|zákon|likum|^laws|^loi|^lois|^ley|^leyes|^lei|^leis|^ligj|zakon|qanun|gesetz|^wet|^lov$|^laki|"
                r"seadus|torveny|törvény|undang|法律|^법|قانون|قوانین|التشريعات|νόμοι|κεφάλαια|^cap$|chapters|revised-laws|"
                r"proclamations|^sb$|statut|^lleis|^leggi|^legge|^zakony|^ustawa|^lag$|^lög|^log$|^kanun|^akt|"
                r"legislacio|legislation|^chap"),
]
PRIMARY_KINDS = {"constitution", "statute", "code"}


def _set_out(lines, m) -> bool:
    """True when a provision mark's line is set out as a provision line: a markdown heading, bold, a section
    sign, or an upper-case designation word. A wrapped sentence ('section 302. Section ...', 'artículo 52."'),
    a page citation ('S. 879), wird verordnet'), a topic heading in a discussion ('## Section 9 Take' followed by
    '## Critical Habitat') or a paragraph ('Section V.B. provides ...') is not."""
    head = lines[m[0]].lstrip()
    word = head.lstrip("#* ").split(" ", 1)[0]
    letters = "".join(ch for ch in word if ch.isalpha())
    if not (word.startswith("§") or (letters[:1].isupper() and len(letters) >= 3)):
        return False
    if not (head.startswith(("#", "**", "§")) or head[:1].isupper()):
        return False
    if head.startswith("#"):
        lvl = head[:len(head) - len(head.lstrip("#"))] + " "
        if any(ln.lstrip().startswith(lvl) for ln in lines[m[0] + 1:]):
            return False
    if not head.startswith(("#", "**", "§")) and not letters.isupper():
        # a plain line: set apart (a blank line or an enacting line ending in ':' before it, 'Arrête :') and
        # either short or labelled with ':'/'.-'/'-' ('Article premier : Il est'); all capitals ('ARTÍCULO ÚNICO.-') pass
        prev = lines[m[0] - 1].strip() if m[0] > 0 else ""
        if prev and not prev.endswith(":"):
            return False
        if len(head.rstrip()) > 100 and not re.match(r"\S+(\s+\S+){0,2}\s*(:|\.-|-)", head):
            return False
    return True
