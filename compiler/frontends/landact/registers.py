"""Printed municipal registers checked against the following enactment."""
from bisect import bisect_left
import re


_LEADER = re.compile(r'(.+?)\.{4,}\s+([1-9]\d{0,2})')
_ENACT = re.compile(r'Auf(?:grund| Grund) (?:von|des|der) §§?\s*\d|'
                    r'Der Gemeinderat der Gemeinde [A-ZÄÖÜ][\w .-]{1,60} hat am \d')
_PAR = re.compile(r'§\s*([1-9]\d{0,2}[a-z]?)\s+(.+)')
_ROMAN = re.compile(r'([IVXL]+)\.\s+(.+)')
_TOTAL = re.compile(r'(.+?)\s+Seite ([1-9]\d{0,2}) von ([1-9]\d{0,2})')
_DATE = re.compile(r'Ausgefertigt, [^,]{2,60}, \d{1,2}\.\d{1,2}\.\d{4}')
_SEALED = re.compile(r'[A-ZÄÖÜ][\w .-]{1,60}, den \d{1,2}\. [A-ZÄÖÜ][a-zäöü]+ \d{4}')


def _join(parts):
    return ' '.join(' '.join(parts).split()).replace('- ', '-')


def _pages(lines, start, head, places):
    """Check printed page numbers against every entry, including the appendix."""
    end = max(i for i in range(head, len(lines)) if lines[i].strip())
    total = places[-1][1]
    if total < 3:
        return []
    blocks = []
    if _TOTAL.fullmatch(lines[end].strip()):
        title = _join(lines[start:head])
        if not title.startswith('Satzung ') or len(title) < 32:
            return []
        for i in range(head+1, end+1):
            m = _TOTAL.fullmatch(lines[i].strip())
            if m:
                if (int(m[2]) != len(blocks)+1 or int(m[3]) != total or
                        _join([lines[i-1], m[1]]) != title or not lines[i-1].strip()):
                    return []
                blocks.append((i-1, i+1))
    else:
        for i in range(head+1, end+1):
            t = lines[i].strip()
            if t.isdecimal():
                if t != str(len(blocks)+1) or lines[i-1].strip() or i < end and lines[i+1].strip():
                    return []
                blocks.append((i, i+1))
    if len(blocks) != total or blocks[-1][1] != end+1:
        return []
    stops = [a for a, _ in blocks]
    if any(bisect_left(stops, i)+1 != p for i, p in places):
        return []
    return blocks


def _entries(lines, head, formula):
    entries, buf = [], []
    for i, line in enumerate(lines[head+1:formula], head+1):
        t = line.strip()
        if not t or (t == '1' and not any(x.strip() for x in lines[i+1:formula])):
            continue
        m = _LEADER.fullmatch(t)
        if not m:
            if buf or not t.startswith('§'):
                return []
            buf.append(t)
            continue
        p = int(m[2])
        if entries and entries[-1][1] > p:
            return []
        entries.append((_join(buf+[m[1]]), p))
        buf = []
    return [] if buf else entries


def _match_title(lines, c, expected):
    row = lines[c['a']].strip()
    if not row.startswith('## §'):
        return False
    label = re.match(r'## (§\s*\d+[a-z]?)(?:\s|$)', row)
    if not label or label[1] != c['label_raw']:
        return False
    text = row[label.end():].strip()
    a = c['a']
    if text:
        first = a
        offset = len(lines[a][:lines[a].rindex(text)].encode())
        if text == expected:
            return first, offset, first+1
    else:
        first = None
        offset = 0
    for j in range(a+1, min(c['b'], a+5)):
        line = lines[j].strip()
        if not line:
            continue
        if first is None:
            first = j
        if text.endswith('-') and not expected.startswith(text):
            text = text[:-1] + line
        else:
            text = _join([text, line])
        if text == expected:
            return first, offset, j+1
    return None


