"""Counterfactual schedule. Construct from raw bytes before asking the two
readers to parse edited twins. Only direct reference determines expected tags.
Review cohort is frozen elsewhere. Controls never enter that cohort."""
from streams import *
def alter(u,start,end,rep):
 t=u['text'];r=dict(u['ref']);s=(t[:start]+rep+t[end:]).encode();i,j=len(t[:start].encode()),len(t[:end].encode())
 need(t.encode()[:i]+rep.encode()+t.encode()[j:]==s,'edit');r.update(size=len(s),end=len(s),span=H(s),sha=H(s));r['file']='CONTROL:'+r['file']
 z=dict(key=key(r),ref=r,text=s.decode());return z,dict(source=u['key'],start=i,end=j,insert=rep,after=H(s))
def variants(a,b,tag):
 # source eligibility before parsing: separate witnesses, no fixtures in originals
 if tag in (0,1,2,3) and a!=b:return
 if tag in (0,1,2,3):
  y=1+max(b)
  if tag==0:yield 1,0,str(y),[y]+b[1:]
  elif tag==1:yield 1,-1,str(y),b[:-1]+[y]
  elif tag==2:yield 0,-1,str(y),a[:-1]+[y]
  else:yield 1,1,str(y)+' '+str(b[1]),b[:1]+[y]+b[1:]
 if tag in (4,5) and len(a)==len(set(a)):
  x=a[0] if tag==4 else a[-2];yield 0,-1,str(x),a[:-1]+[x]
 if tag==6 and not oracle(a,b)[6]:
  x=a[-2]+2;yield 0,-1,str(x),a[:-1]+[x]
 if tag==7 and a==sorted(a):
  x=a[1]+1;yield 0,0,str(x),[x]+a[1:]
def raw(w):
 return [int(m.group())for m in nums(w['text'])]
def suite(g,w):
 # Extend drop controls (only eight equal sorted left rows in linked subset)
 # to any sorted whole input >=2 runs, including shorter whole links.
 pairs=[(w[l],w[r])for d in g for _,l,r in d['links']]
 more=[]
 for l in w.values():
  ref=l['ref'];a=raw(l)
  if ref['start']==0 and ref['end']==ref['size'] and 2<=len(a)<=10 and a==sorted(a):more.append((l,l))
 # more are separate control-only left checks. Right unused by adjacent, never agreement evidence.
 for tag,name in enumerate(TAGS):
  used=set()
  for u,v in (pairs+more if tag==7 else pairs):
   a,b=raw(u),raw(v);orig=oracle(a,b)
   for side,index,rep,z in variants(a,b,tag):
    x=[u,v][side];ref=x['ref'];t=x['text'];m=nums(t)[index]
    if ref['sha'] in used:continue
    used.add(ref['sha']);result=[a,b];result[side]=z
    bad,edit=alter(x,m.start(),m.end(),rep);stable,keep=alter(x,m.start(),m.start(),' ')
    effect=oracle(*result);need(not orig[tag]and effect[tag],name)
    yield dict(tag=name,left=u['key'],right=v['key'],side=side,fault=edit,stable=keep,before=[a,b],after=result,expected=orig,changed=effect)
   if len(used)==32:break
  need(len(used)>=20,name)
def trials(g,w):
 return [dict(id=d['id'],a=d['a'],b=d['b'],tags=oracle(d['a'],d['b']))for d in g],list(suite(g,w))
def controls(t,w):
 for c in t:
  for k in ('source','stable','fault'):
   values=[]
   for side,src in enumerate([c['left'],c['right']]):
    u=w[src]
    if side==c['side'] and k!='source':
     edit=c[k];b=u['text'].encode();i,j=edit['start'],edit['end'];v,n=alter(u,len(b[:i].decode()),len(b[:j].decode()),edit['insert']);need(n==edit,'edit');u=v
    values.append(project(literal(u))['values'])
   need(values==c['after' if k=='fault'else 'before'],'twin')
   yield dict(id=key([c,k]),a=values[0],b=values[1],tags=c['changed' if k=='fault'else 'expected'])
if __name__=='__main__':
 g=list(load('pairs.gz','8d90152b94a6e0aeb4b50075c4fe47c42750c2977c6331b606711761947ebc47'));w={x['key']:x for x in load('windows.gz','9c34339b375f9dcd7f58f09c9b29ffcf814c2ccd94d39523c5506689c2126bdb')}
 p,c=trials(g,w);print(len(p),collections.Counter(v['tag']for v in c));replay('pred.gz',p);replay('edits.gz',c);e=list(controls(c,w));print(len(e));replay('controls.gz',e)
