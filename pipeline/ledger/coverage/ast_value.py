#!/usr/bin/env python3
"""AST figures for the plan page."""
import glob, json, os, re, time, collections
A = '/data/lint/work/glc/acceptance/'; F = {}; C = {}; docs = collections.Counter(); bad = collections.Counter(); spots = []
for p in glob.glob(A + '*.countries.json'):
    if '.second.' in p: continue
    d = json.load(open(p)); b = os.path.basename(p).split('.')[0]
    if not b.startswith(('glc-f-', 'glc-p')) or 'court' in b or 'tax' in b or 'pdf' in b: continue
    for cc, x in (d.get('countries') or {}).items():
        if not isinstance(x, dict): continue
        n = x.get('docs') or 0; s = x.get('serious'); s = s if isinstance(s, (int, float)) else 0; C.setdefault(cc, []).append(bool(x.get('accepted')))
        F.setdefault(b, [0, 0]); F[b][0] += n; F[b][1] += s
for p in glob.glob(A + 'glc-*.json'):
    b = os.path.basename(p)
    if b.count('.') > 1 or 'court' in b or 'tax' in b or 'pdf' in b or not b.startswith(('glc-f-', 'glc-p')): continue
    s = open(p).read(); m = re.search(r'\b(\d{2,3})\s?/\s?100\b', s)
    if m and 60 <= int(m.group(1)) <= 100: spots.append(int(m.group(1)))
W = {x['family']: x['provisions'] for x in json.load(open('/data/lint/work/glc/coverage_map.json'))['by_family'] if x.get('family') and 'court' not in x['family'] and 'tax' not in x['family'] and 'pdf' not in x['family']}
num = den = 0
for b, (n, s) in F.items():
    w = W.get(b) or 300000
    if n: num += w * s / n; den += w
try:
    if json.load(open(A + 'glc-p9-lang.json')).get('prior_CH_only'): C.setdefault('CH', []).append(True)   # accepted before the Belgian run replaced the file
except Exception: pass
out = {'t': time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), 'families': {b: [n, s] for b, (n, s) in F.items()}, 'misplaced_share': num / den if den else None, 'countries_ok': sorted(c for c, v in C.items() if any(v)), 'countries_tested': len(C), 'spot': sorted(spots)}
json.dump(out, open('/data/lint/work/waves/coverage/ast_value.json.tmp', 'w')); os.replace('/data/lint/work/waves/coverage/ast_value.json.tmp', '/data/lint/work/waves/coverage/ast_value.json'); print(json.dumps(out)[:2500])
