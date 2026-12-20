"""Specialize abstract theorem to checked result records. Literal statements;
incorrect records should not elaborate, even when rest of the chart is consistent."""
from pl_eval import *
import gzip,sys

def emit(s,k,t,mode):
 key=f'point_{s}_{k}'
 if k==s:
  assert 'trace' not in t
  print(f'theorem {key} (v r : Nat) (ws : List Block) (ys : List Nat) : ¬ Full {s} {k} v ws ys r := by')
  print(f'  intro h; have u := (@bound {s} {k-1} v r ws ys h).1; omega')
 else:
  ss=t['trace'];w=t['rows'];assert read(s,w)==ss
  b=ss['B']-(mode=='b');v=ss['v']+(mode=='v');z=w[0][:-1];z[-1]+=mode=='w';lo=w[0][-1];ys=[x for x, in w[1:]];ys[-1]+=mode=='y'
  print(f'theorem {key} : Realized {s} {k} {v} {b} {lo} {z} {ys} ∧')
  print(f'    ∀ v b r ws ys, Full {s} {k} v ws ys r → v ≤ {s}*b → {v} ≤ v ∧ {b} ≤ b := by')
  print(f'  exact ⟨attain {s} {k-1} (by decide) (by decide),')
  print(f'    fun v b r ws ys h c => (@optimum {s} {k-1} v b r ws ys h c).2⟩')

def main(mode=''):
 print('import Lift\nopen Boundary\n')
 cells={}
 for i in range(3):
  d=json.load(gzip.open('pl-front'+str(i)+'.gz'));assert d['pin']==pin
  for t in d['data']:
   cell=t['s'],t['k'];assert cell not in cells;cells[cell]=t
 assert sorted(cells)==[(s,k)for s in seats()for k in range(2,s+1)]
 if mode:emit(7,2,cells[7,2],mode);return
 for (s,k),t in sorted(cells.items()): emit(s,k,t,mode)
 print('#print axioms point_7_2\n#print axioms point_20_19\n#print axioms point_20_20')
if __name__=='__main__':main(*sys.argv[1:])
