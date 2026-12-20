from cut import pairs,drop
from joint_guard import reject
import gzip,json,hashlib,collections
D=json.load(open('send.json'));O=[];S=collections.Counter(); H=lambda s:hashlib.sha256(s.encode()).hexdigest()
P={(d['part'],d['cc'],d['prov']):i for i,d in enumerate(D)}
print(json.loads(next(gzip.open('lang.gz')))['a'].keys())
kind={'languages':'Different numbers across languages','implementation':'Different numbers in treaty copies','figures':'Different written quantities','may':'Different duties across languages'}
for src,cc,id,la,lb,x,y in pairs():
 k=src,cc,id
 if k not in P or drop(id):continue
 i=P[k];d=D[i];S[i]+=1
 a,b,c,e=[d[j] for j in 'abcd'];assert 0<=a<=b<=len(x) and 0<=c<=e<=len(y)
 u=x[a:b];v=y[c:e];w=u+'\n'+v;assert u in d['clip'] and v in d['clip']
 L=reject(dict(d,evidence=d['clip']));G=reject(dict(d,evidence=x+'\n'+y))
 print(i,src,cc,L,G,repr(w),len(x),len(y),la,lb)
 if L:continue
 t=d['tag'];o={s:d[s] for s in ('tag','cc','lang','act','prov','url','why','unit','title','part','a','b','c','d')}
 o.update(key=t,src=t,status_before='flag',level='national',words=w,method=['comparison'],kind=kind[d['k']],family='Boundary and Implementation',detector='cross:'+d['k'],version='1.0',evidence=H(w),verified=False,limited=True,conflict=False,full_left=H(x),full_right=H(y));O.append(o)
assert len(P)==len(D)==len(S) and max(S.values())==1
json.dump(O,open('ext0.json','w'),ensure_ascii=False)
