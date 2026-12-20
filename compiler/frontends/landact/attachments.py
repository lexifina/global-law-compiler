"""Orders and treaties whose attachments have an independent article series."""
import re

from ..common.furniture import place_date_line


def _part(a, b, step, label=None):
    return dict(a=a, b=b, path=[step], context=[], label_raw=label)


def _attached(body, step, label):
    # Use the regular context stack. The first gap contains the printed
    # cover only. Its hull includes the articles, not the parent order.
    rows = [dict(c, context=[step], parent_attachment=step) for c in body]
    rows[0].update(display_head=True, attachment=label)
    return rows


def approved(lines, chunks):
    if len(chunks) < 3 or chunks[0]['path'] != ['pre']:
        return chunks
    parent, body = chunks[0], chunks[1:]
    if any(c['context'] or c['path'] != ['art:%d' % n]
           or not lines[c['a']].startswith('## Artículo %d. ' % n) for n, c in enumerate(body, 1)):
        return chunks
    start = body[0]['a']
    items = [(i, lines[i].strip()) for i in range(parent['a'], start) if lines[i].strip()]
    if sum(t == 'DISPONGO:' for _, t in items) != 1:
        return chunks
    pos = next(j for j, (_, t) in enumerate(items) if t == 'DISPONGO:')
    tail = items[pos+1:]
    if not 12 <= len(tail) <= 16 or tail[-2][1] != 'ANEXO I' or not tail[-1][1].startswith('Bases reguladoras '):
        return chunks
    if (not tail[3][1].startswith('Aprobar las bases reguladoras,') or 'como anexo I,' not in tail[3][1]
            or not place_date_line(tail[8][1], ('es',))
            or any(re.search('[«»“”"]', t) or t.startswith('#') for _, t in tail)):
        return chunks
    pattern = [('Primero.', 'ord:primero'), ('Segundo.', 'ord:segundo'),
               ('Disposición adicional.', 'disp_adicional:unica'), ('Disposición final.', 'disp_final:unica')]
    out = [dict(parent, b=tail[0][0])]
    for i, (label, step) in enumerate(pattern):
        a, t = tail[2*i]
        if not t.startswith(label + ' ') or tail[2*i+1][0] <= a+1:
            return chunks
        out.append(dict(_part(a, tail[2*i+2][0], step, label), caption=a))
    out.append(_part(tail[8][0], tail[-2][0], 'cont'))
    return out + _attached(body, 'ann:i', tail[-2][1])


_VOLUME = re.compile(r'Vo[li][.,]\s*\d+[.,]\s*[1I!]?-\d+')
_SERIES = re.compile(r'(?:\d+\s+)?United Nations\s*-\s*Treaty Series .{0,6}Nations Un[il]?es\s*-\s*Recue[il]l\b')


def _pairs(text):
    for i, line in enumerate(text):
        if _VOLUME.fullmatch(line):
            for j in range(i+1, min(len(text), i+4)):
                if _SERIES.match(text[j]):
                    yield i, j
                if text[j]:
                    break


def _appendix(text, cover, note, step):
    # Require both complete sequences and a first numbered paragraph in
    # every article. OCR confuses I, L and 1: retain the literal reading.
    opening = r'1\)' if text[cover] == 'ANNEXE' else r'\(1\)'
    order = [('I.', 'L', '1.'), ('II.', 'I.'), ('III.', 'Ill.', 'IL.'), ('IV.',), ('V.',), ('VI.',)]
    rows = []
    for i in range(cover+1, note):
        t = text[i]
        if not t.startswith('Article '):
            continue
        if (re.match(r'Article [1I]\(\d+\)', t) or
                (t == "Article I.'" and text[i-1].endswith(' under') and text[i+1].startswith('(2) '))):
            continue  # in-line cross-reference wrapped to the next line
        m = re.match(r'(Article\s+([1ILlV]+\.?))\s+' + opening + r'\s', t)
        if not m or len(rows) >= len(order) or m[2] not in order[len(rows)]:
            return
        if rows:
            rows[-1]['b'] = i
        rows.append(_part(i, note, 'art:'+m[2].rstrip('.').lower(), m[1]))
    if len(rows) == len(order) and rows[0]['a'] == cover+1:
        return _attached(rows, step, text[cover])


