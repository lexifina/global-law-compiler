"""Driver: differential lint of extracted trees against flat index units.  Read only.
usage: run_diff.py <outdir> <idxdir> <result.json> <examples.jsonl.gz>
Per family: provision counts / identity, numbering continuity per numbering run,
label-vs-file number, headings, titles, in-force markers (where both sides carry them)."""
import collections, glob, gzip, os, re, sys
import jsonshim as orjson
import pyarrow.parquet as pq
import difflint as D

LAWPFX = {'art', 'sec', 'reg', 'rule', 'par', 'articulo', 'section', 'article', 'pt'}
UKPFX = ('art', 'reg', 'sec', 'rule', 'par')
UNITS = [
    ('glc-p1-uk', 'gb-uk-publisher-originals', 'ukprov', 'ukacts'),
    ('glc-p4-pl', 'pl', 'plprov', 'placts'),
    ('glc-f-land-prov', 'us-sal-split', 't_provisions', 't_acts'),
    ('glc-f-land-prov-2', 'eu', 'p_eu', 'a_eu'),
    ('glc-f-land-prov-2', 'cn-gongbao-split', 'p_cn-gongbao-split', 'a_cn-gongbao-split'),
    ('glc-f-land-prov-2', 'cr-gaceta', 'p_cr-gaceta', 'a_cr-gaceta'),
    ('glc-f-land-prov-2', 'lv-vestnesis-split', 'p_lv-vestnesis-split', 'a_lv-vestnesis-split'),
]
SUPD = {c: str(i) for i, c in enumerate('⁰¹²³⁴⁵⁶⁷⁸⁹')}


def act_of(job, unit, r):
    if job == 'glc-p1-uk':
        a = (r.get('index_act') or {}).get('act')
        return 'history/' + a if a else None
    if job == 'glc-p4-pl':
        return r['inst'].get('act')
    a = (r.get('index_act') or {}).get('act') or ''
    return a.split('/', 1)[1] if a.startswith('2:' + unit + '/') else None


def pl_norm(k):
    """'art:39¹' -> 'art:39-1' (index spelling)."""
    return re.sub(r'([⁰¹²³⁴⁵⁶⁷⁸⁹]+)', lambda m: '-' + ''.join(SUPD[c] for c in m.group(1)), k)


def pl_num(part):
    m = re.match(r'^(\d+)(?:-(\d+))?([a-z]*)$', part)
    return (int(m.group(1)), ('^%03d' % int(m.group(2)) if m.group(2) else '') + m.group(3)) if m else None


def pl_nums(part):
    m = re.match(r'^(\d+)[a-z]*\.\.(\d+)$', part)
    if m and 0 < int(m.group(2)) - int(m.group(1)) < 500:
        return [(x, '') for x in range(int(m.group(1)), int(m.group(2)) + 1)]
    return [pl_num(part)]


def natkey(s):
    """'art-1009.md' after 'art-101.md': numeric parts compared as numbers."""
    s = re.sub(r'\.md$', '', s or '')
    return [(0, int(x), '') if x.isdigit() else (1, 0, x) for x in re.split(r'(\d+)', s)]


def uk_num(s):
    m = re.match(r'^(\d+)([A-Z]{0,3})$', s or '', re.I)
    return (int(m.group(1)), m.group(2).lower()) if m else None


def uk(provs, ir):
    """UK: index rows sec/art/reg/rule = body provisions; index 'par' rows = schedule paragraphs
    (the index flattens all schedules into one list).  Tree: top-level provisions outside quotes,
    body (no annex) and schedules (annex) separately."""
    live = [p for p in provs if p[3] == 0 and not (len(p) > 7 and p[7])]
    tb = [p for p in live if not p[2]]
    ts = [p for p in live if p[2]]
    ib = [x for x in ir if x[1] and x[1][0].split(':')[0] in ('art', 'reg', 'sec', 'rule')]
    ip = [x for x in ir if x[1] and x[1][0].split(':')[0] == 'par']
    out = []
    if len(tb) != len(ib):
        if not ib and tb:
            out.append(('index_bug', 'body_provisions_missing_in_index', '%d tree vs 0 index' % len(tb)))
        elif len(tb) < len(ib) and len({x[1][0] for x in ib}) <= len(tb):
            out.append(('index_bug', 'provision_count_index_duplicate_rows',
                        '%d tree vs %d index (%d distinct)' % (len(tb), len(ib), len({x[1][0] for x in ib}))))
        else:
            out.append(('parser_bug' if len(tb) < len(ib) else 'index_bug', 'provision_count',
                        '%d tree vs %d index' % (len(tb), len(ib))))
    if ip and len(ts) != len(ip):
        out.append(('parser_bug' if len(ts) < len(ip) else 'index_bug', 'schedule_paragraph_count',
                    '%d tree vs %d index' % (len(ts), len(ip))))
    tn = [uk_num(p[0]) for p in tb]
    inn = [uk_num(x[1][0].split(':', 1)[1]) for x in ib]
    if tn and inn and None not in tn and None not in inn:
        inq = {uk_num(p[0]) for p in provs if len(p) > 7 and p[7] and uk_num(p[0])}
        for c, k, v in D.agree_runs(tn, inn):
            if k == 'numbering_gap' and uk_num(v) in inq:
                c, k = 'parser_bug', 'gap_numbers_found_inside_quotation'
            out.append((c, k, v))
    elif tn and inn:
        out.append(('not_comparable', 'unnumbered_labels', '%d/%d' % (tn.count(None), inn.count(None))))
    return out


