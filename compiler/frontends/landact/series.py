"""Supply classifier-only readings of explicit, consecutive article displays.

Positions always index the original lines. Restore labels (including digit
spacing) from those lines when accepting the corresponding chunk.
"""
import re

from .ordinals import argentina, circular, indian, ordinance

_PASAL = re.compile(r'Pasa-?l\s+([1-9](?:\s*[0-9]){0,2})')
_PLAIN = re.compile(r'Pasal\s{1,3}[1-9][0-9]{0,2}')
_MARK = re.compile(r'## §\s*([1-9][0-9]{0,3})\.?')
_RUN = re.compile(r'(§\s*([1-9][0-9]{0,3})\.)(?:1\.\s*)?(?=[A-ZĄĆĘŁŃÓŚŹŻ])')
_PAIR = re.compile(r'## Section ([1-9][0-9]{0,3})')
_TITLE = re.compile(r'(Artikel ([1-9][0-9]{0,3})) ([A-Z].{0,300})')
_LEADER = re.compile(r'\.{3}|…|\t\d+\s*$|\s{3,}\d+\s*$')


def _bridges(marks, initial=False):
    """Unbroken sequence between two unambiguous displays; never fill a gap.

    Polish mixed displays may also have a prefix beginning at § 1. Require
    two independent marked displays even in this case.
    """
    anchors = [i for i, (_, _, plain) in enumerate(marks) if plain]
    if len(anchors) < 2:
        return
    if initial and marks[0][1] == 1 and anchors[0] > 0:
        marks = [(-1, 0, True)] + marks
        anchors = [0] + [i + 1 for i in anchors]
    for start, stop in zip(anchors, anchors[1:]):
        if stop <= start + 1:
            continue
        if all(marks[i][1] == marks[i - 1][1] + 1 for i in range(start + 1, stop + 1)):
            for i in range(start + 1, stop):
                yield marks[i][:2]


_STATUTE = re.compile(r'Pasal\s+\d+\s+Undang-Undang\s+Nomor\s+\d+\s+Tahun\s+\d{4}\s+tentang\b')
_MASTHEAD = re.compile(r'S\.I\. No\.?(?: \d+)? of \d{4}\.?')


def _instruments(scan):
    for i, line in enumerate(scan):
        if _MASTHEAD.fullmatch(line.strip()):
            yield i, '_' + line, None


def _pasal(scan):
    marks = []
    for i, line in enumerate(scan):
        t = line.strip()
        if _STATUTE.match(t):
            yield i, '_' + line, None
        if m := _PASAL.fullmatch(t):
            marks.append((i, int(''.join(m[1].split())), bool(_PLAIN.fullmatch(t))))
    for i, n in _bridges(marks):
        # A wrapped citation is not a freestanding display.
        nxt = next((s.strip() for s in scan[i + 1:i + 9] if s.strip()), '')
        if nxt and not nxt[0].islower():
            yield i, 'Pasal ' + str(n), scan[i].strip()


# In Polish resolutions a stray lower-case "art. 28 Karty …," in a list
# of references (or a damaged reference in a table) is not a display.
# Otherwise two such references can displace hundreds of printed §§.
_PL_REF = re.compile(r'art\.\s*\d+(?:[-–]\d+)?[ \t]+(?:[A-ZĄĆĘŁŃÓŚŹŻ][^.;:]{1,70},$|[\x00-\x08\x0b-\x1f])')


_ID_MARK = re.compile(r'## Pasal\s+([1-9][0-9]{0,2})')


def _marked_pasal(scan):
    marks = []
    for i, line in enumerate(scan):
        t = line.strip()
        if m := _ID_MARK.fullmatch(t):
            marks.append((i, int(m[1]), bool(_PLAIN.fullmatch(t[3:]))))
    for i, n in _bridges(marks):
        yield i, '## Pasal ' + str(n), scan[i].strip()[3:]


# In lower-case cross-references, § or the raised footnote number
# continues the article number directly; there is no sentence stop.
_PL_STATUTE = re.compile(
    r'art\.\s*\d+[a-z]?(?:\s*§\s*\d+[a-z]?(?:\s+i art\.\s*\d+\s*§\s*\d+[a-z]?)?|\s+\d{1,2})'
    r'\s+ustawy z dnia \d{1,2} [a-ząćęłńóśźż]+ \d{4} r\.')


def issue(scan):
    """Regional journal contents block, not a reference to the journal."""
    lines = [l.strip() for l in scan[:50] if l.strip()]
    return (len(lines) >= 5 and lines[0] == 'DZIENNIK URZĘDOWY'
            and lines[1].startswith('WOJEWÓDZTWA ')
            and any(a == 'TREŚĆ:' and b == 'Poz.:' and c.startswith('UCHWAŁ')
                    for a, b, c in zip(lines, lines[1:], lines[2:])))


_BARE_PAR = re.compile(r'§\s*([1-9][0-9]{0,3})')
_BOUNDARY = re.compile(r'(?:załącznik(?: nr\.? \d+)?(?: do\b|$)|(?:rozdział|dział)\s+(?:\d+|[IVXLCDM]+)\b)', re.I)


