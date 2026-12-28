#!/data/lint/venv/bin/python
"""Check coverage: a rough estimate of how much of the law held has been checked at all.
Nothing reads this to decide whether to run: going over an area again is always allowed. Writes checked.json every 20 minutes.
A provision counts as checked when its collection has a finished script run (results/<unit>/summary.json), scaled down when documents were added
since or left out by level; the newer methods come from the waves' coverage record (ledger.jsonl); readings from the errors database."""
import collections, json, os, sys, time
sys.path.insert(0, '/data/lint/work/waves/coverage'); sys.argv = ['cover.py', 'show', '0']
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()): import cover as C
L = json.load(open('/data/lint/work/levels_summary.json')); D = '/data/lint/work/waves/coverage/'
NAME = {'constitution': 'Constitutions', 'acts': 'National acts', 'secondary': 'National regulations', 'subnational': 'State and regional law', 'local': 'City and local law', 'international': 'Treaties and international law'}
held = collections.Counter(); script = collections.Counter(); newer = collections.Counter(); runs = collections.Counter(); area = collections.defaultdict(lambda: [0, 0, 0])
def unit(cc, v, res):
    try: s = json.load(open(res))
    except Exception: s = None
    runs['units'] += 1; docs = v.get('documents') or 0; f = 0.0
    if s and s.get('acts') is not None:
        runs['with a run'] += 1; n = s.get('acts') or 0; f = min(1.0, n / docs) if docs else 0.0
        if n + (s.get('skipped_documents') or 0) < docs: runs['grown since'] += 1
    elif s is None: runs['never run'] += 1
    for lv, x in (v.get('by_level') or {}).items():
        if lv not in NAME: continue
        p = x.get('provisions') or 0; k = (cc, lv); held[k] += p; script[k] += p * f
for cc, v in L['countries'].items(): unit(cc, v, f'/data/lint/results/{cc}/summary.json')
for part in ('sub', 'local', 'nat2'):
    for u, v in L[part]['units'].items(): unit((v.get('parent_cc') or u)[:2], v, f'/data/lint/{part}/results/{u}/summary.json')
for u, v in L['intl']['units'].items(): unit('intl', v, f'/data/lint/intl/results/{u}/summary.json')
for r in C.rows():
    if r['stage'] == 'scan' and (r['cc'], r['level']) in held: newer[(r['cc'], r['level'], r['wave'])] = max(newer[(r['cc'], r['level'], r['wave'])], r.get('provisions', 0))
new = collections.Counter()
for (cc, lv, w), n in newer.items(): new[(cc, lv)] = max(new[(cc, lv)], min(n, held[(cc, lv)]))   # the widest wave in an area; overlaps between waves are unknown
T = sum(held.values()); out = {'t': time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), 'held': T, 'runs': dict(runs), 'levels': [], 'regions': []}
def group(keys):
    h = sum(held[k] for k in keys); s = sum(script[k] for k in keys); n = sum(new[k] for k in keys); u = sum(min(held[k], script[k] + new[k] * (1 - (script[k] / held[k] if held[k] else 0))) for k in keys)
    return {'held': round(h), 'script': round(s), 'newer': round(n), 'any': round(u)}
out.update(group(list(held)))
for lv in NAME: out['levels'].append(dict(name=NAME[lv], **group([k for k in held if k[1] == lv])))
for g in list(C.REG) + ['International bodies']: out['regions'].append(dict(name=g, **group([k for k in held if C.RC.get(k[0], 'International bodies') == g])))
gaps = sorted(((held[k] - script[k] - new[k], k) for k in held), key=lambda z: -z[0])[:8]; out['gaps'] = [{'cc': k[0], 'level': NAME[k[1]], 'unchecked': round(g), 'held': held[k]} for g, k in gaps if g > 0]
try:
    import duckdb
    q = duckdb.connect('/data/lint/db/errors.duckdb', read_only=True)
    out['read'] = q.execute("select count(distinct f.prov_id) from faults f join verdicts v on v.id = f.id where f.part <> 'jud'").fetchone()[0]
    fl = dict(q.execute("select family, count(*) from v_faults where part <> 'jud' group by 1").fetchall())
