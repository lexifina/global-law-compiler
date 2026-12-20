"""Printed section, heading and endorsement boundaries in American members."""
import re

# Require designation punctuation: 'Section 12 of ...' is a reference. A USC
# side citation (even when printed first, including after ##) is not a label.
SEC = re.compile(r'^(?:#{1,6}\s+)?((?:Section|Sec\.)\s*(\d+[A-Z]?(?:\.\d+)*)(?:[.:](?=\s|$)|$))', re.I)
CITE = re.compile(r'^\s+(?:of (?:the|title|public|such|this)\b|(?:is|as|shall be) (?:hereby )?amended\b)', re.I)
CONTENTS = re.compile(r'^#{1,6}\s+Table of Contents\b', re.I)
ENACT = re.compile(r'^Be it enacted by\b', re.I)
# Only a terminal, fully dated formula after punctuation: ordinary uses of
# “approved” (for example an earlier act's date) are not section boundaries.
INLINE = re.compile(r'(?<=[.,;])\s+((?:Approved|Passed|Adopted),?\s+'
                    r'(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+\d{1,2},\s+\d{4}\.?\s*)$')
HEAD = re.compile(r'^#{1,6}\s+\S')
ENDORSE = re.compile(
    r'^(?:#{1,6}\s+)?(?:\**(?:Approved|Passed|Adopted|Agreed to|Signed|Ratified|'
    r'Received by the President|Presented to the President|Concurred in)\b[ ,.:—-]*(?:this\s|the\s+City\s+Council\b|'
    r'(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+\d|\d{1,2}(?:st|nd|rd|th)\b)|'
    r'\[?(?:Note by the Department of State|Note by the Office of the Federal Register|'
    r'The foregoing (?:act|bill|resolution) (?:having been|was) presented)\b)', re.I)


ARTICLE = re.compile(r'## Article [IVXLCDM]+')
TITLED = re.compile(r'(Section (\d{1,6})) - ((?!Section \d)[A-Z].*)')
WITNESS = re.compile(r'IN WITNESS WHEREOF, the undersigned, [^\n]*have signed this Compact\b')
RESUME = re.compile(r'\([a-z]\) (?:\d+ USC \d+ note\.)?Compact of Free Association\b')


def _compact(lines, blocked, act):
    """Embedded agreements have their own opening and execution. Inside
    their Articles, a designation can touch the volume of the running
    folio. Require a series for titles to distinguish a dash from a range.
    """
    from .running_print import _VOLUME
    volume = _VOLUME.search(act)
    folio = re.compile(r'(Section (\d+))' + volume[1] + r' STAT\. \d+') if volume else None
    sections, titles = {}, {}
    article = heading = agreement = False
    witness = resume = None
    for i, line in enumerate(lines):
        if i in blocked:
            continue
        t = line.strip()
        if not t:
            continue
        if t == '## PREAMBLE':
            heading = True
        elif heading and t.startswith('NOW, THEREFORE, MUTUALLY AGREE'):
            agreement = True
        elif ARTICLE.fullmatch(t):
            article = True
        elif not article:
            continue
        elif folio and (m := folio.fullmatch(t)):
            sections[i] = ('sec:' + m[2], m[1])
        elif m := TITLED.fullmatch(t):
            titles[i] = m
        elif WITNESS.match(t):
            witness = i
        elif witness is not None and resume is None and RESUME.match(t):
            resume = i
    numbers = {int(m[2]) for m in titles.values()}
    captions = {}
    for i, m in titles.items():
        if {int(m[2]) - 1, int(m[2]) + 1} & numbers:
            sections[i] = ('sec:' + m[2], m[1])
            char = lines[i].index(m[1]) + m.start(3)
            captions[i] = len(lines[i][:char].encode())
    return sections, captions, agreement, witness, resume


# Only a series beginning at the first article and continuing through
# the second. Do not read an isolated side reference or delayed duplicate
# in the margin as an opening. Retain imperfect print within a series.
ITEM = re.compile(r'Art(?:icle|ide|\.?) ([IVXL]+|\d{1,3})\.')
SIGN = re.compile(r'^[“"]?(?:In witness whereof\b|Signatures\.$|Done at\b|Dated and signed\b|'
                  r'I, [^,]{1,70}, do hereby certify\b)')
