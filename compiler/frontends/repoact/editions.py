"""Publisher layouts with explicit series, column intrusions and edition marks.

Work on the final chunks: preserve the splitters' contexts, including any
unread spans. Coordinates are line and character column, never byte offsets.
"""
import re


def _marks(c, starts):
    """Line-aligned starts within a complete, uninterrupted body."""
    if not starts or c.get('join') or c.get('col') or c.get('end_col') is not None:
        return [c]
    starts.setdefault(c['a'], (c['path'][0], c['label_raw']))
    keys = sorted(starts) + [c['b']]
    if keys[0] < c['a'] or keys[-2] >= c['b']:
        return [c]
    out = []
    for a, b in zip(keys, keys[1:]):
        path, label = starts[a]
        part = dict(c, path=[path], label_raw=label, a=a, b=b)
        if out:
            part.pop('division_marks', None)
        out.append(part)
    return out


def _codes(t, c, unit):
    a, b = c['a'], c['b']
    ix = [i for i in range(a, b) if t[i]]
    if not ix:
        return [c]
    starts = {}
    if unit == 's:us-al' and c['path'] == ['text'] and t[ix[0]].startswith('**Agency:**'):
        chapter = next((m[1] for s in t[:a] if (m := re.match(r'# Chapter ([\w.-]+):', s))), None)
        if chapter:
            rule = re.compile(r'## (' + re.escape(chapter) + r'-\.\d+[A-Za-z]?)\b')
            active = False
            for i in ix:
                if m := rule.match(t[i]):
                    starts[i] = ('rule:' + m[1], m[1])
                    active = True
                elif active and re.match(r'\*\*(?:Author[s]?|Statutory Authority|History):\*\*', t[i]):
                    starts[i] = ('note:history', None)
                    active = False
            if starts:
                starts[a] = ('note:agency', None)
    elif unit in ('s:us-ok', 's:us-ca'):
        for j, i in enumerate(ix[:-1]):
            if t[i] != '### Notes':
                continue
            cite = t[ix[j+1]].replace(' ', '')
            if (cite.startswith(('Cal.CodeRegs.Tit.', 'Okla.Admin.Code§')) and '§' in cite
                    and (i == 0 or any(('#' + cite) == s.split(' - ')[0].replace(' ', '') for s in t[:a]))):
                starts[i] = ('note:history', None)
                break
    elif unit == 'l:us-mo-local' and '..end' in t:
        end = next((i for i in ix if t[i] == '..end'), b)
        if end < b and ix[0] < end and '..body' in t[:end]:
            starts[end] = ('furn:signature', None)
            enact = next((i for i in ix if t[i].upper() == 'BE IT ORDAINED BY THE COUNCIL OF KANSAS CITY:'), None)
            if enact is not None and c['path'] == ['text']:
                rules = {i: ('sec:' + m[2], m[1]) for i in ix if enact < i < end
                         and (m := re.match(r'(Section ([A-Z]|\d[\dA-Z-]*)\.)(?:\s|$)', t[i]))}
                if rules:
                    starts[a] = ('pre', None)
                    starts.update(rules)
    elif unit == 'l:us-il-local' and (m := re.match(r'((\d+[A-Z]?-\d+[A-Z]?-)[0-9]{3,}) ', t[ix[0]])):
        if any(s.startswith('# ') and '(' + m[1] + ' et seq.' in s for s in t[:a]):
            rule = re.compile('(' + re.escape(m[2]) + r'\d{3,}) [A-Z]')
            matches = [(i, r[1]) for i in ix if (r := rule.match(t[i]))]
            if len(matches) >= 2 and all(x[1] < y[1] for x, y in zip(matches, matches[1:])):
                starts = {i: ('sec:' + label, label) for i, label in matches}
    elif unit == 'l:us-ca-local' and len(ix) >= 3:
        i, j = ix[-2:]
        if (re.fullmatch(r'\d{4}-Supplement \d+ T\d+:\d+', t[i])
                and (m := re.fullmatch(r'\$\\S\s*(\d+(?:\.\d+){2,})\$', t[j]))):
            starts[i] = ('furn:page', None)
            starts[j] = ('heading:section', m[1])
    return _marks(c, starts)


