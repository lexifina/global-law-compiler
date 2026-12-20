"""Replay EXACT sampled positions, no propagation of personal text. The detector cannot see reviewer assignments."""
from pathlib import Path
import lex,graph,json,hashlib
from collections import Counter
class Session:
 def __init__(self):self.gates=Counter();self.qs=set();self.f=set();self.skip=Counter();self.fcts=Counter()
 def feature(self,n,c):self.f.add({'list':'L','range':'R','deadline':'T','definition':'D','ref':'C'}.get(n,'-'))
 def q(self,k,*args,**kwargs):self.qs.add('fb'+k)
result={}
ids=json.load(open('../confirm/ids.json'));keys={x[-1]:i for i,x in enumerate(ids,1)}
# Re-use picker's pinned seed and eligibility. Resolve source-spans independently. Passes without the full graph are unknown here.
def calc(fp,t,l,i,k,a,p,d,cands):
 s=Session();F=[];lex.lex(s,(fp,k,l,a,i,None),t,F)
 r=result[fp]={'feature':sorted(s.f-{'-'}),'questions':sorted(s.qs),'kinds':dict(Counter(z[0] for z in F)),'length':len(t),'lang':l,'cit':[]}
 cands[i]=(fp,t,r)
def merge(p,d,cands):
 q=graph.cstat(p,d)
 if not q or q[0]<0 or not cands:return
 for i,a,b,raw,act,j,path,r,gr in graph.joined(p/'citations.parquet',cands):
  fp,t,e=cands[i]
  if a and a>0 and b>a and raw and t[a:b]==raw:
   e['cit'].append([a,b,r,bool(j)])
   if 'C' not in e['feature']:e['feature'].append('C')
s=Path('../confirm/pick.py').read_text();s=s[:s.index(' json.dump([total')]
s=s.replace('pos=[];N=', 'cands={};pos=[];N=').replace('     out.append(', '     calc(fp,t,l,i,k,a,p,d,cands);out.append(').replace('  assert not pos','  assert not pos;merge(p,d,cands)')
exec(compile(s+' return out\n','../confirm/pick.py','exec'),globals());assert run(1080)==ids
assert set(result)==set(keys);print(len(ids),len(result));json.dump([result[x[-1]] for x in ids],open('../confirm/deck.json','w'))
