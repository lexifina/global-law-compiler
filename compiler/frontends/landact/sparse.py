"""Read the ordinary numbering inside corroborated whole-host partitions.

Only common.boundaries proposes structural starts. Local transcriptions here
are all-or-nothing by instrument, not an alternate unmarked-text fallback.
A part owns only its local prefix, not the bodies of any nested parts.
"""
import re
from typing import NamedTuple

from ..common import boundaries as shared
from ..common.furniture import PAGE_NO

COUNTRIES = {'ru', 'gb', 'ec', 'br'}


class Part(NamedTuple):
    kind: str
    parent: int
    start: int
    stop: int
    label: str | None = None
    path: list | None = None
    role: str | None = None


class _Plan(list):
    def __init__(self, data):
        super().__init__()
        self.data = data

    def add(self, kind, up, a, b, label=None, path=None, role=None):
        while a < b and self.data[a:a+1].isspace():
            a += 1
        while b > a and self.data[b-1:b].isspace():
            b -= 1
        if a == b:
            return None
        self.append(Part(kind, up, a, b, label, path, role))
        return len(self)

    def lines(self, a, b):
        for raw in self.data[a:b].splitlines(True):
            if raw.strip():
                yield a + len(raw)-len(raw.lstrip()), raw.strip().decode()
            a += len(raw)

    def complete(self, r):
        # Division rows are envelopes; all other spans must tile the source.
        start, stop = r
        for row in sorted(self, key=lambda x: x.start):
            if row.kind != 'division':
                if (row.start < start or self.data[start:row.start].strip()
                        or row.label and self.data.find(row.label.encode(), row.start, row.stop) < 0):
                    return False
                start = row.stop
        return start <= stop and not self.data[start:stop].strip()


_RU = re.compile(r'(## )?([1-9]\d{0,2}\.)(?!\d)\s*([А-ЯЁ][а-яё]+)')
_GB = re.compile(r'([1-9]\d{0,2}(?:\.|(?=   ))) +(?=[A-Z]|\(1\))')
_VERB = re.compile(r'(?:^|\s)(р\s*е\s*ш\s*и\s*л[оа]?|п\s*о\s*с\s*т\s*а\s*н\s*о\s*в\s*л\s*я\s*(?:ю|е\s*т)):$', re.I)


def _body(out, a, b, cc, lang):
    marks, quotes = [], []
    rows = list(out.lines(a, b))
    style = None
    for j, (off, line) in enumerate(rows):
        if cc == 'ru':
            if not marks:
                if j and (verb := _VERB.search(rows[j-1][1])) and (m := _RU.match(line)):
                    t, prev = rows[j-1]
                    start = t + len(prev[:verb.start(1)].encode())
                    out.add('preamble', 0, a, start)
                    out.add('enacting_words', 0, start, off)
                    style = m[1]
                else:
                    continue
            m = _RU.match(line)
            if m and m[1] != style:
                return False
            if not m and re.match(r'(?:## )?\d+\.(?!\d)', line):
                return False
            if m:
                # Approval reader has independently corroborated the reset
                # after the nested title citations in an enumerated repeal.
                if (quotes and m[3] == 'Опубликовать' and all(x == '»' for x in quotes)
                        and j >= 3 and all(x.startswith('- от ') and x.endswith(('»;', '».'))
                                           for _, x in rows[j-3:j])):
                    quotes.clear()
                if quotes or m[2] != f'{len(marks)+1}.':
                    return False
                marks.append((off, off, m[2]))
        else:
            m = _GB.match(line)
            if not marks:
                if not (m and j >= 2 and line.startswith('1.') and 'In these Bye-Laws' in line
                        and rows[j-1][1] == 'INTERPRETATION' and rows[j-2][1].endswith(':-')):
                    continue
                out.add('preamble', 0, a, rows[j-1][0])
            if m:
                cap, title = rows[j-1]
                if (quotes or not shared._caption(title) or not title.isupper()
                        or m[1].rstrip('.') != str(len(marks)+1)):
                    return False
                marks.append((cap, off, m[1]))
        shared._quotes(quotes, line)
    if len(marks) < (2 if cc == 'ru' else 3) or quotes:
        return False
    for (cap, start, lab), end in zip(marks, [x[0] for x in marks[1:]]+[b]):
        body_end = end
        if end == b:
            pts = shared.split_points(out.data[start:b].decode(), lang, cc, last=True)
            if len(pts) == 1 and pts[0].kind in ('signature', 'furniture'):
                body_end = start+pts[0].offset
        path = [('sec:' if cc == 'gb' else 'art:') + lab.rstrip('.')]
        n = out.add('provision', 0, start, body_end, lab, path)
        if not n:
            return False
        out.add('heading', n, cap, start, role='caption')
        out.add('furniture', 0, body_end, end, role='closing')
    return True


