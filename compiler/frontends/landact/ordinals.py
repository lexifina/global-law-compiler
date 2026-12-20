"""Last-resort readings of body displays, never of cited or inferred numbers."""
import re


def circular(lines, start):
    """An addressed circular, one marked section followed by unmarked body or list."""
    marks = [i for i in range(start, len(lines)) if lines[i].lstrip().startswith('#')]
    if len(marks) != 1:
        return
    i = marks[0]
    if (lines[i].strip() != '## Section 1' or i+1 >= len(lines)
            or not re.match('[A-Z][a-z]+ ', lines[i+1].strip())):
        return
    prior = [s.strip() for s in lines[max(start, i-8):i] if s.strip()]
    if (len(prior) >= 2 and prior[-2] == 'LETTER TO ALL BANKS' and prior[-1].isupper()
            and prior[-1].startswith('GUIDELINES ') and not prior[-1].endswith(':')):
        return [(i, 'sec:1', 'Section 1')]


_ORDINAL = re.compile(r'(?<=\.)(Art\. ([1-9][0-9]{0,2})[º°])\)')
_CONCEJO = re.compile(r'.*\bSANCIONA CON FUERZA DE:')


def ordinance(lines, start):
    """Detached first display, then ordinals fused to the stops of preceding sentences.

    Require a consecutive series in an enacted ordinance, from one. An ambiguous
    or cited display anywhere in the run disqualifies it. inline_start counts
    bytes from the beginning of its physical line, never Unicode positions.
    """
    from ..common.boundaries import _quotes
    marks = [i for i in range(start, len(lines)) if lines[i].lstrip().startswith('#')]
    if len(marks) != 1:
        return
    i = marks[0]
    if (i < start+2 or not re.fullmatch(r'## Art\. 1[º°]', lines[i].rstrip()) or i+1 == len(lines)
            or not re.match(r'\) +[A-ZÁÉÍÓÚÑ]', lines[i+1].strip())):
        return
    j = next((j for j in range(i-1, start-1, -1) if lines[j].strip()), start)
    if j == start or lines[j].strip() != 'ORDENANZA' or not _CONCEJO.fullmatch(lines[j-1].strip()):
        return
    chunks = [dict(path=['pre'], label_raw=None, context=[], a=start, b=i, verb=j-1),
              dict(path=['art:1'], label_raw=lines[i][3:].rstrip(), context=[], a=i, b=len(lines))]
    quotes = []
    for z in range(i+1, len(lines)):
        line = lines[z]
        pos = byte = 0
        for m in _ORDINAL.finditer(line):
            prior = line[pos:m.start()]
            _quotes(quotes, prior)
            if quotes or int(m[2]) != len(chunks) or re.search(r'\bArt\.\s*\d', prior, re.I):
                return
            tail = line[m.end():].strip() or next(
                (lines[y].strip() for y in range(z+1, len(lines)) if lines[y].strip()), '')
            if not re.match('[A-ZÁÉÍÓÚÑ]', tail):
                return
            byte += len(prior.encode())
            chunks[-1]['b'] = z+1
            chunks.append(dict(path=['art:'+m[2]], label_raw=m[1], context=[], a=z, b=len(lines),
                               inline_start=byte))
            byte += len(m[0].encode())
            pos = m.end()
        if re.search(r'\bArt\.\s*\d', line[pos:], re.I):
            return
        _quotes(quotes, line[pos:])
    if len(chunks) >= 4 and not quotes:
        return chunks


_CAPTION = re.compile(r'([1-9][0-9]{0,2})\. +[A-Z][^—]{1,120}\.—')