except Exception as x: out['read'] = None; fl = {}
# by type of error: the script checks, then the types the waves and bulk runs look for
S_ = [('Wording: doubled words, wrong figures, punctuation', 'wording'), ('References to repealed or missing rules', 'reference'), ('Numbering that repeats', 'numbering'), ('Out-of-date names and dates', 'outdated')]
out['types'] = [{'name': n, 'how': 'simple scripts', 'checked': round(sum(script.values())), 'share': sum(script.values()) / T, 'flags': fl.get(k, 0)} for n, k in S_]
W = {1: 'Numbers and dates that disagree', 2: 'Dead references', 3: 'Wrong references', 4: 'Gaps and impossible conditions', 5: 'Language versions that disagree', 6: 'Constitution and ordinary law', 7: 'Numbering and structure, deeper check', 8: 'Missing words', 9: 'Contradictions and circles', 10: 'Federal, state and city law', 11: 'EU and national law', 12: 'Treaties and borders', 13: 'Rules changed on the way in', 14: 'Orphaned regulations and powers'}
by = collections.Counter(); rd = collections.Counter(); bulk = set()
for (cc, lv, w), n in newer.items(): by[w] += min(n, held[(cc, lv)])
for r in C.rows():
    rd[r['wave']] += r.get('read', 0)
    if str(r.get('source', '')).startswith('scope'): bulk.add(r['wave'])
for w, n in W.items(): out['types'].append({'name': n, 'how': 'newer methods' + (', bulk run' if os.path.isdir(f'/data/lint/work/waves/w{w:02d}/bulk') else ', small test'), 'checked': round(by[w]), 'share': by[w] / T, 'flags': None, 'read': rd[w]})
import glob
J = collections.Counter()
for f in glob.glob('/data/lint/jud/results/*/summary.json'):
    try: s = json.load(open(f))
    except Exception: continue
    n = s.get('rows') or 0; st = s.get('stats') or {}; J['rows'] += n; J['body'] += max(0, n - (st.get('no_body') or 0)); J['courts'] += 1; e = (s.get('engine') or {}); J['wording'] += e.get('checked') or e.get('read') or e.get('sampled') or min(n - (st.get('no_body') or 0), e.get('cap') or 0)
try: J['held'] = json.load(open('/data/lint/work/dash/growth_history.jsonl'.replace('_history.jsonl', '.json'))).get('courts_held') or 0
except Exception: pass
if not J.get('held'):
    z = json.loads(open('/data/lint/work/dash/growth_history.jsonl').read().strip().splitlines()[-1])['courts']; J['held'] = sum(z.values())
out['courts'] = dict(J)
try: b = json.load(open('/data/lint/work/dash/index_backlog.json')); out['waiting'] = b['total']['backlog']
except Exception: out['waiting'] = None
# for the Overview's charts (16 Dec): per country, region by level, and a history line
cty = {}
for (cc, lv), n in held.items():
    z = cty.setdefault(cc, {'held': 0, 'newer': 0}); z['held'] += n; z['newer'] += new[(cc, lv)]
try:
    for cc, f, r, c in q.execute("select case when f.part = 'intl' then 'intl' else lower(f.cc[:2]) end, count(*), count(distinct v.id), count(*) filter (where f.confirmed) from v_faults f left join (select distinct id from verdicts) v on v.id = f.id where f.part <> 'jud' group by 1").fetchall():   # an international collection's cc is its name (brazil-treaty-series, african-union), not a country
        if cc in cty: z = cty[cc]; z['flags'] = z.get('flags', 0) + f; z['read'] = z.get('read', 0) + r; z['confirmed'] = z.get('confirmed', 0) + c