_DECIMAL = re.compile(r'(\d{1,3}(?:\.\d{1,3}){0,4}\.)\s+[А-ЯЁ]')


def _paragraphs(rows):
    """Read a complete decimal outline, never bare numbers in form tables.

    Repeated leaf designations are transcribed twice, not renumbered.
    """
    found, last, quotes = [], {}, []
    for off, line in rows:
        if m := _DECIMAL.match(line):
            seq = tuple(map(int, m[1][:-1].split('.')))
            p = seq[:-1]
            prev = last.get(p, 0)
            if (quotes or not seq[-1] or seq[-1] not in (prev, prev+1)
                    or p and (not found or found[-1][1][:len(p)] != p)):
                return []
            last[p] = seq[-1]
            found.append((off, seq, m[1]))
        elif re.match(r'\d+\.', line):
            return []
        shared._quotes(quotes, line)
    return found if last.get((), 0) >= 2 and any(len(t) >= 3 for _, t, _ in found) else []


def _orders(out, parts, cc, lang):
    kinds = [k for _, _, k in parts]
    if 'annex' not in kinds:
        return False
    split = kinds.index('annex')
    head = kinds[:split]
    n = len(head) - int(head[-1:] in (['signature'], ['furniture']))
    if not (head[:n] == ['provision'] or cc == 'gb' and n >= 4 and
            head[:n] == ['preamble']+['provision']*(n-1)):
        return False
    if not _body(out, parts[0][0], parts[n-1][1], cc, lang):
        return False
    if n > 1 and sum(x.kind == 'provision' for x in out) != n-1:
        return False
    if n < split:
        out.add('furniture', 0, *parts[n][:2], role='closing')
    cover = 0
    index = 0
    for a, b, k in parts[split:]:
        rows = list(out.lines(a, b))
        if k == 'annex':
            index += 1
            nested = (cc == 'ru' and len(rows) > 1 and
                      rows[1][1].startswith(('к административному', 'к муниципальной программе')))
            outline = (_paragraphs(rows) if cc == 'ru' and len(rows) > 1 and
                       rows[1][1] in ('УТВЕРЖДЁН', 'УТВЕРЖДЕН') else [])
            parent = out.add('annex', cover if nested else 0, a, outline[0][0] if outline else b,
                             path=[f'sch:{index}'])
            if index == 1:
                cover = parent
            parents = {(): parent}
            for (off, seq, lab), end in zip(outline, [x[0] for x in outline[1:]]+[b]):
                parents[seq] = out.add('paragraph', parents[seq[:-1]], off, end, lab)
        elif cc == 'ru' and k == 'division' and cover:
            m = re.match(r'## (Глава \d+\.) ', rows[0][1])
            if not m:
                return False
            end = next((off for off, text in rows[1:] if not text[0].islower()), b)
            div = out.add('division', cover, a, end, m[1])
            out.add('heading', div, a, end, m[1])
            out.add('paragraph', div, end, b)
        else:
            return False
    return True


_EC = re.compile(r'Art\. Innumerado \(([1-9]\d{0,3})\)\.-(?= )')


def _counted_folio(line):
    # Ordinance layouts give no evidence that a bare number is a page.
    folded = ' '.join(line.casefold().split())
    return (folded.startswith(('página ', 'pagina ')) and (' de ' in folded or '/' in folded)
            and PAGE_NO.fullmatch(line) is not None)


def _ordinance(out, parts):
    a, b, k = parts[0]
    if k != 'preamble':
        return False
    prefix = list(out.lines(a, b))
    j = next((j for j, (_, t) in enumerate(prefix) if t == 'expide la siguiente:'), 0)
    if not j or j+1 == len(prefix):
        return False
    out.add('preamble', 0, a, prefix[j][0])
    out.add('enacting_words', 0, prefix[j][0], prefix[j+1][0])
    out.add('heading', 0, prefix[j+1][0], b, role='title')
    top, number, quotes = None, 0, []
    for a, b, k in parts[1:]:
        rows = list(out.lines(a, b))
        if not rows:
            return False
        lab = rows[0][1]
        if k != 'division' or quotes:
            return False
        if re.fullmatch(r'SECCIÓN [IVXLCDM]+', lab):
            if len(rows) != 2 or not rows[1][1].isupper():
                return False
            top = out.add(k, 0, a, b, lab)
            out.add('heading', top, a, b, lab)
            continue
        if len(rows) < 3 or not (top and re.fullmatch(r'Parágrafo [IVXLCDM]+', lab)):
            return False
        div = out.add(k, top, a, b, lab)
        j = 2 + int(rows[2][1].isupper())
        if j >= len(rows):
            return False
        out.add('heading', div, a, rows[j][0], lab)
        if _counted_folio(rows[j][1]):
            if j+1 >= len(rows):
                return False
            out.add('furniture', div, rows[j][0], rows[j+1][0])
            j += 1
        starts = []
        for pos in range(j, len(rows)):
            off, line = rows[pos]
            if m := _EC.match(line):
                number += 1
                if quotes or str(number) != m[1]:
                    return False
                starts.append((pos, m[0], number))
            elif pos == j or line.startswith('Art. Innumerado'):
                return False
            shared._quotes(quotes, line)
        for (pos, lab, num), end in zip(starts, [x[0] for x in starts[1:]]+[len(rows)]):
            stop = b if end == len(rows) else rows[end][0]
            folio = rows[end-1][0] if _counted_folio(rows[end-1][1]) else stop
            out.add('provision', div, rows[pos][0], folio, lab, [f'art:{num}'])
            out.add('furniture', div, folio, stop)
    return number >= 3 and not quotes


