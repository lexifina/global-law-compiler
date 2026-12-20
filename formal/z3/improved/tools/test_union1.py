"""Small exhaustive controls + exact question census."""
from union_limits1 import compute,options
from itertools import product,combinations_with_replacement as cr
from pathlib import Path
import gzip,json,hashlib,sys,collections
assert __debug__
# Check the cell membership generator against bounded exhaustive search,
# including outside the box and the same point as a single fixed endpoint.
small=range(-1,2);pairs=list(cr(small,2));cases=0
for (a,b),x,L,R in product(pairs,small,[0,1],[0,1]):
 d=options(x,a,b,L,R);out={u<=x<=v for u,v in cr(range(-2,3),2) if (not L or a==u) and (not R or b==v)}
 assert set(d)==out
 for y,(u,v) in d.items():assert u<=v and (not L or u==a) and (not R or v==b) and y==(u<=x<=v)
 cases+=1
# Synthetic unions: empty, split, overlapping, touching, duplicate, clipped.
unions=[t for j in range(3) for t in cr(pairs,j)];tests=0
for (l,h),A,B in product(pairs,unions,unions):
 def points(cells):return {x for x in range(l,h+1) if any(a<=x<=b for a,b in cells)}
 for m,ref in [('either',points(A)^points(B)),('a_only',points(A)-points(B))]:
  z=compute(l,h,m,A,B);assert points(z)==ref and sum(v-u+1 for u,v in z)==len(ref)
  assert all(l<=u<=v<=h for u,v in z) and all(b+1<c for (a,b),(c,d) in zip(z,z[1:]));tests+=1
rows=json.load(gzip.open('sources.json.gz'))['rows'];seen={};acts=collections.Counter();cc=collections.Counter()
lines=['original_id\tcc\tdoc_id\tsecond_id\tquestion_sha\tfirst_same_question\tstatus']
for r in rows:
 q=r['question'];key=hashlib.sha256(json.dumps(q,sort_keys=True,separators=(',',':')).encode()).hexdigest();i=r['id']
 x=q['doc'];y=q['second'] or {};country=x['cc'];cc[country]+=1
 for doc in [x,y]:
  if doc:acts[doc['cc'],doc['act_id']]+=1
 lines.append('\t'.join([i,country,x['act_id'],y.get('act_id',''),key,seen.get(key,''),'complete:retired']))
 seen.setdefault(key,i)
def emit(name,ls):
 assert all('\n' not in v for v in ls);data=('\n'.join(ls)+'\n').encode();p=Path(name)
 if sys.argv[1]=='stage':
  with p.open('xb')as f:f.write(data)
 else:assert p.read_bytes()==data
emit('completion-items.tsv',lines);emit('completion-acts.tsv',['cc\tact_id\treferences\tquestion_status']+[f'{c}\t{k}\t{n}\tcomplete:retired'for (c,k),n in sorted(acts.items())]);print(cases,'cell tests',tests,'union tests',len(seen),'distinct questions',len(acts),'act keys',sum(acts.values()),'references',len(cc),'cc')
