"""Corroborated displays in otherwise undivided source blocks."""
import re
import unicodedata


def series(lines, country, block):
    if country == 'bd':
        return bd_series(lines, block)
    rows = [(i, lines[i].strip()) for i in range(block['a'], block['b']) if lines[i].strip()]
    pieces = []

    def add(i, path, label, **extra):
        if not pieces and i > rows[0][0]:
            pieces.append(dict(block, path=['text' if country == 'lt' else 'pre']))
        if pieces:
            pieces[-1]['b'] = i
        pieces.append(dict(a=i, b=block['b'], path=[path], label_raw=label, context=[], **extra))

    if country == 'lt':
        for j, (i, t) in enumerate(rows):
            m = re.fullmatch(r'Annex ([1-9]\d?)', t)
            if (m and j >= 2 and rows[j-1][1] == m[1] + ' priedas'
                    and re.fullmatch(r'(?:Gamybos|Didmeninio platinimo) licencijos', rows[j-2][1])):
                add(rows[j-2][0], 'ann:' + m[1], rows[j-1][1])
    elif country == 'es':
        for j, (i, t) in enumerate(rows):
            m = re.match(r'## (Artículo único)\.(?: |$)', t, re.I)
            if m and j and re.search(r'\bdispongo:$', rows[j-1][1], re.I):
                add(i, 'art:único', m[1])
                for r in range(j+2, len(rows)-1):
                    if (rows[r][1] == 'Disposición final. Entrada en vigor'
                            and rows[r-1][1].endswith('».') and rows[r+1][1].startswith('El presente ')):
                        add(rows[r][0], 'disp_final:unica', 'Disposición final')
                        break
                break
    else:
        sh = country == 'sh'
        number = 0
        for j, (i, t) in enumerate(rows):
            if sh and number and t == 'SCHEDULE':
                add(i, 'sch:1', t)
                break
            if not sh and number and t == 'Ákvæði til bráðabirgða.':
                add(i, 'trans:1', t)
                break
            m = re.match(r'## ((\d+)\.)(?:\s|$)' if sh else r'((\d+)\. gr\.)$', t)
            if not m:
                continue
            number += 1
            if m[2] != str(number):
                return []
            path = ('sec:' if sh else 'art:') + m[2]
            if (sh and j and re.fullmatch(r"[A-Z][A-Za-z, ’'()-]{2,70}[a-zA-Z)]", rows[j-1][1])
                    and (number > 1 or rows[j-1][1] in ('Citation', 'Definitions'))):
                h = rows[j-1][0]
                add(h, path, m[1], caption=h)
            else:
                add(i, path, m[1])
        if number < 2:
            return []
    return pieces


# Bangladesh (bdlaws markdown): '### <side title>' over '<number>। ...' (Bengali or Latin digits, danda or
# full stop; an amendment footnote mark '[^N][' may lead), chapters '## <ordinal> অধ্যায়' / '## CHAPTER I',
# schedules (তফসিল / SCHEDULE) and the publisher's footnote block. Only a strictly increasing series is used.
_BD_NFC = lambda x: unicodedata.normalize('NFC', x)   # the adapter reads NFC text: 'য়' is two code points there
_BD_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
_BD_NUM = re.compile(r'(?:\[\^\d+\])*\[?\s*(([০-৯0-9]{1,3})([ক-হ]|[A-Z])?\s*(?:[।৷]|\.(?![০-৯0-9])|(?=\s)))')
_BD_SUB1 = re.compile(r'(?:\[\^\d+\])*\[?\s*\((?:১|1)\)')
_BD_OMITTED = re.compile(r'(?:\[\^\d+\])*\[?\s*\*\s*\*\s*\*\s*\]?')
_BD_ORD = {_BD_NFC(w): n for n, w in enumerate(
    'প্রথম দ্বিতীয় তৃতীয় চতুর্থ পঞ্চম ষষ্ঠ সপ্তম অষ্টম নবম দশম একাদশ দ্বাদশ ত্রয়োদশ চতুর্দশ পঞ্চদশ ষোড়শ '
    'সপ্তদশ অষ্টাদশ ঊনবিংশ বিংশ'.split(), 1)}
_BD_ORD[_BD_NFC('যষ্ঠ')] = 6                     # misprint of ষষ্ঠ (sixth) in held acts
_BD_CHAP = re.compile(_BD_NFC(r'## (?:\[\^\d+\])*(?:(\S+) অধ্যা?য়|অধ্যা?য় ?[-‐–]? ?([০-৯0-9]{1,2})|(?:CHAPTER|Chapter|PART|Part) ([IVXLC]+|\d+))\.?'))
_BD_SCHED = re.compile(_BD_NFC(r'(?:#{1,3} )?(?:\S+ )?(?:তফসিল|তফশিল|(?:THE |The )?(?:FIRST |SECOND |THIRD )?SCHEDULE|Schedule)\b'))
_BD_ROMAN = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100}


def _bd_roman(n):
    out = ''
    for v, r in ((100, 'c'), (90, 'xc'), (50, 'l'), (40, 'xl'), (10, 'x'), (9, 'ix'), (5, 'v'), (4, 'iv'), (1, 'i')):
        while n >= v:
            out, n = out + r, n - v
    return out


