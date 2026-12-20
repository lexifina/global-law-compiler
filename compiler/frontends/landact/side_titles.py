"""Nigerian gazette: numbered regulations with headings in the outer margin.

Read body numbers, not arrangement numbers (the list can skip a provision).
Use the list as an independent check on de-interleaving caption fragments.
"""
import re
from ..common.label_numbers import to_roman


_NUMBER = re.compile(r'(?<!\S)([1-9]\d?)(\.?)(—\(1\))? +[A-Z]')


def _words(text):
    return re.sub('[^a-z0-9]', '', text.lower())


def _margin(lines, start, end, column):
    pieces = []
    text = ''
    for i in range(start, min(end, start+9)):
        line = lines[i]
        if column:
            if line[column-2:column] != '  ':
                continue
            part = line[column:].rstrip()
        else:
            if line.startswith(' '):
                continue
            part = re.split(r'  +', line)[0]
        if not part:
            continue
        if part.startswith(' ') or len(part) > 16:
            return [], ''
        text += part
        a = len(line[:column].encode())
        pieces.append((i, a, a+len(part.encode())))
        if part.endswith('.'):
            break
    return pieces, text


def regulations(lines, a):
    t = [s.strip() for s in lines]
    pages = [i for i in range(a, len(t)) if re.fullmatch(r'B +[0-9]+', t[i])]
    if (len(pages) < 7 or any(t[a:pages[0]]) or
            any(t[i].split()[1] != str(k) for k, i in enumerate(pages, 1))):
        return
    p1, p2, p3 = pages[:3]
    head = 'ARRANGEMENT OF REGULATIONS'
    if head not in t[p1+2:p2] or not re.fullmatch(r'S\. I\. No\. \d+ of \d{4}', t[p3+1]):
        return
    arr = t.index(head, p1, p2)
    titles = {}
    for row in t[arr:p3]:
        if m := re.fullmatch(r'(\d{1,2})\. +(.+)', row):
            if int(m[1]) <= max(titles, default=0):
                return
            titles[int(m[1])] = _words(m[2])
    if not titles or 'SCHEDULE' not in t[p2:p3] or 'PART I—' not in '\n'.join(t[arr:p2]):
        return
    if not {'Extraordinary', 'Federal Republic of Nigeria', 'Official Gazette'} <= set(t[pages[-1]+1:]):
        return
    forms = [p for p in pages[3:-1] if re.fullmatch('FORM +[0-9]+', t[p+1])]
    if [i for i in range(p3, pages[-1]) if re.fullmatch('FORM +[0-9]+', t[i])] != [i+1 for i in forms]:
        return
    if (len(forms) < 2 or pages[-len(forms)-1:-1] != forms or
            any(t[p+1].split()[1] != str(k) for k, p in enumerate(forms, 1))):
        return
    last = forms[0]
    seal = [i for i in range(p3, last) if t[i].startswith('MADE at ')]
    if len(seal) != 1 or 'Executive Vice-Chairman' not in t[seal[0]+1:last]:
        return
    end = seal[0]
    pre = [i for i in range(p3, pages[3]) if t[i].endswith('hereby makes the following Regulations—')]
    if len(pre) != 1 or not any(s.startswith('In exercise of the powers ') for s in t[p3:pre[0]]):
        return
    start = next((i for i in range(pre[0]+1, pages[3]) if t[i]), None)
    if not start or not t[start].startswith('PART I—') or t[start] not in t[arr:p2]:
        return

    out = []

    def emit(i, j, step, label=None, **fields):
        out.append(dict(a=i, b=j, path=[step], label_raw=label, context=[], **fields))

    def page(i):
        emit(i, i+1, 'cont', folio=True)

    page(p1)
    emit(p1+1, arr, 'title')
    emit(arr, p2, 'contents')
    page(p2)
    emit(p2+1, p3, 'contents')
    page(p3)
    emit(p3+1, start, 'pre')
    parts, n, sheet = 0, 0, 3
    pending = False
    regs = []
    for i in range(start, end):
        if i == pages[sheet]:
            if pending:
                return
            sheet += 1
            continue
        if t[i].startswith('PART '):
            parts += 1
            if pending or not t[i].startswith('PART '+to_roman(parts)+'—') or not t[i].isupper():
                return
            pending = True
            continue
        m = _NUMBER.search(lines[i])
        if not m:
            if pending:
                return
            continue
        n += 1
        if int(m[1]) != n or not (m[2] or m[3]):
            return
        if sheet % 2:
            col = lines[i].rfind('  ')+2
            if not (4 <= m.start() <= 6 and 78 <= col <= 90):
                return
        else:
            col = 0
            if not (18 <= m.start() <= 23 and lines[i][:m.start()].endswith('  ')):
                return
        regs.append((i, pending, parts, m, col, sheet))
        pending = False
    if pending or parts < 2 or n < 3 or max(titles) != n or len(titles) < n-1:
        return
    for k, (i, lead, part, m, col, sheet) in enumerate(regs, 1):
        stop = regs[k][0]-int(regs[k][1]) if k < n else end
        margins, text = _margin(lines, i, min(pages[sheet], stop), col)
        if not margins or margins[0][0] != i:
            return
        if k in titles and _words(text) != titles[k]:
            return
        if k not in titles and not text.endswith('.'):
            return
        if k == n and (text != 'Citation.' or 'may be cited as' not in lines[i]):
            return
        breaks = [j for j in pages[sheet:] if j < stop]
        emit(i, stop, 'reg:'+str(k), m[1]+m[2], display_head=lead, pages=breaks,
             margins=margins, number_offset=len(lines[i][:m.start()].encode()))
        out[-1]['context'] = ['part:'+to_roman(part).lower()]
    emit(end, last, 'cont')
    for k, p in enumerate(forms, 1):
        page(p)
        emit(p+1, forms[k] if k < len(forms) else pages[-1], 'ann:'+str(k), t[p+1])
    page(pages[-1])
    emit(pages[-1]+1, len(t), 'cont')
    return out
