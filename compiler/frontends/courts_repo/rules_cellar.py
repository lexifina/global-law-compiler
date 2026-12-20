"""EU judgments in the Cellar holding. Never use the parallel PDF deposit as input.

The manifestation is the source. Coordinates in the tree are UTF-8 byte offsets in
its registered text; page boundaries do not require rewriting that text.
"""
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re
import sys

from courts2 import common
from courts2.common import K

PIN = '653eadd9175e108061160d95869e9f27ffb73a4a327d3f21017bd5636f5a45a3'
HOLDING = 'intl/corpora/cjeu-judgments-cellar'
COURTS = {'CJ': 'cjeu-cellar-cj', 'TJ': 'cjeu-cellar-gc', 'FJ': 'cjeu-cellar-cst'}


def prepare_row(m):
    key = m['id']
    court = COURTS.get(key[5:7])
    if not court or not re.fullmatch(r'6[0-9]{4}[CTF]J[0-9]{4}', key) or m['celex'] != key:
        raise ValueError('not a judgment CELEX')
    path = m['text_file']
    if path not in ['texts/'+key+ext for ext in ('.pdf', '.html')]:
        raise ValueError('wrong manifestation path')
    ecli = m['ecli'] if isinstance(m['ecli'], list) else [m['ecli']]
    if len(ecli) != 1 or not ecli[0].startswith('ECLI:EU:'+key[5]+':'):
        raise ValueError('uncertain ECLI')
    r = dict(decision_id=key, court_id=court, _path=path, ecli=ecli[0], adopted=m['dates']['adopted'])
    for k in ('licence_note', 'attribution', 'retrieval_url', 'official_url', 'sha256', 'language', 'institution'):
        if not m.get(k):
            raise ValueError('missing '+k)
        r[k] = m[k]
    if m.get('retrieved_utc'):
        r['retrieved_at'] = m['retrieved_utc']
    else:
        w = m.get('publication_witness') or {}
        if w.get('source_item') != r['retrieval_url'] or not all(w.get(k) for k in ('ledger', 'retrieval_basis', 'peer_file')):
            raise ValueError('no retrieval witness')
        r['publication_witness'] = w
    if m.get('status'):
        r['status'] = m['status']
    return r


def open_holding(stage):
    stage = Path(stage).absolute()
    for p in (*reversed(stage.parents), stage, stage/'texts'):
        if p.is_symlink() or (p/'SEALED.md').exists():
            raise ValueError('not an open direct holding')
    if (stage/'metadata.jsonl').is_symlink():
        raise ValueError('linked metadata')
    return stage


@lru_cache(maxsize=2)
def _bound_rows(stage, pin, stat):
    data = (stage/'metadata.jsonl').read_bytes()
    if hashlib.sha256(data).hexdigest() != pin:
        raise ValueError('different holding')
    return {m['id']: prepare_row(m) for m in map(json.loads, data.splitlines())}


def bind(r, held=Path('/data/lint')/HOLDING, pin=PIN):
    """Accept a local prepared copy or the same pinned holding on the publication machine."""
    if '_file' not in r:
        return  # synthetic fixture
    stage = open_holding(Path(r['_file']).parent.parent)
    if not (stage/'metadata.jsonl').is_file():
        stage = open_holding(held)
    stat = (stage/'metadata.jsonl').stat()
    bound = _bound_rows(stage, pin, (stat.st_ino, stat.st_mtime_ns, stat.st_size))[r['decision_id']]
    path = stage/bound['_path']
    if path.is_symlink() or any(r.get(k) != v for k, v in bound.items()):
        raise ValueError('unbound input')
    r['_file'] = str(path)  # emit checks the actual bytes against the bound hash