def indian(lines, start):
    """Continuous printed short-title series after the parliamentary formula.

    The ordinary classifier sometimes sees only the broken references
    'sub- / section (1)' and 'section 36.' rather than the sections. Require
    the caption stop and dash, not a dated footnote or an item in a table.
    """
    from ..common.boundaries import _quotes, split_points
    head = next((i for i in range(start, min(len(lines), start+500))
                 if re.fullmatch(r'BE it enacted by Parliament .{0,150}as follows:—', lines[i].strip())), None)
    if head is None:
        return
    quotes, marks = [], []
    for i in range(head+1, len(lines)):
        t = lines[i].strip()
        if t.startswith('#'):
            return
        if (m := _CAPTION.match(t)):
            if not marks and (i-head > 6 or not t.startswith('1. Short title')):
                return
            if quotes or int(m[1]) != len(marks)+1:
                return
            marks.append((i, m[1]))
        elif re.match(r'\d{1,3}\. +[A-Za-z].{0,120}\.—', t):
            return
        # A low opening quote paired with a high reversed quote around a
        # single letter is typography, not an open block of replacement text.
        _quotes(quotes, re.sub('„[A-Z]‟', '', t))
    if len(marks) < 4 or quotes:
        return
    chunks = [dict(path=['pre'], label_raw=None, context=[], a=start, b=marks[0][0])]
    for (i, num), stop in zip(marks, [j for j, _ in marks[1:]]+[len(lines)]):
        chunks.append(dict(path=['sec:'+num], label_raw=num+'.', context=[], a=i, b=stop))
    # Some admissions tables have a detached schedule. Only the final
    # display is terminal, and the paired typography check above must pass.
    base = chunks[-1]['a']
    pts = split_points('\n'.join(lines[base:]), 'en', 'in', last=True)
    if len(pts) == 1 and pts[0].kind == 'annex':
        off = 0
        for j in range(base, len(lines)):
            if off == pts[0].offset and j > base:
                chunks[-1]['b'] = j
                chunks.append(dict(path=['sch:1'], label_raw=lines[j].strip(), context=[], a=j, b=len(lines)))
                break
            off += len(lines[j].encode()) + 1
    return chunks


_LEY = re.compile(r'Ley [1-9][0-9]{0,2}(?:\.[0-9]{3})?')
_SENADO = ('El Senado y Cámara de Diputados de la Nación Argentina reunidos en Congreso, '
           'etc. sancionan con fuerza de Ley:')
_NACIONAL = re.compile(r'(ART[IÍ]CULO +([1-9][0-9]{0,2})[º°]) +— +(?=[A-ZÁÉÍÓÚÑ])')
_ORD_TITLE = re.compile(r'Ordenanza N[º°] [1-9][0-9]{0,7}(?:\.[0-9]{3})?(?: */\d{2,4}| \(\d\d/\d\d/\d{4}\))?', re.I)
_LARGO = re.compile(r'## (Art[ií]culo +([1-9][0-9]{0,2})[º°])\.-$')
_CORTO = re.compile(r'## (Art\.? *([1-9][0-9]{0,2})[º°]):$')


_COUNCIL_MARK = re.compile(r'## (Art[ií]culo +([1-9][0-9]{0,2})[º°])(?::|\.-?)', re.I)
_COUNCIL = re.compile(r'EL CONCEJO DELIBERANTE DE (?:LA CIUDAD (?:DE )?)?[A-ZÁÉÍÓÚÑ ]{3,65}')
_VOTE = re.compile(r'SANCIONA (?:CON|POR) FUERZA DE ORDENANZA')
_REGISTER = re.compile(r'ORDENANZA N[°º] *[0-9]{1,5} */ *(?:[0-9]{2}|20[0-9]{2})')
_SESSION = re.compile(r'DADA EN SALA DE SESIONES EL D[IÍ]A [A-ZÁÉÍÓÚÑ ]+ DOS MIL(?: [A-ZÁÉÍÓÚÑ ]+)?[. –-]*')