def parallel(lines, chunks):
    """Bilingual Treaty Series layout: two texts, two covers, one execution."""
    text = [t.strip() for t in lines]
    if any(text.count(tag) != 1 for tag in ('ANNEXE', 'APPENDIX')):
        return chunks
    fr, en = map(text.index, ('ANNEXE', 'APPENDIX'))
    pairs = dict(_pairs(text))

    def first(a, prefix):
        return next((i for i in range(a, len(text)) if text[i].startswith(prefix)), len(text))

    def after(i):
        return next((j for j in range(i+1, len(text)) if text[j]), len(text))

    notes = []
    for cover, prefix in ((fr, 'I Les Etats suivants ont fait '), (en, 'I The following States have made ')):
        note = first(cover, prefix)
        footer = next((i for i in pairs if note < i <= note+8), None)
        if footer is None or after(pairs[footer]) >= len(text):
            return chunks
        notes.append((note, footer, after(pairs[footer])))
    (fn, fp, title), (gn, gp, seal) = notes
    if not (fr < fn < title < en < gn < seal and 'CONVENTION' in text[title]
            and text[seal].startswith('EN FOI DE QUOI,')):
        return chunks
    blank = next((i for i in range(title, en) if not text[i]), en)
    intro = after(blank)
    witness = first(seal, 'IN WITNESS WHEREOF,')
    done = first(witness, 'DONE at ')
    reservations = first(done, 'RESERVATIONS AND DECLARA-')
    if (not seal < witness < done < reservations < len(text)-1
            or not text[reservations+1].startswith('TIONS MADE UPON SIGNATURE')):
        return chunks
    one = [c for c in chunks if c['a'] < fr]
    two = [c for c in chunks if intro < c['a'] < en]
    main = one[1:] if one and one[0]['path'] == ['pre'] else one
    if (len(two) < 2 or two[0]['path'] != ['art:1'] or any(c['context'] for c in one+two)
            or any(not c['path'][0].startswith('art:') for c in two)
            or [c['path'] for c in main] != [c['path'] for c in two]
            or not text[two[0]['a']-1].endswith('have agreed as follows:')):
        return chunks
    left = _appendix(text, fr, fn, 'ann:annexe')
    right = _appendix(text, en, gn, 'ann:appendix')
    if not left or not right:
        return chunks
    one[-1] = dict(one[-1], b=fr)
    for j, c in enumerate(one):
        if c["path"] == ["art:1"] and text[c["a"]].startswith("Article premier. "):
            one[j] = dict(c, label_raw="Article premier.")
    two[-1] = dict(two[-1], b=en)
    out = (one + left + [_part(fn, fp, 'footnote'), _part(fp, title, 'cont'),
                         _part(title, intro, 'title'), _part(intro, two[0]['a'], 'pre')]
           + two + right + [_part(gn, gp, 'footnote'), _part(gp, reservations, 'cont'),
                            _part(reservations, len(text), 'parallel_columns')])
    pages = set(pairs).union(pairs.values())
    for c in out:
        if c['path'][0].startswith('art:'):
            c['pages'] = [i for i in range(c['a'], c['b']) if i in pages]
    return out


