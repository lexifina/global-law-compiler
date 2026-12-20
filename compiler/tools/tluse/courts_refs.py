"""Read-only: per court shard, count references by resolution/type/cited_as, check spans,
collect docket texts of case citations and the dockets of the decisions held.
usage: courts_refs.py <shard_dir> <job> <tag> <out.json>"""
import sys, os, re, json, gzip, collections
d, job, tag, outf = sys.argv[1:5]
T = d + '/tables/'
def op(n):
    p = T + n
    if os.path.exists(p + '.gz'): return gzip.open(p + '.gz', 'rt')
    return open(p) if os.path.exists(p) else None
def norm(s): return re.sub(r'[\s.]+', '', s).upper()
held = []
f = op('decision.jsonl')
court = None
if f:
    for l in f:
        r = json.loads(l); court = r.get('court_id', court)
        ks = [v for _, v in r.get('official_ids') or []]
        row = (r.get('ext') or {}).get('row') or {}
        if row.get('case_number'): ks.append(row['case_number'])
        held.append([r['tree_id'], r['decision_id'], sorted({norm(k) for k in ks if k})])
cnt = collections.Counter(); cited = collections.Counter(); ex = []
nodes = set()
f = op('node.jsonl')
if f:
    rx = re.compile(r'"node_key":"([^"]+)"')
    for l in f:
        m = rx.search(l)
        if m: nodes.add(m.group(1)[-20:])
blobcache = {}
def txt(s, a, b):
    p = d + '/blobs/' + s
    if s not in blobcache:
        if len(blobcache) > 64: blobcache.clear()
        blobcache[s] = open(p, 'rb').read() if os.path.exists(p) else None
    t = blobcache[s]
    if t is None: return None
    if not (0 <= a < b <= len(t)): return ''
    return t[a:b].decode('utf8', 'replace')
f = op('reference.jsonl')
n = 0
if f:
    for l in f:
        r = json.loads(l); n += 1
        ty = (r.get('ext') or {}).get('type'); ca = r.get('cited_as')
        k = '%s|%s|%s|%s' % (r.get('resolution'), ty, ca, r.get('temporal_mode'))
        cnt[k] += 1
        fk = (r.get('from_key') or '')[-20:]
        if fk not in nodes: cnt['bad:from_key_not_in_tree'] += 1
        sp = r.get('span') or []
        t = txt(*sp) if len(sp) == 3 else None
        if t is None: cnt['bad:no_blob'] += 1
        elif t.strip() == '': cnt['bad:empty_or_out_of_range_span'] += 1
        if t and (ty == 'case' or ca in ('docket', 'reporter')):
            cited[norm(t)] += 1
        if t is not None and len(ex) < 40 and n % 97 == 1:
            ex.append({'ref_id': r['ref_id'], 'res': r.get('resolution'), 'type': ty, 'cited_as': ca,
                       'text': t[:120], 'from_key': r.get('from_key'), 'span': sp})
json.dump({'job': job, 'tag': tag, 'court': court, 'refs': n, 'decisions': len(held), 'counts': cnt,
           'cited': dict(cited), 'held': held, 'ex': ex}, gzip.open(outf, 'wt'))
print('ok', job, tag, n, len(held))
