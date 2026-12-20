"""Read printed designations; never infer a label from the leaf's position.

Evidence for punctuated numbers in ordinary prose is an ordered peer in
this section. Numbered rubrics also have independent typographical evidence.
The retained witness is a source prefix, not the number used for matching.
"""
import re


NUM = r'[1-9]\d{0,2}'
ROM = ('I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX '
       'XXI XXII XXIII XXIV XXV XXVI XXVII XXVIII XXIX XXX').split()
ATOM = rf'(?:{NUM}|[IVX]{{1,6}}|[a-zA-Z])'
MARK = re.compile(
    rf'^(?:\((?P<bracket>{ATOM})\)|'
    rf'(?P<value>{ATOM}(?:[ \t]*\.[ \t]*{NUM}(?![\d/])){{0,4}})'
    r'(?:(?P<stop>[ \t]*(?:[.)][ \t]*[–—-]|[.):–—-]))|(?=\s|$)))')
# E.g. 1. 2. 2020., 14. siječnja 2024., 2.123,45, 1.234/2000, 1.01.2016.
CALENDAR = re.compile(r'^\d{1,2}\s*\.\s*(?:\d{1,2}\s*\.\s*\d{4}\b|'
                      r'(?:siječ|velja|ožuj|travn|svib|lipnj|srpn|kolov|rujn|listop|studen|prosinc)\w*)', re.I)
# A dated table cell such as 20-Apr23 or 30-Oct-2024 is not a numbered item.
DAY_MONTH = re.compile(r'^\d{1,2}-(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*-?\d')
FIGURE = re.compile(r'^\d+(?:\.\d{3})+(?!\d)(?:[,/.-]\d|\s+(?:TL|reais|kn|eura)\b)', re.I)
HR_REF = re.compile(r'\b(?:čl|st|str|toč|t|broj|br|stavka|članka)\.?$', re.I)
HR_NEXT = re.compile(r'^(?:t\.|toč\.|st\.|čl\.|stavka |Kž|Kzz|Rev\b|(?:K|Kžm|Kžz|Kr|Krn|Revt|Revr|Gž|Gr|R)[ -]+\d+/\d+)', re.I)
BR_REF = re.compile(r'\b(?:N\.?[º°ª]|LEIS?|ART(?:IGO)?S?\.?|INCISO|SÚMULAS?)$', re.I)
QUOTE = re.compile('[„“”«»"]')


def quoted(us, idx, court):
    """Pair delimiters, including different inner pairs and inline quotes.

    Only completed pairs count. A fresh block onset of the same style
    supersedes a stray earlier opener. Internal pairs in the same unit
    cannot terminate a block just because they contain another mark.
    """
    pairs = {'„': '“', '“': '”', '«': '»', '"': '"'}
    stack = []
    excluded = set()
    for pos, i in enumerate(idx):
        t = us[i][2]
        for m in QUOTE.finditer(t):
            ch = m[0]
            at = m.start()
            left = not at or t[at-1].isspace() or t[at-1] in '(:«„“'
            right = m.end() == len(t) or t[m.end()].isspace() or t[m.end()] in '.,;:?!)]»”"'
            # A question opened low („) can close with a straight double
            # quote before the court resumes its sentence (seen in Croatian
            # rulings). The pairing rests on the marks alone, so every court.
            mixed = (ch == '"' and right and at and
                     t[at-1] in '?!.' and stack and stack[-1][0] == '“')
            if stack and (mixed or ch == stack[-1][0]) and (not left or right or ch in '»”'):
                _, start = stack.pop()
                if start != pos:
                    excluded.update(idx[start+1:pos+1])
            elif ch in pairs and left and (not right or not at):
                end = pairs[ch]
                if stack and not at and stack[-1][0] == end and stack[-1][1] != pos:
                    stack.pop()
                stack.append((end, pos))
    return excluded


TR_MARK = re.compile(
    rf'^(?:\((?P<bracket>{ATOM})\)|'
    rf'(?P<value>{ATOM}(?:\.{NUM}(?![\d/])){{0,3}})'
    r'(?:(?P<stop>[ \t]*(?:[.)][ \t]*[–—-]|[.):–—-]))|(?=\s|…|$)))')
BR_DOCKET = re.compile(r'^(?:\d+-\d+\.\d{4}\.|[A-Z]-[A-Z]{2,})')


