"""Only argument and software channels, no passages."""
import json,sys,collections as C,re,hashlib
from pathlib import Path as P
sys.path.insert(0,'../tools');import peer_cover1 as pc
from credit import direct
plain=direct();H=pc.H
base=P('../../../../detect')
def parser():
 # Run just the pinned definitions and list branch. Exclude separate engine and all I/O.
 b=(base/'replay.py').read_bytes(); assert H(b)=='1829c300e50dd7074263cd1efa6b0210f05bfd5b467791d0ceb648cc6b28a98e'
 src=b.decode().splitlines(True)
 def lines(i,j):return ''.join(src[i-1:j])
 part=lines(34,57)+lines(67,72)+lines(99,109).replace(' elif kind',' if kind')+lines(158,158)
 g=dict(C=C,re=re);exec(part,g);return g['evaluate']

def probe(evaluate,seq,index):
 marks=[str(x)+'. ' for x in seq];t='\n'.join(marks);a=sum(len(m)+1 for m in marks[:index]);b=a+len(marks[index]);assert t[a:b]==marks[index]
 result=evaluate(dict(offset=a,end=b,kind='List numbering',lang='',cc='',why='('+str(seq[index])+')'),t)
 arg=[]
 for op,x,y in result['arguments']:
  assert op=='unique';arg.append((x,y))
 return dict(text=t,span=[a,b],arg=arg,decision=any(plain(*p) for p in arg))

def data():
 obs={};pins={'dev':'efa6b71a22bf525643308907b4e4075f90143b84b6e8aaa592d0a1728afdea06','test':'5dc8752551e051fb2197d0097073dd16ef1e9c4165897877031e9e95091861d0'}
 for phase,h in pins.items():
  b=(base/'bench'/(phase+'.jsonl')).read_bytes();assert H(b)==h
  rows=[]
  for i,l in enumerate(b.splitlines(),1):
   d=json.loads(l)
   if d['kind']!='List numbering' or not d['arguments']:continue
   row=[]
   for op,x,y in d['arguments']:
    assert op=='unique' and 1<=min(x,y)<=max(x,y)<=999;row.append((x,y))
   flag=any(plain(*p) for p in row)
   assert ('Lean' in d['mask'])==('Z3' in d['mask'])==flag
   rows.append(dict(line=i,args=row,decision=flag))
  obs[phase]=rows
 return obs

def setup():
 obs=data();ev=parser();batch=pc.Batch();panels={};links={}
 for s in ['dev','test','joint','symmetric']:
  names=[s] if s in obs else list(obs);sym=s=='symmetric'
  raw=[r for name in names for r in obs[name]];source=[r['args'] for r in raw]
  info,problem=pc.analyze(source,sym);U,A,T,R,opt,extra=problem;batch.queries(s,problem)
  for p in info['probes']:
   t=probe(ev,p['numbers'],1);assert not t['decision'] and sorted({pc.norm(a,sym)for a in t['arg']})==p['keys'];p['synthetic']=t
  for u in U:
   seen=[j for j,r in enumerate(source) if u in [pc.norm(a,sym) for a in r]]
   def changed(j):return raw[j]['decision']!=any(pc.norm(a,sym) in A^{u} for a in source[j])
   witness=[j for j in seen if changed(j)]
   links[s,u]=dict(calls_in_rows=len(seen),single_flip_detected=len(witness),first_changed=witness[:1],
     max_fault_flips=u in A^T,first_use=seen[0],exposed_by=[i for i,r in enumerate(extra) if u in r])
  panels[s]=info
 return batch,panels,obs,links,ev
if __name__=='__main__':
 b,p,o,_,_=setup();sys.stdout.write(b.data)
 for k,t in p.items():print(k,{a:t[a] for a in ['keys','calls','positive','max_hidden','extra','dp']},file=sys.stderr)