def _subscription(lines, a, end):
    for i in range(end-1, max(a, end-32), -1):
        t = lines[i].strip()
        if not lines[i-1].strip() and (_DATE.fullmatch(t) or
                (_SEALED.fullmatch(t) and lines[i+1].strip() == 'Digital qualifiziert gesiegelt')):
            words = _join(lines[a:i])
            if 'Inkrafttreten' in words and words.endswith('.'):
                return i
    return end


def registered(lines, chunks, start):
    if len(chunks) < 4 or chunks[0]['path'] != ['pre'] or any(c['context'] for c in chunks):
        return None
    first = chunks[1]['a']
    head = next((i for i in range(start, min(first, start+40))
                 if lines[i].strip() in ('Inhalt', 'Inhaltsverzeichnis')), None)
    if head is None:
        return None
    formula = next((i for i in range(head+1, first)
                    if _ENACT.match(lines[i].strip())), None)
    if formula is None or first-formula > 24:
        return None
    entries = _entries(lines, head, formula)
    if not entries:
        return None
    def block(path, a, b, **kw):
        return dict(path=[path], context=[], label_raw=None, a=a, b=b, **kw)

    out = []
    if _join(lines[start:head]):
        out.append(block('title', start, head))
    toc = block('contents', head, formula)
    out.extend([toc, block('pre', formula, first, verb=formula)])
    ctx, places, steps, pos = [], [], set(), 0
    for c in chunks[1:]:
        if pos >= len(entries):
            return None
        at = c['a']
        if roman := _ROMAN.fullmatch(entries[pos][0]):
            j = next((i for i in range(at-1, out[-1]['a'], -1) if lines[i].strip()), None)
            if (j is None or _join([lines[j]]) != entries[pos][0] or roman[1] in steps
                    or pos+1 >= len(entries)):
                return None
            steps.add(roman[1])
            ctx = ['div:' + roman[1].lower()]
            places.append((j, entries[pos][1]))
            pos += 1
            out[-1]['b'] = j
        title, page = entries[pos]
        m = _PAR.fullmatch(title)
        if not m or c['path'] != ['par:' + m[1]] or not (caption := _match_title(lines, c, m[2])):
            return None
        places.append((at, page))
        out.append(dict(c, context=ctx, display_head=bool(ctx), register_caption=caption))
        pos += 1
    if not _join(lines[formula:places[0][0]]).endswith('beschlossen:'):
        return None
    last = out[-1]
    notices = []
    j = last['a']+1
    annex = False
    for title, page in entries[pos:]:
        if title in ('Hinweis:', 'Bekanntmachungsvermerk:') and not annex:
            kind = 'notice'
        elif title.startswith('Anlage zu § ') and not annex:
            kind = 'anl:1'
            annex = True
        elif annex and title.endswith('verzeichnis'):
            kind = None
        else:
            return None
        while j < len(lines) and _join([lines[j]]) != title:
            j += 1
        if j == len(lines):
            return None
        if kind:
            notices.append((kind, j))
        places.append((j, page))
        j += 1
    end = notices[0][1] if notices else len(lines)
    stop = _subscription(lines, last['a'], end)
    last['b'] = stop
    if stop < end:
        out.append(block('subscription', stop, end))
    for n, (kind, a) in enumerate(notices):
        b = notices[n+1][1] if n+1 < len(notices) else len(lines)
        out.append(block(kind, a, b))
        if kind == 'anl:1':
            out[-1]['label_raw'] = 'Anlage'
    # Caption and page children of a provision must be emitted in byte
    # order, with the intervening words retained in the provision.
    for a, b in _pages(lines, start, head, places):
        owner = next((c for c in out if c['a'] <= a and b <= c['b']), None)
        if owner and owner['path'][0].startswith('par:'):
            owner.setdefault('body_pages', []).append((a, b))
        elif owner:
            toc.setdefault('register_pages', []).append((a, b))
    return out
