"""Differential lint, run 2: every job's latest-generation trees against the flat index.  Read only.
usage: run_diff2.py <outdir> <job> <result.json> <examples.jsonl.gz>
Per act: provision identity (key sets), numbering continuity per prefix (gaps, disorder,
duplicates, via difflint.agree_runs), headings (where both sides carry them), act titles.
Units are found in /data/lint/{index,nat2/index,sub/index,local/index,intl/index}/<unit>/."""
import zlib
import collections, glob, gzip, os, re, sys
import jsonshim as orjson
LINT = os.environ.get("TLU_LINT", "/data/lint")
import pyarrow.parquet as pq, pyarrow as pa, pyarrow.compute as pc
import difflint as D
import run_diff as R

BASES = ('index', 'nat2/index', 'sub/index', 'local/index', 'intl/index')
LVL = {'2': 'nat2/index', 's': 'sub/index', 'l': 'local/index'}
KRX = re.compile(r'^(\d+)(?:[-_](\d+))?([a-z]{0,3})$', re.I)
WHOLE = {'glc-p5-jp', 'glc-p2-ee', 'glc-p4-pl', 'glc-p1-uk', 'glc-p3-eu', 'glc-f-pdf', 'glc-f-land-prov-2'}


def idxdir(unit, lvl=None):
    for b in ([LVL[lvl]] if lvl in LVL else []) + list(BASES):
        p = LINT + '/%s/%s' % (b, unit)
        if os.path.exists(p + '/provisions.parquet'):
            return p
    return None


def knum(part):
    m = KRX.match(R.pl_norm(part or ''))
    return (int(m.group(1)), ('^%03d' % int(m.group(2)) if m.group(2) else '') + m.group(3).lower()) if m else None


_eu = {}


def eu_map():
    if not _eu:
        t = pq.read_table(LINT + '/nat2/index/eu/acts.parquet', columns=['act_id', 'official_url'])
        for a, u in zip(t.column('act_id').to_pylist(), t.column('official_url').to_pylist()):
            m = re.search(r'CELEX:([0-9A-Z()]+)', u or '')
            if m:
                _eu.setdefault(m.group(1), a)
    return _eu


def locate(job, r):
    """tree -> (lvl, unit, act_id) or None."""
    inst = r.get('inst') or {}
    if job == 'glc-p1-uk':
        a = (r.get('index_act') or {}).get('act')
        return ('2', 'gb-uk-publisher-originals', 'history/' + a) if a else None
    if job == 'glc-p4-pl':
        return ('', 'pl', inst.get('act')) if inst.get('act') else None
    if job == 'glc-p5-jp':
        f = inst.get('file') or ''
        return ('', 'jp', os.path.dirname(f)) if f and inst.get('role') == 'art' else None
    if job == 'glc-p2-ee':
        f = inst.get('file') or ''
        return ('', 'ee', os.path.dirname(f)) if f else None
    if job == 'glc-p3-eu':
        c = r['work'].split('/', 1)[1]
        a = eu_map().get(c)
        return ('2', 'eu', a) if a else ('2', 'eu', None)
    if job == 'glc-f-pdf':
        u, a = r['work'][2:].split('/', 1)
        return ('', u, a)
    if job == 'glc-p9-lang':
        return ('', inst['jur'].lower(), inst['act']) if inst.get('jur') and inst.get('act') else None
    a = (r.get('index_act') or {}).get('act') or ''
    if ':' in a[:2] and '/' in a:
        lvl, rest = a.split(':', 1)
        u, act = rest.split('/', 1)
        return (lvl, u, act)
    return None


def compact(job, r):
    """tree provisions -> [(label, key, annex, depth, heading, quoted)] with keys normalised to the index form."""
    out = []
    for p in r['provs']:
        k = p[1]
        if job == 'glc-p5-jp' and k:
            k = 'art:' + k
        elif job == 'glc-p2-ee' and k and k[:1].isdigit():
            k = 'para:' + k
        elif job == 'glc-p4-pl' and k:
            k = R.pl_norm(k)
        elif job == 'glc-p9-lang' and k:
            if k[:1].isdigit():
                k = 'art:' + k
            elif k == 'preamble':
                k = 'praeambel'
        out.append((p[0], k, p[2], p[3], p[4], p[7] if len(p) > 7 else 0))
    return out

