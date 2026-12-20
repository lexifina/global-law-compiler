"""Terminal municipal explanatory material with signed, numbered evidence."""
import re

from ..common.boundaries import _quotes

_MARK = '## Toelichting (nota-toelichting)'
_CHAP = re.compile(r'Hoofdstuk ([1-9]\d{0,3}) [A-Z].{0,185}[^.;:]')
_GROUP = re.compile(r'Paragraaf ([1-9]\d{0,3})\.([1-9]\d{0,3}) [A-Z].{0,185}[^.;:]')
_TITLE = re.compile(r'Artikel (\d{1,4}(?:\.\d{1,4}){1,2}) ([A-Z][^ ;,:]*)')
_CITE = re.compile(r'Artikel \d+(?:[.:]\d+)*(?:, (?:lid |eerste lid )| (?:van (?:de|het) |'
                   r'is |(?:Wabo|MBV) (?:geeft |heeft |is,? ))).+\.')
_REF = re.compile(r'Toelichting artikel ([1-9]\d{0,3})'
                  r'(?:,? (?:lid \d+(?: en \d+)?|sub [a-z](?: en [a-z])?|onder \d+))*:?')
_OTHER = re.compile(r'\s*(?:#|(?:Bijlage[n]?|Intitulé|Ondertekening|Aldus|Afdeling|Titel|Boek)\b)', re.I)


def _isolated(lines, i):
    return i > 0 and not lines[i-1].strip() and i+1 < len(lines) and not lines[i+1].strip()


def _balanced(lines, start, stops):
    """Keep quote state across lines, including at each proposed boundary.

    Two marked paragraphs of a cited ruling can each carry a paragraph
    prefix instead of paired quotes. Accept this or a terminal quoted
    parenthesis only when no subsequent right mark needs that opener.
    """
    q = []
    detached = False
    second = None
    for i in range(start, len(lines)):
        t = lines[i]
        if i in stops and q:
            return False
        if not q and t.count('‘') == 1 and '’' not in t:
            if (i >= start+2 and lines[i-2].endswith('Citaat uit deze uitspraak:')
                    and i+2 < len(lines) and all(_isolated(lines, j)
                    and re.fullmatch('‘[a-z][^‘’]+[.]', lines[j]) for j in (i, i+2))):
                second = i+2
                t = t[1:]
                detached = True
            elif i == second:
                t = t[1:]
            elif re.search(r'[.] \(‘[A-Z](?:[^()]|\([.]{2}\))+\)[.]$', t) and t.count('(') == t.count(')'):
                t = t.replace('‘', '')
                detached = True
        if detached and '’' in t:
            # Each later closer must have an independent opener.
            for part in re.split('(’)', t):
                if part == '’' and q[-1:] != ['’']:
                    return False
                _quotes(q, part)
        else:
            _quotes(q, t)
        if i in stops and q:
            return False
    return not q


