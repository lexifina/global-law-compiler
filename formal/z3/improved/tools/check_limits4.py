"""Finite pair oracle independent of probes implementation.
Exhaustive ordered pairs rather than free-coordinate counts. Compare typed evidence, cores and reviewers.
"""
from pathlib import Path as P
import json,sys,gzip,itertools,collections
assert __debug__ and sys.argv[1:] in (['stage'],['check'])
def read(name):return map(json.loads,open(name,'rb'))
def save(name,b):
 if sys.argv[1]=='stage':
  with open(name,'xb') as f:f.write(b)
 else:assert P(name).read_bytes()==b
ids=P('ids').read_text().splitlines();cnt=collections.Counter();first=set();second=set();slots='a0_from a0_to b0_from b0_to'.split()
source=json.load(gzip.open('sources.json.gz'))['rows'];masks=json.load(gzip.open('necessity.json.gz'))
notes=map(json.loads,gzip.open('probes.json.gz'));manifest=read('manifest.stage' if sys.argv[1]=='stage' else 'manifest.jsonl')
summary=['id\tcc\tsecond_cc\tunit\tstatus\tglobal+worked\t+twin\t+direction\t+witnesses\tmin_hit_masks\tmin_table_mask\tsurplus_locks']
for i,s,z,p,r,q,m in zip(ids,source,notes,read('plain.jsonl'),read('reviews.jsonl'),read('official.jsonl'),manifest,strict=True):
 assert all(o['id']==i for o in (s,z,p,r,q)) and m['original_id']==i
 assert m['record_hash']==s['record_hash'] and m['plain_key']==p['key']==r['evidence']
 assert m['cc']==s['cc']==s['doc']['cc'] and m['second_cc']==s['second_cc']==s['second']['cc'] and m['unit']==s['unit']
 first.add(m['cc']);second.add(m['second_cc'])
 assert m['gates']['verified']==q['verified']==['L012'] and not any(q['points'].values())
 assert m['original_codes']==q['original'] and not m['excellent_before'] and not m['excellent_after'] and m['new_id'] is None
 assert r['reviewer']==P('reviewer').read_text().strip() and all(r['defects'][f'L{v:03}'] for v in range(1,20))
 assert set(r['angles'])==set('faithfulness scope reuse generality robustness'.split()) and set(r['angles'].values())=={'block','changes needed'}
 l,h=s['domain'];a,b=[s['rules'][k][0][0] for k in 'ab'];t,u=[s['twin']['rules'][k][0][0] for k in 'ab']
 e=s['twin']['x'];hit=s['attack']['global_hit'];D=range(l,h+1); known=(t!=a,u!=b);cnt['enumerated']+=len(D)**2
 W={s['attack']['example'],s['lift']['w']}-{None};assert sorted(W)==z['witnesses']
 pairs=[];unknown=set();fixed=set();patch=set();target=set()
 for c,d in itertools.product(D,repeat=2):
  if (c!=d)!=hit:continue
  support={c,d} if c!=d else set()
  if any((x in support)!=v for x,v in s['worked']):continue
  pairs.append((c,d));target.add(tuple(sorted(support)))
  if (c==t)==(d==u) or ((e in support)==([t,u].count(e)==1)):continue
  unknown.add((c,d))
  if W<=support:fixed.add((c,d))
  if known==(c!=t,d!=u):patch.add((c,d))
 cnt['supports']+=len(target);cnt['pairs']+=len(pairs)
 assert len(pairs)==z['pairs'] and tuple(z['alternative']) in pairs
 assert set(map(tuple,z['unknown_side']))==unknown and set(map(tuple,z['unknown_side_w']))==fixed
 assert len(patch)==z['given_twin'] and patch & fixed=={(a,b)} and z['given_witnesses']==1
 assert fixed==({(a,b),(b,a)} if hit else {(t,t),(u,u)})
 assert not z['fixed_alternative'] or tuple(z['fixed_alternative']) in patch-{(a,b)}
 active={a}^{b};assert p['opposite'] in D and p['opposite'] not in active
 for bound,cut in [('lower',l),('upper',h)]:
  g=z['guards'][bound];assert g['deleted']==[sorted(active&{j}) for j in (a,b)]
  assert g['strict']==[sorted((active-{cut})&{j}) for j in (a,b)]
 test=masks[p['key']];stable={int(k) for k,v in test['tests'].items() if v['changed_table'] is None}
 minimal=sorted(k for k in stable if not any(j!=k and j&k==j for j in stable))
 assert minimal==test['minimal_table_masks'];cnt['table_mask_'+str(minimal[0])]+=1
 surplus=[]
 if not hit:
  assert test['minimal_hit_masks']==minimal
  surplus=[k for j,k in enumerate(slots) if not minimal[0]&(1<<j)]
  assert set(surplus)=={k for k,v in s['lift']['drop'].items() if v=='unsat'}
  cnt['oversized']+=bool(surplus);cnt['surplus']+=len(surplus)
 summary.append('\t'.join(map(str,[i,s['cc'],s['second_cc'],s['unit'],m['status'],len(pairs),len(unknown),len(patch),len(patch&fixed),p['minimal_hit_masks'],minimal[0],','.join(surplus)])))
assert cnt['supports']==json.load(open('probe_counts.json'))['distinct_supports_after_worked']
save('scope.tsv',('\n'.join(summary)+'\n').encode());print('Ordered pairs, primary/secondary tags',len(first),len(second),dict(cnt))
