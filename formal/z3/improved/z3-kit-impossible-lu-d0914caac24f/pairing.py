"""Extend IT via DE pair probe to shared register rows.
Packet suffix is a naming test only. For metadata, test the reference join
and locator separately. Both are blind to whether a rule really applies.
"""
import collections as C,gzip,json,sys
sys.path.insert(0,'../tools')
from impossible1 import meet
assert __debug__
held={r['id']:r['second'] for r in map(json.loads,open('register.jsonl')) if 'second' in r}
rows=[r for r in json.load(gzip.open('sources.json.gz'))['rows'] if r['second']]
by_pair=C.defaultdict(list)
for r in rows:
 p,q=r['doc'],r['second'];assert (p['cc'],q['cc'],q['lang'])==('lu','eu','en')
 assert r['domain']==[0,739967] and r['rules']['rows'][0]==[739966]*2 and r['rules']['rows'][1][0]==0
 if r['id'] in held:
  t=held[r['id']];assert t['ordinal']==r['rules']['rows'][1][1]
  assert (t['sha'],t['span'],t['label'])==(q['sha'],[q['start'],q['end']],q['prov_id'])
 else:assert r['unit']=='civil day ordinal'
 by_pair[p['prov_id'],q['prov_id']].append(r)
reps=[]
for pair,rs in sorted(by_pair.items()):
 a=rs[0];reps.append(a)
 assert all(all(r[k]==a[k] for k in ['doc','second','rules','domain']) for r in rs)
assert len(rows)==49 and len(reps)==23 and len(held)==4
counts=C.Counter()
def swap(a,b):
 p,q=a['doc'],b['second'];ca,cb=(r['rules']['rows'][1] for r in [a,b])
 different=a['second']!=q
 if a['id'] not in held:
  match=p['prov_id'].endswith('a') and q['prov_id']==p['prov_id'][:-1]+'b'
 else:
  t=held[a['id']];match=q['act_id']==t['key']
  assert match==((q['sha'],[q['start'],q['end']])==(t['sha'],t['span']))
 unchanged=[meet(*a['domain'],*a['rules']['rows'][0],*c) for c in (ca,cb)]
 assert unchanged==[None,None] and match==(not different)
 same_digest=a['second']['sha']==q['sha']
 if different and same_digest:
  assert ca==cb and a['id'] not in held and b['id'] not in held
 kind=('self' if a is b else 'shared_slot' if not different else 'same_packet_hash' if same_digest else 'same_end' if ca==cb else 'different_end')
 counts[kind]+=1
 return [b['id'],kind,ca[1],cb[1]]
for a in reps:
 print(json.dumps(dict(ids=sorted(x['id'] for x in by_pair[a['doc']['prov_id'],a['second']['prov_id']]),
                  swaps=[swap(a,b) for b in reps]),sort_keys=True))
assert counts==dict(self=23,shared_slot=2,same_packet_hash=14,same_end=16,different_end=474)
print('ordered join stress',dict(counts),file=sys.stderr)