_BR = re.compile(r'[A-ZÁÉÓÍÊÂÚÃÇ][A-Za-zÀ-ÿ, -]{0,26}\.? ([1-9]\d{0,2}\.?) - *(?=\S)')
_FINAL = re.compile(r'([1-9]\d?º) ')
_PARA = re.compile(r'§ \d+º')


def _decree(out, parts):
    """An older regulation uses the item name as an inline caption.

    Read only whole series. A part may reset the numbering; a repeated
    series within sections has to be qualified by those designations.
    """
    a, b, k = parts[0]
    if k != 'preamble':
        return False
    out.add(k, 0, a, b)
    number, total = 0, 0
    part, title, path = 0, 0, []
    quotes = []
    for a, b, k in parts[1:]:
        rows = list(out.lines(a, b))
        if not rows:
            return False
        lab = rows[0][1]
        if k != 'division' or quotes or len(rows) < 2:
            return False
        if re.fullmatch(r'PARTE [IVXLCDM]+', lab):
            part = div = out.add(k, 0, a, b, lab)
            title, number, path = 0, 0, [lab]
        elif re.fullmatch(r'TITULO [IVXLCDM]+', lab):
            title = div = out.add(k, part, a, b, lab)
            path = path[:int(bool(part))] + [lab]
        elif re.fullmatch(r'SEC[ÇC]ÃO [IVXLCDM]+', lab) and title:
            div = out.add(k, title, a, b, lab)
            path = path[:1+int(bool(part))] + [lab]
        else:
            return False
        j = 1 if _PARA.match(rows[1][1]) else 2
        end = rows[j][0] if j < len(rows) else b
        out.add('heading', div, a, end, lab)
        marks = []
        local = 0
        for off, line in rows[j:]:
            if re.fullmatch(r'(?:SEC[ÇC]ÃO|TITULO|PARTE) [IVXLCDM]+', line):
                return False  # not a confirmed division start
            m = _BR.match(line) or (div == part and _FINAL.match(line))
            if m:
                val = int(m[1].rstrip('.º'))
                if not local and val == 1 and part and div != title:
                    number = 0
                if quotes or val != number+1:
                    return False
                total += 1
                number = local = val
                at = off + len(line[:m.start(1)].encode())
                marks.append((off, at, m[1], [p.lower().replace(' ', ':') for p in path]+[f'art:{val}']))
            elif m := _PARA.match(line):
                marks.append((off, off, m[0], None))
            shared._quotes(quotes, line)
        out.add('paragraph', div, end, marks[0][0] if marks else b)
        for (cap, start, label, address), stop in zip(marks, [x[0] for x in marks[1:]]+[b]):
            if not address:
                out.add('paragraph', div, start, stop, label)
                continue
            cut = stop
            if stop == parts[-1][1]:
                pts = shared.split_points(out.data[start:stop].decode(), 'pt', 'br', last=True)
                if len(pts) == 1 and pts[0].kind == 'signature':
                    cut = start+pts[0].offset
            n = out.add('provision', div, start, cut, label, address)
            out.add('heading', n, cap, start, role='caption')
            out.add('furniture', 0, cut, stop, role='closing')
    return total >= 3 and not quotes


def plan(data, r, cc, lang):
    a, b = r
    parts = [(a+u, a+v, k) for u, v, k in shared.resplit_unlabelled(data[a:b].decode(), lang, cc)]
    if len(parts) < 2:
        return None
    out = _Plan(data)
    ok = (cc in ('gb', 'ru') and _orders(out, parts, cc, lang) or
          cc == 'ec' and _ordinance(out, parts) or cc == 'br' and _decree(out, parts))
    return out if ok and out.complete(r) else None