def record(court, r):
    bind(r)
    if r['court_id'] != court or COURTS[r['decision_id'][5:7]] != court:
        raise ValueError('wrong court')
    rec = dict(court_id=court, key=r['decision_id'], holding=HOLDING, path=r['_path'],
               media_type='application/pdf' if r['_path'].endswith('.pdf') else 'text/html',
               retrieved_from=r['retrieval_url'], authority='official_copy',
               licence=r['licence_note']+' '+r['attribution'], date=r['adopted'], decision_type='judgment',
               sha256=r['sha256'], terms_ref=dict(where='metadata.jsonl licence_note and attribution',
                                                 read='2026-12-16', sha256=PIN),
               rights=dict(hold='yes', process_internal='yes', show_explorer='unknown', release_outside='unknown'),
               ext={k: r[k] for k in ('ecli', 'official_url', 'language', 'institution', 'status') if k in r})
    if r.get('retrieved_at'):
        rec['retrieved_at'] = r['retrieved_at']
    else:
        w = r['publication_witness']
        rec.update(release='Cellar holding metadata.jsonl sha256:'+PIN, retrieval_basis=w['retrieval_basis'])
        rec['ext']['publication_witness'] = w
    return rec


def text(src, media_type):
    if media_type == 'application/pdf':
        from compiler.frontends.pdffam.extract import extract, EXTRACTOR
        x = extract(src)
        if x['textless'] or not x['text']:
            raise ValueError('page without text layer')
        return x['text'], dict(extractor=EXTRACTOR, method='text_layer', page_map=x['page_map'])
    from compiler.frontends.courts.adapter import strip_markup
    return strip_markup(src).encode(), dict(extractor='courts-strip-markup@1', method='markup_stripped')


_RUNNING = re.compile(r'^(?:JUDGMENT OF|ARRÊT DU)\s+\d', re.I)
_START = re.compile(r'^(?:Judgment|Arrêt)(?: [12])?$', re.I)
_EXTRACTS = re.compile(r'\(extracts\)|Only the paragraphs of the present judgment', re.I)
_NUMBER = re.compile(r'^(?:([1-9][0-9]{0,2})$|([1-9][0-9]{3})(?=\s|$))')
_ORDER = re.compile(r'^(?:On those grounds[, ]|Par ces motifs[, ])', re.I)
_SIGNATURE = re.compile(r'^(?:\[?Signatures?\]?|Delivered in open court|Ainsi prononcé|Le greffier|The Registrar)', re.I)
_CONTENTS = re.compile(r'^(?:(?:Table of )?contents|Table des matières)$', re.I)
_ITEM = re.compile(r'^(\d{1,3}[.)])(?:\s|$)')
_HEADING = re.compile(
    r'^(?:Legal context|EU law|European Union law|National law|The Charter|The GDPR|Costs|'
    r'The (?:dispute in the main proceedings|first question|second question|third question|fourth question|'
    r'questions referred|action|appeal|procedure before)|Consideration of the questions|'
    r'Findings of the Court|Arguments of the parties|Procedure|Background to the dispute|'
    r'Admissibility|Substance|The facts|Law|Cadre juridique|Droit de l’Union|Le droit de l’Union|'
    r'Les faits|Sur les dépens|Dépens|En droit|Sur la recevabilité|Sur le fond|Faits et procédure|'
    r'Antécédents du litige|(?:– )?Arguments des parties|(?:– )?Appréciation (?:du Tribunal|de la Cour)|'
    r'Procédure et conclusions des parties|Sur le recours|Conclusions des parties)$', re.I)


