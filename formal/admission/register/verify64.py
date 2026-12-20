# verify diagnostic changes against replay, time reuse
from pathlib import Path as P
import hashlib, gzip,json,collections as C,time
assert __debug__
b=P('proofs/register/drops64.py').read_bytes();assert hashlib.sha256(b).hexdigest()=='b9f2957b77702ade7a0bd34774bc58431ee68d92036153031d791c73014ea0eb'
exec(compile(b.split(b'counts=C.defaultdict')[0],'drops64.py','exec'))
from formal.replay import replay
raw=(p/'drops64.gz').read_bytes();assert H(raw)=='0bfee1a2fd7e26075fbfc0e0a07c8471c0c033fd62bab65fa4e49ff8a3edbb65'
source=[r for _,r in map(json.loads,gzip.open(p/'records.gz'))];rows=json.loads(gzip.decompress(raw))['drops'];cases=[];c=C.Counter();same=C.Counter();flats=C.Counter();empty=C.Counter();dead=C.Counter();custom=C.Counter();labeled=[]
for r,(rec,token,probes) in zip(source,rows,strict=True):
 assert rec==r['receipt'];q=r['question'];l,h=q['domain'];t=q['template'];rr=q['rules'];k='eligible' if t=='impossible' else 'hit';cases.append([t,l,h,rr]);a=replay(t,rr,[l,h])[0];labeled.append(bool(a[k]))
 assert H(json.dumps(cases[-1],sort_keys=True,separators=(',',':')).encode())==token
 if probes and all(v[2]=='unchanged' for v in probes):
  flats[(t,bool(a[k]))]+=1
  if not any(a.get(j) for j in ['both','a_only','b_only','hit']):empty[t]+=1
 for (field,index,variant),(f,i,label,plus,minus,unk) in zip(edits(t,rr),probes,strict=True):
  assert field==f and index==i;out=replay(t,variant,[l,h])[0];bits=mask(t,variant,l,h);assert set(out)==set(bits)
  for name,spans in out.items():assert bits[name]==sum(((1<<(hi-lo+1))-1)<<(lo-l) for lo,hi in spans)
  def first(A,B):
   for lo,hi in A:
    for left,right in B:
     if left<=lo<=right:lo=right+1
    if lo<=hi:return lo
  x=out[k];y=a[k];u=out.get('unknown',[]);assert [plus,minus,unk]==[first(x,y),first(y,x),first(u,[])]
  expected='unknown' if u else 'unchanged' if x==y else 'local' if bool(x)==bool(y) else 'gain' if x else 'lose';assert expected==label;c[label]+=1
  if label=='unchanged':
   other=any(a[j]!=out[j] for j in a if not j.startswith(('branch:','fallback:','win:')));same[t,other]+=1
   if t=='outcomes' and not a['win:'+str(i)]:dead[t]+=1
  if t in ('power','outcomes') and out['silent']!=a['silent']:custom[t,label]+=1
print(c,same,flats,dead,custom)
assert sum(c.values())==17707
# Four paired in-process, pre-loaded trials. Exactly one kit.replay call per key on miss.
for turn in range(4):
 for cache in ([False,True] if turn%2==0 else [True,False]):
  seen={};out=[];start=time.process_time_ns()
  for row in cases:
   t,l,h,r=row
   if cache:key=json.dumps(row,sort_keys=True,separators=(',',':'))
   if cache and key in seen:sign=seen[key]
   else:
    sign=bool(replay(t,r,[l,h])[0]['eligible' if t=='impossible' else 'hit'])
    if cache:seen[key]=sign
   out.append(sign)
  ns=time.process_time_ns()-start;print(turn,cache,len(seen),ns);assert out==labeled and len(seen)==1136*int(cache)
