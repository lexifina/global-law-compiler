# diagnostic interventions, not valid kit submissions
from pathlib import Path as P
import hashlib, gzip, json, collections as C, os
assert __debug__
b=P('proofs/register/masks63.py').read_bytes();assert hashlib.sha256(b).hexdigest()=='5bf108fc7d12fc808583a51809d72ea9bfd519a8a468588c6ec6fc41458b3a63'
exec(compile(b.split(b'# No retrieval')[0],'masks63.py','exec'))
# Intervention: one printed row of encoding, NOT necessarily a source clause.
def edits(t,r):
 if t in ['bands','impossible','outcomes']:fields=['rows']
 elif t in ['countries','limits']:fields=['a','b']
 elif t=='power':fields=['acts','grants']
 elif t=='circle':fields=['steps']
 elif t=='chain':
  for k,v in r['nodes'].items():yield 'node',k,dict(r,nodes={**r['nodes'],k:'unknown'})
  return
 else:
  assert t=='clocks'
  for k in 'ab':
   for item in ['excluded_hours','include_first']:
    if r[k][item]:yield k,item,{**r,k:{**r[k],item:False if item=='include_first' else 0}}
  return
 for k in fields:
  for i in range(len(r[k])):yield k,i,{**r,k:r[k][:i]+r[k][i+1:]}
counts=C.defaultdict(C.Counter);allc=C.Counter();seen=set();result=[];groups=C.defaultdict(set)
for (_,r),box in zip(map(json.loads,gzip.open(p/'records.gz')),map(json.loads,gzip.open(p/'boxes.gz')),strict=True):
 rec=r['receipt'];assert rec==box['receipt'] and rec not in seen;seen.add(rec);q=r['question'];l,h=q['domain'];t=q['template'];rr=q['rules'];c=counts[t];c['records']+=1
 token=H(json.dumps([t,l,h,rr],sort_keys=True,separators=(',',':')).encode());base=mask(t,rr,l,h);key='eligible' if t=='impossible' else 'hit';a=base[key];assert bool(a)==(box['both']=='sat');groups[token].add(bool(a));cases=[]
 for k,i,r2 in edits(t,rr):
  z=mask(t,r2,l,h);m=z[key];diff=a^m;uncertain=z.get('unknown',0)
  if t=='impossible' or (t=='power' and k=='grants'):assert not a&~m
  if (t=='power' and k=='acts') or t=='chain' or (t in ['countries','limits'] and rr.get('mode')=='both'):assert not m&~a
  if t=='bands':assert a&~m==base['overlap']&~z['overlap'] and m&~a==z['gap']&~base['gap']
  if t=='chain':assert uncertain==base['branch:node:'+i] and not diff&~uncertain
  label='unknown' if uncertain else ('unchanged' if not diff else ('local' if bool(a)==bool(m) else ('gain' if m else 'lose')))
  c[label]+=1;c['edits']+=1
  index=lambda v:None if not v else l+(v&-v).bit_length()-1
  cases.append([k,i,label,index(m&~a),index(a&~m),index(uncertain)])
 if cases:c['tested']+=1
 if any(v[2] in ['gain','lose'] for v in cases):c['some_global']+=1
 if any(v[2]=='unchanged' for v in cases):c['some_unchanged']+=1
 if cases and all(v[2]=='unchanged' for v in cases):c['all_unchanged']+=1
 result.append([rec,token,cases])
assert len(seen)==8766 and all(len(s)==1 for s in groups.values())
for t,c in counts.items():
 print(t,*[c[k] for k in ('records','tested','edits','unchanged','local','lose','gain','unknown','some_global','some_unchanged','all_unchanged')]);allc.update(c)
print(allc,len(groups));assert allc['edits']==sum(allc[k] for k in ['unchanged','local','lose','gain','unknown'])
path=p/'drops64.gz';tmp=p/'drops64.new';assert not path.exists()
with gzip.GzipFile(str(tmp),'wb',mtime=0) as f:f.write(json.dumps(dict(summary=counts,total=allc,distinct=len(groups),drops=result),separators=(',',':')).encode())
assert json.load(gzip.open(tmp))['drops']==result;os.replace(tmp,path)