def _lines(data, pages):
    for page, s, e in pages or [[None, 0, len(data)]]:
        us = common.units(data[s:e], 'line' if pages else 'block')
        furniture = set()
        if page:
            if page > 1 and us and _RUNNING.match(us[0][2]):
                furniture.add(0)
                for i in range(1, min(5, len(us))):
                    if us[i][0] - us[i-1][1] > 1 or us[i][2].isdigit():
                        break
                    furniture.add(i)
            for i in range(max(0, len(us)-16), len(us)):
                if re.fullmatch(r'ECLI:EU:\w+:\d+:\d+', us[i][2]):
                    furniture.add(i)
                    # Even-page folios can float between a quoted recital
                    # number and its text. They still follow the outer
                    # paragraph of that number if both are on this page.
                    nums = [j for j, u in enumerate(us) if u[2] == str(page)]
                    if nums:
                        furniture.add(nums[-1])
            for i, (_, _, line) in enumerate(us):
                if line.startswith('* Language of the case:'):
                    furniture.add(i)
                if line.startswith('Only the paragraphs of the present judgment'):
                    furniture.add(i)
                    # Some notes and the folio are interleaved. Exclude
                    # the note marker even if it is also the next ordinal.
                    j = i-1
                    while j >= 0 and (j in furniture or us[j][2] in ('1', '2')):
                        furniture.add(j)
                        j -= 1
                if line in ('EN', 'FR') and i+1 in furniture:
                    furniture.add(i)
        for i, (a, b, t) in enumerate(us):
            yield s+a, s+b, t, i in furniture


def _compact(t):
    import unicodedata
    return ''.join(unicodedata.normalize('NFC', t).split())


def print_titles(xml):
    """Return title lines by physical page. No bytes here become registered text.

    In the two print templates the gutter is outside the 74-unit body margin
    (at 108 dpi). Section titles use whole lines of the body face in emphasis.
    The French setting uses separate runs for words, spaces and even raised
    apostrophes. Include displaced runs but require a whole-line match later.
    """
    import html
    fonts = {k: f.partition('WarnockPro-')[2].split('+')[0]
             for k, f in re.findall(r'<fontspec id="(\d+)" size="1[78]" family="([^"]+)"', xml)}
    titles = {}
    for page, chunk in enumerate(xml.split('<page ')[1:], 1):
        lines = {}
        prose = set()
        for y, x, key, t in re.findall(r'<text top="(\d+)" left="(\d+)" [^>]*?font="(\d+)">(.*?)</text>', chunk):
            font = fonts.get(key)
            if font not in ('Bold', 'It', 'BoldIt', 'Regular') or int(x) < 74:
                continue
            value = _compact(html.unescape(re.sub('<[^>]+>', '', t)))
            if value and font == 'Regular':
                prose.add(int(y))
            elif value:
                lines.setdefault(int(y), []).append((int(x), font, value))
        for top, runs in lines.items():
            if min(runs)[0] != 74:
                continue
            # A long case title may fill a line of its own inside a
            # citation. Follow prose pitch on both sides, including lines
            # with an italic lead and the locator in the regular face.
            # A section title has space above, even if followed at once
            # by a subdivision marker.
            if any(top-d in prose for d in range(17, 24)) and any(top+d in prose for d in range(17, 24)):
                continue
            group = sorted(r for z in range(top-5, top+6) for r in lines.get(z, ()))
            title = ''.join(v for _, _, v in group)
            titles[page, title] = top, group[0][1]
    return titles


def _typography(src):
    import subprocess
    xml = subprocess.check_output(['pdftohtml', '-i', '-xml', '-zoom', '1.5', '-fontfullname',
                                   '-stdout', '-', '-'], input=src, timeout=90, stderr=subprocess.PIPE)
    return print_titles(xml.decode())


def web_titles(src):
    from compiler.frontends.courts.adapter import strip_markup
    titles = {}
    for m in re.finditer(rb'<p class="(?:coj-)?title-grseq-\d+"[^>]*>(.*?)</p>', src, re.S):
        titles[None, _compact(strip_markup(m[1]))] = 0, 'web'
    return titles