RNG = re.compile(r'^(\d+)\.\.(\d+)$')


def canon(k):
    """one spelling for both sides: 14b-1 / 121-2 -> 14_1 / 121_2; 155/to:157 -> 155..157."""
    if not k:
        return k
    # Polish index ranges: art:164/do:179 (or /az:) is the tree form art:164-179
    k = re.sub(r'/(do|az):(\d+)$', r'-\2', k)
    k = k.replace('/to:', '..')
    k = re.sub(r':(\d+)\+(\d+)$', r':\1..\2', k)
    p, _, n = k.partition(':')
    if n and '/' not in n:
        n = re.sub(r'^(\d+)b?-(\d+)$', r'\1_\2', n)
        return p + ':' + n
    return k


def nums(part):
    m = RNG.match(part or '')
    if m and int(m.group(2)) - int(m.group(1)) < 500:
        return [(x, '') for x in range(int(m.group(1)), int(m.group(2)) + 1)]
    return [knum(part)]


SIGN_HEAD_RE = re.compile(r"^\s*(§+|art\.?|article|artikla|pykälä|section|sec\.|cikk)?\s*[.:\-–]?\s*$", re.I)
PUNCT_HEAD_RE = re.compile(r"^[\s|.:;,\-–—_*#\[\]()]+$")


def _norm_label(x):
    return re.sub(r"[\s.:\-–—()]+", "", (x or "")).lower()


def label_sign_heading(h, label=None):
    """An index heading that is not a heading: only the label sign ('§', '§.', 'Cikk'),
    left over from a label line such as '1 §' or '1. Cikk'; only table or markup
    punctuation ('|'); or the label itself repeated (heading 'المادة الثانية' for the
    label 'المادة الثانية'). A tree without a heading is right in all three cases."""
    if not h:
        return False
    if SIGN_HEAD_RE.match(h) or PUNCT_HEAD_RE.match(h):
        return True
    return bool(label) and _norm_label(h) == _norm_label(label)


def unnumbered_tree_keys(findings, ik):
    """A tree provision keyed gap:n (a provision block with no number of its own, such as
    an enacting formula or a signature block under a bare 'Article' heading) that the index
    lacks, while the index holds numbered provisions for the act, is a tree fault: the
    index keeps that text outside the numbered provisions."""
    numbered = any(k and not k.startswith('gap:') for k in ik)
    out = []
    for c, kind, k in findings:
        if kind == 'provision_missing_in_index' and numbered and k.split('/')[0].startswith('gap:'):
            out.append(('parser_bug', 'tree_unnumbered_provision', k))
        else:
            out.append((c, kind, k))
    return out


def keyed(tp, ir, job):
    """tp: compact provisions in document order; ir: index rows (seq, path, heading, label)."""
    out = []
    if job == 'glc-p5-jp':
        okp = ('art',)
    elif job == 'glc-p2-ee':
        okp = ('para',)
    else:
        okp = None
    sel = lambda k: k and k != 'pre' and (okp is None or k.split(':')[0].split('/')[0] in okp)
    tk = [canon(p[1]) for p in tp if sel(p[1])]
    ik = [canon('/'.join(x[1])) for x in ir if x[1] and sel('/'.join(x[1]))]
    if okp is None:  # the tree keeps only top-level provisions: compare index rows at the same level
        tops = {k for k in tk if '/' not in k}
        ik = [k for k in ik if '/' not in k or k in tk]
        tk = [k for k in tk if '/' not in k or k in ik]
    out += unnumbered_tree_keys(D.compare_keys(tk, ik), ik)
    for pfx in sorted({k.split(':')[0] for k in tk + ik if ':' in k and '/' not in k}):
        g = lambda ks: [n for k in ks if "/" not in k and ":" in k and k.split(":")[0] == pfx for n in nums(k.split(':', 1)[1])]
        tn, inn = g(tk), g(ik)
        if tn and inn and None not in tn and None not in inn:
            out += [(c, k, pfx + ':' + v) for c, k, v in D.agree_runs(tn, inn)]
    ih = {canon('/'.join(x[1])): x[2] for x in ir if x[1]}
    il = {canon('/'.join(x[1])): x[3] for x in ir if x[1]}
    th = {canon(p[1]): p[4] for p in tp if p[1]}
    for k in set(th) & set(ih):
        if ih[k] and not th[k]:
            if label_sign_heading(ih[k], il.get(k)):
                out.append(('index_bug', 'index_heading_is_label_sign', k))
            else:
                out.append(('parser_bug', 'heading_missing_in_tree', k))
    return out