def council_rules(lines, chunks):
    """Two signed regulations printed behind a county decision's execution table.

    The second layout is decimal, not another series of ARTICOLUL displays.
    The short Art. markers are those of the parent decision only.
    """
    if not chunks or not chunks[-1]['path'][0].startswith('art:') or chunks[-1]['context']:
        return chunks
    last = chunks[-1]
    lo, end = last['a'], last['b']
    if not re.fullmatch(r'## Art\.\s*\d+\.', lines[lo].strip()):
        return chunks
    s = [line.strip() for line in lines]
    tail = range(lo+1, end)
    covers = [i for i in tail if s[i].startswith('Anexa nr.')]
    if [s[i] for i in covers] != ['Anexa nr.1', 'Anexa nr.2']:
        return chunks
    first, second = covers
    for i in covers:
        if (i+2 >= end or not re.fullmatch(r'la Hotărârea nr\.\s*\d+/\d{2}\.\d{2}\.\d{4}', s[i+1])
                or not s[i+2].startswith('a Consiliului Județean ')
                or not any(t.startswith('REGULAMENT DE ORGANIZARE ') for t in s[i+3:min(end, i+12)])):
            return chunks
    if s[first+1:first+3] != s[second+1:second+3]:
        return chunks
    seals = [i for i in tail if s[i] == 'PREȘEDINTE,']
    tables = [i for i in tail if s[i].startswith('PROCEDURI ADMINISTRATIVE OBLIGATORII,')]
    if len(seals) != 3 or len(tables) != 1:
        return chunks
    close, one, two = seals
    table, = tables
    if not (lo+1 < close < table < first < one < second < two):
        return chunks
    if not all(any(re.search('SECRETAR GENERAL AL JUDE[ȚŢ]ULUI,$', t) for t in s[i+1:i+5]) for i in seals):
        return chunks
    heads = [i for i in tail if s[i].startswith('##')]
    echoes = [i for i in tail if s[i].startswith('ARTICOLUL ')]
    if len(heads) < 2 or len(heads) != len(echoes) or not first+2 < heads[0] < heads[-1] < one:
        return chunks
    numbers = [s[i].split('.')[0] for i in range(second+3, two) if re.match(r'^\d+\.\s', s[i])]
    if numbers[:2] != ['1', '2']:
        return chunks
    body = []
    for n, (a, echo, stop) in enumerate(zip(heads, echoes, heads[1:] + [one]), 1):
        label = f'ARTICOLUL {n}'
        if (s[a] != '## ' + label or s[echo] != label or not a < echo < stop-2
                or any(s[a+1:echo]) or not any(s[echo+2:stop])):
            return chunks
        c = _part(a, stop, f'art:{n}', label)
        cap = echo+1 if s[echo+1] else echo+2
        title = s[cap]
        if cap+1 < stop and title[:1].isupper() and len(title) <= 140 and not title.endswith(('.', ';', ':')):
            c['caption'] = cap
        body.append(c)
    rows = chunks[:-1] + [dict(last, b=close), _part(close, table, 'subscription'), _part(table, first, 'notice')]
    attached = _attached(body + [_part(one, second, 'subscription')], 'ann:1', s[first])
    rows += attached + [_part(second, two, 'ann:2', s[second]), _part(two, end, 'subscription')]

    # Prove a complete print run before taking out the form footers. The
    # cover is a heading in the first gap, not part of the article below.
    pages = [i for i, t in enumerate(s) if t.startswith('F-PG ')]
    if len(pages) >= 3 and all(re.fullmatch(r'F-PG \d+\.\d+\s+' + str(n), s[i])
                               and s[i].split()[1] == s[pages[0]].split()[1] for n, i in enumerate(pages, 1)):
        other = []
        j = 0
        for i in pages:
            while j < len(rows) and rows[j]['b'] <= i:
                j += 1
            if first < i < heads[0]:
                if not any(s[i+1:heads[0]]):
                    attached[0]['cover_folio'] = i
            elif j < len(rows) and rows[j]['a'] <= i:
                c = rows[j]
                if c['path'][0].startswith('art:'):
                    c.setdefault('pages', []).append(i)
                else:
                    other.append((i, i+1))
        rows[-1]['register_pages'] = other
    return rows