def _table_start(nxt, *, established):
    # Uneven justification and blanks in a spoken formula are common in
    # long regulations. Never admit a second column heading or page leader.
    if established:
        return (re.search(r'(?:\.{3}|…)\s*\d|\s{6,}(?![a-ząćęłńóśźż])\S', nxt)
                or _LEADER.search(nxt) and not (nxt.endswith('...') and '„' in nxt))
    return _LEADER.search(nxt) or re.search(r'\S\s{6,}\S', nxt)


def _annex_run(scan):
    """Plain, undotted §§ in attached regulations after a marked resolution.

    Require a new series at 1 below an independent structural boundary.
    A marked paragraph can continue that series. Do not cross a numbering
    gap, side-by-side print, a reference or a table of contents.
    """
    marked = 0
    attached = False
    run = []
    for i, line in enumerate(scan):
        t = line.strip()
        if marked >= 2 and _BOUNDARY.match(t):
            attached = True
        anchor = _MARK.fullmatch(t)
        m = anchor or _BARE_PAR.fullmatch(t)
        if not m:
            continue
        if anchor:
            marked += 1
        if not attached:
            continue
        n = int(m[1])
        if n != len(run) + 1:
            run = []
            if n != 1:
                continue
        nxt = next((s.strip() for s in scan[i+1:i+13] if s.strip()), '')
        if not anchor and (not re.match(r'(?:1\.\s*)?[A-ZĄĆĘŁŃÓŚŹŻ]', nxt)
                           or _table_start(nxt, established=n > 3)):
            run = []
            continue
        run.append(None if anchor else (i, '## § ' + str(n) + '.', t))
        if n >= 3:
            for item in (run if n == 3 else run[-1:]):
                if item:
                    yield item


def _paragraphs(scan):
    marks = []
    bare = False
    for i, line in enumerate(scan):
        t = line.strip()
        if m := _MARK.fullmatch(t):
            marks.append((i, int(m[1]), True))
        elif (m := _RUN.match(t)) and not _LEADER.search(t):
            marks.append((i, int(m[2]), False))
        elif not bare and t.startswith('§') and _BARE_PAR.fullmatch(t):
            bare = True
    if sum(plain for _, _, plain in marks) >= 3:
        # A fully marked § may precede a jump in a multi-column print.
        # Read nonsequential labels only in a paragraph-only issue with
        # multiple independent displays and a matching body after the label.
        journal = (len(marks) >= 8 and issue(scan)
                   and all(_MARK.fullmatch(l.strip()) for l in scan if l.lstrip().startswith('#')))
        for k, (i, n, marked) in enumerate(marks):
            t = scan[i].strip()
            if not marked or not re.match(r'## §\s{4,}', t):
                continue
            if 0 < k < len(marks) - 1:
                left, right = marks[k - 1], marks[k + 1]
                if left[2] and right[2] and left[1] + 1 == n < right[1]:
                    yield i, '## § ' + str(n) + '.', t[3:]
                    continue
            if journal:
                nxt = next((s.strip() for s in scan[i + 1:i + 4] if s.strip()), '')
                if re.match(r'(?:1\.\s*)?[A-ZĄĆĘŁŃÓŚŹŻ]', nxt):
                    yield i, '## § ' + str(n) + '.', t[3:]
        for i, line in enumerate(scan):
            if _PL_REF.match(line.strip()) or _PL_STATUTE.match(line.strip()):
                yield i, '_' + line, None
    if bare:
        yield from _annex_run(scan)
    for i, n in _bridges(marks, initial=True):
        # '§ 3.1. Rysunek ...': 1. opens the first clause, not § 3.1.
        yield i, '## § ' + str(n) + '.', _RUN.match(scan[i].strip())[1]


def _titles(scan):
    # CVDR: confirm repeated, directly paired headings before lifting the
    # plain title length limit. Do not mark these as Markdown: Section N
    # must remain structure for the split into plain articles.
    pairs = []
    prev = None
    for i, line in enumerate(scan):
        t = line.strip()
        if not t:
            continue
        if prev and (m := _TITLE.fullmatch(t)) and prev[1] == m[2] and not _LEADER.search(t):
            pairs.append((i, m))
        prev = _PAIR.fullmatch(t)
    if len({m[2] for _, m in pairs}) >= 2:
        for i, m in pairs:
            if len(m[3]) > 80 and not m[3].endswith((';', ',')):
                yield i, m[1], m[1]


