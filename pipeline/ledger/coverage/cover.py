#!/data/lint/venv/bin/python
"""What has been tested, where, so that no area is tested at the expense of the others.
An area is a country and a level of law. Scans and readings are added as JSON lines; the record is approximate on purpose and repeats are allowed.
  cover.py areas                 rebuild the list of areas and what we hold there
  cover.py add < lines.jsonl     {"wave":7,"source":"scope07-run","method":"formal","stage":"scan|read","cc":"pl","level":"local","lang":"pl","documents":10,"provisions":200,"flags":3,"read":0,"real":0}
  cover.py show [wave]           per wave: countries, levels, provisions, share of what we hold, readings, real errors
  cover.py next WAVE [N]         the N areas with the most law not yet covered for this wave, weakest world regions first
  cover.py export                coverage.json for the report page"""
import collections, fcntl, json, os, sys, time
D = '/data/lint/work/waves/coverage/'; A = D + 'areas.json'; L = D + 'ledger.jsonl'; os.makedirs(D, exist_ok=True)
REG = {'Africa': 'dz ao bj bw bf bi cv cm cf td km cg cd ci dj eg gq er sz et ga gm gh gn gw ke ls lr ly mg mw ml mr mu ma mz na ne ng rw st sn sc sl so za ss sd tz tg tn ug zm zw eh', 'Middle East and Central Asia': 'ae af am az bh cy ge il iq ir jo kg kw kz lb om pk ps qa sa sy tj tm tr uz ye', 'South and East Asia': 'bd bn bt cn hk id in jp kh kp kr la lk mm mn mo mv my np ph sg th tl tw vn', 'Pacific': 'au ck fj fm ki mh nc nr nu nz pf pg pw sb to tv vu ws', 'Europe': 'ad al at ba be bg by ch cz de dk ee es fi fo fr gb gg gi gr hr hu ie im is it je li lt lu lv mc md me mk mt nl no pl pt ro rs ru se si sk sm ua va xk', 'Americas': 'ag ai ar aw bb bm bo br bs bz ca cl co cr cu cw dm do ec gd gl gp gt gy hn ht jm kn ky lc mx ni pa pe pr py sr sv sx tc tt us uy vc ve vg vi'}
RC = {c: r for r, v in REG.items() for c in v.split()}
def areas():
    S = json.load(open('/data/lint/work/levels_summary.json')); H = collections.defaultdict(lambda: [0, 0])
    def put(cc, bl):
        for lv, v in (bl or {}).items(): h = H[(cc or '??', lv)]; h[0] += v.get('documents', 0); h[1] += v.get('provisions', 0)
    for cc, v in S['countries'].items(): put(cc, v.get('by_level'))
    for part in ('sub', 'local', 'nat2'):
        for u, v in S[part]['units'].items(): put((v.get('parent_cc') or u.split('-')[0])[:2], v.get('by_level'))
    for u, v in S['intl']['units'].items(): put('intl', v.get('by_level'))
    json.dump({f'{c}|{l}': h for (c, l), h in H.items()}, open(A + '.tmp', 'w')); os.replace(A + '.tmp', A); return H
def held(): return {tuple(k.split('|')): v for k, v in json.load(open(A)).items()}
def rows(): return [json.loads(x) for x in open(L)] if os.path.exists(L) else []
def scanned(R, w):
    S = collections.defaultdict(lambda: collections.Counter())
    for r in R:
        if r['wave'] == w and r['stage'] == 'scan': S[(r['cc'], r['level'])][(r.get('source'), r.get('method'))] += r.get('provisions', 0)
    return {k: max(v.values()) for k, v in S.items()}   # the widest single scan of an area, so that five methods over one text count once
def summary():
    H = held(); R = rows(); T = sum(v[1] for v in H.values()); C = {c for c, l in H if len(c) == 2 and c != '??'}; out = []
    for w in sorted({r['wave'] for r in R}):
        S = scanned(R, w); X = [r for r in R if r['wave'] == w]; p = sum(min(v, H.get(k, [0, 0])[1] or v) for k, v in S.items()); cs = {c for c, l in S if c in C}
        reg = {g: [len({c for c in cs if RC.get(c) == g}), len({c for c in C if RC.get(c) == g})] for g in REG}
        lv = collections.Counter(); lh = collections.Counter()
        for k, v in S.items(): lv[k[1]] += min(v, H.get(k, [0, 0])[1] or v)
        for k, v in H.items(): lh[k[1]] += v[1]
        out.append({'wave': w, 'countries': len(cs), 'of': len(C), 'languages': len({r.get('lang') for r in X if r.get('lang')}), 'provisions': p, 'share': p / max(1, T), 'read': sum(r.get('read', 0) for r in X), 'real': sum(r.get('real', 0) for r in X), 'flags': sum(r.get('flags', 0) for r in X if r['stage'] == 'scan'), 'regions': reg, 'levels': {l: [n, lh[l]] for l, n in lv.most_common()}})
    return {'t': time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), 'held': T, 'countries': len(C), 'waves': out}
def main():
    a = sys.argv[1:] or ['show']
    if a[0] == 'areas': print(len(areas()), 'areas')
    elif a[0] == 'add':
        N = []
        for x in sys.stdin:
            if not x.strip(): continue
            r = json.loads(x); r['wave'] = int(r['wave']); r['cc'] = str(r['cc']).lower()[:4]; r['stage'] = r.get('stage') if r.get('stage') in ('scan', 'read') else sys.exit('stage must be scan or read: ' + x[:120]); r.setdefault('t', time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()))
            for k in ('documents', 'provisions', 'flags', 'read', 'real'): r[k] = int(r.get(k) or 0)
            N.append(json.dumps(r, ensure_ascii=False))
        with open(L, 'a') as f: fcntl.flock(f, fcntl.LOCK_EX); f.write('\n'.join(N) + ('\n' if N else ''))
        print('added', len(N))
    elif a[0] == 'next':
        w = int(a[1]); n = int(a[2]) if len(a) > 2 else 25; H = held(); R = rows(); S = scanned(R, w); rr = collections.Counter()
        for r in R:
            if r['wave'] == w: rr[RC.get(r['cc'], 'International')] += r.get('read', 0)
        Q = sorted(((v[1] - min(S.get(k, 0), v[1]), k, v) for k, v in H.items() if k[1] not in ('courts', 'other_docs', 'guidance')), key=lambda q: -q[0])
        g = collections.defaultdict(list)
        for q in Q: g[RC.get(q[1][0], 'International')].append(q)
        order = sorted(g, key=lambda r: rr[r]); k = 0
        print('country|level|provisions held|already scanned|region (readings there so far)')
        while k < n and any(g.values()):
            for r in order:
                if g[r] and k < n: u, (c, l), v = g[r].pop(0); print(f'{c}|{l}|{v[1]}|{S.get((c, l), 0)}|{r} ({rr[r]})'); k += 1
    elif a[0] == 'export': json.dump(summary(), open(D + 'coverage.json.tmp', 'w')); os.replace(D + 'coverage.json.tmp', D + 'coverage.json'); print('ok')
    else:
        s = summary(); print(f"held {s['held']:,} provisions, {s['countries']} countries")
        for w in s['waves']:
            if len(a) < 2 or int(a[1]) == w['wave']: print(f"wave {w['wave']}: {w['countries']} of {w['of']} countries, {w['languages']} languages, {w['provisions']:,} provisions ({100 * w['share']:.2f}%), read {w['read']}, real {w['real']}; regions {w['regions']}")
if __name__ == "__main__": main()
