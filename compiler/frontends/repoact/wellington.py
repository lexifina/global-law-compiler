"""Numbered regional bylaws: printed Parts survive outside paragraph echoes.

Columns here are characters. Child material is excised from the parent once,
at byte emission, even if a margin crosses several lines of running prose.
"""
import re


_PART = re.compile(r'^## (\d+)\.\s+\S')
_LABEL = re.compile(r'^## Paragraph (\d+\.\d+(?:\.\d+)?)$')



def _items(lines, a, b, nested=False):
    """A return to the marker column resumes the definition or chapeau.
    Keep the Roman sub-list inside the lettered item that introduces it.
    """
    marker = re.compile(r'\s*(\(i{1,3}\))\s+' if nested else r'\s*(\([a-f1-9]\))\s+')
    spans = []
    for i in range(a, b):
        m = marker.match(lines[i])
        if m:
            j = i+1
            while j < b:
                row = lines[j]
                if row.strip() and (len(row)-len(row.lstrip()) <= m.start(1) or marker.match(row)):
                    break
                j += 1
            spans.append(('subparagraph' if nested else 'paragraph', m[1], [(i, 0, j)]))
    return spans


def _annex(original, t, a, b):
    # The edition profile uses division hulls. Keep the printed Schedule
    # designation in an annex leaf, not an envelope owning all the items too.
    step = original['path'][0]
    blocks = _schedule(t, a, b)
    if not blocks:
        return [original]
    first = blocks[0][2][0][2]
    result = [dict(original, b=first, context=[step])]
    ctx = [step]
    for i, (kind, label, spans) in enumerate(blocks[1:], 1):
        start, _, end = spans[0]
        if label and label.startswith('Part '):
            ctx = [step, 'part:' + label[5:]]
        prefix = 'intro:1' if kind == 'paragraph' else kind + ':schedule'
        result.append(dict(a=start, b=end, path=[prefix, step, str(i)], label_raw=label, context=ctx))
    return result


def refine(lines, chunks):
    t = [s.strip() for s in lines]
    if (not chunks or chunks[0]['path'] != ['pre'] or
            not re.match(r'^## 1\.\s+(Bylaw administration|Preliminary provisions)$', t[chunks[0]['a']]) or
            not any(_LABEL.match(s) for s in t) or
            any(c.get('join') or c.get('col') or c.get('end_col') is not None for c in chunks)):
        return chunks
    navigation = t[chunks[0]['a']].endswith('Preliminary provisions')
    out, context = [], []
    for original in chunks:
        a, b = original['a'], min(original['b'], len(t))
        if original['path'][0].startswith('sch:'):
            out.extend(_annex(original, t, a, b))
            continue
        starts = {a: (original['path'], original.get('label_raw'))}
        # An unmarked successor between two marked paragraphs. Require a
        # three-level address, exact succession and independent clause lead.
        echo = _LABEL.fullmatch(t[a])
        if echo and echo[1].count('.') == 2:
            stem, num = echo[1].rsplit('.', 1)
            nxt = stem + '.' + str(int(num) + 1)
            for i in range(a + 2, b):
                if re.match(re.escape(nxt) + r'\s+[A-Z]', lines[i]):
                    starts[i] = (['par:' + nxt], nxt)
                    break
        for i in range(a, b):
            part = _PART.match(t[i])
            if part:
                starts[i] = (['heading:part'], part[1] + '.')
                after = i + 1
                if after < b and t[after][:1].islower():
                    after += 1
                if any(t[after:b]):
                    starts[after] = (['intro:1'], None)
            if t[i].startswith('(Explanation:') and any(
                    s.endswith(')') for s in t[i:min(i+2, b)]):
                starts[i] = (['note:explanation'], None)
        ix = sorted(starts) + [b]
        for i, j in zip(ix, ix[1:]):
            path, lab = starts[i]
            if path == ['heading:part']:
                context = ['part:' + lab[:-1]]
            c = dict(original, path=path, label_raw=lab, a=i, b=j, context=context)
            if i == a and echo:
                if navigation and echo[1].count('.') == 1 and i + 1 < j:
                    m = re.match(re.escape(echo[1]) + r'\s+(?=\S)', lines[i+1])
                    if m:
                        end = i + 2
                        if end < j and (t[end][:1].islower() or t[end] == 'Wellington Harbour'):
                            end += 1
                        c['bylaw_children'] = [('heading', None, [(i+1, m.end(), end)])]
                elif not navigation and context in (['part:3'], ['part:4']):
                    spans = []
                    for k in range(i+1, j):
                        m = re.search(' {2,}(?=[A-Za-z])', lines[k][61:])
                        if m and 65 <= m.end()+61 <= 70:
                            spans.append((k, m.end()+61, k+1))
                    if spans:
                        c['bylaw_children'] = [('heading', None, spans)]
            if path[0].startswith(('par:', 'intro:')):
                if items := _items(lines, i, j):
                    c.setdefault('bylaw_children', []).extend(items)
            out.append(c)
    return out