def tariff_sheet(lines, chunks):
    """CVDR publication clause, subscription and detached vertical tariff tables.

    The chapter number is printed twice: in the heading and again in a
    column bounded by pipes. Require both for every chapter through EOF.
    """
    if not chunks:
        return chunks
    c = chunks[-1]
    if not c['path'][0].startswith('art:') or c.get('expl') or not re.fullmatch(
            r'Artikel [1-9]\d{0,3} Bekendmaking', lines[c['a']]):
        return chunks
    from ..common.boundaries import _quotes
    items = [(i, lines[i]) for i in range(c['a']+1, len(lines)) if lines[i].strip()]
    if len(items) < 10:
        return chunks
    body, date, *rest = [s for i, s in items[:9]]
    cover = rest.pop()
    if (not body.startswith('Deze verordening wordt bekendgemaakt door ') or not body.endswith('.')
            or not place_date_line(date, ['nl']) or ',' not in date
            or rest != ['de griffier, de voorzitter,', 'Bekendmaking:', '•',
                        'door opname in het Gemeenteblad', '•', 'via www.officielebekendmakingen.nl']
            or not re.fullmatch(r'Tarieventabel behorende bij de [A-Z][^.;:]{4,160} 20\d\d', cover)):
        return chunks
    q = []
    _quotes(q, body)
    if q:
        return chunks
    sign, title = items[1][0], items[8][0]
    out = chunks[:-1] + [dict(c, b=sign), _part(sign, title, 'subscription')]
    starts = []
    for j in range(9, len(items)):
        i, s = items[j]
        if s.startswith('Hoofdstuk '):
            if (not re.fullmatch(rf'Hoofdstuk {len(starts)+1} [A-Z][^.;:]{{1,120}}', s)
                    or lines[i-1].strip() or i+1 == len(lines) or lines[i+1].strip()):
                return chunks
            starts.append(j)
        elif s.startswith(('##', 'Artikel ', 'Bijlage', 'Tarieventabel', 'Aldus ', 'Afdeling ', 'Paragraaf ',
                           'Ondertekening', 'Toelichting', 'Nota-toelichting', 'Slotbepaling')):
            return chunks
    if len(starts) < 2 or starts[0] != 9:
        return chunks
    for k, (j, end) in enumerate(zip(starts, starts[1:] + [len(items)]), 1):
        cells = [s for _, s in items[j+1:end]]
        if (cells[:1] != ['|'] or cells.count('|') < 4
                or any('|' not in pair for pair in zip(cells, cells[1:]))
                or not any(x == z == '|' and y == str(k) for x, y, z in zip(cells, cells[1:], cells[2:]))):
            return chunks
        stop = items[end][0] if end < len(items) else len(lines)
        table = _part(items[j+1][0], stop, 'table')
        table.update(display_head=True, context=['ann:tarieven', f'chap:{k}'])
        if k == 1:
            table.update(attachment='Tarieventabel', inner_head=items[j][0])
        out.append(table)
    return out


_NL_ART = re.compile(r"(Artikel ([1-9][0-9]*)) [A-Z][^;]+")


def _restart(lines, cover, followers, stop):
    # CVDR sometimes leaves the first, long displays inside the annex and
    # assigns shorter displays to the preceding chapter. Require the complete
    # sequence from the title up to a separate next attachment. A lower-case
    # line can continue the current caption across a blank line.
    a = cover["a"]
    printed = cover["label_raw"]
    if not printed or not re.fullmatch(r"(?:Bijlage|BIJLAGE) (?:[IVXLC]+|[0-9]+)", printed):
        return
    if lines[a].strip() in ("Bijlage", "BIJLAGE"):
        a = next((i for i in range(a+1, stop) if lines[i].strip()), stop)
    if a >= stop or not lines[a].strip().startswith(printed):
        return
    parts = []
    for i in range(a+1, stop):
        t = lines[i].strip()
        if not t or (parts and t[0].islower()):
            continue
        m = _NL_ART.fullmatch(t)
        if not m or lines[i-1].strip() or m[2] != str(len(parts)+1):
            return
        if parts:
            parts[-1]["b"] = i
        parts.append(_part(i, stop, "art:" + m[2], m[1]))
    if len(parts) < 2:
        return
    starts = {c["a"]: c["path"] for c in parts}
    if any(starts.get(c["a"]) != c["path"] or c.get("display_head") or c.get("parent_attachment")
           for c in followers):
        return
    return _attached(parts, cover["path"][0], printed)


