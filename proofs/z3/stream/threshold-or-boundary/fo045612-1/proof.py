# proof-id: pf-ed60fda37751
"""Run python3 proof.py SEED beside prereg/1.md; z3-solver 5.5.0."""
from pathlib import Path
import sys,re,hashlib,z3 as z
reg=Path(__file__).with_name('prereg').joinpath('1.md').read_text()
articles={}
for section in reg.split('## Art ')[1:]:
 head,body,_=section.split('```');q=body[1:-1]
 assert hashlib.sha256(q.encode()).hexdigest()==head.split()[-1]
 articles[int(head.split()[0])]=q
assert 'carácter obligatorio' in articles[105]
assert 'con la sumatoria se obtenga la apreciación cualitativa' in articles[115]
assert 'veinte por ciento' in articles[115] and 'equitativamente' in articles[115]
assert 'le corresponderá una apreciación cualitativa' in articles[116]
assert 'igual o superior a\n70 puntos' in articles[117]
assert re.findall(r'^([A-F])\.',articles[114].split('II. CRITERIOS')[1],re.M)==list('ABCDEF')
_,titles,_,row,_=articles[116].splitlines()
labels=re.split('  +',titles)[1:];cols=re.split('  +',row)[1:]
assert len(labels)==len(set(labels))==len(cols)==7
assert cols[-1]=='69 o menos'
bands=[sorted(map(int,v.split(' a '))) for v in cols[:-1]]+[[0,69]]
seed=int(sys.argv[1]);print(z.get_version_string(),seed,list(zip(labels,bands)))
def solver(*args):
 s=z.Solver();s.set(random_seed=seed);s.add(*args);return s
# Single output per result (115-116). Grade indexes are distinct column identities.
x,g=z.Ints('points grade');domain=[x>=0,x<=100,g>=0,g<len(labels)]
def duties(skip=None):
 return [z.Implies(z.And(x>=a,x<=b),g==i) for i,(a,b) in enumerate(bands) if labels[i]!=skip]
# Discover strict overlaps without fixing either grade or score.
s=solver(*domain,z.Sum([z.If(z.And(a<x,x<b),1,0) for a,b in bands])>=2)
found=[]
while True:
 r=s.check()
 if r==z.unsat:break
 assert r==z.sat;n=s.model()[x].as_long();found.append(n);s.add(x!=n)
print('strict conflicts',sorted(found));assert sorted(found)==[87,88]
for n in sorted(found):
 # Partial integer awards up to equal shares of 20: illustrative feasibility only.
 for factors in [[2]*5+[4],[2]*5]:
  caps=[20//k for k in factors for _ in range(k)]
  v=z.IntVector('award',len(caps))
  s=solver(*domain,x==n,z.Sum(v)==x,*[z.And(w>=0,w<=cap) for w,cap in zip(v,caps)])
  assert s.check()==z.sat;print(n,'sum SAT', [s.model()[w].as_long() for w in v])
 for skip,expect in [(None,None),('Notable','Muy Buena'),('Muy Buena','Notable')]:
  s=solver(*domain,x==n,*duties(skip));r=s.check();print(n,'omit',skip,r)
  if not skip:assert r==z.unsat
  else:
   assert r==z.sat and labels[s.model()[g].as_long()]==expect
   s.add(g!=labels.index(expect));assert s.check()==z.unsat
# Ensure no other integer contradictions, incl endpoint sensitivity and mutations.
for skip in [None,'Notable','Muy Buena']:
 s=solver(*domain,*duties(skip));bad=[]
 for n in range(101):
  r=s.check(x==n);assert r!=z.unknown
  if r==z.unsat:bad.append(n)
 print('inclusive conflicts omit',skip,bad);assert bad==([] if skip else [86,87,88,89])
