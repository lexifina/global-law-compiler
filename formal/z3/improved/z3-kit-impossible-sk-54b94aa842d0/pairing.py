"""Probe held pair identity, NOT a legal/text match.
One representative per ordered label pair; compare every second-slot substitution.
"""
import collections as C, gzip,json,sys
sys.path.insert(0,'../tools')
from impossible1 import meet
assert __debug__
rows=[r for r in json.load(gzip.open('sources.json.gz'))['rows'] if r['second']]
by_pair=C.defaultdict(list)
for r in rows:
 p,q=r['doc'],r['second'];assert (p['cc'],q['cc'],q['lang'])==('sk','eu','en')
 assert r['domain']==[0,739967] and r['rules']['rows'][0]==[739966]*2 and r['rules']['rows'][1][0]==0
 by_pair[p['prov_id'],q['prov_id']].append(r)
reps=[]
for pair,rs in sorted(by_pair.items()):
 a=rs[0];reps.append(a)
 assert all(all(r[k]==a[k] for k in ['doc','second','rules','domain']) for r in rs)
assert len(rows)==14 and len(reps)==7
assert len({a['second']['act_id'] for a in reps})==6
counts=C.Counter()
def swap(a,b):
 p,q=a['doc'],b['second'];ca,cb=(r['rules']['rows'][1] for r in [a,b])
 # Ground truth: second-slot identity in the frozen inventory, NOT whether texts differ.
 different=a['second']!=q
 assert different==(a["second"]["prov_id"]!=q["prov_id"])
 same_pair=(q["prov_id"]==a["second"]["prov_id"]) if a["unit"]=="calendar ordinal" else p['prov_id'].endswith('a') and q['prov_id']==p['prov_id'][:-1]+'b'
 unchanged=[meet(*a['domain'],*a['rules']['rows'][0],*c) for c in (ca,cb)]
 assert unchanged==[None,None] and same_pair== (not different)
 same_digest=a['second']['sha']==q['sha']
 assert different or (same_digest and ca==cb)
 kind=('control' if not different else 'same_hash_diff_end' if same_digest and ca!=cb else 'same_hash_same_end' if same_digest else 'same_end' if ca==cb else 'different_end')
 counts[kind]+=1
 return [b['id'],kind,ca[1],cb[1]]
for a in reps:
 print(json.dumps(dict(ids=sorted(x['id'] for x in by_pair[a['doc']['prov_id'],a['second']['prov_id']]),
                  swaps=[swap(a,b) for b in reps]),sort_keys=True))
assert counts['control']==9 and sum(counts.values())==49
print('ordered join stress',dict(counts),file=sys.stderr)
