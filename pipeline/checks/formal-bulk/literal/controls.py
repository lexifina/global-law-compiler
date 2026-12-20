import extra,inspectq,votes
from collections import Counter,defaultdict
class S:
 def __init__(self):
  self.gates=Counter();self.fcts=Counter();self.skip=Counter();self.ops=[];self.flags=[];self.block=set();self.defs=defaultdict(dict);self.nrows=Counter();self.found=defaultdict(Counter);self.stream=self
 def q(self,f,c,a,b,op,bad,rule,score,more):
  h=dict(extra=more,op=op,hit=bad,a=a,end=b,fp='x');inspectq.check(h,None,{'x':[t]});self.ops.append(op);self.flags.append(bad)
 def feature(self,*args):pass
 def write(self,*args):pass
 def line(self,*args):pass
allops=[];allflags=[]
for lang,problem,clean in [
 ('en','within −1 day','within 1 day'),('fr','< 0 jours','< 1 jour'),('en','< 0 persons','≤ 0 persons'),('en',['“train” means a car.','No trains.'],['“train” means a car.','That TRAIN.']),('en',['“road   sign” means a mark.','No roads.'],['“road sign” means a mark.','That road\nSIGN.']),('fr',['«voie» désigne une route.','convoyer.'],['«voie» désigne une route.','Une voie !']),('en',['“walk” means a route.','No walks.'],['“walk” means the walk of life.','No walks.'])]:
 for rows,w in [(problem,1),(clean,0)]:
  s=S();c=['x',None,lang,'act'];r=rows if isinstance(rows,list) else [rows];t=r[0]
  for x in r:extra.scan(s,c,x,[])
  if s.defs:
   for x in r:extra.uses(s,'act',x)
  extra.finish(s);assert s.flags==[bool(w)],(s.flags,rows,s.skip);allops.extend(s.ops);allflags.extend(s.flags)
for t in ['the term “road”','within 1.5 days','within the year','after 0 days','within 3 years ago'[:6],'≥ 0 days','< 9,000 persons']:
 s=S();extra.scan(s,['x',None,'en','act'],t,[]);assert not s.ops,(s.flags,t)
v,stats=votes.vote(allops);assert v==allflags,(v,allflags);print(len(v),sum(v),stats['cpu'])
