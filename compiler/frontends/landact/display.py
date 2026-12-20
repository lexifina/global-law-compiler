"""Line-attested boundaries beside otherwise marked articles; offsets in source bytes."""
import re


_SECTION = re.compile(r'## Section ([1-9]\d*)\.(?:\s.*)?')
_ARTICLE = re.compile(r'ARTICLE +([IVXLCDM]+)')


def sections(lines, first):
    """Printed ARTICLE over a consecutive series of marked Sections is a division."""
    marks = []
    for i in range(first, len(lines)):
        if lines[i].startswith('##'):
            m = _SECTION.fullmatch(lines[i].strip())
            if not m or m[1] != str(len(marks) + 1):
                return
            marks.append(i)
    if len(marks) < 3:
        return
    out, ctx, seen = [], [], set()
    for no, i in enumerate(marks, 1):
        start = i
        for j in range(i-1, max(first-1, i-11), -1):
            t = lines[j].strip()
            m = _ARTICLE.fullmatch(t)
            if m:
                if m[1] in seen:
                    return
                seen.add(m[1])
                ctx = ['chap:' + m[1].lower()]
                start = j
                break
            if t and (not t.isupper() or len(t) > 170):
                break
        if out:
            out[-1]['b'] = start
        elif start > first and any(t.strip() for t in lines[first:start]):
            out.append(dict(path=['pre'], context=[], label_raw=None, a=first, b=start))
        out.append(dict(path=['sec:' + str(no)], context=ctx, a=i, b=len(lines),
                        display_head=start < i, label_raw='Section ' + str(no)))
    return out if seen else None


_NUMBERED = re.compile(
    r'(?:(?:Rozdział|Dział|Hoofdstuk|Afdeling|Paragraaf|Cap[ií]tulo|Se[cç][aã]o|Secci[oó]n|'
    r'CAPO|TITOLO|BAB)\s+(?:[IVXLCDM]+|[0-9]+(?:\.\d+)*[a-z]?)|'
    r'Bagian\s+Ke(?:satu|dua|tiga|empat|lima|enam|tujuh|delapan|sembilan|sepuluh))'
    r'[.º°:]?(?:\s+[-–—]?)?\s*(.*)', re.I)


def _title(t):
    return 2 < len(t) <= 140 and t[0].isupper() and t[-1] not in '.;,:!?"”' and not t[0].isdigit()


def _division(t):
    m = _NUMBERED.fullmatch(t)
    return m and (not m[1] or _title(m[1]))


def _rows(A, s, e):
    for line in A[s:e].split(b'\n'):
        t = line.strip(b' \t')
        if t:
            i = s + line.index(t)
            yield i, i + len(t), t.decode('utf-8', 'replace').strip()
        s += len(line) + 1


def groups(A, s, e):
    start, end = s, s
    for i, j, t in _rows(A, s, e):
        if i > s and _division(t):
            yield start, end
            start = i
        end = j
    yield start, e


def tail(A, r, following):
    """A supported title suffix immediately before a marked provision, not wrapped prose."""
    dutch = following.startswith('Artikel ')
    deep = following.startswith('###### ARTICULO ') or following.startswith('###### ARTÍCULO ')
    if not (dutch or deep or following.startswith('## ')):
        return None
    s, e = r
    rows = list(_rows(A, max(s, e-1400), e))
    limit = 7 if following.startswith('## §') else 5
    for n in range(max(0, len(rows)-limit), len(rows)):
        i, _, t = rows[n]
        if not n and i > s:
            continue
        prev = rows[n-1][2] if n else ''
        blank = n and A[rows[n-1][1]:i].count(b'\n') >= 2
        parts = [x for _, _, x in rows[n+1:]]
        if deep and not parts and re.fullmatch(
                r'#{2,5} CAP[IÍ]TULO (?:PRIMER[OA]?|SEGUND[OA]|TERCER[OA]?|CUART[OA]|QUINT[OA]|'
                r'SEXT[OA]|S[ÉE]PTIM[OA]|OCTAV[OA]|NOVEN[OA]|D[ÉE]CIM[OA])\. [A-ZÁÉÍÓÚÑ].{2,160}', t):
            return i, e
        if dutch and len(parts) <= 1 and t.startswith(('Hoofdstuk ', 'Paragraaf ', 'Afdeling ')):
            m = _NUMBERED.fullmatch(t)
            if (m and (bool(m[1]) != bool(parts)) and _title(m[1] or parts[0]) and
                    (not prev or blank or prev.endswith('.'))):
                return i, e
        if dutch or deep:
            continue
        if following.startswith('## §'):
            if (not parts and prev.endswith('.') and re.fullmatch(
                    r'(?:Rozdział|Dział) (?:[IVXLCDM]+|\d+)\. [A-ZĄĆĘŁŃÓŚŹŻ][^§.;:]{4,136}\.', t)):
                return i, e
            m = re.fullmatch(r'(?:Rozdział|Dział)\s+([IVXLCDM]+|\d+)\.?', t, re.I)
            if m and parts:
                title = parts[1:] if parts[0].rstrip('.') == m[1] else parts
                if (title and re.match(r'(?:[1-9]\d?\. +|[:\-\u2013\u2014] *)?[A-ZĄĆĘŁŃÓŚŹŻ]', title[0])   # ': Ustalenia ...' (FX2)
                        and len(' '.join(title)) <= 400 and
                        not any(re.search(r'§|\S {10,}\S', re.sub(r'^[IVXLCDM]+\. +', '', x)) for x in title)):
                    return i, e
            if n >= 2 and not parts and re.fullmatch(r'\d{1,2}\. [^.;:]{4,66}', t) and t.split()[1][0].isupper():
                nums = [int(z[1]) for x in rows[max(0,n-6):n] if (z := re.match(r'(\d{1,3})\. ', x[2]))]
                if len(nums) >= 2 and nums[-2]+1 == nums[-1] and int(t.split('.')[0]) < nums[-2]:
                    return i, e
        if prev and not prev.endswith(('.', '!', ':', ';', '”', ')')) and not blank:
            continue
        if _division(t) and all(_title(x) or _division(x) for x in parts):
            return i, e
        if not _title(t) or not prev.endswith('.'):
            continue
        if (not parts and following.startswith('## Artículo ') and t.isupper()
                and 2 <= len(t.split()) <= 14):
            return i, e
        if (blank and re.match(r'## \d+\.?\s*§', following) and
                (not parts or (t.endswith(' és') and len(parts) == 1 and _title(parts[0])))):
            return i, e