def unnumbered(lines, chunks):
    """Bare display in an otherwise numbered run. Require a detached,
    section and title before it, then a fresh sentence. Use the
    line position, not an inferred numeral, in the local counted path."""
    out = []
    for c, nxt in zip(chunks, chunks[1:] + [None]):
        out.append(c)
        if not nxt or not (a := _PLAIN.fullmatch(c.get('label_raw') or '')):
            continue
        b = nxt.get('label_raw') or ''
        if not _PLAIN.fullmatch(b) or int(b.split()[1]) != int(a[0].split()[1]) + 2:
            continue
        ids = [i for i in range(c['a'] + 1, c['b']) if lines[i].strip()]
        js = [j for j, i in enumerate(ids) if lines[i].strip() == 'Pasal']
        if len(js) != 1 or not 2 <= js[0] < len(ids) - 1:
            continue
        h, t, i, y = ids[js[0]-2:js[0]+2]
        if (re.fullmatch(r'Bagian Ke[a-z ]+', lines[h].strip())
                and re.fullmatch(r'[A-Z][a-zA-Z ]+', lines[t].strip())
                and i > t + 1 and y > i + 1 and lines[y].strip()[0].isupper()):
            out.append(dict(path=['gap:%d' % (i+1)], label_raw='Pasal', a=i, b=c['b'],
                            context=list(c['context'])))
            c['b'] = i
    return out


_MARGIN = re.compile(r'^(?:[A-Z][a-z]{1,14}(?: [a-z]{1,8})? {3,}| *)([1-9][0-9]{0,2})\. +(?=[A-Z]|\(1\))')
_PENALTY = re.compile(r'Schedule (\d+)\.(?: {3,}Schedule \1)?')


def _regulations(scan):
    """A marginal caption can precede the numeral in the left column.

    Supply only classifier readings for a complete numbered run. Suppress
    the object of 'fine specified in' when wrapped onto the next line;
    retain all other schedule starts from the ordinary splitter.
    """
    from ..common.boundaries import _quotes
    if not scan or not scan[0].startswith('Legal Supplement Part B'):
        return
    if not any(t.strip() == 'REGULATIONS' for t in scan[:20]):
        return
    marks, refs, stack = [], [], []
    for i, line in enumerate(scan):
        t = line.strip()
        if t.startswith('#'):
            return
        if m := _MARGIN.match(line):
            if stack or int(m[1]) != len(marks)+1:
                return
            if not marks and (i > 40 or not t.startswith('1. These Regulations may be cited as ')):
                return
            marks.append((i, m[1]))
        elif (not stack and marks and _PENALTY.fullmatch(t)
              and scan[i-1].rstrip().endswith(' fine specified in')):
            refs.append(i)
        elif re.match(r'Schedule [0-9]+\.', t):
            return
        _quotes(stack, t)
    if stack or len(marks) < 4 or not scan[marks[1][0]].strip().startswith('2. In these Regulations'):
        return
    for i in refs:
        yield i, '_' + scan[i], None
    for i, n in marks:
        yield i, 'Regulation ' + n, n + '.'


_LRF = re.compile(r'Art\. (\d+)[º°]?(?:, §{1,2} \d+[º°](?: e \d+[º°])?)?'
                  r'(?:, [IVX]+(?:, “\w”)?)? da LRF\.?(?: R\$ [\d.,]+)?')


def _table_refs(scan):
    # Some exports give the fiscal basis of each table a display of its
    # own. Match both the display and its complete echoed reference line.
    table = False
    for i, line in enumerate(scan):
        if re.fullmatch(r'ANEXO [IVXLCDM]+(?:\.\d+)*', line.strip()):
            table = True
        if table and (m := re.fullmatch(r'## Art\. (\d+)', line.strip())):
            j = next((p for p in range(i+1, min(i+4, len(scan))) if scan[p].strip()), None)
            if j is not None and (ref := _LRF.fullmatch(scan[j].strip())) and ref[1] == m[1]:
                yield i, '_' + line, None
                yield j, '_' + scan[j], None


def read(scan, country, md):
    if country == 'br' and md:
        return _table_refs(scan)
    if country == 'tt' and not md:
        return _regulations(scan)
    if country == 'ie':
        return _instruments(scan)
    if country == 'id':
        return _marked_pasal(scan) if md else _pasal(scan)
    if country == 'pl' and md:
        return _paragraphs(scan)
    if country == 'nl' and md:
        return _titles(scan)
    return ()


def _br_after_decree(lines, start):
    # A broken display: the label, number and repeated label each have a
    # line of their own. Paragraph displays do not open new articles.
    headers = [i for i in range(start, len(lines)) if lines[i].strip() == 'DECRETA:']
    if len(headers) != 1:
        return
    marks = []
    for i in range(headers[0] + 1, len(lines)):
        t = lines[i].strip()
        if not t or not t.startswith('#') and marks:
            continue
        if t == '## §' and marks:
            continue
        if t != '## Art.' or i + 3 >= len(lines):
            return
        n = str(len(marks) + 1)
        if (lines[i] != t or lines[i + 1] != n or lines[i + 2] != 'Art.'
                or not re.match(n + r'º [A-ZÀ-Ý]', lines[i + 3])):
            return
        marks.append((i, 'art:' + n, 'Art.\n' + n))
    if len(marks) >= 2:
        return marks


def _sole_display(lines, start, formula):
    # The one display directly following the enacting line. The number
    # must be printed on the display itself, not inside a citation.
    marks = [i for i in range(start, len(lines)) if lines[i].lstrip().startswith('#')]
    if len(marks) == 1:
        i = marks[0]
        j = next((j for j in range(i-1, start-1, -1) if lines[j].strip()), None)
        if j is not None and lines[j].strip() == formula:
            return i


