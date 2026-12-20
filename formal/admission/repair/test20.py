from bind20 import *
from tiers import partition
O=load('overlay20');a={o['id']:o for o in O};assert len(a)==len(O)==36
for i in a:
 for c in ('L008','L014'):assert i in t.subset(c)-t.acc[c]
v,detail=partition(list(t.d.values()),a);print(v['sound'],v['strong'])
for s,N,r,M,u in [('four years','4','five years','5','year'),('ten years','10','six years','6','year'),('sept ans','7','cinq ans','5','year'),('two-thirds','2/3','half','1/2','share'),('60%','3/5','61%','61/100','share'),('trois jours','3','six jours','6','day'),('three months','3','one month','1','month')]:
 for x,n in [(s,N),(r,M)]:
  for p in ('','  '):assert get(p+x+' ')==[(len(p),len(p+x),n,u)]
assert not get('six (5) years');print('7 pairs, 2 layouts, 1 conflict')
import copy
w={r['id']:r for r in load('wave5')}
for i in a:
 x=copy.deepcopy(w[i]);x['spans'][0][0]['start']+=1
 try:bind(x)
 except (AssertionError,UnicodeDecodeError):continue
 raise ValueError(i)
print('36 refusals')