def contents(A, s, e):
    """Local Japanese contents runs followed by the displayed operative chapter."""
    if '目'.encode() not in A[s:e] or '次'.encode() not in A[s:e]:
        return
    rows = list(_rows(A, s, e))
    div = re.compile(r'第[0-9０-９一二三四五六七八九十百]+[編章節款目]\s*\S+')
    for n, (a, b, t) in enumerate(rows[:-2]):
        if ''.join(t.split()) != '目次':
            continue
        j = len(rows)
        while j > n+1 and div.match(rows[j-1][2]) and '条' not in rows[j-1][2]:
            j -= 1
        if j < len(rows) and any(div.match(x) and '条' in x for _, _, x in rows[n+1:j]):
            return (a, rows[j-1][1]), [(i, k) for i, k, _ in rows[j:]]
        # The chapter may already have been detached by the Japanese
        # reading and lie outside this preamble. Require an exact replay
        # of the first entry and no intervening prose. Never claim the
        # replay itself (it belongs to the following division).
        entries = [x for _, _, x in rows[n+1:-1]]
        if (j == len(rows) and ''.join(rows[-1][2].split()) == '附則'
                and entries and all(div.fullmatch(x) for x in entries)
                and any('第' in x[1:] and '条' in x for x in entries)):
            following = next(_rows(A, e, min(e + 1024, len(A))), None)
            if following and following[2] == entries[0]:
                return (a, e), []


def folio(A, s, e):
    m = re.search(rb'(?i)Cukup\s+Jelas\.?\s*\n\s*\n\s*([0-9]{1,4})$', A[s:e])
    if m:
        return s + m.start(1), e


def interleave(A, s, e):
    """Synchronized right column with a right-only numbered continuation."""
    if b' ' * 12 not in A[s:e]:
        return
    p, pairs = s, []
    for raw in A[s:e].split(b'\n'):
        line = raw.decode()
        side = re.match(r' {32,}(?=\d{1,3}\)\s+)', line)
        if side:
            matches = [i for i, x in pairs[-10:] if abs(x - side.end()) < 10]
            if len(matches) >= 2:
                return matches[0]
        m = re.search(r'\S {12,}(?=\S)', line)
        if m:
            pairs.append((p, m.end()))
        p += len(raw)+1


def mixed_start(A, s, e, *, ignore=()):
    """In a known parallel issue, stop at facing prose or an independent right-hand marker."""
    first = facing_chapter = None
    for i, _, t in _rows(A, s, e):
        if i in ignore:
            continue
        # A chapter in one column facing the continuation of a list in
        # the other. The caption and the point share a single physical row;
        # assigning that row as a whole to either context would be wrong.
        if facing_chapter is not None and re.match(
                r"[A-ZĄĆĘŁŃÓŚŹŻ][^§;.]{6,68}?\S {12,}\d{1,3}\)\s+\S", t):
            return first if first is not None else facing_chapter
        facing_chapter = (i if re.fullmatch(r"(?:Rozdział|Dział) (?:[IVXLCDM]+|[1-9]\d?)\.?", t, re.I)
                          else None)
        if re.fullmatch(r'Załącznik [Nn]r\.? +[0-9]+', t) and i >= 20 and A[i-20:i] == b' '*20:
            return None  # its own facing table stays in the separately delimited appendix
        for gap in re.finditer(r'\S {5,}(?=\S)', t):
            left, right = t[:gap.start()+1], t[gap.end():]
            if gap.end() >= 28 and re.match(r'(?:§\s*\d+|Przewodnicząc[ya] Rady\b)', right):
                return first if first is not None else i
            if min(len(left), len(right)) >= 14 and min(len(left.split()), len(right.split())) >= 2:
                if first is not None:
                    return first
                first = i
                break
    return _alternating(A, s, e, ignore)


