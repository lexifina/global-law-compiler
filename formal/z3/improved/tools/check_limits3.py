"""Cross-check identification by equivalence classes, including either intervention side."""
import collections as C,json,gzip,itertools as I,sys
from pathlib import Path as P
assert __debug__ and sys.argv[1:] in (['stage'],['check'])
def read(f):return map(json.loads,open(f+'.jsonl'))
ids=P('ids').read_text().splitlines();assert len(ids)==len(set(ids))
source=json.load(gzip.open('sources.json.gz'))['rows'];masks=json.load(gzip.open('necessity.json.gz'))
notes=map(json.loads,gzip.open('probes.json.gz'));cnt=C.Counter()
manifest=read('manifest') if sys.argv[1]=='check' else map(json.loads,open('manifest.stage'))
rows=['original_id\tunit\tstatus\tresult\toriginal_codes\tminimal_table_mask\tworked_pairs\twith_twin_and_side\tplus_witnesses\tplus_witnesses_unknown_side']
for i,s,z,p,r,q,m in zip(ids,source,notes,read('plain'),read('reviews'),read('official'),manifest,strict=True):
 assert all(o['id']==i for o in (s,z,p,r,q)) and m['original_id']==i
 assert m['record_hash']==s['record_hash'] and m['plain_key']==p['key']==r['evidence']
 assert m['gates']['verified']==q['verified']==['L012'] and not any(q['points'].values())
 assert m['original_codes']==q['original'] and not m['excellent_before'] and not m['excellent_after'] and m['new_id'] is None
 assert r['reviewer']==P('reviewer').read_text().strip() and all(r['defects'][f'L{v:03}'] for v in range(1,20))
 assert set(r['angles'])==set('faithfulness scope reuse generality robustness'.split()) and set(r['angles'].values())=={'block','changes needed'}
 l,h=s['domain'];a,b=[s['rules'][k][0][0] for k in 'ab'];t,u=[s['twin']['rules'][k][0][0] for k in 'ab']
 e=s['twin']['x'];(x,v),(y,w)=s['worked'];hit=s['attack']['global_hit'];D=range(l,h+1)
 def tag(k):return (k==x)+2*(k==y)
 bins=C.Counter(map(tag,D));target=v+2*w;total=0
 for (j,n),(k,o) in I.product(bins.items(),repeat=2):
  if j^k!=target:continue
  diagonal=n if j==k else 0
  total+=n*o-diagonal if hit else diagonal
 assert total==z['pairs']>1
 # Vary which coordinate changed. Test probes, twin flip, global and stored witness points separately.
 side=int(t==a);assert (b==u)!=bool(side)
 witnesses=set([s['attack']['example'],s['lift']['w']])-{None};assert sorted(witnesses)==z['witnesses']
 hist=set();both=set();weak=set()
 for k in D:
  for j,(c,d) in enumerate(((k,u),(t,k))):
   if (c,d)==(t,u) or (c!=d)!=hit or (tag(c)^tag(d))!=target:continue
   if sum(z0==e for z0 in (c,d,t,u))%2==0:continue
   if j==side:weak.add((c,d))
   if not all([c,d].count(xx)==1 for xx in witnesses):continue
   both.add((c,d))
   if j==side:hist.add((c,d))
 assert len(weak)==z['given_twin'] and len(hist)==z['given_witnesses'] and hist=={(a,b)}
 assert both==({(a,b),(b,a)} if hit else {(t,t),(u,u)});cnt['unknown_side_alternatives']+=len(both)-1
 assert not z['fixed_alternative'] or tuple(z['fixed_alternative']) in weak-hist
 # Compare clipped actual sets against release/strict entries without the interval library.
 active={a}^{b};assert p['opposite'] in D and p['opposite'] not in active
 for bound,cut in [('lower',l),('upper',h)]:
  g=z['guards'][bound];assert g['deleted']==[sorted(active&{j}) for j in (a,b)]
  assert g['strict']==[sorted((active-{cut})&{j}) for j in (a,b)]
 test=masks[p['key']];changed={int(k) for k,v in test['tests'].items() if v['changed_table'] is not None}
 stable=set(range(16))-changed
 minimal=sorted(k for k in stable if not any(j!=k and j&k==j for j in stable))
 assert minimal==test['minimal_table_masks'];cnt['table_mask_'+str(minimal[0])]+=1
 rows.append('\t'.join(map(str,[i,m['unit'],'complete',m['status'],' '.join(q['original']),minimal[0],total,len(weak),len(hist),len(both)])))
raw=('\n'.join(rows)+'\n').encode()
if sys.argv[1]=='check':assert P('scope.tsv').read_bytes()==raw
else:
 with open('scope.tsv','xb') as f:f.write(raw)
print('Class and coverage checks',len(ids),dict(cnt))