_BR_NUM = re.compile(r'art:([1-9][0-9]{0,4})')
_BR_BODY = re.compile(r'(Art\. ([1-9][0-9]{0,4})(º?))(?: – [A-ZÀ-Ý]| o Poder Executivo regulamentará )')
_BR_EFFECT = re.compile(r'Art\. 2\(-? Este Decreto entra em vigor\b')


def br_articles(lines, chunks):
    """Only insert a printed intervening article, not a guessed number.

    Require both neighbours in the same context, or the closing article
    of a two-article decree with its enacted opening and effectiveness clause.
    """
    out = []
    for j, c in enumerate(chunks):
        out.append(c)
        if len(c['path']) != 1 or not (m := _BR_NUM.fullmatch(c['path'][0])):
            continue
        n = int(m[1])
        nxt = chunks[j+1] if j+1 < len(chunks) else None
        gap = (nxt and nxt['context'] == c['context'] and nxt['path'] == [f'art:{n+2}'])
        pair = (n == 1 and not c['context'] and lines[c['a']] == '## Art. 1'
                and c['a']+1 < c['b'] and lines[c['a']+1].startswith('Art. 1º - ')
                and any(t == 'DECRETA:' for t in lines[max(c['a']-3, 0):c['a']]))
        if not gap and not pair:
            continue
        starts = [i for i in range(c['a']+2, c['b']) if lines[i].startswith('Art.')]
        if len(starts) != 1 or lines[starts[0]-1].strip():
            continue
        i = starts[0]
        if pair and _BR_EFFECT.match(lines[i]):
            label = 'Art. 2('
        elif (gap and (body := _BR_BODY.match(lines[i])) and int(body[2]) == n+1
              and (body[3] or ' – ' in body[0])):
            label = body[1]
        else:
            continue
        out[-1] = dict(c, b=i-1)
        out.append(dict(a=i, b=c['b'], label_raw=label, path=[f'art:{n+1}'], context=c['context'][:]))
    return out


def _decree(lines, start):
    marks = [i for i in range(start, len(lines)) if lines[i].lstrip().startswith('#')]
    if not marks:
        # The ordinal glyph reads as an opening parenthesis in this series.
        # Keep the glyph, and require the full corroborating two-article run.
        arts = [i for i in range(start, len(lines)) if re.match(r'\s*Art\.?\s*\d', lines[i], re.I)]
        if len(arts) == 2:
            i, j = arts
            if (re.match(r'Art\. 1\( [A-ZÀ-Ý]', lines[i]) and _BR_EFFECT.match(lines[j])
                    and next((s for s in reversed(lines[start:i]) if s.strip()), '') == 'D E C R E T A'):
                return [(i, 'art:1', 'Art. 1('), (j, 'art:2', 'Art. 2(')]
    if len(marks) != 1:
        return _br_after_decree(lines, start)
    i = marks[0]
    prev = next((s.strip() for s in reversed(lines[start:i]) if s.strip()), '')
    if not (prev in ('D E C R E T A :', 'DECRETA:')
            or prev.endswith('sanciono e promulgo a seguinte Lei:')):
        return
    if (lines[i] in ('## Art. 1', '## Art.1') and i+1 < len(lines)
            and lines[i+1].startswith(lines[i][3:])
            and re.match(r'Art\. ?1[º°]\.?\s+[A-ZÀ-Ý]', lines[i+1])
            and not any(re.match(r'\s*Art(?:igo|\.)?\s*\d', t, re.I) for t in lines[i+2:])):
        return [(i, 'art:1', lines[i][3:])]


def _modification(lines, start):
    i = _sole_display(lines, start, 'ACUERDO:')
    if (i and lines[i].startswith('## Artículo 1. Modificación de ')
            and any(t.strip().startswith('En su virtud,') for t in lines[start:i])
            and not any(re.match(r'\s*Art(?:ículo|\.)\s*\d', t, re.I) for t in lines[i+1:])):
        return [(i, 'art:1', 'Artículo 1.')]


_COUNCIL = re.compile(r'NOW THEREFORE,? The Council of (?:The Corporation of )?the (?:City|Town|Township) of '
                      r"[A-Z][\w .’'-]{1,80}(?:, in open meeting assembled,)? (?:HEREBY )?ENACTS [AP]S FOLLOWS:", re.I)


def _council(lines, start, i):
    return any(lines[j].strip() and _COUNCIL.fullmatch(' '.join(' '.join(lines[j:i]).split()))
               for j in range(max(start, i-5), i))


