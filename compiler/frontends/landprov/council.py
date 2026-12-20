"""Printed structure of municipal council decisions (one decision per file)."""
import re


_TC = {'T.C.', 'T.C'}
_OFFICE = re.compile(r'^(?:(?:Büyükşehir )?Belediye|Meclis|Komisyon) (?:[\dIVX]+\.?\s*)?Başkan|'
                     r'^(?:Y\. )?Divan K[aâ]tibi')
_TOPIC = re.compile(r'(\d+)\s*-\s+\S')
_ANNEX = re.compile(r'(EK\s+\d+)\s*[-–]')
_SUB = {'KONUNUN GÖRÜŞÜLMESİ VE OYLANMASI SONUNDA', 'Uygun Bulunan Karar:',
        'TALEP:', 'KOMİSYON RAPORU:', 'KARAR:'}


def report_title(t):
    t = t.strip('. \u200b')
    return len(t) < 100 and t[:1].isupper() and t.endswith(
        (' Komisyonu Raporu', ' Komisyon Raporu', ' Komisyonları Müşterek Raporu'))


def caption(t):
    return t.lstrip('.; \u200b') in {
        'MECLİS KARARI', 'MECLIS KARARI', 'Meclis KARARI', 'MECLİSKARARI',
        'MECLİS KARAR', 'MECLS KARARI', 'MECLİSİ KARARI', 'MECİS KARARI'}


def inside(ts):
    """Intervals of print that can recur inside a single decision or report."""
    i = 0
    while i < len(ts):
        t, end = ts[i], i + 1
        if t in _TC and end < len(ts):
            # Page continuation: office, number and folio. A report's
            # fresh masthead instead ends immediately before its caption.
            first = end
            while end < min(first + 5, len(ts)):
                line = ts[end]
                if caption(line) or line == 'K A R A R' or re.fullmatch(r'- *\d+ *-', line):
                    end += 1
                    break
                if report_title(line) or len(line) > 120 or not (
                        line.isupper() or line.startswith(('Karar No', 'Karar Tarihi'))):
                    break
                end += 1
            if end > first:
                yield i, end, 'furniture', 'running_page'
        elif caption(t) or report_title(t):
            yield i, end, 'heading', 'division'
        i = end


def _signature(ts, begin, end):
    # Back up from the office to the names, never past a completed sentence.
    for i in range(begin+1, end):
        if len(ts[i]) < 150 and _OFFICE.match(ts[i]) and not any(
                t in _TC or caption(t) or report_title(t) or len(t) > 180 or t.endswith(('verildi.', 'olunur.')) for t in ts[i:end]):
            j = i
            while j > begin+1 and len(ts[j-1]) < 150 and not caption(ts[j-1]) and (
                    ts[j-1] not in _TC and not report_title(ts[j-1])) and not ts[j-1].endswith(('.', ';', ':', '”')):
                j -= 1
            return j
    return end