def _carve(lines, c, spans, cap):
    """Separate marginal material; resume the interrupted body at its own parent."""
    if not spans:
        return [c]
    start = (c['a'], c.get('col') or 0)
    stop = (c['b'], 0) if c.get('end_col') is None else (c['b']-1, c['end_col'])
    stop = min(stop, cap)
    out = []
    resumed = False

    def emit(left, right, path=None):
        nonlocal resumed
        if left >= right:
            return
        a, col = left
        end, pos = right
        b = end + bool(pos)
        if not any(lines[i][col if i == a else 0:pos if i == end else None].strip() for i in range(a, b)):
            return
        item = dict(a=a, b=b, col=col, context=c['context'])
        if pos:
            item['end_col'] = pos
        if not path:
            item = {**c, 'end_col': None, **item}
            if resumed:
                if c['path'][0].startswith(('ann:', 'sch:', 'app:')) or c.get('resume_annex'):
                    item['resume_annex'] = True
                elif c['path'] != ['pre'] and not c['path'][0].startswith('furn:'):
                    item['join'] = True
                item.pop('division_marks', None)
            resumed = True
        else:
            item.update(path=[path], label_raw=None)
        out.append(item)

    for left, right, path in sorted(spans):
        if start <= left < right <= stop:
            emit(start, left)
            emit(left, right, path)
            start = right
    emit(start, stop)
    return out or [c]


def _chicago(t, c):
    a, b = c['a'], c['b']
    ix = [i for i in range(a, b) if t[i]]
    if not ix:
        return [c]
    starts = {}
    if t[ix[0]] == 'CITY OF CHICAGO':
        for j in range(2, min(5, len(ix)+1)):
            if ' '.join(t[i] for i in ix[:j]) != 'CITY OF CHICAGO ECONOMIC DISCLOSURE STATEMENT AND AFFIDAVIT':
                continue
            if j == len(ix):
                starts[a] = ('heading:form', None)
            elif t[ix[j]].startswith('APPENDIX '):
                starts[a] = ('heading:form', None)
                starts[ix[j]] = ('ann:appendix', None)
            break
    tracking = 'Document Tracking Sheet' in t or 'Document Tracking Slieet' in t
    if c['path'] == ['text'] and tracking:
        # Parking memoranda: the committee assignment ends the tracking form.
        # The notice to the applicant, if supplied, follows the ward signature.
        for j, i in enumerate(ix):
            if not j or not t[i].startswith('PROHIBITION AGAINST PARKING'):
                continue
            memo = next((k for k in range(max(1, j-2), j)
                         if re.match(r'MEMOR\w+ *FOR *TRAFFIC', t[ix[k]], re.I)), None)
            ward = next((k for k in range(j+1, len(ix))
                         if re.match(r'Alderman\b.*\bWard\b', t[ix[k]], re.I)), None)
            if not memo or not ward:
                continue
            first = memo - int(t[ix[memo-1]].upper().endswith(('CHICAGO,', 'CHICAGO')))
            starts[a] = ('note:tracking', None)
            starts[ix[first]] = ('heading:memorandum', None)
            starts[i] = ('parking', None)
            for line in ix[j+1:ward]:
                if t[line].startswith('LIMITATION OF PARKING PRIVILEGES'):
                    starts[line] = ('limitation', None)
            sig = ward - int(t[ix[ward]].lower().startswith('alderman,')
                             and bool(re.fullmatch(r"[A-Z][\w.'’,-]+(?: [A-Z][\w.'’,-]*)+", t[ix[ward-1]])))
            starts[ix[sig]] = ('furn:signature', None)
            if ward + 1 < len(ix) and any(t[k].startswith('Dear Applicant') for k in ix[ward+1:]):
                starts[ix[ward+1]] = ('ann:attachment', None)
            return _marks(c, starts)
        for j, i in enumerate(ix[1:-1], 1):
            if (re.search(r'Ordained by the City Council of *the City of Chicago?', t[i], re.I)
                    and t[ix[j+1]].startswith('Permission and authority')):
                title = next((p for p in ix[:j] if t[p] == 'ORDINANCE'), None)
                if title:
                    starts[a] = ('note:tracking', None)
                    starts[title] = ('heading:ordinance', None)
                    starts[i] = ('pre', None)
                    starts[ix[j+1]] = ('sole', None)
                break
    for j, i in enumerate(ix):
        if not j or not re.match(r'Alderman\b', t[i], re.I):
            continue
        page = next((k for k in range(j+1, min(j+4, len(ix))) if re.fullmatch(r'Page \d+', t[ix[k]])), None)
        if page and tracking:
            starts[i] = ('furn:signature', None)
            starts[ix[page]] = ('furn:page', None)
            if page+1 < len(ix):
                starts[ix[page+1]] = ('ann:attachment', None)
            break
        if j >= len(ix)-2 and re.search(r'(?:Ward\s*\d+|\d+.{0,7} Ward)\s*$', t[i], re.I):
            name = t[ix[j-1]]
            before = (j >= 2 and re.match(r'Alderman,', t[i], re.I) and len(name) <= 52
                      and re.fullmatch(r"[A-Z][\w'’ -]+(?: [A-Z][\w'’.-]*)+", name))
            starts[ix[j-1] if before else i] = ('furn:signature', None)
            break
    return _marks(c, starts)


