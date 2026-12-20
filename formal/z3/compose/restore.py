"""Rebuild only the evidence records (not counters) and compare to frozen manifest."""
from pathlib import Path
from trees import *
from bulk import unit,dump,gzip
import sys

def restore(root,n=None):
 dst=Path(root)/'replay';dst.mkdir(exist_ok=True)
 for x in plans():
  name=x['unit'];path=Path(root)/name
  if not path.with_suffix('.stats').exists() or (dst/(name+'.proof.gz')).exists():continue
  if not json.loads(path.with_suffix('.stats').read_text())['counts'].get('asked'):continue
  want={}
  for l in gzip.open(str(path)+'.jsonl.gz','rt'):
   z=json.loads(l)
   if z['trace']:want[z['act_id']]=z
  order=list(want);rows={}
  for a in read(x,want=want):
   u,v=unit(a,True);r=want.pop(a['act_id']);
   def strip(z):
    del z['us']
    for q in z['trace']:del q['positive_us'],q['negative_us']
    return json.loads(dump(z))
   assert strip(r)==strip(u), (name,a['act_id']);rows[a['act_id']]=v
  assert not want
  tmp=dst/(name+'.tmp')
  with gzip.open(tmp,'wt',compresslevel=4)as out:
   for key in order:out.write(dump(rows[key])+'\n')
  tmp.rename(dst/(name+'.proof.gz'));print(name,len(rows),flush=True)
if __name__=='__main__':restore(sys.argv[1])
