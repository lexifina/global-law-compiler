"""Adds one finished wave's own coverage to the record. stdin: its result.json with "_new" (confirmed new errors)."""
import json, collections, sys, pyarrow.parquet as pq
r = json.load(sys.stdin); w = int(r['wave']); L = '/data/lint/work/waves/coverage/ledger.jsonl'
if any(json.loads(x)['wave'] == w and json.loads(x).get('source') == 'wave lead' for x in open(L)): sys.exit('already there')
B = collections.defaultdict(lambda: [0, '']); docs = collections.Counter()
for x in pq.read_table('/data/lint/work/kit/cases/data/unseen.parquet').to_pylist():
    d = x['doc'] if isinstance(x['doc'], dict) else json.loads(x['doc']); cc = str(d.get('cc') or str(d.get('unit'))[:2]).lower()[:2]; docs[cc] += 1; b = B[(cc, x['level'])]; b[0] += 1; b[1] = d.get('lang') or b[1]
cov = json.load(open('/data/lint/work/waves/w07/coverage.json'))['cc']; c = r.get('coverage') or {}; n = int(c.get('countries') or 199); keep = {k for k, _ in collections.Counter(cov).most_common(n)}; tot = sum(v for k, v in cov.items() if k in keep); ck = int(c.get('provisions_checked') or 0)
with open(L, 'a') as f:
    for (cc, lv), (d, lg) in B.items():
        if cc in keep: f.write(json.dumps({'wave': w, 'source': 'wave lead', 'method': 'all five', 'stage': 'scan', 'cc': cc, 'level': lv, 'lang': lg, 'documents': d, 'provisions': round(cov.get(cc, 0) * d / max(1, docs[cc]) * ck / max(1, tot)), 'flags': 0, 'read': 0, 'real': 0}) + '\n')
    f.write(json.dumps({'wave': w, 'source': 'wave lead', 'method': 'all five', 'stage': 'read', 'cc': 'all', 'level': 'mixed', 'documents': 0, 'provisions': 0, 'flags': 0, 'read': sum(int(x.get('read') or 0) for x in r.get('scoreboard') or []), 'real': int(r.get('_new') or 0)}) + '\n')
print('seeded wave', w)