_ISSUE = r'[Čâ]ástka \d+/\d{4}'
_PAGE = r'Strana \d+'
_VESTNIK = r' V[ěû]stník právních p.{1,2}edpis. .{1,55} kraje '
_CZ = re.compile(f'(?:{_PAGE}{_VESTNIK}{_ISSUE}|{_ISSUE}{_VESTNIK}{_PAGE})')


def _folios(t, unit):
    ix = [i for i, s in enumerate(t) if s]
    digits = [(i, int(t[i])) for i in ix if re.fullmatch(r'\d{1,4}', t[i])] if unit == 'l:cz' else []
    pages = {}
    if len(digits) >= 8 and all(y == x+1 for (_, x), (_, y) in zip(digits, digits[1:])):
        pages.update({i: (i+1, 'furn:page') for i, _ in digits})
    form = None
    for k, i in enumerate(ix):
        s = t[i]
        a, b = i, i+1
        if unit == 's:us-pr':
            if _ANEJO.fullmatch(s):
                form = s
            m = re.fullmatch(r'P[aá]gina (\d{1,4}) de (\d{1,4})', s, re.I)
            if not m:
                continue
            if int(m[1]) < int(m[2]) and k+2 < len(ix) and t[ix[k+1]] == form:
                b = ix[k+1]+1
        elif unit == 'l:us-il-local':
            if not re.fullmatch(r'(?:V\S{1,19}\s+)?Page \d{1,3} of \d{1,3}', s, re.I):
                continue
        elif unit in ('l:us-pr-local', 'l:us-wi-local'):
            if (k+2 < len(ix) and re.fullmatch(r'ORDENANZA N[UÚ]M\. *\d+', s, re.I)
                    and re.fullmatch(r'SERIE \d{4}-\d{4}', t[ix[k+1]], re.I)
                    and re.fullmatch(r'P[AÁ]G\. *\d+', t[ix[k+2]], re.I)):
                b = ix[k+2]+1
            elif not re.fullmatch(r'-\d{1,4}-', s):
                continue
        elif unit == 'l:cz':
            if not _CZ.fullmatch(s):
                continue
            # Alternating columns can put the two signatories before
            # the list governed by the article on the preceding page resumes.
            if k+3 < len(ix) and all('v. r.' in t[j] for j in ix[k+1:k+3]) and re.match(r'[a-z]\)', t[ix[k+3]]):
                pages[ix[k+1]] = (ix[k+2]+1, 'furn:signature')
        elif unit == 'l:de':
            if not re.fullmatch(r'Hallesches Stadtrecht, veröffentlicht .+ Seite \d+', s):
                continue
            if k+1 < len(ix) and re.fullmatch(r'.{1,90} SR [\d.-]+', t[ix[k+1]]):
                b = ix[k+1]+1
        elif unit == 'n:im':
            if not re.fullmatch(r'Page \d+ SD \d{4}/\d+ c|c SD \d{4}/\d+ Page \d+', s):
                continue
            if k and re.fullmatch(r'(?:Article \d+|SCHEDULE) .{3,124}\d{4}|'
                                  r'.{3,124}\d{4} (?:Article \d+|SCHEDULE|Explanatory Note)', t[ix[k-1]]):
                a = ix[k-1]
        else:
            continue
        pages[a] = (b, 'furn:page')
    return pages


