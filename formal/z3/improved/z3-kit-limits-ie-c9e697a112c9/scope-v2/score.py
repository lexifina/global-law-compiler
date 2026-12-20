"""Reveal labels after both judgments; join per-ID status."""
import sys,json,hashlib,gzip,collections,re
from pathlib import Path as P
assert __debug__ and sys.argv[1:] in (['stage'],['check'])
def read(n):return json.load(gzip.open(n+'.gz'))
def lines(n):return map(json.loads,open('../'+n+'.jsonl'))
def h(b):return hashlib.sha256(b).hexdigest()
def save(n,b):
 if sys.argv[1]=='stage':
  with open(n,'xb') as f:f.write(b)
 else:assert P(n).read_bytes()==b
ids=P('../ids').read_text().splitlines();assert len(set(ids))==len(ids)==259
assert h(P('../ids').read_bytes())=='c9e697a112c9bc32ca7be53301f2f8d0780ae1f002b3c02ef3faa4f6fb76055f'
assert h(P('../SHA256SUMS').read_bytes())=='a7650083b3d72fa75aeee4c71f33634666971a7db561d67087bde7a4fbcc7baf'
cards,truth,guesses=map(read,['cards','key','predictions']);assert cards.keys()==truth.keys()==guesses.keys()
lookup=collections.defaultdict(dict);metrics=collections.Counter();categories=collections.Counter()
for token,(i,label) in truth.items():
 assert label not in lookup[i];lookup[i][label]=token
assert set(ids)==set(lookup)
table=['id\tfamily\tprimary\tsecondary\tact_A\tact_B\tprovision_A\tprovision_B\tsection\tunit\tA\tB\tanchor_check\tquality_v3\tL001_L019\tfive_angles\tfree_constants_drop_locks\tclean_fault_twin_swap\treplay\tmasked_review\tdisposition\tstatus']
sources=read('../sources.json')['rows'];notes=map(json.loads,gzip.open('../probes.json.gz'))
dates={c['id']:c for c in json.load(open('../date_trials.json'))['calendar']}
for i,r,m,p,v,q,z,n in zip(ids,sources,lines('manifest'),lines('plain'),lines('reviews'),lines('official'),read('../refs.json'),notes,strict=True):
 assert all(t['id']==i for t in [r,p,v,q,z,n]) and m['original_id']==i
 assert m['status']=='retired' and m['new_id'] is None and m['why'] and m['change']
 assert q['version']=='v3' and q['family']=='kit:limits' and m['gates']['failed']==q['failed'] and m['points']==q['points']
 assert m['before_q']==m['after_q']==q['q']==0 and not (q['excellent'] or m['excellent_after'] or m['excellent_before'])
 assert all(v['defects'][f'L{k:03}'] for k in range(1,20)) and len(v['angles'])==5
 assert p['twin_flip'] and p['plain'] and p['synthetic']['prose'] and n['replay'] and len(n['unknown_side_w'])==2
 assert p['erased_at_l']['hit']!=p['erased_at_l']['miss']
 a,b=[r['rules'][k][0][0] for k in 'ab'];x,y=r['doc'],r['second'];u=r['unit'];cc=y['cc'];packet=x['part']=='packet'
 assert x['cc']=='ie' and y['part']==x['part'] and packet==('L018' in m['original_codes'])
 if packet:
  assert z['blocked'];anchor='input only: virtual packet'
  if cc=='ie':section='packet '+r['scope'].split(' for ')[1].split(' at character')[0]
  else:
   assert i in dates and dates[i]['all_fit'];month='-'.join(dates[i]['scope_month']);assert month in r['scope']
   section='packet '+(r['scope'].split()[2] if cc=='ch' else 'adoption')+' '+month
 else:
  assert cc=='ie' and x['act_id']==y['act_id'];anchor='held digits: '+z['edge']
  section=x['act_id'].split('/')[-1]+' '+r['scope'].split()[4]
 categories[cc,section,a!=b]+=1
 assert set(lookup[i])=={'silent','flip','stable','stable0'}
 for label,token in lookup[i].items():
  c=cards[token];assert c['box']==r['domain'];k=c['kind'];assert k==('record' if packet else 'digit')
  if packet:assert c['source']==[[a,a],[b,b]]
  else:
   for source,d,s in zip(c['source'],[x,y],['english','irish'],strict=True):
    num=z[s]['nums'][z[s]['selected']];assert source==[d['file'],d['sha'],num['char']]
  f,g=map(int,c['marks']);fault=(a,b)!=(f,g);global_flip=(a==b)!=(f==g)
  assert fault==(label in ['silent','flip']) and global_flip==(label=='flip')
  if label=='silent':assert {a}^{b}=={f}^{g} and a!=f and b!=g
  for j,guess in zip(['xor','fields'],guesses[token],strict=True):
   outcome=('TP' if guess else 'FN') if fault else ('FP' if guess else 'TN')
   metrics[k,j,outcome]+=1
 row=[i,q['family'],x['cc'],cc,x['act_id'],y['act_id'],x['prov_id'],y['prov_id'],section,u,str(a),str(b),anchor]+['complete']*7+[m['status'],'complete']
 assert len(row)==len(table[0].split('\t')) and not any('\t' in val or '\n' in val for val in row);table.append('\t'.join(row))
for k,size in [('record',19),('digit',240)]:
 for j in ('xor','fields'):
  tp,fn,tn,fp=[metrics[k,j,t] for t in ('TP','FN','TN','FP')]
  print(k,j,'TP FN TN FP',tp,fn,tn,fp);assert tn==size*2 and fp==0 and tp+fn==size*2 and fn==(size if j=='xor' else 0)
for cc,s in sorted({(cc,s) for cc,s,b in categories}):print('equal/unequal',cc,s,categories[cc,s,False],categories[cc,s,True])
save('STATUS.tsv',('\n'.join(table)+'\n').encode());print('complete',len(table)-1)