def _canadian(lines, start):
    # Only one Markdown display and one printed number, with an explicit
    # council formula immediately above it, not 'Section 1 of ...'.
    marks = [i for i in range(start, len(lines)) if lines[i].lstrip().startswith('#')]
    if marks:
        i = marks[0]
        if (len(marks) == 1 and lines[i].strip() == '## Section 1' and i+1 < len(lines)
                and re.match(r'1\.\s+[A-Z]', lines[i+1].strip())
                and not any(re.match(r'\s*\d+[.)]', t) for t in lines[i+2:]) and _council(lines, start, i)):
            return [(i, 'sec:1', 'Section 1')]
        return

    # A plain left-margin series after the enacting formula. The decimals
    # belong to their sections, not to the outer series. Reject resets,
    # missing numbers, nested enumerations and quote boundaries.
    from ..common.boundaries import _quotes
    quotes = []
    for i in range(start, len(lines)):
        t = lines[i]
        if not marks and not (t.startswith('1.') and _council(lines, start, i)):
            continue
        if re.match(r'\s*\d{1,3}[.)](?!\d)', t):
            m = re.match(r'([1-9]\d{0,2})\.[ \t]+(?=[A-Z]|[a-z]\))', t)
            if not m or quotes or int(m[1]) != len(marks)+1:
                return
            marks.append((i, 'sec:' + m[1], m[1] + '.'))
        elif not marks:
            return
        _quotes(quotes, t)
    if len(marks) >= 2 and not quotes:
        return marks


def enacted(lines, start, country):
    """Last resort when the ordinary splitter found no articles."""
    if country == 'ar':
        return ordinance(lines, start) or argentina(lines, start)
    read_marks = {'br': _decree, 'ca': _canadian, 'es': _modification, 'ng': circular}.get(country)
    if read_marks and (marks := read_marks(lines, start)):
        chunks = [dict(path=['pre'], label_raw=None, context=[], a=start, b=marks[0][0])]
        for (i, key, label), end in zip(marks, [m[0] for m in marks[1:]] + [len(lines)]):
            chunks.append(dict(path=[key], label_raw=label, context=[], a=i, b=end))
        return chunks


_NUMBER = re.compile(r'## ([1-9][0-9]{0,3})\.')
_RULES = re.compile(r"([A-Z][A-Z ’'-]{1,110} RULES) [–-] SECTIONS? [0-9].*")
_CAPTION = re.compile(r"[A-Z][\w ’(),:/-]{1,150}(?:etc\.)?")


def _paired_run(lines, base, end, ctx):
    """Short-title-led displays. Ask the common reader where the run ends
    *before* interpreting repeated numbers or executions in the printed forms.
    """
    from ..common.boundaries import _quotes, split_points
    cut = end
    pts = split_points('\n'.join(lines[base:end]), 'en', 'ms', last=False)
    if pts:
        if len(pts) != 1 or pts[0].kind != 'annex':
            return
        off = 0
        for i in range(base, end):
            if off == pts[0].offset:
                cut = i
                break
            off += len(lines[i].encode()) + 1
        if cut == end:
            return
    out, quotes = [], []
    for i in range(base, cut):
        line = lines[i]
        _quotes(quotes, line)
        if not line.startswith('##'):
            continue
        m = _NUMBER.fullmatch(line.rstrip())
        if (not m or quotes or int(m[1]) != len(out)+1 or i < base+2 or lines[i-1].strip()
                or i+1 >= cut or not lines[i+1].strip().startswith(m[1] + '. ')):
            return
        # In this print layout a detached caption precedes the displayed
        # number. Never absorb the preceding text to supply a missing one.
        a = i-2
        if lines[a].strip() == 'etc.' and a > base and lines[a-1].rstrip().endswith(','):
            a -= 1
        cap = ' '.join(t.strip() for t in lines[a:i-1])
        if not _CAPTION.fullmatch(cap):
            return
        if not out:
            who = 'These Rules' if ctx else 'This Act'
            if (a != base or cap != 'Short title'
                    or not lines[i+1].strip().startswith('1. ' + who + ' may be cited as ')):
                return
        else:
            if a <= out[-1]['caption_end']+2:
                return
            out[-1]['b'] = a
        out.append(dict(a=a, caption=a, caption_end=i-1, b=cut, context=ctx, display_head=True,
                        path=ctx+['sec:'+m[1]], label_raw=m[1]+'.'))
    if len(out) < 2 or quotes:
        return
    if cut < end:
        out.append(dict(a=cut, b=end, context=ctx, path=['sch:1']+ctx, label_raw=lines[cut].strip()))
    return out


def paired_sections(lines, start):
    """Numbered displays followed by a printed echo in Montserrat collections.

    A rules series must restart on its own short-title provision, preceded by
    publication identifier and commencement date. Use the printed title, not
    the ordinal of this run in a changing compilation, as its namespace.
    """
    while start < len(lines) and not lines[start].strip():
        start += 1
    if start >= len(lines) or lines[start].strip() != 'Short title':
        return
    runs = [(start, start, [])]
    for i in range(start, len(lines)):
        if m := _RULES.fullmatch(lines[i].strip()):
            if (i+4 >= len(lines) or not lines[i+1].strip().startswith('(S.R.O.')
                    or lines[i+2].strip() != 'Commencement' or not re.fullmatch(
                        r'\[[0-9]{1,2} [A-Z][a-z]+ [0-9]{4}\]', lines[i+3].strip())):
                return
            key = 'rules:' + '-'.join(re.findall('[a-z]+', m[1].lower()))
            runs.append((i, i+4, [key]))
    out = []
    for (_, base, ctx), end in zip(runs, [i for i, *_ in runs[1:]] + [len(lines)]):
        sections = _paired_run(lines, base, end, ctx)
        if not sections:
            return
        out.extend(sections)
    return out


