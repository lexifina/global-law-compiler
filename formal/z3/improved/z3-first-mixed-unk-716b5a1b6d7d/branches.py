"""Group the supplied point controls by shared *unsigned* predicate list."""
from inputs import dr,ex,json
from first_profile1 import profile,mask,Q

def branches(rows,F):
 decks={};controls={}
 for k,r in rows.items():
  label=F[k]['label'];stem=F[k]['stem']
  if '->' not in label:continue
  point,want=label.split(' -> ');point=Q(point);want=json.loads(want)
  t,D=ex.language(r);pre,eq,*signed=t[1][1:]
  assert eq==('=','v',point)and list(D)==['v']
  # Remove every supplied answer then recompute from the unsigned tests.
  tests=[v[1] if v[0]=='not' else v for v in signed]
  grid=[pre]+tests
  def classify(x):return ex.listbits(mask(tests,{'v':x}),tests)
  got=classify(point);assert got==want==[i for i,x in enumerate(signed) if x[0]!='not']
  assert dr.calc6(pre,{'v':point})
  M,n=profile(grid,D)
  basis={str(m>>1):dict(branches=ex.listbits(m>>1,tests),at=w['v'])for m,w in M.items() if m&1}
  base=dict(sort=D['v'],unsigned=repr(grid),all_vectors=basis,probes=n)
  deck=decks.setdefault(stem,dict(rule=base,controls=[]));assert deck['rule']==base
  deck['controls'].append(k);controls[k]=dict(stem=stem,point=str(point),indices=got,flipped0=sorted(set(got)^{0}))
  assert controls[k]['flipped0']!=got
 for stem,deck in decks.items():
  seen={str(sum(1<<j for j in controls[k]['indices'])) for k in deck['controls']}
  allv=deck['rule']['all_vectors'];assert seen<=allv.keys()
  deck['unprobed_vectors']=sorted(allv.keys()-seen)
 return decks,controls
