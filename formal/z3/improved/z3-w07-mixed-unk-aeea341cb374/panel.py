# proofimp-z3-20261217-1140
from pathlib import Path as P
import json,sys,collections
sys.path.insert(0,'../tools')
from sequence_panel1 import Batch,solve,failures,hits
from peer_cover1 import H,wire
assert __debug__
controls={d['id']:d for d in map(json.loads,open('../../../../waves/w07/controls.jsonl'))}
ids=P('ids').read_text().splitlines()
assert len(ids)==len(set(ids))==78 and set(ids)=={f'w07:{f}:{i}:{k}' for f in ['next','distinct'] for i in controls for k in ['held','clean','one_change']}
def put(name,b,save):
 if save:
  with open(name,'xb') as out:out.write(b)
 else:assert P(name).read_bytes()==b,name

def panel(save=False):
 data=collections.defaultdict(list);batch=Batch()
 for d in controls.values():
  for k in ['held','clean','one_change']:
   x=[v-d['clean'][0] for v in d[k]];data[len(x)].append(x)
 results=[solve(n,data[n],batch) for n in sorted(data)]
 put('panel.json',wire(results)+b'\n',save)
 put('panel.smt2',batch.data.encode(),save)
 put('predictions.jsonl',b''.join(wire(dict(key=k,**v))+b'\n' for k,v in batch.db.items()),save)
 print('n,paired,seen,missing,extra',[(a['n'],a['paired'],len(a['seen']),len(a['survive']),a['minimum']) for a in results])
 return results,batch
if __name__=='__main__':panel(sys.argv[1:]==['prepare'])