def _alternating(A, s, e, ignore):
    """Two parallel columns emitted as L R L R rather than LR LR.

    Already restricted to material with interleaving established elsewhere.
    Retain the left start, then preserve the uncertain stream in source order.
    """
    if b' ' * 54 not in A[s:e]:
        return
    last = []
    for i, _, t in _rows(A, s, e):
        if i in ignore or len(t) < 14 or len(t.split()) < 2:
            last.clear()
            continue
        x = i - max(s, A.rfind(b'\n', s, i) + 1)
        if A[i-x:i].strip(b' '):
            last.clear()
            continue
        last = last[-3:] + [(i, x, x + len(t))]
        if len(last) == 4:
            (_, l, end), (cut, r, _), (_, m, middle), (_, n, _) = last
            if (max(l, m) <= 8 and min(r, n) >= 54 and abs(r - n) <= 4
                    and max(end, middle) + 5 <= min(r, n)):
                return cut


_CHAPTER = re.compile(r'(?:Hoofdstuk|HOOFDSTUK) ([IVXLCDM]+|[0-9]+)[.:]? [A-Z][^.;]{0,180}[^.;:,]')
_SUBTITLE = re.compile(r'(?:(?:Paragraaf|Stap|§) )?[0-9]+(?:\.[0-9]+)*\.? [A-Z].{0,150}[^.;:,]')


_CVDR_SECTION = re.compile(r'## Section (\d+(?:\.\d+)*):?')
_DOTTED = re.compile(r'HOOFDSTUK ([IVXLCDM]+|[0-9]+)\.? (?:[A-Z][A-Z /(),-]{1,180}|[A-Z][a-z]{2,36})\.')


def section_list(lines):
    """An unlabelled index must account for every marked Section, in order."""
    marked = [(i, m[1]) for i, line in enumerate(lines) if (m := _CVDR_SECTION.fullmatch(line.strip()))]
    if len(marked) < 4:
        return
    for i, number in marked:
        if i+2 >= len(lines) or lines[i+1].strip():
            return
        body = re.fullmatch(r'Artikel (\d+(?:\.\d+)*)\.? .+', lines[i+2])
        if not body or body[1] != number:
            return
    end = marked[0][0] - 2
    if end < 1 or not re.fullmatch(r'HOOFDSTUK 1: [A-Z].{1,175}', lines[end]):
        return
    start = next((i for i in range(end-1, max(-1, end-2000), -1) if lines[i] == lines[end]), None)
    if start is None or lines[end+1].strip():
        return
    articles, chapters = [], 0
    for line in lines[start:end]:
        if not line.strip():
            continue
        if m := re.fullmatch(r'HOOFDSTUK (\d+): [A-Z][^.;“”]{1,175}', line):
            chapters += 1
            if m[1] != str(chapters):
                return
        elif m := re.fullmatch(r'Artikel (\d+(?:\.\d+)*)\.? [^.;“”]{1,175}', line):
            articles.append(m[1])
        else:
            return
    if chapters >= 2 and articles == [s for _, s in marked] and len(set(articles)) == len(articles):
        # Include the next heading until chapter() promotes it to a heading gap.
        return start, end+1, marked[0][0]+2


_GUIDE = re.compile('Para facilidade de consulta, o regulamento foi dividido em ([IVX]+) capítulos e I anexo:')
_DISPLAY = re.compile(r'(?:CAPÍTULO|SECÇÃO|ANEXO) [IVX]+|Artigo [1-9]\d*\.º')


def article_list(lines, offset):
    """Check every caption before masking the listed annex in the classifier.

    A short Anexo line otherwise opens an annex enclosing the entire body.
    """
    intro = next((i for i in range(offset, len(lines)) if _GUIDE.fullmatch(lines[i])), None)
    if intro is None:
        return
    start = intro + 2
    expected, chapters, articles = [], [], 0
    for i in range(start, len(lines)):
        line = lines[i]
        if line == 'CAPÍTULO I':
            break
        if not line.strip():
            continue
        label, _, caption = line.partition(' - ')
        if not 2 <= len(caption) <= 220 or not _DISPLAY.fullmatch(label if label.startswith('Artigo ') else label.upper()):
            return
        if label.startswith('Capítulo '):
            chapters.append(label.split()[1])
        if label.startswith('Artigo '):
            articles += 1
            if label != f'Artigo {articles}.º':
                return
        expected.append((label.upper(), caption.upper()))
    else:
        return
    if (articles < 4 or len(chapters) < 2 or chapters != _ROMANS[1:len(chapters)+1]
            or chapters[-1] != _GUIDE.fullmatch(lines[intro])[1] or expected[0][0] != 'CAPÍTULO I'
            or expected[-1][0] != 'ANEXO I' or lines[intro+1].strip()):
        return
    actual, first = [], None
    for j in range(i, len(lines)):
        if _DISPLAY.fullmatch(lines[j]):
            if j+2 >= len(lines) or lines[j+1].strip():
                return
            if lines[j] == 'Artigo 1.º':
                first = j
            actual.append((lines[j].upper(), lines[j+2].upper()))
    if first is not None and actual == expected:
        return start, i, first


