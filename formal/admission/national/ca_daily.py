"""Derived inputs for running the proved partial-information policy; no publication."""
from ca_bind import *
import gzip,itertools
from pathlib import Path

def inputCases(n,w,base=False):
 for k in ['small','fork','achieve']:
  obj=json.load(gzip.open('ca-'+k+'.gz'));m=obj['runs'][k]['model'];N,W,H=obj.get('params',[n,w,w-2]);d=m['d']
  for aa,bb in ['ab','xy']:
   a,b=[[m[t+str(i)] for i in range(N)]for t in (aa,bb)];check(sorted(set(a))==a and sorted(set(b))==b,'order')
   yield W,d,a,b
   if base: continue
   if k=="achieve":
    for x in range(N):
     yield W,d,a[:x]+a[x+1:],b
     yield W,d,a,b[:x]+b[x+1:]
   if k=='fork':
    for i in range(N):
     for j in (-1,1):
      u=a.copy();u[i]+=j
      if min(u)>0 and sorted(set(u))==u:yield W,d,u,b
      v=b.copy();v[i]+=j
      if min(v)>0 and sorted(set(v))==v:yield W,d,a,v

def plain(W,d,a,b):
 # direct, test every t in the common range
 table=[(min(x,y),x,y)for x in a for y in b if any(x<t<=x+W and y<t<=y+W for t in range(max(x,y)+1,max(x,y)+W+1))]
 if not table:return 0,0
 return tuple(i if i<=d else 0 for i in min(table)[1:])

def create():
 n,w=size(); raw=list(inputCases(n,w)); rows=list({str(x):x for x in raw}.values()); print("shared controls",len(raw)-len(rows))
 mk=lambda i:'some '+str(i) if i else 'none';S='import Merge\nopen Notice\n';att=[];twins=[]
 S+=f'''theorem windowSize (h : Nat) : (∃ F, Restricted {n} {w} h F) ↔ {w-1} ≤ h := by
  rw [need (by decide) (by decide)]; omega
theorem shortest : ∃ d A B X Y, Challenge {n} {w} {w-2} d {2*n+2*w-3} A B X Y ∧ occupied A B X Y {2*n+2*w-3} = {2*n} :=
  tight (n:={n}) (w:={w}) (by decide) (by decide)
theorem cannotBeat {{d T A B X Y}} (c : Challenge {n} {w} {w-2} d T A B X Y) :
    {2*n+2*w-3} ≤ T ∧ {2*n} ≤ occupied A B X Y T := minimum c (by decide)
#print axioms windowSize
#print axioms shortest
#print axioms cannotBeat
'''
 # proof applications on both worlds, incl solver-found fork; no synthetic applications credit
 for i,(W,d,a,b) in enumerate(rows):
  if (W,d,a,b) in list(inputCases(n,w,True)):
   x,y=plain(W,max(a+b),a,b);check(x*y>0,'empty')
   S+=f'''example : ∃ i j t, days {a} i ∧ days {b} j ∧ (i<t ∧ j<t ∧ t≤i+{W} ∧ t≤j+{W}) ∧
    ∀ d, report {W} {W-1} d {a} {b} = (mark d i,mark d j) := by
  apply guaranteed
  · simp [OrdList]
  · simp [OrdList]
  · decide
  · exact ⟨{x},{y},by simp [Good,days]⟩
'''
   if W==w:
    m,l=plain(W,d,a,b)
    val=f'{mk(m)},{mk(l)}'
    nasty=f'{mk(m+1)},{mk(l)}'
    arg='[report,logAt,takeTo,merge'+(',mark]' if m else ']')
    clean=f'example : report {W} {W-1} {d} {a} {b} = ({val}) := by simp {arg}'
    att.append(clean.replace('= ('+val+')','= ('+nasty+')'))
    twins.append(clean)
 S+='#print axioms guaranteed\n'
 cases='import Merge\nopen Notice\ndef cases : List (Nat × Nat × List Nat × List Nat) := [\n'+',\n'.join(f' ({W},{max(a+b)},{a},{b})'for W,d,a,b in rows)+']\n'+'''def main : IO Unit := do
  for (w,t,a,b) in cases do
    for d in [:t+2] do
      let (x,y) := report w (w-1) d a b
      IO.println s!"{x.getD 0} {y.getD 0}"
'''
 outputs=[' '.join(map(str,plain(W,t,a,b)))for W,d,a,b in rows for t in range(max(a+b)+2)]
 # independent rejection: wrong h, window, count, either extremum, changed output; holds for t=0?
 att+=[f'example : (∃ F, Restricted {n} {w} {w-2} F) := by rw [windowSize]; decide',
       f'example : ¬ (∃ F, Restricted {n} {w} {w-1} F) := by rw [windowSize]; decide',
       f'example : ∃ d A B X Y, Challenge {n} {w} {w-2} d {2*n+2*w-4} A B X Y ∧ occupied A B X Y {2*n+2*w-4} = {2*n} := shortest',
       f'example : ∃ d A B X Y, Challenge {n} {w} {w-2} d {2*n+2*w-3} A B X Y ∧ occupied A B X Y {2*n+2*w-3} = {2*n-1} := shortest']
 for file,s in [('Yes.lean','import Daily\nopen Notice\n'+'\n'.join(twins)+'\n'),('Daily.lean',S),('Week.lean',cases),('ca-output','\n'.join(outputs)+'\n'),('Wrong.lean','import Daily\nopen Notice\n'+'\n'.join(att)+'\n')]:
  f=Path(file+'.new');f.write_text(s);check(f.read_text()==s,'bytes');f.rename(file)
 print(len(rows),len(outputs),len(att),S.count('apply guaranteed'))
if __name__=='__main__':create()