def unkeyed(tp, ir):
    out = []
    tb = [p for p in tp if p[3] == 0 and not p[5] and not p[2]]
    ib = [x for x in ir if x[1] and x[1][0] != 'pre' and len(x[1]) == 1]
    if len(tb) != len(ib):
        out.append(('parser_bug' if len(tb) < len(ib) else 'index_bug', 'provision_count', '%d tree vs %d index' % (len(tb), len(ib))))
    tn = [D.label_num(p[0]) for p in tb]
    inn = [D.label_num(x[3]) or knum((x[1][0].split(':', 1) + [''])[1]) for x in ib]
    if tn and inn and None not in tn and None not in inn:
        out += D.agree_runs(tn, inn)
    elif tn and inn:
        out.append(('not_comparable', 'unnumbered_labels', '%d/%d' % (tn.count(None), inn.count(None))))
    return out


PART = tuple(int(x) for x in os.environ['TLU_PART'].split('/')) if os.environ.get('TLU_PART') else None
UONLY = set(filter(None, os.environ.get('TLU_UNITS', '').split(',')))
USKIP = set(filter(None, os.environ.get('TLU_XUNITS', '').split(',')))


def file_routed(job, provs):
    """Land-prov family trees whose provision keys are file keys ('file:...')
    are matched by file name; path-keyed trees go to the keyed comparator.
    Routing is decided on the key shape, not on the job name alone."""
    return job.startswith('glc-f-land-prov') and any(
        (p[1] or '').startswith('file:') for p in provs)


def index_whole_text(ir, provs):
    """The index holds the act as one whole-text row (path ['text']) while the tree
    splits it into keyed provisions: the two sides differ in granularity only, so
    the act is not comparable by provision (it is not a parser or index fault).
    The reverse (tree whole text, index split) stays reported."""
    return bool(ir) and all(list(x[1]) == ['text'] for x in ir) and \
        any(p[1] and p[1] != 'text' for p in provs)


PLACEHOLDER_RE = re.compile(r"\b(not printed|repealed|reserved|omitted|expired|vacant)\b", re.I)


NOT_PRINTED_RE = re.compile(r"\s*This (section|chapter|article) is not printed\b", re.I)


def index_placeholder(ir, provs, texts):
    """The tree has no provisions and every index row is a short whole-text
    placeholder ('This section is not printed ... Repealed by ...', 'Reserved'):
    the act holds no operative provision, so the provision count is not comparable."""
    if provs or not ir or not all(list(x[1]) == ['text'] for x in ir):
        return False
    return all(t is not None and ((len(t) <= 400 and PLACEHOLDER_RE.search(t)) or
                                  (len(t) <= 2000 and NOT_PRINTED_RE.match(t))) for t in texts)


