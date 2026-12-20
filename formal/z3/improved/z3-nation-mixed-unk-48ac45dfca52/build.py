"""proofimp-z3-20261217-1800"""
from attack import *
from sources import collect,wire
from itertools import permutations
from review import review
import grid,panel,basis,replay

def shape(i):
 A,D=terms(i);names=sorted(D)
 def canon(p):
  f={k:(D[k],p.index(k)) for k in names}
  def r(t):
   if type(t)==tuple:return (t[0],*map(r,t[1:]))
   if type(t)==str:return f[t]
   return t
  return tuple(sorted(repr(r(t))for t in A))
 return tuple(sorted(D.values())),min(canon(p) for p in permutations(names))

def summary(P,B):
 pp=list(P.values());sl=[x for p in pp for x in p['slots']];vv=[y for u in sl for y in u['edited']];aa=[j for p in pp for j in p['edits']]
 return dict(items=len(pp),excellent_before=0,excellent_after=0,retired=len(pp),mean_q_before=0,mean_q_after=0,
  code_counts=collections.Counter(c for r in rows.values() for c in r['codes'].split()),sat=sum(bool(p['full'])for p in pp),background=sum(bool(p['background'])for p in pp),
  unique_shapes=len({shape(i)for i in ids}),masks=sum(len(p['masks'])for p in pp),cores=sum(len(p['cores'])for p in pp),clauses=len(aa),negation_sat=sum(x['negated_sat']for x in aa),
  slots=len(sl),free_sat=sum(u['free']=='sat' for u in sl),changes=len(vv),visible=sum(bool(v['difference'])for v in vv),
  visible_status_flips=sum((p['status']=='sat')!=v['sat'] for p in pp for u in p['slots']for v in u['edited']),
  panel=[{k:v for k,v in a.items() if type(v)==int} for a in B.values()])

def build():
 s,q,t,decks=collect();P={};M={};sh={i:shape(i)for i in ids};F={i:replay.parse(s[i])for i in ids}
 L=['id\tscope\tdeck\tchanged\tstatus\tq_before\tq_after\taction\tseparation']
 codes=json.load(open('codes.json'))
 for i in ids:
  p=P[i]=inspect(i,t[i]);p['aliases']=[j for j in ids if j!=i and sh[i]==sh[j]]
  assert q[i]['query']==s[i]['direct']['status']==[p['status']]
  replay.validate(F,p);m=M[i]=review(s[i],q[i],p);assert m['diagnostic_only'].keys()==codes.keys()
  L.append('\t'.join(map(str,[i,m['country'],s[i]['deck'],s[i]['changed'],p['status'],q[i]['q'],q[i]['q'],m['action'],p['words']])))
 a=panel.compare(s,t,P);B=basis.basis(P);z=summary(P,B);print(wire(z).decode())
 data=grid.generate()
 for name,obj in [('summary',z),('reviewers',a),('basis',B),('decks',decks)]:data[name+'.json']=wire(obj)+b'\n'
 for name,obj in [('sources',s),('evidence',P),('manifest',M)]:data[name+'.jsonl']=b''.join(wire(obj[i])+b'\n'for i in ids)
 data['acceptance.tsv']=('\n'.join(L)+'\n').encode();return data

if __name__=='__main__':
 assert __debug__ and sys.argv[1:] in (['stage'],['check'],['test']);files=build()
 for k,b in files.items():
  if sys.argv[1]=='check' or k in ('grid.smt2','grid.out'):assert Path(k).read_bytes()==b,k
  elif sys.argv[1]=='stage':
   with open(k,'xb') as f:f.write(b)
 print(sys.argv[1],len(files))