_DECREE_ART = re.compile(r'(Art\. ([1-9][0-9]{0,2})[º°]) ([A-ZÁÉÍÓÚÂÊÔÇ].+)')


def _printed_correction(lines, chunks):
    """The two terminal displays after ERRATA are readings of an existing article."""
    if len(chunks) < 3:
        return chunks
    prev, old, new = chunks[-3:]
    if (old['path'] != new['path'] or prev['path'] != old['path'] or old['context'] or new['context']
            or len(old['path']) != 1 or not (num := _BR_NUM.fullmatch(old['path'][0]))):
        return chunks
    i = next((k for k in range(prev['a'], old['a']) if lines[k] == 'ERRATA'), None)
    if i is None:
        return chunks
    tail = [x for x in lines[i:] if x.strip()]
    mark = '## Art. ' + num[1]
    if (not 9 <= len(tail) <= 12 or not tail[1].startswith('(Publicada no Diário Oficial')
            or tail[-6:-4] != ['Onde se lê:', mark] or tail[-3:-1] != ['Leia-se:', mark]
            or not all(re.match(r'Art\. ' + num[1] + r'[°º] ', x) for x in (tail[-4], tail[-1]))):
        return chunks
    return chunks[:-3] + [dict(prev, b=i), dict(a=i, b=len(lines), path=['correction'],
                                               context=[], label_raw=None)]


def decree_echo(lines, chunks):
    """A marked echo may be followed by a plain series before execution.

    Require consecutiveness *from the echo*, effectiveness then repeal, and
    the printed subscription. Do not infer any number from the neighbours.
    """
    from ..common.furniture import place_date_line
    out = []
    for c in _printed_correction(lines, chunks):
        out.append(c)
        a, z = c['a'], c['b']
        if (c['context'] or z-a < 7 or len(c['path']) != 1 or not (n := _BR_NUM.fullmatch(c['path'][0]))
                or lines[a] != '## Art. ' + n[1]):
            continue
        at = next((i for i in range(a+4, z) if lines[i].endswith('Revogam-se as disposições em contrário.')), None)
        if (not at or at+2 >= z or lines[at+1].strip() or not place_date_line(lines[at+2], ('pt',))
                or not any(t in ('Governador do Estado', 'Governador de Estado', 'Governador do Estado em exercício')
                           for t in lines[at+3:min(at+10, z)])):
            continue
        starts = [(i, _DECREE_ART.fullmatch(lines[i])) for i in range(a+1, at+1) if lines[i].startswith('Art.')]
        if (len(starts) < 2 or starts[0][0] != a+2 or starts[-1][0] != at or starts[-2][0] != at-2
                or any(not m or lines[i-1].strip() or int(m[2]) != int(n[1])+j for j, (i, m) in enumerate(starts))
                or not starts[-2][1][3].startswith('Este Decreto entra em vigor ')
                or starts[-1][1][3] != 'Revogam-se as disposições em contrário.'
                or any(re.search('[“”«»"]', t) for t in lines[a:at+1])):
            continue
        if len(starts) > 2 and not starts[0][1][3].startswith(('Fica aprovado ', 'Ficam aprovados ')):
            continue
        for i, m in starts[1:]:
            out[-1] = dict(out[-1], b=i)
            out.append(dict(path=['art:'+m[2]], label_raw=m[1], a=i, b=z, context=[]))
    return out


_AMENDING = r'Art\. ([1-9][0-9]{0,2})[º°]\.? (?:- )?'
_CITED = (r'(?:do [Dd]ecreto|da [Ll]ei)(?: Municipal)? (?:n(?:\.[º°]?|[º°]\.?) )?'
          r'[0-9](?:[0-9./]{0,21}[0-9])?(?:, de [0-9]{1,2} de [a-zç]+ de [0-9]{4})?')
_REWORD = re.compile(_AMENDING + r'(Passa o|O) (?:art\.|artigo) \1[º°],? ' + _CITED +
                     r',? (a ter a|passa a vigorar com a) seguinte redação:')
_CHANGE = re.compile(_AMENDING + r'Fica alterad(?:o o (?:inciso [IVX]+ do )?|'
                     r'a a (?:alínea ‘[a-z]’ do inciso [IVX]+ do |redação do ))'
                     r'(?:art\.|artigo) \1[º°] ' + _CITED +
                     r', (?:que passa|passando|a qual passa) a vigorar com a seguinte redação:')
_CHANGE_TEXT = re.compile(_AMENDING + r'Fica alterada a redação do artigo \1[º°] da Lei '
                          r'[0-9][0-9.]{0,12}/[0-9]{4}, que passa a ter a seguinte redação\.')
