"""Rescore actual joins; inventory unordered rule pairs in v3 questions, one record per common Var (or present subset bridge if none), different provision. No back-end dependence."""
from pathlib import Path
import gzip,json,itertools,collections,random
from ir import leaves

def source(d,r):return d['rules'][r]['source']
def deck():
 for path in sorted(Path('v3').glob('*.proof.gz')):
  for d in map(json.loads,gzip.open(path)):
   m=d['meta'];yield m['cc'],m['act_id'],d

def shared(d,r):
 def walk(a):
  if isinstance(a,dict):
   if 'measure'in a:yield tuple(a[k]for k in ('subject','measure','unit','when','frame'))
   else:
    for v in a.values():yield from walk(v)
  if isinstance(a,list):
   for v in a:yield from walk(v)
 return set(v for k in ['guard','unless','effect']for t in leaves(d['rules'][r][k])for v in walk(d['atoms'][t]))

def edges(D):
 for n,(cc,act,d)in enumerate(D):
  pairs={p for j in d['answers']for p in itertools.combinations(sorted(set(j['question']['rules'])),2)}
  for l,r in sorted(pairs):
   if source(d,l)['clause']==source(d,r)['clause']:continue
   A,B=shared(d,l),shared(d,r)
   for v in sorted(A&B):yield n,l,r,v
   if not A&B:
    for X,Y in [(A,B),(B,A)]:
     for v in sorted(X):
      if v[1]!='members present':continue
      w=v[:1]+('sitting members',)+v[2:]
      if w in Y and any(a['kind']=='subset' and a['var']['subject']==v[0] and a['var']['measure']==v[1] and a['value'].get('measure')==w[1]for a in d['atoms'].values()):yield n,l,r,(v[0],'present subset of seats',*v[2:])

def sample():
 D=list(deck());J=list(edges(D));return D,J,sorted(random.Random(1712).sample(J,150))
if __name__=='__main__':
 D=list(deck());J=list(edges(D));print('distinct',len(J),'acts',len(set(n for n,*_ in J)),collections.Counter(D[n][0] for n,*_ in J))
 if len(J)>=150:
  _,_,pool=sample();print('sample',len(pool),'acts',len(set(n for n,*_ in pool)))
  with open('v3/binding.tsv','w')as f:
   for i,(n,l,r,v)in enumerate(pool):
    cc,act,d=D[n];print(i,n,cc,act,l,r,*v,sep='\t',file=f)