def _schedule(t, a, b):
    """Own the display in the annex and split the form, tables and rubrics
    inside it. A place name in a list is not itself a location heading.
    """
    m = re.match(r'^## Schedule (\d+)\s+[–-]', t[a])
    if not m:
        return []
    number = m[1]
    first = a + 1
    if first < b and t[first] == 'lanes and reserved areas':
        first += 1
    blocks = {}

    def mark(i, k='heading', label=None, size=1):
        blocks[i] = (k, label, i+size)

    for i in range(first, b):
        s = t[i]
        if not s:
            continue
        if part := re.match(r'^(Part [A-Z]) [–-] ', s):
            mark(i, label=part[1])
        elif s.startswith('Note:'):
            j = i + 1
            while j < b and t[j]:
                j += 1
            mark(i, 'note', size=j-i)
        elif number == '1' and i+1 < b and t[i+1].startswith(('All that area', 'The more or less continuous area')):
            mark(i)
        elif number == '2' and s in ('Prohibited anchorages', 'Explosives anchorage',
                                    'Bulk oil discharges', 'Restricted access area for non-commercial craft'):
            mark(i)
        elif number == '3' and (not t[i-1] or i == first):
            for j in range(i+1, min(i+3, b)):
                if not t[j]:
                    break
                if t[j].startswith(('All that area', 'Any area within', 'The area shown below',
                                    'Black and white horizontally')):
                    mark(i, size=j-i)
                    break
        elif number == '4':
            if s == 'HOT WORK PERMIT':
                mark(i)
            elif s.startswith('* '):
                mark(i, 'note')
            elif item := re.match(r'^(\d+\.)\s+', s):
                j = i + 1
                while j < b and t[j] and not re.match(r'^\d+\.\s+', t[j]):
                    j += 1
                mark(i, 'paragraph', item[1], j-i)
        elif number == '5':
            if s == 'Wellington pilotage waypoints' and i+1 < b and t[i+1].startswith('(Based on '):
                mark(i, size=2)
            elif s.isupper() and re.fullmatch('[A-Z /]+', s):
                mark(i)
        elif number == '6':
            if re.fullmatch('The (western|eastern) boundary', s):
                mark(i)
            elif item := re.match(r'^(\([ab]\))\s+', s):
                j = i+1
                while j < b and t[j] and not re.match(r'^\([ab]\)\s+', t[j]):
                    j += 1
                mark(i, 'paragraph', item[1], j-i)
    children = [('heading', None, [(a, 0, first)])]
    cur = first
    for i in sorted(blocks) + [b]:
        if any(t[cur:i]):
            children.append(('paragraph', None, [(cur, 0, i)]))
        if i != b:
            k, label, cur = blocks[i]
            children.append((k, label, [(i, 0, cur)]))
    return children


def carve(chunk, parent, lines, raw, bpos, trim, child, counts):
    """Replace the source envelope with disjoint, ordered byte runs."""
    (digest, start, end, _), = parent['segments']
    pieces = []
    pos = start
    for i, (kind, label, spans) in enumerate(chunk['bylaw_children'], 1):
        runs = []
        for line, col, stop in spans:
            a, b = trim(raw, bpos(line) + len(lines[line][:col].encode()), min(end, bpos(stop)))
            assert pos <= a < b <= end
            if r := trim(raw, pos, a):
                pieces.append([digest, *r, 'lead_in' if not pieces else 'between'])
            pos = b
            runs.append([digest, a, b, None])
        node = child(kind, parent, runs[0][1], runs[0][2], label_source='counted',
                     ext={'path': [*chunk['path'], f'{kind}:{i}']})
        node['segments'] = runs
        if label:
            node.update(label_raw=label, label_source='text')
        counts[kind] = counts.get(kind, 0) + 1
        if kind == 'paragraph' and (subs := _items(lines, line+1, stop, nested=True)):
            carve(dict(path=node['ext']['path'], bylaw_children=subs), node,
                  lines, raw, bpos, trim, child, counts)
    if r := trim(raw, pos, end):
        pieces.append([digest, *r, 'closing'])
    assert pieces
    parent['segments'] = pieces
