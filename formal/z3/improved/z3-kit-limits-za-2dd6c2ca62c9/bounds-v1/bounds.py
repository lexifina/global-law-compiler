"""Exact individual guard deletion; no legal interpretation."""
import sys,gzip,json,collections,hashlib
from pathlib import Path as P
assert __debug__ and sys.argv[1:] in (['stage'],['check'])
assert hashlib.sha256(P('../manifest.jsonl').read_bytes()).hexdigest()=='84833472c38cfc251e1231663789dc1b4da8f1985ea5d47ae8fa0b867ea133ea'
rows=json.load(gzip.open('../sources.json.gz'))['rows'];ids=P('../ids').read_text().splitlines()
results=[];n=collections.Counter()
for r,i,rec in zip(rows,ids,map(json.loads,open('../plain.jsonl')),strict=True):
 assert i==r['id']==rec['id'];lo,hi=r['domain'];z=r['rules']
 a,b=[z[k][0][0] for k in 'ab'];assert z['a']==[[a,a]] and z['b']==[[b,b]] and lo<min(a,b)<=max(a,b)<hi
 target=[{u for left,right in spans for u in range(left,right+1)} for spans in rec['result']]
 def directed(s,t,l,h):
  # XOR only possible on {s,t}, including on unbounded axes
  return [{v for v in {s,t} if v==u and v!=w and (l is None or l<=v) and (h is None or v<=h)} for u,w in [(s,t),(t,s)]]
 def fmt(pair):return [sorted(x) for x in pair]
 assert target==directed(a,b,lo,hi) and any(target)==rec['hit']
 row=dict(id=i,ordered=[lo<=hi,*[z[k][0][0]<=z[k][0][1] for k in 'ab']],baseline=fmt(target))
 assert all(row['ordered']);n['order_implied']+=sum(row['ordered'])
 for name,l,h,edge,inside in [('lower',None,hi,lo,lo+1),('upper',lo,None,hi,hi-1)]:
  deleted=directed(a,b,l,h);assert target==deleted
  # Exclude original endpoint. A strictness bug is invisible on all historical assignments.
  strict=(lo+1,hi) if name=='lower' else (lo,hi-1)
  assert directed(a,b,*strict)==target
  # Positive sensitivity control under an edge mark, then the adjacent excluded integer.
  outside=2*edge-inside
  assert directed(edge,inside,lo,hi)==[{edge},{inside}]
  assert directed(edge,inside,*strict)==[set(),{inside}]
  assert directed(outside,inside,lo,hi)==[set(),{inside}]
  assert directed(outside,inside,l,h)==[{outside},{inside}]
  # Change global answer as well with BOTH controls outside, not a syntax/type failure.
  farther=2*outside-edge
  assert directed(outside,farther,lo,hi)==[set(),set()]
  assert directed(outside,farther,l,h)==[{outside},{farther}]
  row[name]=dict(after_deletion=fmt(deleted),strict=fmt(target),edge_control=[edge,inside],
    release_control=[outside,inside],hit_control=[outside,farther],
    replay=f'Both marks {outside} and {farther} lie outside the supplied range. Removing just the {name} guard admits both, the first for A alone and the second for B alone.')
  n['redundant_bound']+=1;n['strict_hidden']+=1;n['endpoint_control']+=1;n['release_control']+=1;n['global_flip_control']+=1
 results.append(row)
raw=gzip.compress(b''.join((json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode() for v in results),mtime=0)
p=P('guards.jsonl.gz')
if sys.argv[1]=='stage':
 with p.open('xb') as f:f.write(raw)
else:assert p.read_bytes()==raw
print('Guards',len(results),dict(n))