_GENERAL = re.compile(r'Algemene toelichting (Verordening [^.;:]{10,165})', re.I)
_DETAIL = re.compile(r'Artikelsgewijze toelichting (Verordening [^.;:]{10,165})', re.I)
_NOTE_ART = re.compile(r'Artikel (\d{1,4})(?: en (\d{1,4}))?\.? [A-Z].{0,174}[^.;:]')


def titled_notes(lines, chunks):
    """A signed CVDR ordinance followed by two titled explanatory sections.

    The last publisher Section may repeat as context on every note. Trust
    the printed explanation sequence instead, including a joint commentary
    on consecutive articles; dotted references inside it are not articles.
    """
    general = [i for i, t in enumerate(lines) if _GENERAL.fullmatch(t)]
    if len(general) != 1:
        return chunks
    x, = general
    last = next((k for k, c in enumerate(chunks) if c['a'] < x < c['b']), None)
    if last is None:
        return chunks
    c = chunks[last]
    labels = [m[1] for t in lines if (m := _CVDR_SECTION.fullmatch(t))]
    n = len(labels)
    if (n < 4 or labels != [str(i) for i in range(1, n+1)] or c['path'] != [f'art:{n}']
            or c['context'][-1:] != [f'sect-group:{n}']):
        return chunks
    signs = [i for i in range(max(c['a']+1, x-18), x)
             if lines[i].startswith('Aldus besloten in de openbare vergadering van de raad')]
    if len(signs) != 1:
        return chunks
    sign, = signs
    offices = [s for s in lines[sign+1:x] if s.strip()]
    if (len(offices) > 4 or [s for s in offices if s in ('De voorzitter,', 'De griffier,')]
            != ['De griffier,', 'De voorzitter,']):
        return chunks
    details = [i for i in range(x+2, c['b']) if _DETAIL.fullmatch(lines[i])]
    if len(details) != 1:
        return chunks
    y, = details

    def isolated(i):
        return not lines[i-1].strip() and i+1 < len(lines) and not lines[i+1].strip()

    general_name = _GENERAL.fullmatch(lines[x])[1].casefold()
    detail_name = _DETAIL.fullmatch(lines[y])[1].casefold()
    if (general_name != detail_name
            and re.sub(r' (?:19|20)\d\d$', '', general_name) != detail_name):
        return chunks
    if (not all(map(isolated, (sign, x, y)))
            or not any(t.strip() for t in lines[x+1:y])):
        return chunks
    from ..common.boundaries import _quotes
    q = []
    for t in lines[c['a']:sign]:
        _quotes(q, t)
    if q:
        return chunks
    for t in lines[x+1:y]:
        _quotes(q, t)
    if q:
        return chunks
    result = chunks[:last] + [dict(c, b=sign),
                              dict(a=sign, b=x, path=['cont'], context=[], label_raw=None),
                              dict(a=x+1, b=y, path=['text'], context=[], label_raw=None,
                                   expl=True, expl_head=x),
                              dict(a=y, b=y+1, path=['title'], context=[], label_raw=None)]
    chapter = number = 0
    pending = False
    for i in range(y+1, len(lines)):
        t = lines[i]
        if not t.strip():
            continue
        if t.casefold().startswith(('##', 'bijlage', 'aldus ', 'intitulé', 'artikelsgewijze toelichting')):
            return chunks
        if m := _CHAPTER.fullmatch(t):
            if (q or not isolated(i) or pending or not t.isupper() or not m[1].isdecimal() or len(m[1]) > 4
                    or int(m[1]) <= chapter or (not chapter and m[1] != '1')):
                return chunks
            if chapter:
                result[-1]['b'] = i
            chapter = int(m[1])
            pending = True
        elif m := _NOTE_ART.fullmatch(t):
            if (q or not isolated(i) or not chapter or int(m[1]) != number+1
                    or (m[2] and int(m[2]) != number+2)):
                return chunks
            if not pending:
                result[-1]['b'] = i
            number = int(m[2] or m[1])
            result.append(dict(a=i, b=len(lines), path=['art:' + m[1]], label_raw=None,
                               expl=True, context=[f'chap:{chapter}'], display_head=True))
            pending = False
        elif (pending or not chapter or t.upper().startswith('HOOFDSTUK ')
              or re.match(r'Artikel (?!\d+\.\d)', t, re.I)):
            return chunks
        # Two typewriter apostrophes can delimit a single term. In quoted
        # alternatives the second term may lack a terminator before a new
        # sentence with more paired terms. Never relax a block opener.
        check = t.replace("''", '"')
        if not q:
            check = re.sub(r'(?<=\w)( ‘[^‘’]+’ of ‘[^‘’]+)\. (?=‘[^‘’]+’)', r'\1’. ', check)
        _quotes(q, check)
    if q or pending or not 3 <= number <= n:
        return chunks
    return result


