"""proofimp-z3-20261217-1105"""
from inputs import *
from collections import Counter
import consumers,attack

def output():
 b,panels,obs,links,parser=consumers.setup();stream=b.data.encode();out=P('peer.out').read_bytes()
 assert stream==P('peer.smt2').read_bytes()
 for j,(v,r) in enumerate(zip(b.db.values(),out.decode().splitlines(),strict=True)):
  assert v['expect']==r;v.update(index=j,observed=r)
 assert len(b.db)==28
 proofs=dict(formulas=b.db,stream=H(stream),response=H(out),z3='1bfaf5bbe81fd0b7800500ee08eef426aaabe18f8b9c4c4c32adffcd72f86cd5')
 first={};ev=[];ms=[];f=fixtures();phases={'dev':set(),'test':set()}
 for q,a in official():
  i=q['id'];z,m=attack.review(q,a,f[i],first,links,parser);ms.append(m);ev.append(z)
  phase='dev' if 'dev' in i else 'test';p=tuple(z['background']);assert p not in phases[phase];phases[phase].add(p)
 for phase,keys in phases.items():assert keys=={p for row in obs[phase] for p in row['args']}
 summary=dict(items=len(ms),retired=sum(m['action']=='retire' for m in ms),unchanged=sum(m['before']==m['after'] for m in ms),
  answers=Counter(m['before']['query'][0] for m in ms),ordered=len(set.union(*phases.values())),overlap=len(set.intersection(*phases.values())),symmetric=len(first),
  consumer={k:{a:(len(t[a]) if isinstance(t[a],list) else t[a]) for a in ['users','calls','profiles','positive','keys','forced_false','forced_true','hidden_alone','hidden_only_joint','extra','max_hidden']}for k,t in panels.items()},
  statuses=Counter(v['observed'] for v in b.db.values()))
 def lines(rows):return b''.join(wire(r)+b'\n' for r in rows)
 return {'evidence.jsonl':lines(ev),'panels.json':wire(panels)+b'\n','consumers.json':wire(obs)+b'\n',
  'cache.json':wire(proofs)+b'\n','summary.json':wire(summary)+b'\n','manifest.jsonl':lines(ms)}

if __name__=='__main__':
 mode,=sys.argv[1:];assert mode in ['stage','check','staged']
 for name,raw in output().items():
  p=P(name)
  if mode!='check' and name=='manifest.jsonl':assert not p.exists();p=P(name+'.stage')
  if mode=='stage':
   with p.open('xb')as f:f.write(raw)
  else:assert raw==p.read_bytes(),p
 print(mode,'78 original decisions, consumer links, 28 cached polarities, manifest',H(raw))
