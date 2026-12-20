"""Sparse global search. Positive trigger + policy before AST lookup. p2."""
from run1 import *
import front,run1 as core,pilots,rows5,rows6,extra5 as gen,pyarrow.compute as pc
# Match before Python. RE2's default word classes are narrower than Unicode.
cue='(?i)'+rows6.ref.replace(r'\w',r'[\p{L}\p{N}_]').replace(r'\b','')
def pre(x,c):
 p=trees1.checkpath(base/x['path']);require(x['sig']==sig(p),'signature or mirror')
 want=set();q=pq.ParquetFile(p/'provisions.parquet')
 for j,b in enumerate(q.iter_batches(batch_size=8192,columns=['act_id','text'],use_threads=False)):
  if j%4==0:ready()
  want.update(b.filter(pc.match_substring_regex(b.column(1),pattern=cue)).column(0).unique().to_pylist())
 if not want:c['no_trigger']=sum(x['levels'].values());return {},{},p
 d,sel,p=front._raw(x,c);want.intersection_update(d)
 c['no_trigger']=sum(sel[a][1] for a in d if a not in want)
 ok=front.allowed(p,want) if want else set()
 c['suppressed']=sum(sel[a][1] for a in want if a not in ok)
 return {a:d[a] for a in d if a in ok},sel,p

def acts(x,d,*rest):
 if d:yield from front._orig_acts(x,d,*rest)
def activate():
 gen.activate();core.inventory=pre;core.acts=acts;core.out=Path('run6')
 rows5.local5=lambda t:();rows5.partition=rows6.deictic
 gen.notes['procedure-local']='Literal current whole provision only. Inspect headings, versions, nested subdivisions, sibling assignments, penalty clauses without explicit marker, other grants, blanket transfers and general procedure law before interpreting. Witness compares marked locations only; no closed legal inventory assumed.'
if __name__=='__main__':
 ready();activate();xs=sorted((x for x in jobs() if x['cc'] not in front.BLOCK and (len(sys.argv)==1 or x['path'] in sys.argv[1:])),key=gen.order)
 for x in xs:front.run2(x)