_SESSION = re.compile(r'\b[A-Z]{3,12}(?:-[A-Z]{3,12}){0,2} CONGRESS\. Sess\. [IVX]+\. '
                      r'(?:CH|Ch)S?\. [\d, –-]{1,36}\. (?:17|18|19)\d{2}\. *\d{1,5}')


def _volume(path):
    # Match only the printing volume identified by the publisher. Former
    # volumes and parenthesized Stat. references are part of the sentence.
    m = re.search(r'(?:^|/)vol-0*([1-9]\d{0,2})/', path or '')
    if m:
        return re.compile(r'\b' + m[1] + r' (?:STAT|Stat)\. (?:(?:\d{2,4}?)(?=[1-9]\d? USC )|\d{1,4}(?!\d))')


def _margins(lines, t, c, volume):
    spans = []
    for i in range(c['a'], c['b']):
        s = lines[i]
        if volume:
            for m in volume.finditer(s):
                before, after = s[:m.start()], s[m.end():]
                if (before.rstrip().endswith(('(', '[')) or re.search(r'\bat *$', before[-15:])
                        or ('Stat.' in m[0] and re.search(r'\b(?:of|in) *$', before[-15:]))):
                    continue
                if after and (after[0] in '.,;:–-)]' or after.lstrip().startswith(('et seq.', '§'))):
                    continue
                if before and (before[-1] != ' ' or not after or after[0].islower()
                               or 'STAT.' in m[0] or after.startswith(' ')):
                    spans.append(((i, m.start()), (i, m.end()), 'furn:page'))
        if len(s) < 48:
            continue
        if 'CONGRESS.' in s:
            spans.extend(((i, m.start()), (i, m.end()), 'furn:page') for m in _SESSION.finditer(s))
        # Duplication in the same edition: consecutive short lines also
        # inserted verbatim in running prose. Require a fused edge or
        # adjacency to an already identified header or marginal note.
        end = -1
        for j in range(i+1, min(i+49, len(t))):
            r = t[j]
            if not r:
                continue
            if not 4 <= len(r) < min(len(s), 250) or r.startswith('#'):
                break
            a = s.find(r)
            if a < 0:
                if len(r) > 90:
                    break
                continue
            b = a + len(r)
            if ((a and s[a-1].islower() and r[0].isupper()) or a == end
                    or (b < len(s) and r[-1] in '.;:' and s[b].isalpha())
                    or (spans and spans[-1][1] == (i, a))):
                spans.append(((i, a), (i, b), 'note:margin'))
                end = b
    return spans


_CODES = {'s:us-al', 's:us-ok', 's:us-ca', 'l:us-mo-local', 'l:us-il-local', 'l:us-ca-local'}
_PRINT = {'s:us-pr', 'l:us-pr-local', 'l:us-wi-local', 'l:us-il-local', 'l:de', 'n:im', 'l:cz'}


def _body(c):
    return c['path'] and c['path'][0].split(':')[0] not in ('note', 'furn', 'heading', 'unp')


