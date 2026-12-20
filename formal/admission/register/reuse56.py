'''Named Lean reuse screen. Finite index, not a decision procedure.''' 
from pathlib import Path as P
import hashlib,re,collections,math,json,sys
import pyarrow as pa,pyarrow.parquet as pq
pa.set_cpu_count(1);pa.set_io_thread_count(1)
R=P('proofs/register')
def read(f):return pq.read_table(R/(f+'.parquet'),use_threads=False).to_pylist()
base={x['id']:x['statement'] for f in ('audit','roll50')for x in read(f) if x['kind']=='Lean'}
a={x['id']:x['statement'] for g in '8SVF'for x in read('admissions'+g)}
for k in set(base)&set(a): assert base[k].split()==a[k].split()
b={**base,**a};assert len(b)==1061
# Approximate token signature: remove outer declaration and nullary alias, split camelCase, retain order in adjacent pairs.
def tokens(s):
 s=re.sub(r'^RuleSpan\.\w+ : ∀ xs : List Piece, \w+ xs\s*def \w+ \(xs : List Piece\) :=\s*','',s)
 t=re.findall(r'\w+|[^\w\s]',s,re.UNICODE)
 return [i for i in t if i not in '(:),.']
def patt(t,rename=False,bag=False):
 d={}
 if rename:t=[d.setdefault(i, '@'+str(len(d))) if i[0].isalpha() and i not in ('def','true','false','none','some','List') else i for i in t]
 return tuple(sorted(t) if bag else t)
T={k:tokens(s)for k,s in b.items()}
def features(t):return set(t)|set(zip(t,t[1:]))
F={k:features(t) for k,t in T.items()}; freq=collections.Counter(w for l in F.values() for w in l)
def w(l):return sum(math.log(1+len(b)/freq[t]) for t in sorted(l,key=str))
W={k:w(l)for k,l in F.items()}
def near(k):
 def score(j):
  v=w(F[k]&F[j]);return v/(W[k]+W[j]-v)
 return sorted(((round(score(j),3),j)for j in b if j!=k),reverse=True)[:3]
Pats={}
for z in [(False,False),(True,False),(False,True)]:
 d=collections.defaultdict(list)
 for k in b:d[patt(T[k],*z)].append(k)
 Pats[z]=d
for k in a:
 matches={str(z):[j for j in d[patt(T[k],*z)]if k!=j]for z,d in Pats.items()}
 print(json.dumps(dict(id=k,exact_or_pattern=matches,related=near(k)),ensure_ascii=False))
