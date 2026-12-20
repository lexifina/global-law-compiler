"""Cross-representation: print marks sorted by candidate, then by ballot.
Python reconstructs from ballot-major; Lean sorts each candidate's arc."""
import gzip,sys
from pl_eval import ballot,seats,json,check,pin,read

def get():
 cells={}
 for i in range(3):
  d=json.load(gzip.open(f'pl-front{i}.gz'));check(d['pin']==pin,'receipt')
  for t in d['data']:
   cell=t['s'],t['k'];check(cell not in cells,'repeated cell');cells[cell]=t
 check(sorted(cells)==[(s,k)for s in seats() for k in range(2,s+1)],'grid')
 for (s,k),t in sorted(cells.items()):
  if s==k:continue
  w=t['rows'];trace=t['trace'];check(read(s,w)==trace,'trace')
  high=w[0][:-1];low=w[0][-1];ys=[x for x, in w[1:]]
  yield s,k,w,trace['B'],trace['v'],high,low,ys

def emit(mode):
 if mode=='matrix':
  for s,k,w,b,v,*_ in get():
   keys=[(i,j)for i,row in enumerate(w)for j in range(len(row))];inv={key:[]for key in keys}
   for r,a in enumerate(ballot(s,w)):
    for key in a:inv[key].append(r)
   print((s,(k,(b,(v,list(inv.values()))))))
  return
 print('import Chart\nimport Cast\nopen Wheel Boundary')
 print('def matrix (s k b : Nat) (xs : List Nat) :=\n  (s,k,b,xs.sum,(deal b 0 xs).map (fun c => c.mergeSort))')
 calls=[]
 for s,k,w,b,v,high,low,ys in get():
  if mode:
   if (s,k)!=(7,2):continue
   b+=mode=='raise';b-=mode=='lower';v+=mode=='total';low+=mode=='candidate'
   if mode=='permute': high[0],low=low,high[0]
  xs=high+[low]+ys
  print(f'theorem matrix_{s}_{k} :\n    Fits {b} {s} {xs} (deal {b} 0 {xs}) ∧\n    (deal {b} 0 {xs}).flatten.length = {v} := pack point_{s}_{k}.1')
  calls.append(f'  IO.println (matrix {s} {k} {b} {xs})')
 if not mode:
  print('#print axioms matrix_7_2\n#print axioms matrix_20_19')
 print('def main : IO Unit := do');print('\n'.join(calls))
if __name__=='__main__':emit(*sys.argv[1:]or[''])