def _bd_chapter(t):
    m = _BD_CHAP.fullmatch(_BD_NFC(t))
    if not m:
        return None
    if m[1]:
        return _BD_ORD.get(m[1], -1)              # -1: an ordinal word misprinted in the held text: the next one
    if m[2]:
        return int(m[2].translate(_BD_DIGITS))
    w = m[3]
    if w.isdigit():
        return int(w)
    n = 0
    for k, ch in enumerate(w):
        v = _BD_ROMAN[ch]
        n += -v if k + 1 < len(w) and _BD_ROMAN[w[k + 1]] > v else v
    return n


_BD_PART = re.compile(_BD_NFC(r'(?:## (?:\[\^\d+\])*(\S+) ভাগ|### (?:\[\^\d+\])*অংশ[-‐– ]?([০-৯0-9]{1,2}))'))


def _bd_part(t):
    m = _BD_PART.fullmatch(_BD_NFC(t))
    if not m:
        return None
    w = m[1] or m[2]
    d = re.match(r'[০-৯0-9]+', w)
    return int(d[0].translate(_BD_DIGITS)) if d else _BD_ORD.get(w)


def bd_series(lines, block):
    rows = [(i, lines[i].strip()) for i in range(block['a'], block['b']) if lines[i].strip()]
    pieces, ctx, end, part, chapter = [], [], [None], [], 0
    number, sections, schedules, omitted = 0, 0, 0, 0

    def add(i, path, label, **extra):
        if not pieces and i > rows[0][0]:
            pieces.append(dict(block, path=['pre'], context=[]))
        if pieces:
            pieces[-1]['b'] = i if end[0] is None else end[0]
        end[0] = None
        pieces.append(dict(a=i, b=block['b'], path=path, label_raw=label, context=list(ctx), **extra))

    pairs = []                                    # (row, number) of every caption over a numbered line
    for jj in range(len(rows) - 1):
        m = _BD_NUM.match(rows[jj + 1][1]) if rows[jj][1].startswith('### ') else None
        if m:
            pairs.append((jj, int(m[2].translate(_BD_DIGITS))))
    j = 0
    while j < len(rows):
        i, t = rows[j]
        if t == '## Publisher footnotes' and pieces:
            ctx = []
            add(i, ['footnote'], None)
            break
        if (sections and _BD_SCHED.fullmatch(_BD_NFC(t).rstrip(' :-'))
                and not any(jj > j and kk > number for jj, kk in pairs)):   # a schedule follows the last section
            schedules += 1
            ctx = []
            add(i, ['sch:%d' % schedules], t.lstrip('# ').strip())
            j += 1
            continue
        if schedules:
            j += 1
            continue
        n = _bd_part(t)
        if n:
            part = ['part:' + _bd_roman(n)]
            ctx = list(part)
            if end[0] is None:
                end[0] = i
            j += 1
            continue
        n = _bd_chapter(t)
        if n:
            n = chapter + 1 if n == -1 else n
            chapter = n
            ctx = part + ['chap:' + _bd_roman(n)]
            if end[0] is None:
                end[0] = i
            j += 1
            continue
        if t.startswith('### ') and j + 1 < len(rows):
            m = _BD_NUM.match(rows[j + 1][1])
            if m:
                k = int(m[2].translate(_BD_DIGITS))
                suffix = m[3] or ''
                bare = not m[1].rstrip().endswith(('।', '৷', '.'))
                # a side title over a numbered line is a section of the act even where the held text misnumbers
                # it (a repeated or lower number); a bare number (no danda) only continues the series
                if (k == number + 1) if bare else (k > 0):
                    number = max(number, k)
                    sections += 1
                    add(i, ['sec:%d%s' % (k, suffix)], m[1].strip(), caption=i)
                    j += 2
                    continue
            cap_omit = _BD_OMITTED.fullmatch(t[4:].strip())         # '### [^84][***]': the omitted section's mark
            if sections and (cap_omit or _BD_OMITTED.fullmatch(rows[j + 1][1])):
                omitted += 1
                if cap_omit:                                         # the mark alone: no caption to set apart
                    add(i, ['omitted:%d' % omitted], None)
                else:
                    add(i, ['omitted:%d' % omitted], None, caption=i)
                j += 1 if cap_omit else 2
                continue
            if sections and _BD_SUB1.match(rows[j + 1][1]):      # a captioned section printed without its number
                omitted += 1
                add(i, ['unnumbered:%d' % omitted], None, caption=i)
                j += 2
                continue
        j += 1
    if sections < 2:
        return []
    return pieces


CLOSE = {
    'es': re.compile(r'(?m)^Santiago de Compostela, [^\n]{1,36} de [a-z]+ de dos mil [a-záéíóú ]{2,36}\s+'
                     r'(?:[^\n]{1,90}\n)?Presidente\b'.encode()),
    'bi': re.compile(r'(?m)^[ \t]*Fait [aà4] Bujumbura, le[^\n/]{0,12}/[^\n/]{1,10}/ *\d{4}\s+'
                     r'(?:LE MINISTRE |CABINET DU )'.encode()),
    'is': re.compile(r'(?m)^[ \t]*\S{1,60}ráðuneytinu, \d{1,2}\. \S+ \d{4}\.\s+F\. h\. r\.'.encode()),
}


def closing_start(data, span, country):
    m = CLOSE[country].search(data, *span)
    if m and data[span[0]:m.start()].strip():
        return m.start()