# Public consultations: a native draft and its notice / description travel
# together. Only the draft paragraphs contain the proposed operative text.
_BG_ROWS = {
    'Основания за иницииране на промени', 'Заинтересовани групи',
    'Анализ на разходи и ползи', 'Административна тежест и структурни промени',
    'Въздействие върху нормативната уредба',
}


def _consultation(t, chunks, path):
    # The general splitter requires a series. A displayed one-section
    # draft can also have an opening, even without a second designation.
    if len(chunks) == 1 and chunks[0]['path'] == ['text']:
        c = chunks[0]
        ix = [i for i in range(c['a'], c['b']) if t[i]]
        if (len(ix) >= 3 and re.fullmatch('Проект!?', t[ix[0]], re.I)
                and re.match(r'Наредба\b', t[ix[1]], re.I)):
            cuts = [i for i in ix[2:] if t[i].startswith('§')]
            if len(cuts) == 1 and (m := re.match(r'(§\s*1\.)\s+', t[cuts[0]])):
                chunks = _marks(c, {c['a']: ('pre', None), cuts[0]: ('par:1', m[1])})
    name = str(path).rsplit('/', 1)[-1]
    out = []
    for j, c in enumerate(chunks):
        ix = [i for i in range(c['a'], c['b']) if t[i]]
        if not ix:
            out.append(c)
            continue
        starts = {}
        first = t[ix[0]]
        flat = len(chunks) == 1 and c['path'] == ['text']
        section_next = j+1 < len(chunks) and (chunks[j+1].get('label_raw') or '').startswith('§')
        if section_next and c['path'] == ['pre'] and any(re.fullmatch('Проект!?', t[i], re.I) for i in ix):
            for i in ix:
                if i == ix[0] and t[i].isdigit():
                    starts[i] = ('furn:folio', None)
                elif re.fullmatch('Проект!?', t[i], re.I):
                    starts[i] = ('note:draft', None)
                elif t[i] == 'Приложение':
                    starts[i] = ('ann:attachment', None)
                elif re.match(r'Наредба\b', t[i], re.I):
                    starts[i] = ('heading:draft', None)
                    break
            if not any(p == 'heading:draft' for p, _ in starts.values()):
                starts.clear()
        elif (section_next and len(ix) > 1 and (c.get('label_raw') or '').startswith('§')
              and re.fullmatch(r'(?:Заключителна разпоредба|(?:Преходни и )?заключителни разпоредби)',
                               t[ix[-1]], re.I)):
            starts[ix[-1]] = ('heading:final', None)
        elif flat and name == 'NOTICE.md' and first.startswith('NOT LAW — public consultation '):
            for i in ix:
                if i == ix[0] or not t[i-1]:
                    starts[i] = ('note:notice', None)
        elif flat and name == 'consultation-description.md':
            for i in ix:
                if t[i].startswith('ОБЯВЛЕНИЕ ') or t[i] == 'Приложения':
                    starts[i] = ('heading:announcement', None)
                elif i == ix[0] or not t[i-1] or t[i-1].endswith('.') or t[i-1].startswith('ОБЯВЛЕНИЕ '):
                    starts[i] = ('note:description', None)
                if m := re.match(r'(\d+\.|•|o)\s+', t[i]):
                    starts[i] = ('note:item', m[1])
        elif (flat and len(ix) > 2 and t[ix[1]] == 'ПЛАН СМЕТКА'
              and (m := re.match(r'Приложение\s+(№\s*\d+)\b', first))):
            starts[ix[0]] = ('ann:' + m[1], m[1])
            starts[ix[1]] = ('heading:plan', None)
            for i, k in zip(ix[2:], ix[3:]):
                if t[k] == '№' and (m := re.match(r'([IVX]+\.)\s+РАЗХОДИ\b', t[i])):
                    starts[i] = ('heading:expenses', m[1])
                    starts[k] = ('note:table', None)
        elif flat and first.startswith('Предварителна оценка на въздействието'):
            for a, i in enumerate(ix[:-1]):
                if t[i] == 'Елементи на оценката' and t[ix[a+1]] == 'Аргументация':
                    starts[ix[0]] = ('heading:assessment', None)
                    starts[i] = ('heading:columns', None)
                elif starts:
                    for b in range(a+1, min(len(ix), a+4)):
                        if ' '.join(t[k] for k in ix[a:b]) in _BG_ROWS:
                            starts[i] = ('heading:criterion', None)
                            starts[ix[b]] = ('note:grounds', None)
                            break
                    if t[i].startswith('Ползи - ') and any(t[k].startswith('Разходи - ') for k in ix[:a]):
                        starts[i] = ('note:benefits', None)
        out.extend(_marks(c, starts))
    return out


