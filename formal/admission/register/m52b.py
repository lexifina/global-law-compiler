# Given controlled words; independent count of feasible collisions under this priority convention.
import sys,itertools,collections,hashlib,json
from pathlib import Path as P
sys.path[:0]=['compose','compose/scope17'];import mixed as m
# (s2 membership service, s4 max, s9 max, s14 end, s18 min, s18 end, s25 min, s31 end, s37 day, s37 min age)
base=(11,17,16,17,11,18,17,19,18,17)
# Only numeric substitutions. 1 existence case pins day to s37. All needed booleans can be true and relative false.
def verdict(b):
 threshold,old,exc,end,minimum,stop,adult,dead,day,young=b
 if max(young,exc+1)>old or day<=end or day>dead:return False
 # s18 active defeats 31 unless it ended, age enters 25, or service can stay below minimum.
 return day>stop or old>=adult or threshold<minimum
loc=[(0,'11'),(1,'17'),(2,'16'),(3,'-17;'),(4,'11'),(4,'-18;'),(5,'17'),(6,'-19;'),(7,'-18 '),(7,' 17 ')]
variants=[base]
for j,x in enumerate(base):
 for v in [-1,1]:variants.append(base[:j]+(x+v,)+base[j+1:])
for e in [10,11,12]:
 for u in [10,11,12]:
  b=list(base);b[0]=e;b[4]=u;b[6]=18;variants.append(tuple(b))
D=[]
for g in m.words:
 for b in variants:
  a=m.make(g,'joint')
  for i,(j,tag)in enumerate(loc):
   s=a['pp'][j]['text'];assert s.count(tag)==1,(s,tag);a['pp'][j]['text']=s.replace(tag,tag.replace(str(base[i]),str(b[i])))
  p=m.extract(a);q,=[q for q in m.limited(p)if q.kind=='duties'];e=m.Engine(p);r=e.answer(q);assert e.background['result']=='sat';v=verdict(b);w=r['verdict'];h=r['hit']
  D.append([g,b,hashlib.sha256(json.dumps(a).encode()).hexdigest(),v,w,h,r.get('reason','')]);assert w=='UNKNOWN' or (w=='sat')==v==h,(D[-1],r)
 print(g,collections.Counter((x[3],x[4],x[6])for x in D if x[0]==g),flush=True)
print('unique',len(set(x[2] for x in D)));out=P('proofs/register/m52b.json');assert not out.exists();out.write_text(json.dumps(D))
