"""Internal plain-check parameter identifiability, never law readings."""
import json,gzip,sys,collections,hashlib
from pathlib import Path
assert __debug__ and sys.argv[1:] in (['stage'],['check'])
def put(f,v):
 b=''.join(json.dumps(x,sort_keys=True,separators=(',',':'))+'\n' for x in v).encode()
 if sys.argv[1]=='stage':
  with open(f,'xb') as fp:fp.write(b)
 else:assert Path(f).read_bytes()==b

def shape(r,rows):
 l,h=r['domain'];(a,b),(c,d)=rows
 assert l<=a<=b<=h and l<=c<=d<=h
 if r['unit'] in ('table row','calendar ordinal','civil day ordinal'):
  assert a==b and c==l;return 'point',[a,d]
 if r['unit']=='hour':
  assert a==l and d==h;return 'reverse',[b,c]
 assert b==h and c==l;return 'forward',[a,d]
def decode(mode,l,h,z):
 a,b=z
 if mode=='point':return [[a,a],[l,b]]
 if mode=='reverse':return [[l,a],[b,h]]
 assert mode=='forward';return [[a,h],[l,b]]
def support(mode,z):
 a,b=z
 if mode=='reverse':a,b=b,a
 return None if a>b else (a,a if mode=='point' else b)
def hit(x,s):return s is None or x<s[0] or x>s[1]
def gap(a,b):
 if a==b:return None
 return next(x for x in sorted(set((a or ())+ (b or ()))) if hit(x,a)!=hit(x,b))
def setat(z,j,x):return [x,z[1]] if j==0 else [z[0],x]
def partitions(l,h,marks):
 cuts=sorted({l,h+1,*marks,*(x+1 for x in marks)})
 assert min(cuts)==l and max(cuts)==h+1
 return [(x,y-1) for x,y in zip(cuts,cuts[1:])]
