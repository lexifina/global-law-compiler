from qaindex import *
from screen17 import *
T=C.Counter()
for n,item,route in items():
 if not item or not english(X[n]) or item[0]['k']=='par':continue
 x,t,a,b,_=item;z=t[a:b];q1=t[max(0,a-50):b+50];q2=t[max(0,a-27):b+27];tr=(x['k'],a==b,bool(re.search('[\n\t\r]',z)),bool(header.search(q1)),bool(header.search(q2)),bool(re.search(r'[A-Z0-9]',q2)),bool('\n' in q2));
 if n in neg:print(n,tr)
 if V[n]['verdict']=='real':T[tr]+=1
print(T.most_common(18))