def _aligned_titles(ls, pages, titles):
    from collections import Counter
    if not titles:
        return {}
    keys, pos = {}, 0
    for i, (a, b, t, note) in enumerate(ls):
        while pages and a >= pages[pos][2]:
            pos += 1
        if not note:
            keys[i] = (pages[pos][0] if pages else None, _compact(t))
    seen = Counter(keys.values())
    return {i: (key[0], *titles[key]) for i, key in keys.items()
            if key in titles and seen[key] == 1 and not _NUMBER.match(ls[i][2])}


def layout(data, pages, titles=None):
    ls = list(_lines(data, pages))
    titles = _aligned_titles(ls, pages, titles)
    starts = [i for i, (_, _, t, _) in enumerate(ls) if _START.match(t.strip())]
    begin = starts[0] if starts else next((i for i, (_, _, t, note) in enumerate(ls) if t == '1' and not note), 0)
    ops = [i for i, (_, _, t, _) in enumerate(ls) if _ORDER.match(t.strip())]
    op = ops[-1] if ops else len(ls)
    # Some chamber reports set even a complete title in the ordinary face.
    # Require an adjacent subordinate caption and no sentence ending.
    pairs = {i for i in range(begin+1, op-1)
             if not ls[i][3] and not ls[i+1][3]
             and re.fullmatch(r'Sur (?:le |la |les |l’).+[^,;:.?!]', ls[i][2])
             and re.fullmatch(r'(?:– )?(?:Arguments des parties|Appréciation (?:du Tribunal|de la Cour))',
                              ls[i+1][2])}
    extracts = bool(_EXTRACTS.search(data.decode()))
    us, kinds, labels = [], [], {}
    signed = index = omitted = False
    sec, prev, next_no = 'header', None, 1
    for i, (a, b, t, note) in enumerate(ls):
        clean = t.strip()
        label = None
        if i == begin:
            sec = 'reasoning'
        if i == op:
            sec = 'operative_part'
        # The GC print edition sometimes appends a page index. Its
        # hierarchy restarts at 1 and is not a second disposition.
        if signed and _CONTENTS.match(clean):
            index = True
        if note or index or (extracts and clean == '…'):
            kind = 'note'
        elif sec == 'header':
            kind = 'heading' if clean.startswith(('JUDGMENT OF', 'ARRÊT DU')) else 'note'
        elif _START.match(clean) or i == op or _HEADING.match(clean) or i in pairs or (begin < i < op and i in titles):
            kind = 'heading'
        elif i > op and (prev == 'signature' or _SIGNATURE.match(clean)):
            signed = True
            kind = 'signature'
        else:
            kind = 'paragraph'
            if i < op and (m := _NUMBER.match(clean)):
                # Four-digit gutter labels run into the first line. Short
                # labels stand alone, as do tariff cells before a unit.
                n = int(m[0])
                cell = i+1 < op and ls[i+1][2].strip() == 'p/st'
                # Year-led continuations look like wide numbers, but a
                # jump into four digits has a printed omission before it.
                jump = extracts and n > next_no and (n < 1000 or omitted)
                if not cell and (n == next_no or jump):
                    label = m[0]
                    next_no = n+1
            elif i > op and (m := _ITEM.match(clean)):
                label = m[1]
        # Number and following passage form one addressed paragraph, even
        # across an empty line. Keep page notes and headings out of it.
        # Adjacent titles are distinct, unless they are consecutive lines
        # of one print title (one line advance, identical emphasis).
        wrap = False
        if kind == prev == 'heading' and begin+1 < i < op and i in titles and i-1 in titles:
            page, y, face = titles[i]
            p, y0, prior = titles[i-1]
            wrap = page == p and face == prior and 17 <= y-y0 <= 23 and a-us[-1][1] == 1
        if wrap or (us and not label and kind == prev == 'paragraph' and sec == kinds[-1][0]
                and (a-us[-1][1] == 1 or us[-1][2].strip() == labels.get(len(us)-1))):
            start = us[-1][0]
            us[-1] = start, b, data[start:b].decode()
        else:
            if label:
                labels[len(us)] = label
            us.append((a, b, t))
            kinds.append((sec, kind))
        if not note:
            omitted = clean == '…'
        prev = kind
    return us, kinds, labels