def refine(lines, chunks, unit, path=None):
    if unit == 'l:nz-wellington':
        from . import wellington
        return wellington.refine(lines, chunks)
    if unit not in _DISPLAYS | _CODES | _PRINT | _EDITIONS | {'2:us-sal', 'l:bg'}:
        return chunks
    # A final label with no following body can carry a virtual end line.
    chunks = [dict(c, b=len(lines)) if c['b'] > len(lines) else c for c in chunks]
    t = [s.strip() for s in lines]
    if unit == 'l:bg':
        return _consultation(t, chunks, path)
    if unit == 's:us-pr' and chunks:
        # The final emitted span extends through EOF, including forms after
        # an internal Part boundary that lacks any subordinate article.
        last = chunks[-1]
        if (last['path'] and last['path'][0].startswith('art:') and not last.get('join')
                and last.get('end_col') is None and any(_SAN_JUAN.match(s) for s in t[last['a']:last['b']])):
            chunks[-1] = dict(last, b=len(t))
    if unit in _DISPLAYS:
        chunks = [part for c in chunks for part in (_display(t, c, unit) if _body(c) else [c])]
    if unit in _EDITIONS:
        chunks = [part for c in chunks for part in (_edition(t, c, unit) if _body(c) else [c])]
    if unit in _CODES:
        chunks = [part for c in chunks for part in (
            _codes(t, c, unit) if _body(c) and c['path'][0].split(':')[0] in ('text', 'sec', 'rule', 'art') else [c])]
    if unit == 'l:us-il-local':
        chunks = [part for c in chunks for part in (_chicago(t, c) if _body(c) else [c])]
    pages = _folios(t, unit) if unit in _PRINT else {}
    if not pages and unit not in ('2:us-sal', 'n:gr'):
        return chunks
    volume = _volume(path) if unit == '2:us-sal' else None
    out = []
    for j, c in enumerate(chunks):
        if not _body(c) and not (unit == 'n:im' and c['path'] == ['furn:signature']):
            out.append(c)
            continue
        cap = (len(lines), 0)
        if j+1 < len(chunks):
            cap = chunks[j+1]['a'], chunks[j+1].get('col') or 0
        spans = [((i, 0), (pages[i][0], 0), pages[i][1]) for i in range(c['a'], c['b']) if i in pages]
        if unit == '2:us-sal' and c['path'] != ['pre']:
            spans.extend(_margins(lines, t, c, volume))
        if unit == 'n:gr' and c['path'][0].startswith('art:'):
            spans.extend(((i, m.start()), (i, m.end()), 'furn:page')
                         for i in range(c['a'], c['b']) for m in _RAP_PAGE.finditer(lines[i]))
        out.extend(_carve(lines, c, spans, cap))
    return out


_EDITIONS = {'2:hu-kozlony', '2:lv-vestnesis', 's:it-bz', 'n:ru', 'n:sy', 'n:gr'}
_RAP_PAGE = re.compile(
    r'Σελ\.\s*\d+,\d+(?:\([α-ω]\))?\s+Τεύχος\s+[Α-Ω]?\d+\s*[-–]\s*Σελ\.\s*\d+'
    r'(?:\s+-\s+\d+\s+[^.\n]{2,80}?\s+\d+\.[Α-Ω]\.[α-ω]\.\d+(?:-\d+)?)?')