def restarted_articles(lines, chunks):
    out = []
    start = None
    for i, c in enumerate(chunks):
        if c["path"][0].startswith("ann:"):
            if start is not None:
                run = _restart(lines, chunks[start], chunks[start+1:i], c["a"])
                if run:
                    del out[-(i-start):]
                    out.extend(run)
            start = i
        elif not c["path"][0].startswith("art:"):
            start = None
        out.append(c)
    return out


_PL_PAR = re.compile(r"par:(\d+)")
_PL_ANNEX = re.compile(r"(?:\*\*)?((?:Załącznik|ZAŁĄCZNIK)(?: +(?:Nr|nr|NR)\.? *([0-9]{1,3}|[IVXLC]{1,6})[a-z]?)?)(?:\*\*)?"
                       r"(?: +(?:do|DO)\b.*)?")
_PL_DIV = re.compile(r"(?:Rozdział|ROZDZIAŁ|Dział|DZIAŁ) +(?:[0-9]{1,3}|[IVXLC]{1,6}|[A-Z]|pierwszy|PIERWSZY)\b\.?.*")
_PL_ENACT = re.compile(r"Na podstawie\b")


def _pl_caption(lines, lo, hi):
    """Last annex caption line in [lo, hi): 'Załącznik Nr 2 do uchwały ...', 'Załącznik do uchwały Nr ...' or a bare
    'Załącznik Nr 1' over a 'do uchwały' line; (line, printed label, number) or None."""
    for j in range(hi - 1, lo - 1, -1):
        t = lines[j].strip()
        m = _PL_ANNEX.fullmatch(t)
        if not m:
            continue
        if " do " in t.lower() + " " or next((x.strip() for x in lines[j + 1:hi] if x.strip()), "").lower().startswith("do "):
            return j, m[1], m[2]
    return None


def pl_restarted(lines, chunks):
    """Polish annexes printed with their own '## § N' series (a statute, rules, regulations approved by the
    resolution): the series restarts at § 1 after an annex caption 'Załącznik Nr k do uchwały ...' printed at the
    end of the paragraph before. The paragraphs are the annex's provisions (until the next chunk of another kind or
    the next restart), the caption block its head (FX16, R-LA PL triage 7f0f57d7: 5 of 30)."""
    out, step, seen, last = [], None, set(), 0
    for c in chunks:
        m = _PL_PAR.fullmatch(c["path"][0]) if len(c["path"]) == 1 else None
        plain = m is not None and not c.get("context") and not set(c) - {"path", "context", "label_raw", "a", "b"}
        prev = out[-1] if out else None
        if plain and m[1] == "1" and prev is not None and _PL_PAR.fullmatch(prev["path"][0]) and (
                cap := _pl_caption(lines, prev["a"] + 1, c["a"])):
            j, label, num = cap
            name = "ann:%s" % (num or len(seen) + 1)
            step = name if name not in seen else "ann:%d" % (len(seen) + 1)
            seen.add(step)
            out[-1] = dict(prev, b=j)
            row = dict(c, context=[step], parent_attachment=step, display_head=True, attachment=label)
            for k in range(j + 1, c["a"]):
                t = lines[k].strip()
                if _PL_DIV.fullmatch(t):
                    row["cover_head"] = k
                    break
                if _PL_ENACT.match(t):
                    row["cover_pre"] = k
                    break
            out.append(row)
            last = 1
            continue
        if step is not None and plain and int(m[1]) == last + 1:
            out.append(dict(c, context=[step], parent_attachment=step))
            last += 1
            continue
        step = None
        out.append(c)
    return out