_INSERT = re.compile(_AMENDING + r'Fica criado o artigo ([1-9][0-9]{0,2})[º°]([A-Z]) '
                     r'no Decreto n\. [0-9]{1,6}/[0-9]{4}, com a seguinte redação:')
_ECHO = re.compile(r'Art\. ([1-9][0-9]{0,2})[º°]([A-Z]?)(?=\s|\.|$)')


# An article number in a quoted act need not agree with the local one.
# Require the named article, its printed marker and its own echo to agree.
_DATE_PT = (r'(?:[0-9]{1,2}º? de [a-zç]+ de [0-9]{4}|'
            r'[0-9]{2}/[0-9]{2}/[0-9]{4}|[0-9]{2}\.[0-9]{2}\.[0-9]{4})')
_NAMED = (r'(?:do [Dd]ecreto|da [Ll]ei)(?: Municipal)? (?:n(?:\.[º°]?|[º°]\.?) )?'
          r'[0-9]{1,8}(?:\.[0-9]{3})?(?:/[0-9]{2,4})?(?:,? de ' + _DATE_PT + r')?')
_TARGET = r'(?:[Aa]rt\.|artigo) ([1-9][0-9]{0,2})[º°],? ' + _NAMED
_WORDS = r'a (?:ter a|vigorar com a) seguinte redação(?: a partir de ' + _DATE_PT + r')?:'
_NEW_WORDS = re.compile(_AMENDING + r'O ' + _TARGET + r',? passa ' + _WORDS)
_PART = (r'(?:[Ii]nciso [IVX]+,? do |caput do |§ [1-9][0-9]?[°º] do |'
         r'cargo de Titular (?:(?!\bartigos?\b)[^;:.]){1,200} do )?')
_NEW_PART = re.compile(_AMENDING + r'Fica (?:(?:alterado|retificado) o ' + _PART +
                       r'|alterada a alínea “[a-z]” do inciso [IVX]+,? do )' + _TARGET +
                       r',? (?:que passa|passando) ' + _WORDS)
_BARE_DECREE = re.compile(_AMENDING + r'Fica alterado o art\. ([1-9][0-9]{0,2})[°º] Decreto '
                          r'n[°º] [0-9]{1,7}, de ' + _DATE_PT + r', que passa ' + _WORDS)
_ITEM = re.compile(_AMENDING + r'Fica alterada a alínea “[a-z]” do inciso ([IVX]+) do ' +
                   _TARGET + r', com a seguinte redação:')
_MODIFY = re.compile(_AMENDING + r'O Decreto nº [0-9]{1,7}, de ' + _DATE_PT +
                     r', passa a vigorar com a\n\nseguinte modificação:')
_OMISSION = re.compile(r'“\.{6,}|\(\.\.\.\)|\.{3,}')


def _bracketed(lines, opening, display):
    last = next((lines[p].strip() for p in range(display['b']-1, display['a']+1, -1)
                 if lines[p].strip()), '')
    if opening.startswith('“'):
        return bool(re.fullmatch(r'\.{6,}”', last))
    if opening == '(...)':
        return last == opening
    return bool(re.fullmatch(r'\.{3,}', last))


def _extract_start(lines, j, stop, number):
    return (j+4 < stop and re.fullmatch(r'Art\. '+number+r'[º°] - \.{6,}', lines[j+1])
            and not lines[j+2].strip() and (p := re.fullmatch(r'## §([1-9][0-9]?)', lines[j+3]))
            and lines[j+4].startswith('§'+p[1]+'º - '))


def _pair(lines, c, display):
    a, j = c['a'], display['a']
    if (not 1 < j-a <= 6 or j+1 >= display['b'] or c['context'] != display['context']
            or not lines[a].startswith('## Art. ') or not (echo := _ECHO.match(lines[j+1]))):
        return False
    end = a+1
    while (end < j and end <= a+3 and lines[end].strip() not in ('', '[...]', '“')
           and not _OMISSION.fullmatch(lines[end].strip())):
        end += 1
    marks = [t.strip() for t in lines[end:j] if t.strip()]
    cue = ' '.join(' '.join(lines[a+1:end]).split())
    split = _MODIFY.fullmatch('\n'.join(lines[a+1:j]).rstrip())
    if not split and any(t not in ('[...]', '“') for t in marks):
        if len(marks) != 1 or not _OMISSION.fullmatch(marks[0]) or not _bracketed(lines, marks[0], display):
            return False
    if (m := _INSERT.fullmatch(cue)):
        target = m[2], m[3]
    elif (m := _NEW_WORDS.fullmatch(cue)) or (m := _NEW_PART.fullmatch(cue)):
        target = m[2], ''
    elif marks == ['...'] and (m := _BARE_DECREE.fullmatch(cue)):
        target = m[2], ''
    elif ((m := _ITEM.fullmatch(cue)) and re.fullmatch(r'Art\. '+m[3]+r'[º°]\.{6,}', lines[j+1])
          and _bracketed(lines, '...', display)
          and any(t.startswith(m[2]+' – ...') for t in lines[j+2:display['b']])):
        target = m[3], ''
    elif split and _extract_start(lines, j, display['b'], split[1]):
        m, target = split, (split[1], '')
    elif ((m := _CHANGE.fullmatch(cue)) or (m := _CHANGE_TEXT.fullmatch(cue)) or
          ((m := _REWORD.fullmatch(cue)) and (m[2] == 'Passa o') == (m[3] == 'a ter a'))):
        target = m[1], ''
    else:
        return False
    return (echo.groups() == target and c['path'] == ['art:'+m[1]] and lines[a] == '## Art. '+m[1]
            and lines[j] == '## Art. '+target[0] and display['path'] == ['art:'+target[0]])