def candidate(t, prev, court, sec, kind):
    m = (TR_MARK if court == 'tr-danistay' else MARK).match(t)
    if not m or CALENDAR.match(t) or FIGURE.match(t) or DAY_MONTH.match(t):
        return
    value = m['bracket'] or m['value']
    stop = (m['stop'] or '').strip()
    body = t[m.end():].lstrip()
    br, hr, tr = court == 'br-tst', court == 'hr-vsrh', court == 'tr-danistay'
    if not body or body.startswith(('/', ',', '%', 'º', 'ª', '°')):
        return
    if hr and (HR_NEXT.match(body) or (HR_REF.search(prev) and stop == '.')):
        return
    if hr and sec == 'reasoning' and t.rstrip('."”»“').endswith('?'):
        return  # questions quoted or listed inside a reason
    if br and (BR_DOCKET.match(t) or BR_REF.search(prev) and value[0].isdigit()):
        return
    if tr and sec == 'operative_part' and prev.endswith('Mahkemesi') and 'Dairesi' in body[:30]:
        return  # wrapped chamber number, not the next decision
    # In orders the label can touch either the next word or a law number
    # (1.2577 sayılı ...). Four digits cannot be a nested title number.
    if stop == '.' and body[0].isdigit() and not t[m.end()].isspace():
        if not (tr and sec == 'operative_part' and re.match(r'\d{4}\b', body)):
            return
    parts = re.split(r'\s*\.\s*', value)
    top = parts[0]
    if top.isdecimal():
        family, num = 'arabic', int(top)
    elif top in ROM:
        family, num = 'roman', ROM.index(top)+1
    else:
        if len(top) != 1 or not (stop == ')' or m['bracket'] or (br and stop.endswith(('-', '–', '—')))):
            return
        family, num = ('cap' if top.isupper() else 'letter'), ord(top.lower())-96
    # Unpunctuated numbers require a rubric; a spaced title word such
    # as V O T O is not the fifth Roman item.
    rubric = br and (kind == 'heading' or re.match(r'[A-ZÀ-Ú]{3,}\b', body))
    bare_order = hr and family == 'roman' and sec == 'operative_part'
    if tr and sec == 'operative_part' and family == 'arabic' and body.startswith('…'):
        bare_order = True  # number touches a redaction; still requires an adjacent peer
    if not (stop or m['bracket'] or bare_order or hr and len(parts) > 1) and not (rubric and (
            family == 'arabic' or re.match(r'[A-ZÀ-Ú]{3,}\b', body))):
        return
    if len(parts) > 1:
        if tr and (not stop or sec != 'facts'):
            return
        if not stop and len(parts[-1]) == 3:
            return
    if tr and (m['bracket'] or sec == 'facts' and body[0] in '….'):
        return
    if hr and m['bracket'] and sec == 'reasoning':
        return  # subsections in reproduced legislative text
    if family == 'letter' and not rubric and not (tr and kind == 'heading' or hr and sec == 'operative_part'):
        return
    return m[0], family, num, tuple(map(int, parts[1:])), bool(rubric)


def printed(us, labels, idx, court, sec):
    if sec == 'header' and court != 'br-tst':
        return {}
    found = {}
    for pos, i in enumerate(idx):
        kind = labels[i][1]
        if kind not in ('paragraph', 'heading') and not (
                sec == 'header' and court == 'br-tst' and kind == 'note'):
            continue
        t = us[i][2]
        if t and (t[0].isdigit() or t[0] in '(IVX' or t[1:2] == ')' or court == 'br-tst'):
            prev = us[idx[pos-1]][2] if pos else ''
            cand = candidate(t, prev, court, sec, kind)
            if cand:
                # The court sometimes prints no number on the first
                # disposition, then numbers the sole remittal instruction.
                if (court == 'tr-danistay' and sec == 'operative_part' and cand[0] == '2.'
                        and t[2:].lstrip().startswith('Yeniden ') and 'dosyanın' in t
                        and prev.rstrip().upper().endswith(('MASINA,', 'MESİNE,'))):
                    cand = (*cand[:-1], True)
                found[i] = cand
    if not found:
        return {}
    skip = quoted(us, idx, court)
    out, seen, parents = {}, {}, set()
    # A run can print 7., 8.1., 8.2., 9. without a separate 8.
    stems = {(family, num) for i, (_, family, num, suffix, _) in found.items()
             if i not in skip and suffix and suffix[0] == 1}
    for i, (raw, family, num, suffix, rubric) in found.items():
        if i in skip:
            continue
        if rubric or (not suffix and any((family, n) in stems for n in (num-1, num, num+1))):
            out[i] = raw
        if suffix:
            key = family, num, suffix[:-1]
            n = suffix[-1]
        else:
            key = family, None, ()
            n = num
        prev = seen.get((key, n-1))
        if prev is not None:
            out[i] = raw
            out[prev] = found[prev][0]
        seen[key, n] = i
    for i, (raw, family, num, suffix, _) in found.items():
        if i in out:
            parents.add((family, num, suffix))
        if i not in skip and suffix and (family, num, suffix[:-1]) in parents:
            out[i] = raw
            parents.add((family, num, suffix))
    return out


def numbered_kind(court, sec, kind, t, raw):
    if court == 'tr-danistay' and raw:
        if sec == 'operative_part' and t.endswith((',', ';', '.')):
            return 'paragraph'
        if sec == 'reasoning' and len(t) <= 170 and not t.endswith(('.', ';', ',')):
            body = t[len(raw):].strip()
            if body and body[0].isupper() and (body.endswith(':') or not re.search(r'[.;]', body)):
                return 'heading'
    return kind