def _edition(t, c, unit):
    a, b = c['a'], c['b']
    ix = [i for i in range(a, b) if t[i]]
    if len(ix) < 2:
        return [c]
    s = [t[i] for i in ix]
    starts = {}
    heading = ('heading:subject', None)
    if unit == '2:hu-kozlony':
        for j, line in enumerate(s):
            if re.fullmatch(r'A Magyar Közlönyt .{1,100} szerkeszti\.', line) and any(
                    k.startswith('Felelős kiadó:') for k in s[j+1:j+16]):
                if s[-1].startswith('Felelős kiadó:'):
                    starts[ix[j]] = ('furn:imprint', None)
        if c['path'][0] in ('text', 'sole', 'body') and a and t[0].startswith('# '):
            title = t[0][2:].strip()
            for j in range(1, min(7, len(ix)-1)):
                if ' '.join(s[:j]) != title:
                    continue
                for k in range(j, min(j+9, len(ix)-1)):
                    if re.search(r'r[őõó]l\*?$', s[k]) and re.match(r'A[z]? ', s[k+1]):
                        starts[a] = heading
                        starts[ix[k+1]] = ('sole', None)
                        break
                break
    elif unit == 's:it-bz' and s[0].startswith('REGIONE ') and s[1].startswith('LEGGE PROVINCIALE '):
        gu = next((i for i in ix[2:] if t[i].startswith('(GU n.')), None)
        if gu and s[-1].rstrip('.') == '(Omissis)' and len(ix) < 18:
            starts = {a: heading, gu: ('note:publication', None)}
    elif unit == 'n:ru' and s[:2] == ['РОССИЙСКАЯ ФЕДЕРАЦИЯ', 'ФЕДЕРАЛЬНЫЙ ЗАКОН']:
        for j in range(3, min(10, len(ix)-2)):
            if (s[j].startswith('Принят Государственной Думой')
                    and s[j+1].startswith('Одобрен Советом Федерации')
                    and s[j+2].startswith('Ратифицировать ')):
                starts = {a: heading, ix[j]: ('note:adoption', None), ix[j+2]: ('sole', None)}
                break
    elif unit == '2:lv-vestnesis' and s[0].startswith('LATVIJAS REPUBLIKAS MINISTRU PADOMES LĒMUMS'):
        cue = next((i for i in ix if t[i] == 'Latvijas Republikas Ministru Padome nolemj:'), None)
        if cue:
            points = [(i, m[1]) for i in ix if cue < i and (m := re.match(r'(\d{1,3})\. ', t[i]))]
            if points and all(int(label) == k for k, (_, label) in enumerate(points, 1)):
                starts = {a: heading, cue: ('pre', None)}
                starts.update({i: ('par:' + n, n + '.') for i, n in points})
    elif unit == 'n:sy':
        if re.match(r'.{1,180}/[^\n]{1,250}/مادة\s*\d+/$', s[0]):
            starts = {a: heading, ix[1]: ('sole', None)}
        if re.match(r'القضية\s*:\s*\d+', s[0]) and re.match(r'قرار\s*:', s[1]):
            for j in range(2, len(s)-1):
                if re.match(r'المبدأ\s*:', s[j]) or re.fullmatch(
                        r'(?:النظر بالطعن|لذلك تقرر (?:بالاتفاق|بالإجماع|بالأكثرية))\s*:', s[j]):
                    starts.setdefault(a, ('note:case', None))
                    starts[ix[j]] = heading
                    starts[ix[j+1]] = ('body', None)
        if starts and s[-2] == '♦' and s[-1].isdigit():
            starts[ix[-2]] = ('furn:page', None)
        if starts and re.fullmatch(r'\(.*أساس .*قرار .*تاريخ .*صفحة \d+\)', s[-1]):
            starts[ix[-1]] = ('note:citation', None)
    elif unit == 'n:gr' and s[0].startswith('<!-- Consolidated text as compiled by Raptarchis'):
        points = [(i, m[1], m[2]) for i in ix[1:]
                  if (m := re.match(r'(Άρθρ\.\s*(\d+[Α-Ω]?)\.)\s*[-–]', t[i]))]
        if points and len(points) == len({n for _, _, n in points}):
            starts[a] = ('note:edition', None)
            if ix[1] < points[0][0]:
                starts[ix[1]] = heading
            starts.update({i: ('art:' + n, raw) for i, raw, n in points})
    return _marks(c, starts)