def pl(provs, ir):
    out = []
    nolab = [p for p in provs if p[0] is None and p[1] is None]
    if nolab:
        out.append(('parser_bug', 'provision_without_label_or_key', '%d provisions' % len(nolab)))
    # printed ranges: tree key art:164-179 (ASCII dash; superscripts stay raw) and index art:164/do:179
    # (or /az:) both become art:164..179, expanded to its numbers in the continuity check
    rng = lambda k: re.sub(r'^([a-z]+:\d+[a-z]*)(?:-|/do:|/az:)(\d+)$', r'\1..\2', k)
    tk = [pl_norm(rng(p[1])) for p in provs if p[1]]
    # the index spells superscripts art:39-1, so only its /do: /az: form is a range
    ik = [re.sub(r'^([a-z]+:\d+[a-z]*)/(?:do|az):(\d+)$', r'\1..\2', '/'.join(x[1]))
          for x in ir if x[1] and x[1][0] != 'pre']
    out += D.compare_keys(tk, ik)
    for pfx in sorted({k.split(':')[0] for k in tk + ik if ':' in k} & LAWPFX):
        sel = lambda ks: [n for k in ks if '/' not in k and k.split(':')[0] == pfx for n in pl_nums(k.split(':', 1)[1])]
        tn, inn = sel(tk), sel(ik)
        if tn and inn and None not in tn and None not in inn:
            out += [(c, k, pfx + ':' + v) for c, k, v in D.agree_runs(tn, inn)]
    return out


def land_label(label, filenum):
    """Label number for a file-per-section act. A dotted label '<part>.<n>' ('1416.109',
    '§ 3.1') names the section by its last component, so when any numeric component of the
    label equals the file number the label agrees with the file."""
    lab = D.label_num(label)
    if lab is None or lab[0] == filenum:
        return lab
    comps = [int(x) for x in re.findall(r'\d+', str(label))]
    if len(comps) > 1 and re.search(r'\d\s*[.\-]\s*\d', str(label)) and filenum in comps:
        return (filenum, lab[1] if comps[-1] != filenum else '')
    return lab


def land(provs, ir, ihead):
    out = []
    tk = [p[1][5:] for p in provs if (p[1] or '').startswith('file:')]
    ik = [os.path.basename(x[2]) for x in ir if x[1] and x[1][0] != 'pre']
    out += D.compare_keys(tk, ik)
    tby = {}
    for p in provs:
        if (p[1] or '').startswith('file:'):
            tby.setdefault(p[1][5:], p)
    runs = collections.defaultdict(lambda: ([], []))
    for b in ik:
        fk = D.file_key(b)
        if fk and fk[0] in LAWPFX:
            runs[fk[:2]][1].append(fk[2])
    for b in tk:
        fk = D.file_key(b)
        if fk and fk[0] in LAWPFX:
            lab = land_label(tby[b][0], fk[2][0])
            if lab is not None and lab[0] != fk[2][0]:
                out.append(('index_bug', 'label_file_mismatch', '%s label %s' % (b, tby[b][0])))
            runs[fk[:2]][0].append(fk[2] if lab is None else (lab[0], fk[2][1]))
    for (pfx, run), (tn, inn) in sorted(runs.items()):
        if tn and inn:
            out += [(c, k, '%s%s:%s' % (pfx, '-' + run if run else '', v)) for c, k, v in D.agree_runs(tn, inn)]
    if ihead:
        for b in set(tk) & set(ihead):
            hi, ht = bool(ihead[b]), bool(tby[b][4])
            if hi and not ht:
                out.append(('parser_bug', 'heading_missing_in_tree', b))
            elif ht and not hi:
                out.append(('not_comparable', 'heading_tree_only', b))
    return out