# For the role that changes between original and twin, vary only the original.
# For the shared role, change both equally. Preserve both signs and probe labels
# on BOTH sides at the union of worked and swap points, including implicit ones.
def axis(mode,l,h,orig,twin,j,xs):
 expected=[support(mode,z) for z in (orig,twin)]
 def observe(ss):return [(bool(s),*[hit(x,s) for x in xs]) for s in ss]
 baseline=observe(expected);shared=orig[j]==twin[j];out={}
 def classify(k):
  z=setat(orig,j,k);t=setat(twin,j,k) if shared else twin
  actual=[support(mode,v) for v in (z,t)]
  if observe(actual)!=baseline:return 'caught'
  if k==orig[j]:return 'control'
  if expected[0]!=actual[0]:return 'original_delta'
  if expected[1]!=actual[1]:return 'twin_only_delta'
  return 'both_masked'
 for a,b in partitions(l,h,orig+twin+xs):
  label=classify(a);assert classify(b)==classify((a+b)//2)==label
  if label not in out:out[label]={'n':0,'cells':[]}
  rec=out[label];rec['n']+=b-a+1;rec['cells'].append([a,b])
  if 'example' in rec or label in ('control','caught'):continue
  z=setat(orig,j,a);t=setat(twin,j,a) if shared else twin
  m,n=[support(mode,v) for v in (z,t)];w=gap(expected[0],m);u=gap(expected[1],n)
  before,after=[decode(mode,l,h,v)[j] for v in (orig,z)]
  y=gap(tuple(before),tuple(after));assert y is not None
  words=f'Changing row {j+1} from {before} to {after} changes that row at {y}.'
  if w is not None:words+=f' The original conjunction changes at {w}.'
  elif u is not None:words+=f' Only the twin conjunction changes, for example at {u}.'
  else:words+=' Neither conjunction changes on any tick.'
  rec['example']=dict(value=a,original_point=w,twin_point=u,row_point=y,words=words)
 assert sum(o['n'] for o in out.values())==h-l+1 and out['control']['n']==1
 return dict(role=j,shared=shared,classes=out)
# Independent count by inversion. Keep k if each currently live sample is inside
# the moving row, and each dead sample inside the fixed row stays outside the
# moving one. Global nonemptiness iff moving row touches fixed row. Check also
# exactly when the entire intersection is preserved, not just the sampled bits.
def verify(mode,l,h,j,rows,xs,o):
 shared=rows[0][j]==rows[1][j];assert shared==o['shared']
 def touches(pair):
  x,y=pair
  if mode=='point' and j==0:return x,y
  if (mode=='forward' and j==0) or (mode=='reverse' and j==1):return l,y
  return x,h
 lo,hi=l,h;excluded=set();same=[]
 def restrict(pair,live):
  nonlocal lo,hi
  a,b=touches(pair)
  if live:lo,hi=max(lo,a),min(hi,b)
  elif a==l:lo=max(lo,b+1)
  elif b==h:hi=min(hi,a-1)
  else:
   assert a==b;excluded.add(a)
 for idx,r in enumerate(rows):
  if idx and not shared:same.append((l,h));continue
  fixed=r[1-j];moving=r[j];u,v=fixed;p,q=moving
  live=p<=v and u<=q;restrict(fixed,live)
  for x in xs:
   if u<=x<=v:restrict([x,x],p<=x<=q)
  if not live:same.append((l,h))
  elif mode=='point' and j==0:same.append((p,p))
  elif touches([h,h])==(l,h):same.append((l,u) if p<=u else (p,p))
  else:same.append((v,h) if q>=v else (q,q))
 def count(a,b):return max(b-a+1,0)-sum(a<=x<=b for x in excluded)
 def eq(n):return count(max([lo]+[a for a,b in same[:n]]),min([hi]+[b for a,b in same[:n]]))
 expected=dict(caught=h-l+1-eq(0),control=1,original_delta=eq(0)-eq(1),twin_only_delta=eq(1)-eq(2),both_masked=eq(2)-1)
 assert {k:v['n'] for k,v in o['classes'].items()}=={k:n for k,n in expected.items() if n},(rows,o,expected)
 for k,v in o['classes'].items():
  if 'example' not in v:continue
  e=v['example'];y=e['row_point']
  def member(row,x):return row[0]<=x<=row[1]
  for idx,r in enumerate(rows):
   if idx and not shared:continue
   old=r[j];new=[e['value'],e['value']] if mode=='point' and j==0 else [e['value'],h] if touches([h,h])==(l,h) else [l,e['value']]
   assert member(old,y)!=member(new,y)
   x=e['twin_point' if idx else 'original_point']
   if x is not None:assert member(old,x)!=member(new,x) and member(r[1-j],x) and x not in xs

def review(r,p):
 assert r['id']==p['id'];l,h=r['domain'];assert l<h
 rows=[v['rules']['rows'] for v in (r,r['twin'])];(mode,z),(other,t)=[shape(r,v) for v in rows]
 assert mode==other and [decode(mode,l,h,v) for v in (z,t)]==rows
 assert sum(x!=y for x,y in zip(z,t))==1
 assert [list(s) if s else None for s in [support(mode,z),support(mode,t)]]==[p['intersection'],p['twin']]
 xs=sorted({x for x,y in r['worked']}|{r['twin']['x']});assert len(xs)==2
 axes=[axis(mode,l,h,z,t,j,xs) for j in (0,1)]
 for j,o in enumerate(axes):verify(mode,l,h,j,rows,xs,o)
 return dict(id=r['id'],mode=mode,anchors=xs,axes=axes)
rows=json.load(gzip.open('sources.json.gz'))['rows'];stats=collections.Counter();result=[]
for r,p in zip(rows,map(json.loads,open('plain.jsonl')),strict=True):
 a=review(r,p);result.append(a);stats[a['mode']]+=1;s=set()
 for o in a['axes']:
  for k,d in o['classes'].items():
   stats['values_'+k]+=d['n'];s.add(k);stats[('shared_' if o['shared'] else 'moved_')+k]+=1
 for k in s:stats['items_'+k]+=1
 if len(s-{'control','caught'}):stats['ambiguous']+=1
assert [a['id'] for a in result]==json.load(open('batch.json'))['ids']
put('axis.jsonl',result);put('axis-counts.json',[stats]);print(dict(stats))
