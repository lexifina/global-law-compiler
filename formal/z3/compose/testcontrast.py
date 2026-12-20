"""Second polarity tests. A contrast must imply the whole negative.
Compare against cvc5 even on non-signals. Identity over all completions
of common background, not just the particular witness.
"""
from run import *
from testsheet import fixture
from plant import deck,pair,families
import pairs
from pathlib import Path

def examples():
 for f,a,h,b in deck():
  for k in families:
   for flag in range(2):yield extract(pair(a,h,b,k,flag))
 for k,project,clean,bad in pairs.decks():
  for a in (clean,bad):yield project(a)
 yield extract(fixture('must apply if resident','must not apply if resident'))
 for path in Path('review5').glob('*.json'):yield extract(json.load(open(path)))
 yield extract(json.load(open('review6/fm.json')))
 if '--wide' in sys.argv:
  from gather import held
  for _,a,_ in held():yield extract(a)

def checks():
 ct=Counter();ct2=Counter();qs=0;special=0
 for p in examples():
  qq=list(limited(p));s=Engine(p)
  for q in qq:
   z=s.answer(q);qs+=1
   bg=[p.bg[j][1] for j in z['background_indices']]
   tests=[('contrast'+str(i),f)for i,(l,f)in enumerate(q.contrast)]
   if q.kind.startswith('special:'):
    tests=[('live3',q.controls[3][1])];special+=1
   assert tests
   for k,f in tests:
    assert cvc_check(p,bg+[q.f,f])=='unsat'
    r=z[k]['result'];assert r==cvc_check(p,bg+[f])
    ct[r]+=1;ct2[q.kind,r]+=1
    if z['signal']:assert z['cvc5'][k]==r
    if q.kind=='duties' and not p.meta.get('act_id') and z['negative']['result']=='sat' and r=='unsat':
     assert z['hit']
 assert ct2['duties','unsat']
 print('contrast tests',qs,'main, of which',special,'via live3;',ct)
 print(ct2)
if __name__=='__main__':checks()