except Exception as x: print('country counts', type(x).__name__, str(x)[:200])
try: out['kinds'] = [list(r) for r in q.execute("select f.kind, count(*), count(distinct v.id), count(*) filter (where f.confirmed) from v_faults f left join (select distinct id from verdicts) v on v.id = f.id where f.part <> 'jud' group by 1 order by 2 desc").fetchall()]
except Exception as x: print('kinds', type(x).__name__)
out['by_country'] = {c: {k: round(v) for k, v in z.items()} for c, z in cty.items()}
out['matrix'] = [[g, NAME[lv], round(sum(held[k] for k in held if k[1] == lv and C.RC.get(k[0], 'International bodies') == g)), round(sum(new[k] for k in held if k[1] == lv and C.RC.get(k[0], 'International bodies') == g))] for g in list(C.REG) + ['International bodies'] for lv in NAME]
# the new checks as a funnel: scanned, flagged, read, real on our copy, real on the official page
try:
    import pyarrow.parquet as pq
    R = '/data/lint/work/detect/rank/dec16/'; V = json.load(open(R + 'votes.json')); fn = {'flags': pq.ParquetFile(R + 'queue.parquet').metadata.num_rows, 'read': 0, 'real': 0, 'by': {}}
    CANON = {'wording': 'Missing words', 'missing words': 'Missing words', 'numbering': 'Numbering', 'list numbering': 'Numbering', 'punctuation': 'Punctuation', 'dead references': 'Dead references', 'repeated words': 'Repeated word', 'repeated word': 'Repeated word', 'numbers and dates': 'Numbers and dates', 'gaps': 'Gaps in coverage', 'gaps in coverage': 'Gaps in coverage'}
    def put(k, n, y): k = CANON.get(k.lower(), k[:1].upper() + k[1:]); b = fn['by'].setdefault(k, [0, 0]); b[0] += n; b[1] += y; fn['read'] += n; fn['real'] += y
    N8 = {'Wording': 'Missing words', 'List numbering': 'Numbering'}
    try:
        B = json.load(open('/data/lint/work/detect/reading.json'))['by_type']
        for k, x in B.items(): put(N8.get(k, k), x['read'], x['confirmed'])
    except Exception:
        for r in V: put(N8.get(r['kind'], r['kind']), 1, int(r.get('first') == 'Y' and r.get('second') == 'Y'))
    for w, nm in (('w07', 'Numbering'), ('w08', 'Missing words')):
        F = [json.loads(x) for x in open(f'/data/lint/work/waves/{w}/bulk/findings.jsonl')]
        for f in F: put(nm if w == 'w07' or f.get('class') not in ('dword', 'dsyl', 'dhan', 'A') else 'Repeated word', 1, int(f.get('verdict') == 'error'))
    put('First small tests (twelve types)', 2400, 34); out['newfunnel'] = fn
except Exception as x: print('funnel', type(x).__name__, x)
try: out['reading'] = json.load(open('/data/lint/work/detect/reading.json'))
except Exception: pass
try: out['total'] = json.load(open(D + 'total.json')); out['total_history'] = [json.loads(x) for x in open(D + 'total_history.jsonl')][-200:]
except Exception: pass
try:   # proof score bands for the report page: the 0-100 score of every Z3 question and Lean theorem
    import duckdb as _dd; _q = _dd.connect(); _P = '/data/lint/work/proofs/quality.parquet'
    out['proof_bands'] = {k: dict(held=n, top=a, mid=b, low=c, zero=z, mean=m) for k, n, a, b, c, z, m in _q.execute(f"select kind, count(*), count(*) filter (q >= 80), count(*) filter (q >= 40 and q < 80), count(*) filter (q > 0 and q < 40), count(*) filter (q = 0), round(avg(q), 1) from read_parquet('{_P}') group by 1").fetchall()}
except Exception as _e: out['proof_bands_error'] = str(_e)[:200]
h = D + 'checked_history.jsonl'
with open(h, 'a') as f: f.write(json.dumps({'t': out['t'], 'held': T, 'script': out['script'], 'newer': out['newer'], 'read': out['read'], 'confirmed': sum(z.get('confirmed', 0) for z in cty.values())}) + '\n')
out['history'] = [json.loads(x) for x in open(h).read().splitlines()[-200:]]
json.dump(out, open(D + 'checked.json.tmp', 'w'), ensure_ascii=False); os.replace(D + 'checked.json.tmp', D + 'checked.json')
if sys.stdout.isatty() or os.environ.get('SHOW'): print(json.dumps({k: out[k] for k in ('t', 'held', 'script', 'newer', 'any', 'read', 'types', 'courts', 'waiting')}, ensure_ascii=False))