RETURN = re.compile(r'^(?:The following agreement\b|That for the purpose of\b|And,$|Therefore,$|'
                    r'Agreement (?:to submit|with [^\n]*ratified\.)|Ratification\.$|“We, the undersigned, head men\b)')


def _agreements(lines, blocked, sections, notes, returns):
    series = []
    previous = ''
    for i, ln in enumerate(lines):
        if i in blocked or not (t := ln.strip()):
            continue
        if (m := ITEM.fullmatch(t)) and t not in previous:
            series.append((i, t, m[1]))
        previous = t
    for j, (i, _, number) in enumerate(series[:-1]):
        second = {'1': '2', 'I': 'II'}.get(number)
        if not second or series[j+1][2] != second:
            continue
        for k, label, num in series[j:]:
            if k != i and (num in ('1', 'I') or num.isdigit() != number.isdigit()):
                break
            sections[k] = ('art:' + num.lower(), label)
    if not sections:
        return
    # A witness formula can precede further operative text, or a new
    # agreement in the same printed member. Only open a note when a
    # stopping point is identifiable (including a terminal approval).
    pending = None
    for i, ln in enumerate(lines):
        if i in blocked or not (t := ln.strip()):
            continue
        if pending is not None:
            if i in sections or HEAD.match(t) or ENDORSE.match(t) or RETURN.match(t):
                notes.add(pending)
                if RETURN.match(t):
                    returns.add(i)
                pending = None
        elif SIGN.match(t):
            pending = i


CODE = re.compile(r'## (Sec\. (\d+-\d+)\.) - (.+)')
DIV = re.compile(r'(?:ARTICLE|CHAPTER) \d+\. - .+')
ORDER = re.compile(r'(SECTION\s+([IVXHD]{1,7}):)\s*(?:AND\s+)?BE IT\b')
EDGE = re.compile(r'(?:\|\s*)+(SECTION\s+(\d+)\.)(?=\s+[A-Z][^|]*\|?$)')
SPACED = re.compile(r'((?i:section)\s+(\d{1,3})\s+\.)(?=\s+[A-Z])')
AMENDING = re.compile(r'[iJ| ]*(SECTIONS?\s+(\d+)(?:\.|e))\s+Section\s+\d+\.\d+\b')


DASH = re.compile(r'## ((?:Section|SECTION) +(\d+)) *[-–](?!\d) *(.+)')
GROUP = re.compile(r'(?:(?:## )?ARTI?CLE +([IVX]+))(?: - .*)?')
DECIMAL = re.compile(r'SECTION +\d+\.\d+:')
DAMAGED = re.compile(r'(SECTION +([\d.]+\d):?)(?=\s|$)')
UNCLEAR = re.compile(r'\(? *((?:SECTION|Section|\$ECTION) +(S|I I|g|\d+)\.) +[A-Z]')


def _decimal_code(text, sections, divisions, footnotes):
    # Dense code: first a chapter directory, then repeated decimal titles.
    # Keep damaged print as headings if no numeric token can be read.
    first = next((i for i, t in enumerate(text) if re.match('ARTICLE +I:', t)), None)
    if first is None or sum(bool(DECIMAL.match(t)) for t in text[first:]) < 3:
        return
    directory = next((i for i in range(first) if text[i].startswith('ARTICLE ')), None)
    if directory is not None and sum(t.startswith('CHAPTER ') for t in text[directory:first]) >= 2:
        footnotes.add(directory)
    for i in range(first, len(text)):
        t = text[i]
        if m := DAMAGED.match(t):
            sections[i] = ('sec:' + m[2], m[1])
        elif t.startswith(('CHAPTER ', 'ARTICLE ', 'SECTION')):
            divisions.add(i)