def _council(lines, start):
    """A signed council record, with a detached, sometimes wrapped vote.

    The publisher alternates capitals and omitted accents within one run.
    Check the whole series, including the terminal registration order and
    separately dated subscription, before replacing a partial generic read.
    """
    from ..common.boundaries import _quotes
    rows = [(i, ' '.join(lines[i].split())) for i in range(start, len(lines)) if lines[i].strip()]
    if not rows or not _REGISTER.fullmatch(rows[-1][1]):
        return
    marks = []
    quotes = []
    for j, (i, t) in enumerate(rows[:-1]):
        if t.startswith('#'):
            m = _COUNCIL_MARK.fullmatch(lines[i].strip())
            if not m or quotes or int(m[2]) != len(marks)+1 or (marks and j == marks[-1][0]+1):
                return
            marks.append((j, m[1], m[2]))
        elif marks and re.match(r'(?:Art(?:[ií]culo)?[ .]*\d|(?:T[IÍ]TULO|CAP[IÍ]TULO|ANEXO|ORDENANZA|SANCIONA)\b)', t, re.I):
            return
        _quotes(quotes, t)
    if quotes or len(marks) < 2:
        return

    def joined(a, b):
        return ' '.join(s for _, s in rows[a:b])

    first, last = marks[0][0], marks[-1][0]
    vote = next((v for v in range(max(1, first-3), first) if _VOTE.fullmatch(joined(v, first))
                 and any(_COUNCIL.fullmatch(joined(c, v)) for c in range(max(0, v-2), v))), None)
    if vote is None or not re.match('Reg[ií]strese,', rows[last+1][1], re.I):
        return
    date = next((d for d in range(max(last+2, len(rows)-4), len(rows)-1)
                 if _SESSION.fullmatch(joined(d, -1))), None)
    if date is None or not re.search(r'arch[ií]vese[. –-]*$', joined(last+1, date), re.I):
        return
    chunks = [dict(path=['pre'], label_raw=None, context=[], a=start, b=rows[first][0], verb=rows[vote][0])]
    for j, label, number in marks:
        chunks[-1]['b'] = rows[j][0]
        chunks.append(dict(path=['art:'+number], label_raw=label, context=[], a=rows[j][0], b=rows[date][0]))
    chunks.append(dict(path=['subscription'], label_raw=None, context=[], a=rows[date][0], b=len(lines)))
    # Some printers repeat the same two-line council imprint, occasionally
    # with their motto, between blank lines. Keep a mid-sentence continuation.
    h = 1 if re.fullmatch('“[^”]{5,100}”', rows[0][1]) else 0
    if (h+2 < first and rows[h+1][1] == 'CONCEJO DELIBERANTE'
            and re.fullmatch(r'Municipalidad de [A-ZÁÉÍÓÚÑ].{2,48}', rows[h][1])):
        imprint = lines[start:start+h+2]
        if rows[h+1][0] == start+h+1:
            for c in chunks[1:-1]:
                for i in range(c['a']+2, c['b']-len(imprint)):
                    stop = i+len(imprint)
                    if (not lines[i-1].strip() and not lines[stop].strip() and lines[i:stop] == imprint
                            and any(t.strip() for t in lines[c['a']+1:i]+lines[stop:c['b']])):
                        c.setdefault('body_pages', []).append((i, stop))
    return chunks


_DATED = re.compile(r'Ordenanza N *[º°] [1-9][0-9]{0,6}(?:\.[0-9]{3})? +'
                    r'\(([0-3]\d)/([01]\d)/([12]\.?\d{3})\)', re.I)
_ORDER = re.compile(r'(?:Declárase|Autorízase|Dispónese|Prorrógase|Acéptase|Establécese|Apruébase|'
                    r'Facúltase|Nom[ií]nase|Condónase|Modif[ií]case|Homológase|Adhiérase|Exímase|'
                    r'Dónase|Determínase)\b')