def main(out, job, resf, exf):
    groups = collections.defaultdict(lambda: collections.defaultdict(list))
    unloc = 0
    for f in sorted(glob.glob('%s/%s/*.trees.jsonl.gz' % (out, job))):
        for l in gzip.open(f):
            r = orjson.loads(l)
            loc = locate(job, r)
            if not loc or not loc[2]:
                unloc += 1
                continue
            lvl, u, a = loc
            if PART and zlib.crc32(u.encode()) % PART[1] != PART[0]:
                continue
            if (UONLY and u not in UONLY) or u in USKIP:
                continue
            raw = job in ('glc-p1-uk', 'glc-p4-pl', 'glc-f-land-prov-2')
            if job == 'glc-p3-eu':
                # an act holds several consolidated versions: compare only the latest expression
                g = groups[(lvl, u)][a]
                ex_ = r.get('expression') or ''
                if g and (g[0].get('expr') or '') > ex_:
                    continue
                if g and (g[0].get('expr') or '') < ex_:
                    g.clear()
            groups[(lvl, u)][a].append({'tree_id': r['tree_id'], 'shard': r['shard'], 'expr': r.get('expression'),
                                         'file': (r.get('inst') or {}).get('file'),
                                         'title': (r.get('inst') or {}).get('title'),
                                         'provs': r['provs'] if raw else compact(job, r)})
    cnt = collections.defaultdict(collections.Counter)
    ex = collections.defaultdict(list)
    cands, meta = [], {'unlocated_trees': unloc}
    for (lvl, u), acts in sorted(groups.items()):
        c = cnt['%s|%s' % (job, u)]
        d = idxdir(u, lvl)
        if not d:
            c['unit_without_index'] += len(acts)
            continue
        cols = ['act_id', 'seq', 'path', 'heading', 'label_raw', 'file', 'in_force_from']
        t = pq.read_table(d + '/provisions.parquet', columns=cols)
        t = t.filter(pc.is_in(t.column('act_id'), value_set=pa.array(list(acts))))
        rows = collections.defaultdict(list)
        for a, s, p, h, lab, fl, ff in zip(*(t.column(x).to_pylist() for x in cols)):
            rows[a].append((int(s), p or [], h, lab, fl or '', ff))
            c['index_rows_in_force_marked'] += ff is not None
        del t
        ta = pq.read_table(d + '/acts.parquet', columns=['act_id', 'title'])
        titles = {a: x for a, x in zip(ta.column('act_id').to_pylist(), ta.column('title').to_pylist()) if a in acts}
        empty = [a for a, trs in acts.items() if not any(r['provs'] for r in trs) and rows.get(a)]
        ptext = collections.defaultdict(list)
        if empty:
            tt = pq.read_table(d + '/provisions.parquet', columns=['act_id', 'text'],
                               filters=[('act_id', 'in', empty)])
            for a_, x_ in zip(tt.column('act_id').to_pylist(), tt.column('text').to_pylist()):
                ptext[a_].append(x_)
            del tt
        for a, trs in acts.items():
            c['acts'] += 1
            c['trees'] += len(trs)
            ir = sorted(rows.get(a, []))
            first = trs[0]
            if not ir:
                found = [('index_bug', 'act_missing_in_index', first['file'] or a)]
            else:
                if len(trs) > 1:
                    trs.sort(key=lambda r: R.natkey(r['file']))
                provs = [p for r in trs for p in r['provs']]
                if index_placeholder(ir, provs, ptext.get(a, [None])):
                    c['granularity_index_placeholder'] += 1
                    found = [('not_comparable', 'index_placeholder_row', (ptext.get(a) or [''])[0][:80])]
                elif index_whole_text(ir, provs):
                    c['granularity_index_whole_text'] += 1
                    found = [('not_comparable', 'index_whole_text', '%d tree provisions' % len(provs))]
                elif job == 'glc-p1-uk':
                    found = R.uk(provs, [(x[0], x[1], x[4]) for x in ir])
                elif job == 'glc-p4-pl':
                    found = R.pl(provs, [(x[0], x[1], x[4]) for x in ir])
                elif file_routed(job, provs):
                    ih = {os.path.basename(x[4]): x[2] for x in ir if x[4]}
                    found = R.land(provs, [(x[0], x[1], x[4]) for x in ir], ih)
                elif any(p[1] for p in provs):
                    found = keyed(provs, ir, job)
                else:
                    found = unkeyed(provs, ir)
                x = D.compare_title(first['title'], titles.get(a)) if first['title'] else None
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
                e = {'job': job, 'unit': u, 'act': a, 'cls': cl, 'kind': kind, 'value': v,
                     'tree_id': first['tree_id'], 'shard': first['shard'], 'trees_in_act': len(trs),
                     'source': first['file'] or (ir[0][4] if ir else None), 'index': d}
                if len(ex[(job, u, cl, kind)]) < 5:
                    ex[(job, u, cl, kind)].append(e)
                if cl == 'candidate_law_fault':
                    cands.append(e)
        print(job, u, len(acts), {k: v for k, v in c.items() if not k.startswith('kind:')}, flush=True)
    res = {'counts': {k: dict(v) for k, v in cnt.items()}, 'meta': meta, 'candidates': len(cands)}
    open(resf, 'wb').write(orjson.dumps(res, option=orjson.OPT_INDENT_2))
    with gzip.open(exf, 'wb') as g:
        for v in ex.values():
            for e in v:
                g.write(orjson.dumps(e) + b'\n')
    with gzip.open(exf.replace('.jsonl.gz', '.cands.jsonl.gz'), 'wb') as g:
        for e in cands:
            g.write(orjson.dumps(e) + b'\n')


if __name__ == '__main__':
    main(*sys.argv[1:5])