_ANEJO = re.compile(r'ANEJ[O0] *(\d{1,4}[a-z]?)\.?')
_SAN_JUAN = re.compile(r'Aprobad[oa] en San Juan, Puerto Rico,? (?:el|a) \d', re.I)
_DISPLAYS = {'n:cz', 'n:iq', 'n:fi', 's:us-pr'}


def _display(t, c, unit):
    starts = {}
    a, b = c['a'], c['b']
    path = c['path'][0].split(':')[0]
    if path not in ('art', 'par', 'text', 'pre'):
        return [c]
    if unit == 'n:fi':
        for i in range(a, b):
            m = re.match(r'### ((\d+) ([a-z]) §\.?)(?:\s|$)', t[i])
            if m:
                if not starts and path == 'text' and i > a:
                    starts[a] = ('pre', None)
                starts[i] = ('par:' + m[2] + m[3], m[1])
    elif unit == 's:us-pr' and path == 'art':
        for i in range(a+1, b):
            if _SAN_JUAN.match(t[i]):
                starts[i] = ('furn:signature', None)
                prev = None
                for k in range(i+1, b):
                    m = _ANEJO.fullmatch(t[k])
                    if m and m[1] != prev:
                        prev = m[1]
                        starts[k] = ('ann:' + m[1], t[k])
                break
            m = re.match(r'(Art[fíi]culo (\d{1,4})\.) Vigencia\b', t[i], re.I)
            if m and c['path'] == ['art:' + str(int(m[2])-1)]:
                starts[i] = ('art:' + m[2], m[1])
    elif unit == 'n:cz' and path == 'text':
        heads = [i for i in range(a, b) if re.match(r'## (ČÁST|ODDÍL) ', t[i])]
        if len(heads) < 2:
            return [c]
        points = [(i, m) for i in range(heads[0]+1, b) if (m := re.match(r'(\d{1,4})\\\.\s', t[i]))]
        nums = [int(m[1]) for _, m in points]
        if len(nums) < 3 or nums[0] != 1 or any(x >= y for x, y in zip(nums, nums[1:])):
            return [c]
        starts[a] = ('pre', None)
        for i in range(heads[0], points[-1][0]):
            if re.fullmatch(r'## .+|\*\*.+\*\*|K § .+nařízení\.', t[i]):
                starts[i] = ('heading:division', None)
        starts.update({i: ('point:' + m[1], m[0].strip()) for i, m in points})
        for i in range(points[-1][0]+1, b):
            if t[i] in ('Ministr', 'Ministr-předseda') and any('v. r.' in s for s in t[i+1:min(i+6, b)]):
                starts[i] = ('furn:signature', None)
                j = next((k for k in range(i+1, b) if t[k].startswith('<sup>')), None)
                if j is not None:
                    starts[j] = ('note:footnote', None)
                break
    elif unit in ('n:cz', 'n:iq'):
        # Require a following top-level display; do not promote quoted
        # material from the middle of an amendment or a treaty annex.
        nxt = next((s for s in t[b:b+3] if s), '')
        if unit == 'n:cz' and re.match(r'### (?:Čl|§)', nxt):
            ix = [i for i in range(max(a, b-8), b) if t[i]]
            for j, i in enumerate(ix):
                if re.match(r'## (?:ČÁST|Kapitola|ODDÍL|HLAVA) ', t[i]) and len(ix)-j <= 3:
                    starts[i] = ('heading:division', None)
        elif unit == 'n:iq' and nxt.startswith('##### المادة '):
            i = next((k for k in range(b-1, a, -1) if t[k]), None)
            if i and t[i].startswith('### '):
                starts[i] = ('heading:division', None)
    return _marks(c, starts)