def _extract(lines, start):
    """An ordinance digest may print just article 1. Never infer an article 2."""
    from datetime import date
    from ..common.boundaries import _quotes
    m = _DATED.fullmatch(lines[start].strip())
    if not m:
        return
    try:
        date(int(m[3].replace('.', '')), int(m[2]), int(m[1]))
    except ValueError:
        return
    rows = [(i, lines[i].strip()) for i in range(start+1, len(lines)) if lines[i].strip()]
    if not 2 <= len(rows) <= 10 or not rows[-1][1].endswith(('.', '.-')):
        return
    first, display = rows[0]
    mark = _CORTO.fullmatch(display)
    if not (mark and mark[2] == '1' and _ORDER.match(rows[1][1])):
        return
    quotes = []
    for _, t in rows[1:]:
        if (t.startswith('#') or t.isupper() or re.match(
                r'(?:Art(?:[ií]culo)?[ .]*\d|(?:ordenanza|resoluci[oó]n|decreto|anexo|cap[ií]tulo|'
                r'primero|segundo|tercero|convenio|acta|t[ií]tulo)\b)', t, re.I)):
            return
        _quotes(quotes, t)
    if not quotes:
        return [dict(path=['pre'], label_raw=None, context=[], a=start, b=first),
                dict(path=['art:1'], label_raw=mark[1], context=[], a=first, b=len(lines))]


def argentina(lines, start):
    """Full runs in national statutes and municipal ordinances.

    A national statute needs the complete enacting clause immediately
    preceding article one. In the ordinances require standalone display
    lines throughout. A second instrument or a numbered citation where a
    display would start makes the proposed run ambiguous.
    """
    from ..common.boundaries import _quotes
    if start >= len(lines):
        return
    if run := _council(lines, start) or _extract(lines, start):
        return run
    title = lines[start].strip()
    national = bool(_LEY.fullmatch(title))
    if not (national or _ORD_TITLE.fullmatch(title)):
        return
    pattern = _NACIONAL if national else None
    chunks = [dict(path=['pre'], label_raw=None, context=[], a=start, b=len(lines))]
    quotes = []
    prev = start
    for i in range(start+1, len(lines)):
        text = lines[i].strip()
        if not text:
            continue
        if text.startswith('#') or re.match(r'Art(?:[ií]culo)?[ .]*\d', text, re.I):
            if not pattern:
                pattern = _LARGO if _LARGO.match(text) else _CORTO
            m = pattern.match(text)
            if not m or quotes or int(m[2]) != len(chunks):
                return
            if len(chunks) == 1 and national:
                if lines[prev].strip() != _SENADO:
                    return
                chunks[0]['verb'] = prev
            if len(chunks) > 1 and not national and prev == chunks[-1]['a']:
                return
            chunks[-1]['b'] = i
            chunks.append(dict(path=['art:'+m[2]], label_raw=m[1], context=[], a=i, b=len(lines)))
        elif _ORD_TITLE.fullmatch(text) or _LEY.fullmatch(text):
            return
        _quotes(quotes, text)
        prev = i
    if len(chunks) >= 3 and not quotes and (national or prev > chunks[-1]['a']):
        return chunks


def _folios(lines, a, b):
    """A whole sequence of isolated folios. Footnote numbers touch their notes."""
    fs, total = [], None
    for i in range(max(a, 1), min(b, len(lines)-1)):
        t = lines[i].strip()
        m = re.fullmatch(r'(?:Page )?([1-9][0-9]{0,3})(?: of ([1-9][0-9]{0,3}))?', t)
        if not m or lines[i-1].strip() or lines[i+1].strip():
            continue
        if t.startswith('Page ') != bool(m[2]) or (fs and total != m[2]):
            return []
        total = m[2]
        if int(m[1]) != len(fs)+1 or (total and int(total) < int(m[1])):
            return []
        fs.append(i)
    return fs if len(fs) >= 3 else []


