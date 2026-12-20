from collections import Counter
import extra,inspectq,votes
class S:
 def __init__(self):self.gates=Counter();self.fcts=Counter();self.skip=Counter();self.ops=[];self.flags=[]
 def q(self,f,c,a,b,op,bad,rule,score,more):
  assert f==kind,(f,kind);h=dict(extra=more,op=op,hit=bad,a=a,end=b,fp='x');inspectq.check(h,None,{'x':[t]});self.ops.append(op);self.flags.append(bad)
 def feature(self,*_):pass
s=S()
for kind,problem,clean in [
 ('window','at least 6 and at most 5 days','at least 4 and at most 6 days'),('window','au plus 12 mois et au moins 17 mois','au plus 28 mois et au moins 23 mois'),('bound','pelo menos 80 kg e no máximo 30 kg','pelo menos 80 kg e no máximo 80 kg'),('alias','“road” means lane; “road” means path','“road” means lane; “walk” means path')]+[('suffix',*['\n'.join(a+' language used here' for a in labels.split()) for labels in pair]) for pair in [('① ② ③ ⑤ ⑥ ⑦','① ② ③ ④ ⑤ ⑥'),('I- II- III- V- VI- VII-','I- II- III- IV- V- VI-'),('۱- ۲- ۲- ۳- ۴- ۵-','۱- ۲- ۳- ۴- ۵- ۶-')]]:
 for t,want in [(problem,1),(clean,0)]:
  j=len(s.ops);F=[];extra.scan(s,None,t,F);assert len(s.ops)>j and sum(s.flags[j:])==want,(F,t)
for t in ['at least 3 weeks and at most 2 days','at least 6 or at most 4 days','at most 1,234 and at least 4 kg','November 22-31','“road” not defined']:
 j=len(s.ops);extra.scan(s,None,t,[]);assert len(s.ops)==j
v,stats=votes.vote(s.ops);assert v==s.flags,(v,s.flags);print(len(v),sum(v),stats['cpu'])