def _page_words(src, page):
    """Consult the printed coordinates, only on pages with detached labels."""
    import html
    import subprocess
    import unicodedata
    p = str(page)
    xml = subprocess.check_output(['pdftotext', '-bbox', '-f', p, '-l', p, '-', '-'],
                                  input=src, timeout=45, stderr=subprocess.PIPE).decode()
    return [(float(x), float(y), unicodedata.normalize('NFC', html.unescape(w)))
            for x, y, w in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" [^>]*>([^<]+)</word>', xml)]


def _body(words, label, lines):
    ys = [y for x, y, w in words if x < 40 and w == label]
    if len(ys) != 1:
        raise ValueError('ambiguous gutter')
    # Gutter glyphs sit slightly below the tops of the larger body glyphs.
    # Compare prefixes: raised note marks late in a line can be out of order.
    text = ''.join(w for x, y, w in words if x >= 40 and 0 < ys[0]-y < 4)
    prefix = ''.join(text.split())[:24]
    candidates = [start for start, line in lines if prefix and line.startswith(prefix)]
    if len(candidates) != 1:
        raise ValueError('ambiguous gutter body')
    return candidates[0]


def _assign(data, us, labels, pages, src, read):
    # Here the text layer lists several numbers down the left, followed by
    # the paragraphs down the right. Never reorder the registered text.
    assigned, boxes, skip = {}, {}, -1
    for i, label in labels.items():
        if i <= skip or not label.isdigit() or us[i][2] != label:
            continue
        j = i
        while j in labels and us[j][2] == labels[j]:
            j += 1
        if j not in labels or not labels[j].isdigit():
            raise ValueError('incomplete gutter group')
        skip = j
        p, end = next((p, b) for p, a, b in pages if a <= us[i][0] < b)
        if p not in boxes:
            boxes[p] = read(src, p)
        a = us[j][0] + len(labels[j])
        b = min(end, next((us[k][0] for k in labels if k > j), end))
        lines = [(a+m.start(), ''.join(m.group().decode().split()))
                 for m in re.finditer(rb'(?m)^.+$', data[a:b])]
        starts = [_body(boxes[p], labels[k], lines) for k in range(i, j+1)]
        if starts != sorted(set(starts)) or data[a:starts[0]].strip():
            raise ValueError('gutter order')
        assigned.update(zip(starts, range(i, j+1)))
    return assigned


def build(tid, th, data, us, kinds, labels, pages, src, read=_page_words):
    assigned = _assign(data, us, labels, pages, src, read) if pages else {}
    pieces, owners, kept, types = [], [], [], []
    for i, (a, b, txt) in enumerate(us):
        cuts = [a] + sorted(m for m in assigned if a < m < b) + [b]
        for u, v in zip(cuts, cuts[1:]):
            piece = (a, b, txt)
            if len(cuts) > 2:
                t = data[u:v].rstrip()
                piece = u, u+len(t), t.decode()
            h = assigned.get(u, i)
            if h in labels and u in assigned:
                if kinds[i] != kinds[h] or kinds[i][1] != 'paragraph':
                    raise ValueError('gutter crosses section or heading')
            else:
                kept.append(piece)
                types.append(kinds[i])
            pieces.append(piece)
            owners.append(h)
    nodes, root, by_unit = common.build_nodes(tid, th, data, kept, types)
    key = {n['node_key']: n for n in nodes}
    units, physical = {}, {}
    for k, ((s, e, _), h) in enumerate(zip(pieces, owners)):
        if s not in assigned:
            units[h] = by_unit[len(units)]
        else:
            units[h]['segments'].append([th, s, e, None])
            region = key[units[h]['parent_key']]['segments'][0]
            region[2] = max(region[2], e)
        physical[k] = units[h]
    for i, label in labels.items():
        units[i].update(label_raw=label, label_source='text')
    return nodes, root, pieces, physical


def emit(out, minter, run, rec, src):
    """Same node and binding machinery as courts2; raw manifestation and text are distinct blobs."""
    from collections import Counter
    sh = K.source_key(src)
    if rec['sha256'] != sh:
        raise ValueError('held hash differs')
    data, method = text(src, rec['media_type'])
    th = K.text_key(data)
    rk, rv = common.revision(rec)
    aid = K.acquisition_key(sh, rec['holding'], rec['path'], rk, rv)
    out.setdefault('_blobs', {}).update({sh: src, th: data})

    def add(t, **row):
        out.setdefault(t, []).append(row)

    add('source', source_sha256=sh, bytes=len(src))
    fields = ('media_type', 'holding', 'path', 'licence', 'authority', 'retrieved_from', 'release',
              'retrieved_at', 'terms_ref', 'rights', 'retrieval_basis', 'ext')
    add('acquisition', acquisition_id=aid, source_sha256=sh, robots_state='not_recorded', revision_kind=rk,
        **{k: rec[k] for k in fields if k in rec})
    add('text', text_sha256=th, source_sha256=sh, acquisition=aid, offset_unit='utf8-bytes', **method)
    did = rec['court_id']+'/'+rec['key']
    work, expr = minter.work_expr(did)
    fmt = 'print_text_layer' if method.get('page_map') else 'web_page'
    recipe = method['extractor']
    rend = K.rendition_key(expr, fmt, [(th, recipe)])
    add('rendition', rendition_id=rend, work=work, expression=expr, format=fmt, components=[[th, recipe]],
        recipe=recipe, text=th, acquisition=aid)
    digests = common.spec_digests(sys.modules[__name__])
    tid = K.tree_key(work, expr, rend, digests)
    titles = _typography(src) if method.get('page_map') else web_titles(src)
    us, kinds, labels = layout(data, method.get('page_map'), titles)
    nodes, root, us, by_unit = build(tid, th, data, us, kinds, labels, method.get('page_map'), src)
    if method.get('page_map'):
        for n in nodes:
            n['quality'] = 'print_derived'
    out.setdefault('node', []).extend(nodes)
    add('tree', tree_id=tid, rendition=rend, work=work, root_key=root, origin='built', first_run=run,
        build_spec=dict(digests, expression=expr))
    # Publication identifiers may be external to the printed identity region.
    add('decision', decision_id=did, court_id=rec['court_id'], decision_type='judgment', tree_id=tid,
        held_form='full_text', work=work, expression=expr, official_ids=[], decision_date=rec['date'],
        ext=dict(id_candidates=[['ECLI', rec['ext']['ecli']], ['CELEX', rec['key']]],
                 **({'publication_form': 'extracts'} if _EXTRACTS.search(data.decode()) else {})))
    counts = Counter(n['kind'] for n in nodes)
    kept, dropped = common.references(out, rec['court_id'], tid, th, data, us, by_unit)
    recovered = out['_blobs'][sh]
    restored = K.source_key(recovered)
    playback, playback_info = text(recovered, rec['media_type'])
    replay = playback == out['_blobs'][th] and playback_info == method
    return tid, dict(nodes=len(nodes), provisions=0, judgment_units=counts['paragraph'], unit_kinds=dict(counts),
                     stated=None, sha_ok=restored == rec['sha256'], acquisition_sha_state='match', acquisition_sha256=rec['sha256'],
                     reconstruction_sha256=restored, replay_ok=replay,
                     unparsed=counts['unparsed'], references=kept, references_dropped=dropped, tree_id=tid,
                     operative=counts['operative_part'], reasoning=counts['reasoning'], facts=counts['facts'],
                     opinions=0, parties=0, body_only=not (counts['reasoning'] or counts['operative_part']))