def _dash_code(text, blocked, code, divisions, footnotes):
    if sum(bool(DASH.match(t)) for t in text) < 2:
        return
    groups = [(i, m[1]) for i, t in enumerate(text) if (m := GROUP.fullmatch(t))]
    ignored = set()
    for (i, title), (j, other) in zip(groups, groups[1:]):
        if title == other and any(t.upper() == 'INDEX OF CODE' for t in text[i:j]):
            footnotes.add(i)
            ignored.update(range(i, j))
    divisions.update(i for i, _ in groups if i not in ignored)
    blocked.update(ignored)
    for i, t in enumerate(text):
        if i in blocked:
            continue
        if re.fullmatch(r'SCHEDULE [IVX]+ OF [A-Z ]+', t):
            divisions.add(i)
        elif m := DASH.fullmatch(t):
            code[i] = m
        elif groups and (m := re.fullmatch(r'(SECTI?ON +(\d+|I)) *[-–](?!\d) *(.+)', t)):
            code[i] = m
        elif re.match(r'## (?:[Ss]ection (?:[IVX]+-[A-Z](?: [a-z*]|\.$)|\d+[\d.]*,)|Article \d+[A-Z]\b)', t):
            # Continuation references carry the same markup as headings.
            blocked.add(i)


def _local(lines, blocked, sections, captions, divisions, footnotes, notes):
    text = [ln.strip() for ln in lines]
    _decimal_code(text, sections, divisions, footnotes)
    if any(t.startswith('## ') and SEC.match(t) for t in text):
        for i, t in enumerate(text):
            if i not in blocked and not SEC.match(t) and (m := UNCLEAR.match(t)):
                sections[i] = ('sec:' + m[2].lower().replace(' ', ''), m[1])
    adopted = False
    # A repeated code amendment formula can outlast its opening quote
    # in damaged print. Do not break into other quoted paragraphs.
    amending = {}
    code = {}
    _dash_code(text, blocked, code, divisions, footnotes)
    for i, ln in enumerate(lines):
        t = ln.strip()
        if m := AMENDING.match(t):
            amending[i] = m
        if i in blocked:
            continue
        if t.startswith('ADOPTED BY THE MAY') or t.startswith('ADOPTED BY THE IVIAY'):
            notes.add(i)
            adopted = True
        elif adopted and re.fullmatch(r'(?:Exhibit|E[XK]HIBIT) [A-Z]:?', t):
            divisions.add(i)
        elif m := CODE.fullmatch(t):
            code[i] = m
        elif m := ORDER.match(t) or EDGE.match(t) or SPACED.match(t):
            sections[i] = ('sec:' + m[2].lower(), m[1])
    if len(amending) >= 3:
        nums = {int(m[2]) for m in amending.values()}
        for i, m in amending.items():
            if {int(m[2]) - 1, int(m[2]) + 1} & nums:
                sections[i] = ('sec:' + m[2], m[1])
    if len(code) < 2:
        return
    for i, m in code.items():
        sections[i] = ('sec:' + m[2], m[1])
        captions[i] = len(lines[i][:lines[i].index(text[i]) + m.start(3)].encode())
    for i, ln in enumerate(lines):
        if i not in blocked and DIV.fullmatch(ln.strip()):
            divisions.add(i)
        elif i not in blocked and ln.strip() == 'FOOTNOTE(S):':
            footnotes.add(i)


