from ie_replay import *
import gzip

header='''import Quota
import Scatter
open Roster Roster.Row Trade

def showOne (xs : Table) : List Nat :=
  let out : Pick → List Nat := fun f => [voice (xs.filter f), total (xs.filter f), (accept xs f).toNat]
  [xs.length, voice xs, total xs, (test xs).toNat] ++ out p ++ out q ++ out r ++ out t ++
  xs.flatMap fun x => [x.shares,x.p.toNat,x.q.toNat,x.r.toNat,x.t.toNat]

def Result (xs : Table) := Sharp xs.length (total xs) ∧
  ∀ ws threshold, ¬ ∀ f : Pick, accept xs f ↔ threshold ≤ score ws f xs

theorem useTest (xs : Table) (h : test xs) : Result xs := ⟨Roster.floor h, impossible h⟩
#print axioms useTest
'''

def series():
 seq=header;plain='';seen=set();cases=yes=units=0
 for f in sorted(pathlib.Path('.').glob('ie-*.gz')):
  for name,x in json.load(gzip.open(f))['runs'].items():
   check(sha(x['smt'].encode())==x['sha256'] and x['cvc5']==x['z3'] and x['z3'] in ['sat','unsat'],'run')
   if 'model'not in x:check(x['z3']=='unsat','missing');continue
   check(x['z3']=='sat','present')
   m=x['model']; U=make(m); units+=len(U)
   cells=' '.join('{n:='+str(m['n'+i])+',s:='+str(m['s'+i])+'}'for i in 'ABCDIO')
   sets=[{k for k in U if k[0] in mask} for mask in ('IAC','IBD','IAB','ICD')]
   verdict=[score(U,S) for S in sets]; b=[all(t[-2:])for t in verdict]==[True,True,False,False]
   v=[len(U),verdict[0][1],sum(U.values()),int(b)]
   for z,_,u,_,a,c in verdict:v.extend([z,u,int(a and c)])
   for k in U:v.extend([U[k]]+[int(k in S)for S in sets])
   plain+=str(v)+'\n';cases+=1
   if cells not in seen:
    seen.add(cells);i=len(seen);yes+=int(b)
    seq+=f'def xs{i} := expand {cells}\n'
    if b:seq+=f'theorem win{i} : Result xs{i} := useTest _ ((complete _ _ _ _ _ _).mpr (by decide))\n'
    else:seq+=f'theorem fail{i} : ¬ test xs{i} := mt (complete _ _ _ _ _ _).mp (by decide)\n'
   seq+=f'#eval showOne (expand {cells})\n'
 print('models, distinct, positive, positions',cases,len(seen),yes,units)
 check((cases,len(seen),yes)==(37,36,16),'model count');return seq,plain

if __name__=='__main__':
 a,b=series();pathlib.Path('Spread.lean.new').write_text(a);pathlib.Path('row.expect').write_text(b)
