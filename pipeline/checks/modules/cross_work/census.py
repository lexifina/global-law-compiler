from cut import drop
from num2 import pairs
import collections as c,json,re
x=json.load(open('inv.json'));m={k:[l for l in v if re.fullmatch('[a-z]{2,3}',l) and l not in ('mul','und')] for k,v in x['langs'].items()};both={k:sorted(v) for k,v in m.items() if len(v)>1};D=c.defaultdict(c.Counter);P=c.defaultdict(c.Counter)
for src,cc,k,a,b,x1,y in pairs():
 if src=='core' or drop(k):continue
 D[cc][a+'-'+b]+=1;P[cc][src]+=1
print(len(m),len(both),len(D),sum(sum(x.values()) for x in D.values()),len(set(both)&set(D)));print(sorted(set(both)-set(D)));print({k:sum(x.values()) for k,x in D.items()});print(len({q for s in D.values() for k in s for q in k.split('-')}))
assert sum(sum(x.values()) for x in D.values())==80029
json.dump(dict(stats=x['stats'],candidate_groups=x['possible'],multicode=both,missing=sorted(set(both)-set(D)),tested=D,sources=P,note='Simple language labels only. Distinct labels need not denote different official languages. More than one language can occur under a single label. Some pairs come from separate tables. Does not certify contemporaneity, authority or coverage of countries.'),open('census.json','w'))