def write(T, root, th, A, lines, off, work, unit, pk, ext, st, role, act):
    from .adapter import _blocks_node, _provision, _quoted_lines, trim
    local = unit.startswith('l:us-')
    end = len(lines)
    front = 0
    if local and end and lines[0].strip() == '---':
        front = next((i + 1 for i in range(1, end) if lines[i].strip() == '---'), 0)
    blocked = set(_quoted_lines(lines))
    if not local:
        last = next((i for i in reversed(range(front, end)) if lines[i].strip()), None)
        if last is not None and last not in blocked and (m := INLINE.search(lines[last])):
            prefix = lines[last][:m.start(1)]
            lines = [*lines[:last], prefix, m[1], *lines[last + 1:]]
            off = [*off[:last + 1], off[last] + len(prefix.encode()), *off[last + 1:]]
            end += 1
    sections, heads, tail, contents = {}, set(), [], set()
    special, captions = {}, {}
    witness = resume = None
    agreement = False
    if not local and (b'## Article ' in A or b'## PREAMBLE' in A):
        special, captions, agreement, witness, resume = _compact(lines, blocked, act)
    divisions, footnotes, notes, returns = set(), set(), set(), set()
    if local:
        _local(lines, blocked, special, captions, divisions, footnotes, notes)
    elif b'Art' in A and not special:
        _agreements(lines, blocked, special, notes, returns)
    previous = None
    enacted = None
    for i in range(front, end):
        t = lines[i].strip()
        if not t or (i in blocked and i not in special):
            continue
        m = SEC.match(t)
        if not local and ENACT.match(t) and enacted is None and not sections:
            enacted = i
        if i in special:
            sections[i] = special[i]
        elif m and previous in contents and re.search(r'\bSec\.\s*\d+', t[m.end():], re.I):
            # One printed line of entries, not the start of the body.
            contents.add(i)
        elif m and not CITE.match(t[m.end():]):
            sections[i] = ('sec:' + m[2].lower(), m[1])
        elif HEAD.match(t):
            heads.add(i)
            if CONTENTS.match(t):
                contents.add(i)
        previous = i
        if ENDORSE.match(t):
            tail.append(i)
    heads.update(divisions)
    if local and not (sections or tail or heads):
        return False
    # The approval is outside the last section. A prior instrument's approval
    # inside a quotation, before a further heading/section, is not this tail.
    closing = next((i for i in tail if i > max([*sections, *(heads - set(tail))], default=-1)), end)
    heads = {i for i in heads if i < closing}
    if agreement and not sections:
        role = 'preamble'
    if witness is not None and any(witness <= j < closing for j in (*heads, *sections)):
        witness = resume = None

    def pos(i):
        return len(A) if i >= end else off[i]

    def put(kind, parent, i, j, why):
        r = trim(A, pos(i), pos(j))
        if r:
            return T.add(kind, parent, th, *r, ext=dict(ext, role=why),
                         ord_source='contents_list' if parent == root else 'file_order')

    if front:
        put('note', root, 0, front, 'front_matter')
    start = front
    if local and sections:
        start = min([*sections, *divisions, *footnotes, *notes])
        if trim(A, pos(front), pos(start)):
            _blocks_node(T, 'preamble', root, th, A, lines, off, front, start, dict(ext))
            st['preamble'] += 1
    # Adjacent marked lines are a stack of headings, not empty provisions.
    # Split on a new marked line *after body words*, or an explicit section.
    extra = notes | returns | divisions | footnotes
    boundaries, content = [], False
    for i in range(start, closing):
        if not lines[i].strip():
            continue
        if (not boundaries or i in sections or i in (enacted, witness, resume) or i in extra or
                (i in heads and (content or i in contents))):
            boundaries.append(i)
            content = False
        if i not in heads:
            content = True
    member = ext['file']
    count = 0
    for a, b in zip(boundaries, boundaries[1:] + [closing]):
        if a in footnotes:
            put('note', root, a, b, 'editorial')
            continue
        if a == witness or a in notes:
            put('note', root, a, b, 'execution')
            continue
        titles = [i for i in range(a, b) if i in heads]
        if not any(lines[i].strip() and i not in heads for i in range(a, b)):
            for i in titles:
                put('heading', root, i, i + 1, 'structural_heading')
            continue
        listing = a in contents and any(i in contents and i not in heads for i in range(a, b))
        if listing or (role == 'preamble' and a not in sections) or (enacted is not None and a < enacted):
            # Keep heading siblings separate: notes are leaves, and a
            # preamble with children must not have body text of its own.
            for i in titles:
                put('heading', root, i, i + 1, 'structural_heading')
            body = titles[-1] + 1 if titles else a
            if listing:
                put('note', root, body, b, 'contents_list')
                st['toc'] += 1
            else:
                put('preamble', root, body, b, 'opening')
                st['preamble'] += 1
            continue
        else:
            lab = sections.get(a)
            path = member + '#' + (lab[0] if lab else 'body:%d' % (count + 1))
            parent = _provision(T, root, th, A, pos(a), pos(b), lab, work, unit, path, pk,
                                dict(ext, split_from=member, split_basis='marked_sections'))
            if a in captions:
                r = trim(A, pos(a) + captions[a], pos(a + 1))
                T.add('heading', parent, th, *r, ext=dict(ext, role='title'), ord_source='file_order')
            count += 1
        for i in titles:
            put('heading', parent, i, i + 1, 'title')
    if closing < end:
        put('note', root, closing, end, 'execution')
    if role == 'whole':
        st['whole'] += 1
    if not count and role == 'provision' and heads:
        st['heading_files'] += 1
    st['splits'] += max(0, count - 1)
    return True