def chapter(lines, prev, cur, inherited):
    """One chapter caption and at most one subcaption directly above the Section."""
    end = prev['b']
    if not _CVDR_SECTION.fullmatch(' '.join(lines[end:cur['a']]).strip()):
        return inherited
    tail = [(i, lines[i].strip()) for i in range(max(prev['a']+1, end-6), end) if lines[i].strip()]
    if tail and _SUBTITLE.fullmatch(tail[-1][1]):
        tail.pop()
    if tail and (m := _CHAPTER.fullmatch(tail[-1][1]) or _DOTTED.fullmatch(tail[-1][1])):
        from ..common.boundaries import _quotes
        quotes = []
        for i in range(prev['a'], tail[-1][0]):
            _quotes(quotes, lines[i])
        if quotes:
            return inherited
        prev['b'] = tail[-1][0]
        cur['display_head'] = True
        return 'chap:' + m[1].lower()
    if not any(re.match(r'(?:Hoofdstuk|HOOFDSTUK) [0-9IVX]', t) for _, t in tail):
        return inherited


_ATTACH = {
    'br': re.compile(r'(ANEXO (ÚNICO|[IVXLCDM]+|\d+(?:-[A-Z])?))(?: (?:[-–—] )?(?!DA |DE |DO )[A-ZÁÀÃÉÍÓÚÇ][^;]{2,170})?'),
    'nl': re.compile(r'(Bijlage ([IVXLCDM]+|\d+))\.?(?: (?:[-–—] )?[A-Z][^;]{2,170})?'),
}


def attachments(lines, chunks, country):
    """Unmarked, detached schedule blocks outside the quotation stack."""
    from ..common.boundaries import _quotes
    from ..common import nl_annex
    rx = _ATTACH[country]
    out = []
    for c in chunks:
        out.append(c)
        step = c['path'][0]
        if country == 'br' and step.startswith('ann:') and c['a'] < c['b']:
            m = re.fullmatch(r'## (ANEXO (\d+-[A-Z]))', lines[c['a']].strip())
            if m:
                c.update(path=['ann:' + m[2].lower()], label_raw=m[1])
        if not step.startswith('art:'):
            continue
        end = c['b']
        q = []
        cover = None
        for i in range(c["a"], end):
            t = lines[i].strip()
            if not t:
                continue
            if not q and i > c["a"] + 1 and not lines[i-1].strip():
                m = rx.fullmatch(t)
                if country == "nl" and not m:
                    caption = nl_annex.caption(t, loose=True)
                    if caption and caption["num"]:
                        m = re.match(r"((?:BIJLAGE|Bijlage) ([IVXLC]+|[0-9]+))", t)
                if m:
                    a = cover if cover is not None else i
                    out[-1]["b"] = a
                    out.append(dict(path=["ann:" + m[2].lower()], context=[], a=a, b=end, label_raw=m[1]))
                cover = i if country == "nl" and t in ("Bijlage", "BIJLAGE") else None
            else:
                cover = None
            _quotes(q, t)
    return out


_CARRY = re.compile(r'pasal (\d+)(?:\.{3})? (?:SK No *[0-9l]+ *A )?PRES *IDEN '
                    r'(?:REPUBLIK INDONESIA|REPIJBLIK INOONESIA) - *\d+ *-', re.I)


def page_carry(text, following, unit):
    if unit.split(':')[-1].split('-')[0] != 'id':
        return False
    m = _CARRY.fullmatch(' '.join(text.split()))
    return bool(m and re.fullmatch('Pasal ' + m[1], ' '.join(following.split()), re.I))


