"""Detached division markers before marked articles, including displaced column text."""
import re

from ..common.boundaries import _quotes
from ..common.label_numbers import roman_canonical
from .display import _CHAPTER, _title
from .printed import _ID


def _indonesia(rows, ctx):
    """A BAB can remain implicit, but never borrow a Bagian from an earlier BAB."""
    n = next((k for k in reversed(range(len(rows))) if _ID.fullmatch(rows[k][1])), None)
    if n is None or n + 1 >= len(rows) or not _title(rows[n+1][1]):
        return
    i, line = rows[n]
    rest = rows[n+2:]
    heads = [s for s in ctx if s.startswith('chap:')]
    inner = None
    chapter = next((k for k in reversed(range(n)) if rows[k][1].startswith('BAB ')), None)
    if chapter is not None:
        titles = [t for _, t in rows[chapter+1:n]]
        m = re.fullmatch('BAB ([IVXLCDM]+)', rows[chapter][1])
        if (not m or not roman_canonical(m[1]) or not 1 <= len(titles) <= 3
                or not all(t.isupper() for t in titles) or not _title(' '.join(titles))):
            return
        heads = ['chap:' + m[1].lower()]
        inner, n = i, chapter
    group = 'sect-group:' + ''.join(line.split()[1:]).lower().rstrip(':.')
    if not rest:
        return n, heads + [group], inner, None
    # Column labels appear first, before the article display. Their
    # relation to the following prose is not linearly recoverable.
    markers = [t for _, t in rest]
    if len(rest) >= 2 and markers == [f'({k})' for k in range(1, len(rest)+1)]:
        return n, heads + [group], inner, dict(displaced=rest[0][0])
    if (2 <= len(rest) <= 5 and re.match(r'\(1\) [A-Z]', markers[0]) and markers[-2].endswith('.')
            and re.fullmatch(r'jdih\.[a-z-]+\.go\.id', markers[-1])
            and not any(t.startswith(('(', '#')) for t in markers[1:-1])):
        return n, heads + [group], inner, dict(displaced=rest[0][0], watermark=rest[-1][0])


def _dutch(rows):
    if len(rows) < 2 or not (m := _CHAPTER.fullmatch(rows[-2][1])):
        return
    i, text = rows[-1]
    if (i > rows[-2][0]+1 and text.startswith(('De ', 'Het ', 'Op ')) and text.endswith('.') and
            re.search(r'\b(?:is|zijn|wordt|worden) (?:van |overeenkomstig)', text)):
        return len(rows)-2, ['chap:' + m[1].lower()], None, dict(rule=i)


def divisions(lines, chunks, country):
    label = {'id': 'Pasal', 'nl': 'Artikel'}.get(country)
    if not label or len(chunks) < 2:
        return chunks
    out = [chunks[0]]
    active = source = None
    for prev, cur in zip(chunks, chunks[1:]):
        ctx, a = cur['context'], cur['a']
        out.append(cur)
        if (not cur['path'][0].startswith('art:') or a >= len(lines) or not lines[a].startswith('## ' + label + ' ')
                or prev['path'][0].split(':')[0] not in ('pre', 'art') or prev['b'] > a
                or any(not s.startswith('chap:') for s in ctx) or any(s.strip() for s in lines[prev['b']:a])):
            active = None
            continue
        rows = [(j, lines[j].strip()) for j in range(max(prev['a'], a-20), a) if lines[j].strip()]
        # Stop propagation even if this next display cannot be resolved.
        if ctx != source or any(t.startswith(('BAB ', 'Hoofdstuk ', 'HOOFDSTUK ')) for _, t in rows):
            active = None
        if active:
            cur['context'] = active.copy()
        if not re.fullmatch('## ' + label + r' [1-9]\d*(?: [A-Z].*)?', lines[a].strip()):
            continue
        match = _indonesia(rows, cur['context']) if country == 'id' else _dutch(rows)
        if not match:
            continue
        n, heads, inner, extra = match
        cut = rows[n][0]
        if (not n or not rows[n-1][1].endswith(('.', ';')) or cut <= prev['a']
                or prev['context'] == heads or (inner and heads[0] in prev['context'])):
            continue
        q = []
        for j in range(prev['a'], cut):
            _quotes(q, lines[j].strip())
        if q:
            continue
        prev['b'] = cut
        active, source = heads, ctx
        cur['context'] = heads.copy()
        first = cur
        if extra:
            first = dict(path=['gap:' + str(len(out))], a=min(extra.values()), b=a,
                         label_raw=None, context=heads.copy(), **extra)
            out.insert(-1, first)
        first['display_head'] = True
        if inner:
            first['inner_head'] = inner
    return out