def write(T, root, th, A, lines, off, work, uslug, pk_seen, ext, st, whole=False):
    from . import adapter as a
    # Index a list of non-empty lines; cuts are always on the original bytes.
    ids = [i for i, l in enumerate(lines) if l.strip()]
    ts = [' '.join(lines[i].split()) for i in ids]
    n = len(ts)
    if n < 2:
        return False
    bp = lambda i: len(A) if i >= n else off[ids[i]]
    title, top, label, prefix = None, 0, None, 'masthead'
    if caption(ts[0]) or report_title(ts[0]):
        title = 0
    elif ts[1] == 'BELEDİYE MECLİSİ KARARI' and ts[0].isupper():
        title = 1
    elif ts[0] in _TC or ts[0].startswith('T.C. '):
        title = next((i for i, t in enumerate(ts[1:20], 1)
                      if caption(t) or t in {'K A R A R', 'KARAR'}), None)
    elif (n >= 3 and re.fullmatch(r'\d{4}-\d\d-\d\d', ts[0]) and ts[1].isupper()
          and (m := _TOPIC.match(ts[1])) and ids[2] > ids[1]+1):
        title, label, prefix = 1, m[1], 'issue_date'
    if title is None and ext['file'].endswith('summary.txt'):
        # A series of separately addressed agenda items, not a date or quantity.
        items = [re.match(r'([a-z]\))\s+', t) for t in ts]
        if not (all(items) and [ord(m[1][0])-97 for m in items] == list(range(n))):
            items = [re.match(r'(\d{1,3}\.?)\w+ İlçesi,', t) for t in ts]
            if not all(items) or any(int(m[1].rstrip('.')) != int(items[0][1].rstrip('.'))+i
                                     for i, m in enumerate(items)):
                items = []
        motions = [i for i in range(1, n-1) if re.fullmatch(r'Önerge \d+', ts[i])]
        close = re.search(rb'karar verildi\.\s*(\d\d\.\d\d\.\d{4})\s*$', A)
        if not items and not motions and not close:
            return False
        end = close.start(1) if close else len(A)
        pv = a._provision(T, root, th, A, 0, end, None, work, uslug, ext['file'], pk_seen, dict(ext))
        for i, m in enumerate(items):
            T.add('paragraph', pv, th, *a.trim(A, bp(i), min(bp(i+1), end)), label_raw=m[1],
                  label_source='text', ext=dict(ext, role='agenda_item'))
        for i in motions:
            T.add('heading', pv, th, *a.trim(A, bp(i), bp(i+1)), ext=dict(ext, role='division'))
        if close:
            T.add('note', root, th, *close.span(1), ext=dict(ext, role='execution_date'))
        return True
    if title is None and ext['file'].endswith('genelge.md'):
        # Header and number on adjacent rendered lines; keep markup in situ.
        plain = [re.sub(r'<[^>]*>', '', t).strip() for t in ts[:6]]
        j = next((i+1 for i in range(1, len(plain)) if plain[i-1] == 'GENELGE' and
                  re.fullmatch(r'\(?\d{4}/\d+\)?', plain[i]) and not any(plain[:i-1])), None)
        if j and j < n:
            T.add('heading', root, th, *a.trim(A, 0, bp(j)), ext=dict(ext, role='title'))
            a._provision(T, root, th, A, bp(j), len(A), None, work, uslug, ext['file'], pk_seen, dict(ext))
            return True
    if title is None or title + 1 == n:
        return False
    begin = title + 1
    report = next((i for i in range(begin+1, n-2) if ts[i] in _TC and
                   any(report_title(t) for t in ts[i+1:i+5])), n)
    if report == n:
        report = next((i for i in range(begin+1, n-1) if report_title(ts[i])), n)
    tail = next((i for i in range(begin+1, report) if ts[i].startswith('Powered by TCPDF (')
                 or i == n-1 and ts[i] == '×'), report)
    stop = _signature(ts, begin, tail)
    def schedules(start, end):
        xs = [i for i in range(start, end) if _ANNEX.match(ts[i])]
        for i, j in zip(xs, xs[1:] + [end]):
            yield i, next((k for k in range(i+1, j) if ts[k].startswith('denilmektedir.')), j)

    annexes = list(schedules(begin+1, stop))
    finish = annexes[0][0] if annexes and annexes[-1][1] == stop and all(
        j == k for (_, j), (k, _) in zip(annexes, annexes[1:])) else stop

    def add(kind, parent, i, j, role, printed=None):
        kw = {'label_raw': printed, 'label_source': 'text'} if printed else {}
        return T.add(kind, parent, th, *a.trim(A, bp(i), bp(j)), ord_source='contents_list',
                     ext=dict(ext, role=role), **kw)

    if title > top:
        add('note', root, top, title, prefix)
    add('heading', root, title, begin, 'title', label)
    pv = a._provision(T, root, th, A, bp(begin), bp(finish), None, work, uslug, ext['file'], pk_seen,
                      dict(ext, whole_text=True) if whole else dict(ext))
    for i in range(begin, finish):
        if ts[i] in _SUB and not any(x <= i < y for x, y in annexes):
            add('heading', pv, i, i+1, 'division')

    def schedule(parent, i, j):
        c = add('annex', parent, i, j, 'attachment', _ANNEX.match(ts[i])[1])
        add('heading', c, i, i+1, 'title')
        if j > i+1:
            add('paragraph', c, i+1, j, 'annex_text')
        st['annex'] += 1

    for i, j in annexes:
        schedule(pv if i < finish else root, i, j)
    if stop < tail:
        add('signature', root, stop, tail, 'closing_formula')
    for i in range(tail, report):
        add('note', root, i, i+1, 'page_number' if re.fullmatch(r'\d+ / \d+', ts[i]) else 'footer')
    if report < n:
        c = add('carried', root, report, n, 'attached_document')
        h = next(i for i in range(report, n) if report_title(ts[i]))
        if report < h:
            add('note', c, report, h, 'masthead')
        add('heading', c, h, h+1, 'title')
        sig = _signature(ts, h+1, n)
        if h+1 < sig:
            rc = add('paragraph', c, h+1, sig, 'report_text')
            for i, j in schedules(h+1, sig):
                schedule(rc, i, j)
        if sig < n:
            add('signature', c, sig, n, 'closing_formula')
    return True
