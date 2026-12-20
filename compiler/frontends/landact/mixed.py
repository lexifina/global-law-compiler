"""Secondary displays in partially marked article series."""
import re

_DISPLAY = re.compile(r'#{1,6}\s+(Art\.\s*(\d+)[º°])\)?')
_JOINED = re.compile(r'\.(Art\. (\d+)º)\)$')
_DASH = re.compile(r'(Art\. (\d+))\.? - [A-ZÀ-Ý]')
_ARTICLE = re.compile(r'(Article (\d+))')
_FR = re.compile(r'(Titre|Chapitre) ([IVX]+|\d+) (?:[:.] *)?\S.{0,180}', re.I)


def bridged(lines, a, b, want):
    return (_DISPLAY.fullmatch(lines[a].strip()) and _DISPLAY.fullmatch(lines[b].strip())
            and any((m := _JOINED.search(lines[i].rstrip())) and m[2] == str(want) for i in range(a+1, b)))


def _decimal(lines, c, following):
    # A decimal series can restart just after an unmarked Part display.
    # Match both neighbouring displays, the Part number and the next label.
    nxt = re.fullmatch(r'sec:(\d{1,3})\.2', following['path'][0])
    if not nxt or not re.fullmatch(r'sec:\d{1,3}\.\d{1,3}', c['path'][0]):
        return None
    part = nxt[1]
    if not (lines[c['a']].startswith('## Section ') and lines[following['a']].startswith('## Section ')):
        return None
    for i in range(c['a']+2, c['b']-1):
        if (lines[i-1].strip().startswith('PART '+part+'—')
                and lines[i].strip().startswith(part+'.1. ')):
            node = dict(a=i, b=c['b'], path=['sec:'+part+'.1'], context=list(following['context']),
                        label_raw=part+'.1.')
            c['b'] = i
            return node
    return None


def expand(lines, chunks):
    """A missing number between adjacent displays or an unmarked continuation.

    Require the same form as the opening article. A heading-only Article N
    may resume after an omission; inline numbers need both neighbours.
    """
    out = []
    french = False
    for ix, c in enumerate(chunks):
        out.append(c)
        if c['path'][0].startswith('sec:') and ix+1 < len(chunks):
            found = _decimal(lines, c, chunks[ix+1])
            if found:
                out.append(found)
        if len(c['path']) != 1 or not re.fullmatch(r'art:\d{1,9}', c['path'][0]):
            continue
        first = lines[c['a']].strip()
        display = _DISPLAY.fullmatch(first)
        dash = _DASH.match(first)
        fr = _ARTICLE.fullmatch(first.lstrip('# ').strip())
        if not (display or dash or (fr and first.startswith('#'))):
            continue
        french |= bool(fr)
        after = chunks[ix + 1] if ix + 1 < len(chunks) else None
        nxt = after['path'] if after else []
        expected = int(c['path'][0][4:]) + 1
        prev = c
        end = c['b']
        for i in range(c['a'] + 1, c['b']):
            s = lines[i].strip()
            if not s:
                continue
            inline = 0
            if display:
                m = _DISPLAY.fullmatch(s)
                if not m and nxt == [f'art:{expected+1}'] and _DISPLAY.fullmatch(lines[after['a']].strip()):
                    m = _JOINED.search(lines[i].rstrip())
                    if m:
                        inline = len(lines[i][:m.start(1)].encode())
            elif dash:
                m = _DASH.match(s)
            else:
                m = _ARTICLE.fullmatch(s)
            if not m or len(m[2]) > 9:
                continue
            num = int(m[2])
            if num < expected or (num != expected and not fr) or nxt == [f'art:{num}']:
                continue
            prev['b'] = i + int(bool(inline))
            prev = dict(a=i, b=end, path=[f'art:{num}'],
                        context=list(c['context']), label_raw=m[1], inline_start=inline)
            out.append(prev)
            expected = num + 1
    if french and not any(c['context'] for c in out):
        _french_heads(lines, out)
    return out


def _french_heads(lines, chunks):
    stack = []
    for i, c in enumerate(chunks):
        if not c['path'][0].startswith('art:'):
            stack.clear()
            continue
        start = c['a']
        seen = []
        for j in range(start - 1, (chunks[i - 1]['a'] if i else 0) - 1, -1):
            if not lines[j].strip():
                continue
            m = _FR.fullmatch(lines[j].strip())
            if not m:
                break
            seen.append(m)
            start = j
        if seen and i:
            chunks[i - 1]['b'] = min(chunks[i - 1]['b'], start)
        for m in reversed(seen):
            if m[1].lower() == 'titre':
                stack = ['titre:' + m[2].lower()]
            else:
                stack = [x for x in stack if x.startswith('titre:')] + ['chap:' + m[2].lower()]
        c['context'] = list(stack)


def regulation(lines, a, markers):
    """A decision followed by the regulation it enacts. Two independent
    number runs, a displayed title and an explicit attachment reference."""
    start = next((i for i in range(a + 1, len(lines)) if lines[i].strip() == 'QUY ĐỊNH'
                  and any(t.strip().startswith('(Ban hành kèm theo Quyết định số') for t in lines[i+1:i+10])), None)
    if start is None:
        return
    run = re.compile(r'^(?:## )?Điều 1\.')
    if not (any(run.match(t.strip()) for t in lines[a:start])
            and any(run.match(t.strip()) for t in lines[start:])):
        return
    lead = markers(lines[:start], a)
    if not lead:
        return
    cuts = [start] + [i for i in range(start+1, len(lines)) if re.fullmatch(r'PHỤ LỤC [IVX]+', lines[i].strip())
                      and any(t.strip().startswith('(Ban hành kèm theo') for t in lines[i+1:i+10])]
    if not markers(lines[start:cuts[1] if len(cuts)>1 else len(lines)], 0):
        return
    for n, (s, end) in enumerate(zip(cuts, cuts[1:]+[len(lines)]), start=1):
        lead.append(dict(a=s, b=end, path=[f'ann:{n}'], label_raw=lines[s].strip(), context=[], attached_vn=n == 1))
    return lead


def chapters(sub, chunks):
    for prev, c in zip(chunks, chunks[1:]):
        if c['a'] <= prev['a']:
            continue
        marks = [j for j in range(max(prev['a'], c['a'] - 5), c['a']) if sub[j].strip()]
        if len(marks) >= 2 and sub[marks[-1]].strip().isupper():
            m = re.fullmatch(r'Chương ([IVXLCDM]+|\d+)', sub[marks[-2]].strip())
            if m:
                prev['b'] = marks[-2]
                c['chap'] = 'chap:' + m[1].lower(), marks[-2]
