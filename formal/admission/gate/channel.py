"""Separate process. From context and offsets only; never given the desired answers."""
import sys,json,collections,os
sys.path.insert(0,os.getcwd());import forest
class Match(forest.Session):
 def __init__(self):
  self.ops=[];self.gates=collections.Counter();self.fcts=collections.Counter()
 def q(self,f,c,a,b,op,bad,rule,score=6,more=None):self.ops.append([f,a,b,op,bad])
for message in sys.stdin:
 t,l,k,a,b=json.loads(message);s=Match();ctx=[None,None,l]
 if k=='band':s.cells(t,ctx,[])
 else:s.dates(t,t.lower(),ctx,[])
 print(json.dumps([r[3:] for r in s.ops if r[:3]==[k,a,b]]))