def main(out, idx, resf, exf, only=None):
    cnt = collections.defaultdict(collections.Counter)
    ex = collections.defaultdict(list)
    cands, meta = [], {}
    for job, unit, pf, af in UNITS:
        if only and unit not in only.split(','):
            continue
        trees = collections.defaultdict(list)
        for f in sorted(glob.glob('%s/%s/*.trees.jsonl.gz' % (out, job))):
            for l in gzip.open(f):
                r = orjson.loads(l)
                a = act_of(job, unit, r)
                if a:
                    trees[a].append(r)
        if not trees:
            continue
        cols = ['act_id', 'seq', 'path', 'file', 'heading', 'in_force_from']
        t = pq.read_table('%s/%s.parquet' % (idx, pf), columns=cols)
        rows = collections.defaultdict(list)
        ihead = collections.defaultdict(dict)
        inforce = 0
        for a, s, p, fl, h, ff in zip(*(t.column(c).to_pylist() for c in cols)):
            inforce += ff is not None
            if a in trees:
                rows[a].append((int(s), p or [], fl or ''))
                if fl:
                    ihead[a][os.path.basename(fl)] = h
        del t
        ta = pq.read_table('%s/%s.parquet' % (idx, af), columns=['act_id', 'title'])
        titles = {a: x for a, x in zip(ta.column('act_id').to_pylist(), ta.column('title').to_pylist()) if a in trees}
        del ta
        key = (job, unit)
        heads = sum(1 for d in ihead.values() for h in d.values() if h)
        meta['%s|%s' % key] = {'acts_with_trees': len(trees), 'trees': sum(map(len, trees.values())),
                               'index_rows_in_force_marked': inforce, 'index_rows_with_heading_for_tree_acts': heads}
        c = cnt[key]
        for a, trs in trees.items():
            c['acts'] += 1
            ir = sorted(rows.get(a, []))
            if not ir:
                c['index_bug:act_missing_in_index'] += 1
                e = {'job': job, 'unit': unit, 'act': a, 'cls': 'index_bug', 'kind': 'act_missing_in_index',
                     'value': (trs[0]['inst'] or {}).get('file'), 'tree_id': trs[0]['tree_id'], 'shard': trs[0]['shard']}
                if len(ex[(job, unit, 'index_bug', 'act_missing_in_index')]) < 20:
                    ex[(job, unit, 'index_bug', 'act_missing_in_index')].append(e)
                continue
            if job == 'glc-p4-pl':
                trs.sort(key=lambda r: natkey((r['inst'] or {}).get('file')))
            provs, keyof = [], {}
            for r in trs:
                for p in r['provs']:  # document order (p[6] is the sibling ordinal, not global)
                    provs.append(p)
                    keyof[id(p)] = r
            if job == 'glc-p1-uk':
                found = uk(provs, ir)
                found.append(('not_comparable', 'title_tree_carries_none', ''))
            elif job == 'glc-p4-pl':
                found = pl(provs, ir)
            else:
                found = land(provs, ir, ihead.get(a) if heads else None)
            if job != 'glc-p1-uk':
                x = D.compare_title((trs[0]['inst'] or {}).get('title'), titles.get(a))
                if x:
                    found.append(x)
            if not [f for f in found if f[0] != 'not_comparable']:
                c['agree'] += 1
            else:
                c['acts_with_disagreement'] += 1
            for cl in {f[0] for f in found}:
                c['acts:' + cl] += 1
            for cl, kind, v in found:
                c[cl] += 1
                c['kind:%s:%s' % (cl, kind)] += 1
                e = {'job': job, 'unit': unit, 'act': a, 'cls': cl, 'kind': kind, 'value': v,
                     'tree_id': trs[0]['tree_id'], 'shard': trs[0]['shard'], 'trees_in_act': len(trs),
                     'source': (trs[0]['inst'] or {}).get('file') or ir[0][2]}
                if len(ex[(job, unit, cl, kind)]) < 20:
                    ex[(job, unit, cl, kind)].append(e)
                if cl == 'candidate_law_fault':
                    cands.append(e)
        print(job, unit, {k: v for k, v in c.items() if not k.startswith('kind:')}, flush=True)
    res = {'counts': {'%s|%s' % k: dict(v) for k, v in cnt.items()}, 'meta': meta, 'candidates': len(cands)}
    open(resf, 'wb').write(orjson.dumps(res, option=orjson.OPT_INDENT_2))
    with gzip.open(exf, 'wb') as g:
        for v in ex.values():
            for e in v:
                g.write(orjson.dumps(e) + b'\n')
    with gzip.open(exf.replace('.jsonl.gz', '.cands.jsonl.gz'), 'wb') as g:
        for e in cands:
            g.write(orjson.dumps(e) + b'\n')


if __name__ == '__main__':
    main(*sys.argv[1:6])
