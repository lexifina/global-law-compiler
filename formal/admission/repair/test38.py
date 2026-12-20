from delta38 import *
from copy import deepcopy
# Independent recount from old partition and current serialized export.
verify();prev={x['id']:x for x in map(json.loads,gzip.open('ledger26.gz'))};new=list(map(json.loads,gzip.open('ledger38.gz')))
expected=make();files={f:read(f) for f in expected};check(expected,files)
retires=set(j('retire30')['ids']);cases={};up=Counter();counts=Counter();used=Counter()
for n,x in enumerate(new):
 i=x['id'];r=prev.pop(i);a=x['historical'];stop=i in retires
 must((x['action']=='STOP')==stop and (x['action']=='math only')==(r['route']=='J8'),'action')
 must(sorted(a)==sorted(r['codes'].split()) and x['dispatch']==r['route'],'preserve')
 for c,s in a.items():
  must((s=='credit')==(c in r['credit']),'historical')
  if s=='credit'and not stop:used[c]+=1
  if s=='proposed'and c not in r['packets']:up[c,x['reference'][c]]+=1
  counts[c,s]+=1
  cases.setdefault(s,n)
 if stop:cases['STOP']=n
must(not prev and used=={'L018':3362,'L014':3181,'L010':1}and up=={('L014','v27'):22,('L014','v28'):76,('L014','v32'):4,('L008','v32'):4},'delta')
m=j('summary38')['historical'];must({(c,s):k for c,b in m.items()for s,k in b.items()}==counts,'tally')
num=0
for _,n in cases.items():
 t=list(new);t[n]=t[n]|dict(action='accepted');v=files|{'ledger38.gz':(''.join(canon(r)+'\n'for r in t)).encode()}
 try:check(expected,v)
 except ValueError:num+=1
 else:raise ValueError('tamper accepted')
print(len(new),sum(counts.values()),up,used,num)