def regulations(lines, start):
    """Delegated regulations with unmarked titles, chapters and detached forms.

    Require both sequences to agree, from the enacting formula to the
    schedules. References to sections in the delegated power and in the
    body can otherwise be the only numbers the line classifier opens.
    """
    from ..common.boundaries import _quotes
    from ..common.label_numbers import to_roman
    h = next((i for i in range(start, min(len(lines), start+300))
              if lines[i].strip() == 'CHAPTER I'), None)
    if h is None:
        return
    prefix = ' '.join(' '.join(lines[max(start, h-10):h]).split())
    if not re.search(r'\bhereby makes the following regulations, .{0,460}namely:\s*-$', prefix, re.I):
        return
    chunks = [dict(path=['pre'], label_raw=None, context=[], a=start, b=h)]
    qs, titles, schedules = [], [], []
    chapter = n = 0
    pending = None
    for i in range(h, len(lines)):
        t = lines[i].strip()
        if not t:
            continue
        if re.fullmatch(r'SCHEDULE [IVXLCDM]+|Annexure [A-Z]', t):
            if not schedules and (qs or pending is not None or chapter < 2 or n < 4):
                return
            if t.startswith('SCHEDULE '):
                name, step = 'SCHEDULE ' + to_roman(len(schedules)+1), 'sch:'
            else:
                name, step = 'Annexure ' + chr(65+len(schedules)), 'ann:'
            if name != t or (schedules and schedules[0] != step):
                return
            schedules.append(step)
            chunks[-1]['b'] = i
            chunks.append(dict(path=[step+t.split()[1].lower()], label_raw=t, context=[], a=i, b=len(lines)))
        elif t.startswith('CHAPTER '):
            if qs or pending is not None or schedules or t != 'CHAPTER ' + to_roman(chapter+1):
                return
            chapter += 1
            pending, titles = i, []
            chunks[-1]['b'] = i
        elif schedules:
            continue
        elif t.startswith('#') or re.search(r'\.{4}|…', t):
            return
        elif m := re.match(r'([0-9]+)\.(?!\d)', t):
            if (qs or m[1] != str(n+1) or not re.match(r'\d+\.\s+[A-Z]', t)
                    or not n and not re.match(r'1\.\s+Short title and commencement\.', t)):
                return
            if pending is not None:
                if not titles or not n and titles != ['PRELIMINARY']:
                    return
            else:
                chunks[-1]['b'] = i
            n += 1
            chunks.append(dict(path=['reg:'+m[1]], label_raw=m[1]+'.', a=i, b=len(lines),
                               context=['chap:'+to_roman(chapter).lower()], display_head=pending is not None))
            pending = None
        elif pending is not None:
            if not t.isupper() or len(titles) >= 3 or len(t) > 130:
                return
            titles.append(t)
        _quotes(qs, t)
    if not schedules:
        return
    fs = _folios(lines, h, chunks[n]['b'])
    for c in chunks[1:n+1]:
        c['pages'] = [i for i in fs if c['a'] < i < c['b']]
    return chunks


def amendment(lines, start):
    """Amendment and commencement on two printed displays in a German Satzung.

    A folio fused to Art. 1 defeats the plain display reader. Require both
    the council's decision and the amendment formula. A replacement § in
    quotation marks belongs to the amendment, not to its numbering series.
    """
    from ..common.boundaries import _quotes
    rows = [(i, lines[i].strip()) for i in range(start, len(lines)) if lines[i].strip()]
    marks = [j for j, (_, s) in enumerate(rows) if s.startswith('#')]
    if len(marks) != 1 or rows[marks[0]][1] != '## Art. 2':
        return
    k = marks[0]
    if k+1 == len(rows) or not re.search(r'\btritt\b.*\bin Kraft\.$', rows[k+1][1]):
        return
    page = re.compile(r'[-–]\s+[1-9]\d{0,4}\s+Art\. 1')
    first = [j for j, (_, t) in enumerate(rows) if page.fullmatch(t)]
    if len(first) != 1 or not 0 < first[0] < k-2:
        return
    j = first[0]
    if (not rows[j-1][1].endswith(' beschlossen:')
            or not re.fullmatch(r'§\s*\d+[a-z]? erhält folgende Fassung:', rows[j+1][1])
            or not any('Satzung' in s for _, s in rows[:j])):
        return
    q = []
    for n, (_, s) in enumerate(rows):
        if n in (j, k) and q:
            return
        if not q and re.match(r'^(?:Art\.\s*\d+|Artikel \d+|Anlage\b)', s):
            return
        _quotes(q, s)
    if q:
        return
    a, b = rows[j][0], rows[k][0]
    offset = len(lines[a][:lines[a].index('Art.')].encode())
    return [dict(path=['pre'], label_raw=None, context=[], a=start, b=a),
            dict(path=['cont'], label_raw=None, context=[], a=a, b=a+1, folio=True),
            dict(path=['art:1'], label_raw='Art. 1', context=[], a=a, b=b, inline_start=offset),
            dict(path=['art:2'], label_raw='Art. 2', context=[], a=b, b=len(lines))]