_ROMANS = [tens + unit for tens in ('', 'X', 'XX', 'XXX')
           for unit in ('', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX')]
_PLAIN_SECTION = re.compile(r'Section ([1-9]\d{0,3})\.(?: \[([1-9]\d{0,3})\.\])?(?=\s|$)')


def charter(lines, chunks, country):
    """Two numbering conventions; demand a complete nested series before changing levels."""
    if country not in ('ph', 'us'):
        return
    pre = chunks[:1] if chunks and chunks[0]['path'] == ['pre'] else []
    articles = []
    for c in chunks[len(pre):]:
        i = c['a']
        # Continuation of a cross-reference in the prose, not a new ARTICLE.
        if (country == 'us' and articles and i and i < c['b'] and lines[i-1].rstrip().endswith(' by')
                and re.match(r'Article \d+ Section \d+\b', lines[i].strip())):
            articles[-1] = dict(articles[-1], b=c['b'])
        else:
            articles.append(c)
    if any(not c['path'][0].startswith('art:') or c['context'] for c in articles):
        return
    starts = [i for i,c in enumerate(articles) if c['path'] == ['art:i']]
    if starts not in ([0], [0, len(articles)//2]):
        return
    toc, body = articles[:starts[-1]], articles[starts[-1]:]
    if not 2 <= len(body) < len(_ROMANS):
        return
    out = []
    if toc:
        if not pre or [c['path'] for c in toc] != [c['path'] for c in body]:
            return
        h = next((n for n in range(pre[0]['a'], toc[0]['a']) if lines[n].strip() == 'CONTENTS'), None)
        if h is None or any(_PLAIN_SECTION.match(x.strip()) for x in lines[h:body[0]['a']]):
            return
        if h > pre[0]['a']:
            out.append(dict(pre[0], b=h))
        out.append(dict(path=['contents'], context=[], a=h, b=body[0]['a'], label_raw=None))
    elif pre:
        out.extend(pre)
    count = 0
    if country == 'ph' and pre and not toc:
        lead = [n for n in range(pre[0]['a'], pre[0]['b']) if _PLAIN_SECTION.match(lines[n].strip())]
        if len(lead) != 1 or not lines[lead[0]].strip().startswith('Section 1.'):
            return
        out.pop()
        if lead[0] > pre[0]['a']:
            out.append(dict(pre[0], b=lead[0]))
        out.append(dict(a=lead[0], b=pre[0]['b'], path=['sec:1'], context=[], label_raw='Section 1.'))
        count = 1
    for number, c in enumerate(body, 1):
        roman = _ROMANS[number]
        if not re.fullmatch(r'ARTICLE ' + roman + r'(?:\. [—–-] .{1,140})?', lines[c['a']].strip()):
            return
        marks = [(i, m) for i in range(c['a']+1, c['b']) if (m := _PLAIN_SECTION.match(lines[i].strip()))]
        if not marks or marks[0][0] > c['a'] + 5:
            return
        titles = [x.strip() for x in lines[c['a']+1:marks[0][0]] if x.strip()]
        if len(titles) > 2 or not all(_title(x) for x in titles):
            return
        for j, (i, m) in enumerate(marks):
            count += 1
            if int(m[2] or m[1]) != (count if country == 'ph' else number*100 + j + 1):
                return
            stop = marks[j+1][0] if j+1 < len(marks) else c['b']
            out.append(dict(a=i, b=stop, path=['sec:' + (m[2] or m[1])], context=['chap:' + roman.lower()],
                            label_raw=m[0], display_head=(j == 0)))
    return out if count >= 4 else None


_TERMINAL = {
    'cw': ('art:', r'(BIJLAGE ([A-Z]))'),
    'aw': ('art:', r'(BIJLAGE ([A-Z]))(?: {2,}.{3,160})?'),
    'za': ('reg:', r'## (ANNEXURE ([A-Z]))'),
    'ie': ('rule:', r'(Schedule ([1-9]\d?))'),
    'au': ('sec:', r'(Schedule ([1-9]\d?))(?:—[A-Z].{2,160})?'),
    'ca': ('sec:', r'(?:(SCHEDULE ([A-Z])) (?:(?i:to by-law) +\d+-\d+|TO OFFICIAL PLAN)|(APPENDIX ([A-Z])))'),
}


def terminal(lines, chunks, country):
    """A detached display at the end of a marked series, with publisher-specific evidence."""
    from ..common.boundaries import _quotes
    if country not in _TERMINAL or not chunks:
        return
    step, pattern = _TERMINAL[country]
    last = chunks[-1]
    if not last['path'][0].startswith(step):
        return
    start, stop = last['a'], last['b']
    q = []
    for i in range(start, stop):
        t = lines[i].strip()
        quoted = bool(q)
        _quotes(q, t)
        if quoted or i <= chunks[-1]['a'] + 1:
            continue
        prev = lines[i-1].strip()
        if prev and not (country == 'au' and re.fullmatch('—{4,}', prev)):
            continue
        m = re.fullmatch(pattern, t)
        if not m:
            continue
        label, ident = (m[1], m[2]) if m[1] else (m[3], m[4])
        following = next((s.strip() for s in lines[i+1:min(stop, i+5)] if s.strip()), '')
        if not following or not any(s.strip() for s in lines[chunks[-1]['a']+1:i]):
            continue
        if country == 'aw' and not t.isupper():
            continue
        if country == 'za' and following != label:
            continue
        if country == 'ie' and not re.fullmatch(r'ORDER [1-9]\d*[A-Z]?', following):
            continue
        if country == 'au':
            if t == label:
                if not following.isupper() or len(following) < 5:
                    continue
            elif not re.fullmatch(r'\[cl\. [0-9.()a-z]+\]', following):
                continue
        key = {'SCHEDULE': 'sch', 'APPENDIX': 'app'}.get(label.split()[0].upper(), 'ann')
        chunks[-1]['b'] = i
        chunks.append(dict(path=[key + ':' + ident.lower()], context=[], a=i, b=stop, label_raw=label))


_TITLES = ['', 'PRIMERO', 'SEGUNDO', 'TERCERO', 'CUARTO', 'QUINTO', 'SEXTO', 'SÉPTIMO', 'OCTAVO',
           'NOVENO', 'DÉCIMO']


def superheadings(lines, chunks, country):
    """Repeated outer level omitted by the splitter: require a series starting at one."""
    if country not in ('in', 'mx'):
        return
    india = country == 'in'
    series = _ROMANS if india else _TITLES
    step = 'reg:' if india else 'art:'
    hits = {}
    for n, (prev, cur) in enumerate(zip(chunks, chunks[1:]), 1):
        if not cur['path'][0].startswith(step):
            break
        if any(not ctx.startswith('chap:') or india for ctx in cur['context']):
            return
        b, a = prev['b'], cur['a']
        if b <= prev['a'] or a >= len(lines):
            continue
        t = lines[b-1].strip()
        if not t.startswith('CHAPTER ' if india else '## TÍTULO '):
            continue
        gap = ' '.join(' '.join(lines[b:a]).split())
        if india:
            m = re.fullmatch(r'CHAPTER ([IVXLCDM]+) *[–—:-] *[A-Z].{2,155}', t)
            if gap or not t.isupper() or not re.fullmatch(r'## Regulation \d+', lines[a].strip()):
                return
        else:
            m = re.fullmatch(r'## TÍTULO (\w+)\. [A-ZÁÉÍÓÚ].{2,155}', t)
            if not cur['context'] or not gap.startswith('### CAPÍTULO '):
                return
        idx = len(hits) + 1
        if not m or idx >= len(series) or m[1] != series[idx]:
            return
        hits[n] = ('chap:' if india else 'title:') + m[1].lower()
    if len(hits) < 2 or 1 not in hits:
        return
    active = None
    for n, cur in enumerate(chunks[1:], 1):
        if not cur['path'][0].startswith(step):
            break
        if n in hits:
            chunks[n-1]['b'] -= 1
            cur['display_head'] = True
            active = hits[n]
        cur['context'] = [active] + cur['context']


_VN_MARK = re.compile(r'(?:Chương|CHƯƠNG|Mục|MỤC)\s+(?:[IVXLCDM]+|[0-9]+)\b')
_VN_LEVEL = re.compile(r'(Chương|CHƯƠNG|Mục|MỤC) ([IVXL]+|[1-9][0-9]?):?(?: (.{3,220}))?')
_VN_OTHER = re.compile(r'(?:PHỤ LỤC|PHẦN|CHƯƠNG|MỤC|TIỂU MỤC|ĐIỀU|BẢNG|MẪU|NƠI NHẬN|'
                       r'CHỦ TỊCH|BỘ TRƯỞNG|KT|TM|QUYẾT ĐỊNH|LUẬT)\b')


def _vn_display(lines, i, end, inline):
    """The heading may wrap to a second uppercase line before the next level."""
    at = i+1
    if inline:
        title = inline
    elif at < end:
        title = lines[at].strip()
        at += 1
    else:
        return
    if (not title.isupper() or not 3 <= len(title) <= 220 or _VN_MARK.match(title)
            or re.match(r'(?:PHỤ LỤC|PHẦN|BẢNG|MẪU|ĐIỀU [0-9]+)\b', title)):
        return
    if at < end:
        tail = lines[at].strip()
        if (tail.isupper() and 3 <= len(tail) <= 220-len(title)
                and not _VN_OTHER.match(tail) and re.fullmatch(r'[^\W\d_][\w ,–-]+', tail)):
            at += 1
    return at


def vbpl(lines, chunks):
    """A complete numbered article series with detached Chương and Mục lines.

    Collect the proposed divisions first: a restart, gap or incomplete caption
    invalidates this reading, including any levels already seen.
    """
    from ..common.boundaries import _quotes
    if not chunks or chunks[0]['path'] != ['pre']:
        return
    chapter = section = 0
    chap = sect = None
    changes, q = [], []
    for n, (prev, cur) in enumerate(zip(chunks, chunks[1:]), 1):
        end = cur['a']
        if (end >= len(lines) or cur['context'] or cur['path'] != ['art:' + str(n)] or prev['b'] != end
                or not re.match(rf'## Điều {n}(?:\.|$)', lines[end].strip())):
            return
        starts = []
        last = None
        for i in range(prev['a'], end):
            t = lines[i].strip()
            quoted = bool(q)
            _quotes(q, t)
            m = _VN_LEVEL.fullmatch(' '.join(t.split()))
            if not m:
                if _VN_MARK.match(t):
                    return
                continue
            if quoted or q or (last is not None and i != last):
                return
            last = _vn_display(lines, i, end, m[3])
            if last is None:
                return
            if m[1] in ('Chương', 'CHƯƠNG'):
                chapter += 1
                section, sect = 0, None
                if (starts or chapter >= len(_ROMANS) or m[2] not in (str(chapter), _ROMANS[chapter])
                        or (chap and m[2].isdigit() != chap.isdigit())):
                    return
                chap = m[2].lower()
            else:
                section += 1
                if (not chapter or (starts and section > 1) or section >= len(_ROMANS)
                        or m[2] not in (str(section), _ROMANS[section])):
                    return
                sect = m[2].lower()
            starts.append(i)
        if not chapter or (starts and last != end):
            return
        ctx = ['chap:' + chap]
        if sect:
            ctx.append('sect-group:' + sect)
        changes.append((prev, cur, starts, ctx))
    if chapter < 2 or any(_VN_MARK.match(t.strip()) for t in lines[chunks[-1]['a']:chunks[-1]['b']]):
        return
    for prev, cur, starts, ctx in changes:
        cur['context'] = ctx
        if starts:
            prev['b'] = starts[0]
            cur['display_head'] = True
        if len(starts) == 2:
            cur['inner_head'] = starts[1]


_VN_ANNEX = re.compile(r'(?:PHỤ LỤC|Phụ lục)(?: ([IVXLCDM]+|[1-9][0-9]?))?[:.]?')
_VN_CITATION = re.compile(
    r'\( *(?:Ban hành )?Kèm theo (?:Quyết định|Thông tư(?: liên tịch)?|Nghị định|Nghị quyết|Luật) '
    r'số *:? *[0-9]+ */ *[\w-]+[^()]{0,350}\)', re.I)


def _vn_cited(lines, a, b):
    # A title can be on the line of the reference or stand above it. The
    # issuing instrument must be explicit, and not the end of the source.
    window = ' '.join(' '.join(lines[a+1:min(a+12, b)]).split())
    prefix = window.split('(', 1)[0]
    if prefix and (len(prefix) > 350 or not prefix.isupper()):
        return False
    m = _VN_CITATION.match(window, len(prefix))
    return bool(m and (re.search(r'\w', window[m.end():]) or
                       any(re.search(r'\w', t) for t in lines[a+12:b])))


def vbpl_enclosures(lines, chunks):
    """Separate a complete set of cited enclosures before looking for signatures."""
    from ..common.boundaries import _quotes
    if not chunks or any(c['path'][0].startswith('ann:') for c in chunks):
        return
    cur = chunks[-1]
    a, end = cur['a'], cur['b']
    if (a >= end or len(cur['path']) != 1 or not cur['path'][0].startswith('art:')
            or not re.match(r'(?:## )?Điều\s+[0-9]+[.:]', lines[a].strip())):
        return
    marks = []
    for i in range(a + 1, end):
        t = ' '.join(lines[i].split())
        if re.match(r'(?:## )?(?:Điều|ĐIỀU) [0-9]+\b', t):
            return
        if m := _VN_ANNEX.fullmatch(t):
            marks.append((i, m[1]))
        elif re.match(r'(?:## )?(?:PHỤ LỤC|Phụ lục)(?: [A-Z0-9]+\b|[:.]|$)', t):
            return
    if not marks:
        return
    nums = [num for _, num in marks]
    if nums not in ([None], _ROMANS[1:len(nums)+1], [str(i+1) for i in range(len(nums))]):
        return
    q, pos, pending = [], chunks[0]['a'], []
    for n, (i, num) in enumerate(marks):
        stop = marks[n+1][0] if n+1 < len(marks) else end
        if not _vn_cited(lines, i, stop):
            return
        for j in range(pos, i):
            _quotes(q, lines[j])
        if q:
            return
        pos = i + 1
        pending.append(dict(a=i, b=stop, path=['ann:' + (num or '1').lower()],
                            label_raw=lines[i].strip(), context=[]))
    cur['b'] = marks[0][0]
    chunks.extend(pending)


_PART = re.compile(r'Part ([1-9]\d?)([A-Z]?)')
_REVISION = re.compile(r'\(\d+ of \d{4} s\. \d+[A-Z]?\)')


def part_notes(lines, chunks):
    """Detach a consecutive series of numbered Parts with editorial citations.

    Require the marked section after each display, including the added Part
    number in a legal notice. Refuse a partial series rather than inheriting
    a stale Part after an ambiguous display.
    """
    from ..common.boundaries import _quotes
    if len(chunks) < 3 or chunks[0]['path'] != ['pre'] or chunks[1]['path'] != ['sec:1']:
        return
    changes, q = {}, []
    number = suffix = 0
    for n, (prev, cur) in enumerate(zip(chunks, chunks[1:]), 1):
        end = cur['a']
        if (cur['context'] or not cur['path'][0].startswith('sec:') or end >= len(lines)
                or not re.fullmatch(r'## Section [1-9]\d*[A-Z]?\.(?: .+)?', lines[end].strip())):
            return
        for i in range(prev['a'], end):
            t = lines[i].strip()
            quoted = bool(q)
            _quotes(q, t)
            m = _PART.fullmatch(t)
            if not m:
                continue
            if (quoted or q or i <= prev['a'] or end != i + 5 or prev['b'] != i + 4
                    or any(lines[j].strip() for j in (i-1, i+2, i+4))
                    or not re.fullmatch(r"[A-Z][a-zA-Z ,'-]{2,99}", lines[i+1].strip())):
                return
            note = lines[i+3].strip()
            if m[2]:
                suffix += 1
                if (not number or int(m[1]) != number or ord(m[2]) != 64 + suffix or
                        not re.fullmatch(rf'\({t} added L\.N\. \d+ of \d{{4}}\)', note)):
                    return
            else:
                number += 1
                suffix = 0
                if int(m[1]) != number or not _REVISION.fullmatch(note):
                    return
            changes[n] = (i, 'part:' + t[5:].lower())
    if number < 2 or 1 not in changes:
        return
    active = None
    for n, cur in enumerate(chunks[1:], 1):
        if n in changes:
            start, active = changes[n]
            chunks[n-1]['b'] = start
            cur.update(display_head=True, part_note=start+3)
        cur['context'] = [active]
