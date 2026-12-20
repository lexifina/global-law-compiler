"""Check directly by enumerating points. No import from generators."""
import json,gzip,itertools as I,collections as C,sys
from pathlib import Path as P
assert __debug__ and sys.argv[1:] in (['stage'],['check'])

def sig(z):
 a,c,d=z
 if a==d:return 2 if a==c else 4
 if a==c:return 3
 if a in range(c,d+1):return 5
 return int(a>d)

def support(z):
 a,c,d=z;return {a}&set(range(c,d+1))

def decode(rows):
 (a,b),(c,d)=rows;assert a==b and c<=d;return a,c,d

def invisible(box,p):
 # Test full eligibility and one-endpoint deletions without using the order criterion.
 A,B=p
 return tuple(tuple(x for x in box if all(j==drop or ok for j,ok in enumerate((x>=A,x<=A,x>=B,x<=B)))) for drop in range(-1,4))

def variants(r,e):
 l,h=r['domain'];D=range(l,h+1);(a,_),(b,_)=r['rules']['rows'];v=[a,b];j=0 if e['side']=='first' else 1
 assert r['twin']['rules']['rows'][1-j]==r['rules']['rows'][1-j]
 def labels(p):return invisible(D,p)
 base=labels(v);assert not base[0]
 candidates=[];same=[];full=[]
 for w in D:
  t=v.copy();t[j]=w;k=labels(t)
  if k[0]!=base[0]:continue
  candidates.append(w)
  if list(map(bool,k))==list(map(bool,base)):same.append(w)
  if k==base:full.append(w)
 assert full==[v[j]] # row deletion witnesses / deletion supports convey more than signs
 m=e['release'];assert m['possible']==candidates and m['with_core']==same
 q=m['branch_probe'];w=m['witness']
 if len(candidates)==1:assert q is w is e['alternative'] is e['same_core'] is None
 else:
  assert w in candidates and w!=v[j] and q in D and [s for s in candidates if (q==s)==(q==v[j])]==[v[j]]
  assert (w in same)==e['same_core']==(len(same)>1)
  p=v.copy();p[j]=w;assert e['alternative']==[[x,x] for x in p]
 return len(candidates)-1,len(same)-1

def checkgap(g,patterns):
 # Enumerate the six-bit mutants directly on boxes with signed endpoints.
 truth='001111';assert g['correct']==truth;new=[];basis=[]
 for j in g['extra']:
  h=j['h'];z=tuple(j[t] for t in ['a','c','d']);assert 0<=min(z)<=max(z)<=h
  ix=sig(z);assert g['regimes'][ix]==j['case'] and j['want']==bool(support(z))
  assert all(sig((a,c,d))!=ix for a,c,d in I.product(range(h),repeat=3) if c<=d)
  basis.append(ix);new.append(j['one_bit'])
 assert len(set(basis))==len(basis)
 def ok(k,obs):return all(k[t]==truth[t] for t in obs)
 survivors=[k for n in range(64) if ok(k:=f'{n:06b}',patterns)]
 assert survivors==g['compatible'] and [k for k in survivors if ok(k,basis)]==[truth]
 for j,k in zip(basis,new):assert k in survivors and k!=truth and ok(k,set(basis)-{j})
 for a,c,d in I.product(range(-4,6),repeat=3):
  if c<=d:assert int(truth[sig((a,c,d))])==len(support((a,c,d)))
 return len(survivors)

def main():
 rows=json.load(gzip.open('sources.json.gz'))['rows'];read=lambda s:map(json.loads,open(s+'.jsonl'))
 f=json.load(open('point-counts.json'));g=f['grammar'];names=g['regimes'];count=C.Counter();obs=C.Counter();units=C.defaultdict(C.Counter)
 for r,p,e in zip(rows,read('plain'),read('point'),strict=True):
  assert r['id']==p['id']==e['id'];D=range(r['domain'][0],r['domain'][1]+1)
  for obj,field,out in [(r,'orig','intersection'),(r['twin'],'twin','twin')]:
   z=decode(obj['rules']['rows']);s=support(z);idx=sig(z);obs[idx]+=1;assert e[field]==names[idx]
   assert s==({z[0]} if z[0]==z[2] else set()) # upper-only bug survives both sides
   assert s==(set(range(p[out][0],p[out][1]+1)) if p[out] else set())
   count['positions']+=len(D)
   assert all(l<=h and l in D and h in D for l,h in obj['rules']['rows'])
  n,k=variants(r,e);u=units[r['unit']];u['cases']+=1;u['hidden']+=n>0;u['same']+=k>0
  count.update(dict(unseen=n,unseen_with_core=k,ambiguous=n>0,probe=n>0,ambiguous_with_core=k>0))
 print('positions',count.pop('positions'),'units',dict(units))
 assert count==f['c'] and {names[i]:v for i,v in obs.items()}==f['seen']
 survivors=checkgap(g,obs);print('global/point signatures, endpoint releases and coverage OK',sum(obs.values()),survivors,'of 64 -> 1')
main()