def bylaw(lines, start):
    """Gazetted council by-laws. Read the marked run, not Section references in notes."""
    if not any(s.startswith('BY-LAW MADE UNDER THE LOCAL GOVERNMENT ACT ') for s in lines[start:start+6]):
        return
    from ..common.furniture import _MONTHS
    if any(re.search(r'[“”"]|^(?:SCHEDULE|PART|APPENDIX|ANNEX)\b', s.strip()) for s in lines[start:]):
        return
    end = next((i for i in range(max(start, len(lines)-14), len(lines))
                if lines[i].startswith('This by-law was duly made and passed at a meeting of the')), None)
    if not end or not ''.join(lines[end:]).rstrip().endswith('Chief Executive Officer'):
        return
    chunks = [dict(path=['pre'], label_raw=None, context=[], a=start, b=end)]
    part = num = 0
    pending = False
    note = None
    isolated = []
    dates = {}
    for i in range(start, end):
        s = lines[i].strip()
        if not s:
            continue
        if m := re.fullmatch(r'## PART ([1-9]\d?)—([A-Z][A-Z -]+)', s):
            part += 1
            if pending or m[1] != str(part):
                return
            chunks[-1]['b'] = i
            pending = True
            note = None
        elif m := re.fullmatch(r'## ([1-9]\d{0,2})\. [A-Z].{1,100}', s):
            num += 1
            if not part or m[1] != str(num):
                return
            if num == 1 and (s != '## 1. Title' or not lines[i+1].startswith('This by-law may be cited as ')):
                return
            if not pending:
                chunks[-1]['b'] = i
            chunks.append(dict(path=['cl:'+m[1]], label_raw=m[1]+'.', a=i, b=end, caption=i,
                               context=['part:'+str(part)], display_head=pending, pages=[], editorial=[]))
            pending = False
            note = None
        elif pending:
            return
        elif s == 'Note:':
            if not num or note or i <= chunks[-1]['a']+1:
                return
            note = i
        elif s.startswith('#'):
            if note and re.match(r'## Section \d+ of the .+ provides that ', s):
                continue
            if re.fullmatch(r'## (?:19|20)\d\d\.', s) and i >= start+2 and not lines[i-1] and lines[i-2].endswith(' Act'):
                continue
            return
        elif note and (m := re.match(r'^(\d+)\.\d+\b', s)):
            if m[1] != str(num):
                return
            note = None
        elif num and not lines[i-1].strip() and not lines[i+1].strip():
            if re.fullmatch('[1-9][0-9]{2,4}', s):
                isolated.append((i, int(s)))
            elif re.fullmatch(r'\d{1,2} (?:'+_MONTHS['en']+r') \d{4}', s):
                dates.setdefault(s, []).append(i)
    if pending or part < 2 or num < 3:
        return
    pages = {i for group in dates.values() if len(group) >= 2 for i in group}
    if len(isolated) >= 2 and all(v == isolated[0][1]+k for k, (_, v) in enumerate(isolated)):
        pages.update(i for i, _ in isolated)
    for k, c in enumerate(chunks[1:], 1):
        note = None
        body = False
        for i in range(c['a']+1, c['b']):
            s = lines[i].strip()
            if i in pages:
                c['pages'].append(i)
            if note and (i in pages or re.match(rf'{k}\.\d+\b', s)):
                c['editorial'].append((note, i))
                note = None
            if s == 'Note:':
                note = i
            if s and i not in pages and not note:
                body = True
        if note:
            c['editorial'].append((note, c['b']))
        if not body:
            return
    chunks.append(dict(path=['cont'], label_raw=None, context=[], a=end, b=len(lines)))
    return chunks