def replacement(lines, chunks):
    """Absorb only an expressly introduced replacement in another act.

    Check runs backwards: the next article must be unambiguous or itself
    begin a confirmed pair. Never fold an unexplained duplicate or triple.
    """
    pairs = set()
    for i in range(len(chunks)-3, -1, -1):
        c, display, nxt = chunks[i:i+3]
        if (i+1 in pairs or nxt['context'] != c['context'] or (i and chunks[i-1]['path'] == c['path'])
                or (i+2 not in pairs and i+3 < len(chunks) and chunks[i+3]['path'] == nxt['path'])
                or not _pair(lines, c, display)):
            continue
        number = str(int(c['path'][0][4:])+1)
        k = nxt['a']
        if (nxt['path'] == ['art:'+number] and lines[k] == '## Art. '+number and k+1 < nxt['b']
                and (echo := _ECHO.match(lines[k+1])) and echo.groups() == (number, '')):
            pairs.add(i)
    return [dict(c, b=chunks[i+1]['b']) if i in pairs else c
            for i, c in enumerate(chunks) if i-1 not in pairs] if pairs else chunks


_JOURNAL = re.compile(r'(Województwa [A-ZŁŚ][a-ząćęłńóśźż-]+(?: Nr [1-9][0-9]{0,3})?) '
                      r'([-–]) ([1-9][0-9]{0,6}) \2(?: Poz\.(?: ?[0-9]+(?: i [0-9]+)?)?)?')


def issue_pages(lines):
    """Two-row regional gazette folios; prove each run in file order.

    Repeated issues may start again with the same numbering. Never complete
    a broken folio from adjacent prose or infer a page between good runs.
    """
    if sum(l.startswith('## §') for l in lines) < 3:
        return
    run = []
    prev = None
    for i, line in enumerate(lines):
        if line.strip() != 'Dziennik Urzędowy':
            continue
        m = None
        if i + 1 < len(lines) and (not i or lines[i-1].strip() != 'Dziennik Urzędowy'):
            m = _JOURNAL.fullmatch(' '.join(lines[i+1].split()))
        if not m or prev != (m[1], m[2], int(m[3])):
            if len(run) >= 3:
                yield from run
            run = []
            prev = None
        if m:
            run.append(i)
            prev = m[1], m[2], int(m[3]) + 1
    if len(run) >= 3:
        yield from run


def replacements(lines, chunks):
    """A single replacement quotation can contain a run of article addresses.

    Require the amending instruction, opening mark and closing mark. In
    regulations printed without a final guillemet, require both the repeated
    address of the first quoted article and the host series resuming with a
    separate amendments caption.
    """
    result = []
    until = 0
    for c in chunks:
        if c["a"] < until:
            continue
        result.append(c)
        if not re.fullmatch(r'art:\d{1,6}', c['path'][0]):
            continue
        for i in range(c['a']+1, c['b']):
            s = lines[i].strip()
            if not s.startswith(('“', '«')):
                continue
            lead = next((lines[j].strip() for j in range(i-1, c['a']-1, -1) if lines[j].strip()), '')
            if not re.search(r'(?:seguinte reda[çc][ãa]o|seguinte cap[ií]tulo [IVXLCDM]+):$', lead, re.I):
                continue
            if stop := _resume(lines, chunks, c, i, s):
                until = stop
                result[-1] = dict(c, b=stop)
                break
    return result


def _resume(lines, chunks, host, i, s):
    closer = {'“': '”', '«': '»'}[s[0]]
    following = 'art:' + str(int(host['path'][0][4:])+1)
    first = re.fullmatch('«Artigo (\\d+)\\.º', s)
    depth = 0
    start = i
    folded = False
    for c in chunks:
        if c['a'] <= i:
            continue
        for ln in lines[start:c['a']]:
            depth += ln.count(s[0]) - ln.count(closer)
            if depth <= 0:
                return c["a"] if folded and ln.rstrip().endswith((closer, closer+'.', closer+' (NR)')) else None
        if (folded and first and following == 'art:'+first[1] and first[0][1:] == lines[c['a']].strip()
                and c['a']+1 < c['b'] and lines[c['a']+1].strip() in ('Aditamentos', 'Aditamento')):
            return c['a']
        if not c['path'][0].startswith('art:'):
            return None
        start = c['a']
        folded = True
    if folded and depth + sum(t.count(s[0])-t.count(closer) for t in lines[start:]) == 0:
        return len(lines)
