"""Explicit chapter, section, page and transcription boundaries in local instruments."""
import re

_MARK = re.compile(r'^#{1,6}\s+')
_ES_NUMBER = (r'(?:PRIMER[OA]?|SEGUND[OA]|TERCER[OA]?|CUART[OA]|QUINT[OA]|SEXT[OA]|S[ÉE]PTIM[OA]|'
              r'OCTAV[OA]|NOVEN[OA]|D[ÉE]CIM[OA](?:\s+\w+)?|[ÚU]NIC[OA]|[IVXL]+|\d+(?:[oº°])?)')
_ES_ART = re.compile(r'^(ART[ÍI]CULO\s+(' + _ES_NUMBER + r'(?:\s+(?:Bis|Ter|Qu[aá]ter|Quinquies|'
                     r'Sexies|Septies|Octies|Nonies|Decies)|[- ][A-Z])?)(?:[.:]|$))', re.I)
_TRANS_ITEM = re.compile(r'^((' + _ES_NUMBER + r')[.:])', re.I)
_TRANS = re.compile(r'^(?:ART[ÍI]CULOS?)?TRANSITORIOS?[.:—-]*$', re.I)
_ES_TAIL = re.compile(r'^(?:Dad[oa]s? en |Se expide (?:este|el presente) Decreto en |'
                      r'Expedid[oa] en |[Ff]irmad[oa] en |\(\s*R[ÚU]BRICA\s*\)|'
                      r'Sal[oó]n de Sesiones (?:del|de la) )', re.I)
_GAZETTE = re.compile(r'^(?:P|D)\.\s*O\.(?:\s*F\.)?\s*,?\s*\d{1,2}\s+DE\s+', re.I)
_DE_ART = re.compile(r'^((?:§\s*|Artikel\s+)(\d+[a-z]?))(?=\s|$|[.:]\s)', re.I)
_DE_REF = re.compile(r'^\s*(?:Abs(?:atz|\.)|Nr\.|Satz\b|Buchst|bis\b|und\b|i\.\s*V\.|der\b|'
                     r'des\b|wird\b|gilt\b|in(?=\s)|ist\b|[,(]\d)', re.I)
_DE_DIV = re.compile(r'^(?:(?:Abschnitt|Teil|Kapitel)\s+(?:\d+|[IVXL]+)\b|[IVXL]+\.\s+[A-ZÄÖÜ])')
_DE_TAIL = re.compile(r'^(?:Ausgefertigt\b|Bekanntmachungsvermerk\b|gez\.\s|'
                      r'[A-ZÄÖÜ][\w-]+(?: [\w-]+){0,3},\s+(?:den\s+)?\d{1,2}\.\s*(?:\d|[A-Z]))', re.I)
_FOLIO = re.compile(r'^(?:[-–]?\s*Seite\s+\d+\s+(?:von|/)\s*\d+\s*[-–]?|[IVXL]+\s+\d+|[-–]\s*\d+\s*[-–])$', re.I)


def _events(lines, start, german):
    from .adapter import _quoted_lines
    quoted = set(_quoted_lines(lines))
    trans = False
    for i in range(start, len(lines)):
        t = lines[i].strip()
        if not t:
            continue
        body = _MARK.sub('', t)
        marked = t != body
        transition = not german and _TRANS.match(''.join(body.split()))
        # A promulgating quotation may span the entire printed act.
        if i in quoted and not (marked or transition):
            continue
        if german:
            a = _DE_ART.match(body)
            if a and (marked or not _DE_REF.match(body[a.end():])):
                yield i, 'provision', ('sec:' + a[2], a[1])
            elif marked and (m := re.match(r'^(\d+)\.\s', body)):
                yield i, 'provision', ('sec:' + m[1], m[1] + '.')
            elif _FOLIO.match(body):
                yield i, 'page', None
            elif _DE_TAIL.match(body):
                yield i, 'tail', None
            elif marked or _DE_DIV.match(body):
                yield i, 'division', None
        else:
            if _GAZETTE.match(body):
                trans = True
                yield i, 'publication', None
            elif transition or (marked and body.startswith('[N.') and 'TRANSITORI' in body):
                trans = True
                yield i, 'division', None
            elif (a := _ES_ART.match(body)) or (trans and (a := _TRANS_ITEM.match(body))):
                yield i, 'provision', (('trans:' if trans else 'art:') + a[2].lower(), a[1])
            elif _ES_TAIL.match(body):
                yield i, 'tail', None
            elif marked:
                trans = False
                yield i, ('heading' if t.startswith('# ') else 'division'), None


def write(T, root, th, A, lines, off, work, unit, pk, ext, st, role):
    from .adapter import _provision, trim
    german = unit.startswith('l:de-')
    end = len(lines)
    front = 0
    if end and lines[0].strip() == '---':
        front = next((i + 1 for i in range(1, end) if lines[i].strip() == '---'), 0)
    ev = list(_events(lines, front, german))
    if not any(k in ('provision', 'division') for _, k, _ in ev):
        return False
    pages = {i for i, k, _ in ev if k == 'page'}
    cuts = [(i, k, lab) for i, k, lab in ev if i not in pages]
    if cuts[0][0] > front:
        cuts.insert(0, (front, 'preamble', None))
    member = ext['file']

    def pos(i):
        return off[i] if i < end else len(A)

    def put(k, parent, a, b, why):
        r = trim(A, pos(a), pos(b))
        if r:
            return T.add(k, parent, th, *r, ext=dict(ext, role=why),
                         ord_source='contents_list' if parent == root else 'file_order')

    if front:
        put('note', root, 0, front, 'front_matter')
    count = 0
    trans_part = 0
    for (a, kind, lab), (b, _, _) in zip(cuts, cuts[1:] + [(end, None, None)]):
        if kind == 'publication' or (
                kind == 'division' and not german and 'TRANSITORI' in ''.join(lines[a].upper().split())):
            trans_part += 1
        if kind == 'provision':
            path = member + ('#supp:%d' % trans_part if lab[0].startswith('trans:') else '') + '#' + lab[0]
            parent = _provision(T, root, th, A, pos(a), pos(b), lab, work, unit, path, pk,
                                dict(ext, split_from=member, split_basis='local_sections'))
            count += 1
            # The section-sign heading with markup was read in _provision.
            if german and not (lab[1].startswith('§') and lines[a].lstrip().startswith('#')):
                label = lab[1].encode('utf-8')
                title = trim(A, A.index(label, pos(a), pos(a + 1)) + len(label), pos(a + 1))
                if title:
                    T.add('heading', parent, th, *title, ext=dict(ext, role='title'))
        elif kind == 'publication':
            put('note', root, a, b, 'publication')
            continue
        elif kind == 'tail':
            put('note', root, a, b, 'execution')
            continue
        else:
            if kind in ('division', 'heading'):
                put('heading', root, a, a + 1, 'structural_heading')
                a += 1
            for i in sorted(x for x in pages if a <= x < b) + [b]:
                if put('preamble', root, a, i, 'opening'):
                    st['preamble'] += 1
                if i != b:
                    put('note', root, i, i + 1, 'folio')
                a = i + 1
            continue
        if parent and pages:
            for i in range(a, b):
                if i in pages:
                    put('note', parent, i, i + 1, 'folio')
    st['splits'] += max(0, count - 1)
    if role == 'whole':
        st['whole'] += 1
    return True