def _events(lines, x, sign, flat):
    """Emit only complete series attested in the earlier operative text."""
    before = lines[:sign]
    if flat:
        sections = [s for s in before if s.startswith('## Section ')]
        n = len(sections)
        title = lines[x+2].removeprefix('Toelichting op de ')
        echo = 'Deze regeling wordt aangehaald als: ' + title
        if (n < 2 or sections != [f'## Section {i}' for i in range(1, n+1)]
                or not {echo, echo + '.', echo + ' gemeente'}.intersection(before)):
            return
    else:
        chapters = {int(m[1]) for s in before if (m := re.match(r'Hoofdstuk (\d{1,4})\.? ', s))}
        titles = {m.groups() for s in before if (m := _TITLE.match(s))}
        groups = {tuple(map(int, label.split('.')[:2])) for label, _ in titles if label.count('.') == 2}
    chapter = group = ref = count = 0
    previous = ()
    ctx = []
    events = []
    for i in range(x+2, len(lines)):
        t = lines[i]
        if _OTHER.match(t):
            return
        if not t.startswith(('Hoofdstuk ', 'Paragraaf ', 'Artikel ', 'Toelichting artikel ')):
            continue
        head = False
        if flat:
            m = _REF.fullmatch(t)
            if not m or not ref <= int(m[1]) <= min(n, ref+1):
                return
            ref = int(m[1])
        elif m := _CHAP.fullmatch(t):
            num = int(m[1])
            if num not in chapters or num <= chapter or not chapter and num != 1:
                return
            chapter, group = num, 0
            ctx = [f'chap:{chapter}']
            head = True
        elif m := _GROUP.fullmatch(t):
            ch, num = map(int, m.groups())
            if ch != chapter or num <= group or (ch, num) not in groups:
                return
            group = num
            ctx = [f'chap:{ch}', f'sect-group:{ch}.{group}']
            head = True
        elif _CITE.fullmatch(t):
            continue  # running citation, not a title
        elif m := _TITLE.match(t):
            number = tuple(map(int, m[1].split('.')))
            if (len(t) > 225 or t.endswith(('.', ';', ':')) or m.groups() not in titles
                    or number <= previous or number[0] != chapter or group and number[1] != group):
                return
            previous = number
            count += 1
        else:
            return
        if not _isolated(lines, i):
            return
        events.append((i, head, ctx))
    if (flat and ref >= 2) or (not flat and chapter >= 2 and count >= 2):
        return events


def signed_notes(lines, chunks):
    if _MARK not in lines or lines.count(_MARK) != 1:
        return chunks
    x = lines.index(_MARK)
    if x+4 >= len(lines) or not _isolated(lines, x) or not _isolated(lines, x+2):
        return chunks
    flat = lines[x+2] != 'Nota-toelichting'
    title = x+2 if flat else x+4
    if not lines[title].startswith('Toelichting op de ') or not _isolated(lines, title):
        return chunks
    last = next((k for k, c in enumerate(chunks) if c['a'] < x < c['b']), None)
    if last is None or any(c.get('expl') for c in chunks):
        return chunks
    c = chunks[last]
    if not c['path'] or not c['path'][0].startswith(('art:', 'ann:')):
        return chunks
    lead = ('Aldus vastgesteld in de vergadering van ' if flat else
            'Aldus besloten in de openbare vergadering van de raad')
    signs = [i for i in range(max(c['a']+1, x-20), x) if lines[i].startswith(lead)]
    if len(signs) != 1 or not _isolated(lines, signs[0]):
        return chunks
    sign, = signs
    pair = ['De secretaris,', 'De burgemeester,'] if flat else ['De griffier,', 'De voorzitter,']
    offices = lines[sign+1:x]
    if ([s for s in offices if s in pair] != pair
            or any(_OTHER.match(s) or s.startswith(('Artikel ', 'Paragraaf ', 'Hoofdstuk ')) for s in offices)):
        return chunks
    events = _events(lines, x, sign, flat)
    if not events:
        return chunks
    stops = {i for i, _, _ in events}
    for later in chunks[last+1:]:
        i = later['a']
        if (not later['path'] or not later['path'][0].startswith('art:')
                or (i not in stops and (flat or not _CITE.fullmatch(lines[i])))):
            return chunks
    if not _balanced(lines, c['a'], stops | {sign, x, title}):
        return chunks
    result = chunks[:last] + [dict(c, b=sign),
                              dict(a=sign, b=x, path=['subscription'], context=[], label_raw=None)]
    # A chapter can open directly onto a numbered note. Leave its display
    # to the context transition, never emit an empty intermediate note.
    for (i, head, ctx), (b, next_head, _) in zip([(x+2, False, [])] + events,
                                                events + [(len(lines), True, [])]):
        body = next((j for j in range(i+1, b) if lines[j].strip()), None)
        if body is None and i != x+2:
            if head and not next_head:
                continue
            return chunks
        result.append(dict(a=body if head else i, b=b, path=['text'], context=list(ctx),
                           label_raw=None, expl=True, display_head=True))
    result[last+2]['expl_head'] = x
    return result
