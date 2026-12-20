"""Project entire linked streams from strong/1, not one chosen numeral per receipt.
No historical question, answer or solver used. See PLAN.md."""
from receipts import H,Reject,need,write,json,Path,gzip,collections,re,sys
from blind_extract import literal
from strong import validate,add,rule
if not __debug__:raise RuntimeError('enable checks')
def load(f,h):
 p=Path(f);need(H(p.read_bytes())==h,f);return map(json.loads,gzip.open(f))
def J(d):return json.dumps(d,separators=(',',':'),sort_keys=True,ensure_ascii=False)
def key(d):return H(J(d).encode())
def replay(f,rows):
 if sys.argv[1:]==['write']:
  need(not Path(f).exists(),f+' frozen');write(f,rows)
 need(list(map(json.loads,gzip.open(f)))==rows,f)
TAGS='absent omitted lists omission duplicate doubled jump adjacent'.split()
# Independent direct reference, no recursive code from Lean.
def oracle(a,b):
 return [b[0] not in set(a),not set(a)>=set(b),set(a)!=set(b),
         a in [b[:i]+b[i+1:] for i in range(len(b))],len(a)!=len(set(a)),
         any(x==y for x,y in zip(a,a[1:])),max(y-x for x,y in zip(a,a[1:]))>=2,a!=sorted(a)]
def nums(t):return list(re.finditer(r'\d+',t))
def project(r):
 validate(r);t=r['text'];ref=r['source']['locator'];fs=[f for f in r['fields']if f['role']=='number' and type(f['value'])is str]
 ms=nums(t);need(len(ms)==len(fs) and ref['start']==0 and ref['end']==ref['size']==len(t.encode())and H(t.encode())==ref['sha']==ref['span'],'byte identity')
 p=rule(t,**r['source']);xs=[];spans=[]
 for m,f in zip(ms,fs):
  i,j=m.span();a=len(t[:i].encode());b=a+len(m.group().encode());s=H(t.encode()[a:b]);x=int(m.group())
  need((f['start'],f['end'],f['value'],f['start_byte'],f['end_byte'])==(i,j,m.group(),a,b),'reading')
  add(p,**f,span=s);xs.append(x);spans.append(dict(start=a,end=b,sha=s))
 if xs:add(p,'list',xs,ms[0].start(),ms[-1].end(),unit='printed integer',node='all-decimal-runs')
 validate(p);return dict(rule=p,values=xs,spans=spans)
def inventory():
 w={x['key']:x for x in load('windows.gz','9c34339b375f9dcd7f58f09c9b29ffcf814c2ccd94d39523c5506689c2126bdb')}
 q={x['source']['source_key']:x for x in load('literals.gz','4b7d37be50228831188eee4e4c05239b081ff526a081c88f66f06563f7fd3d08')}
 idx={};groups={};skip=[];seen={}
 for x in load('link.gz','e3a7c6eaf4f3322cac2cb3222a8f8a6d962786ebc26a17ef793e484964a2971c'):
  if x['channel']!='whole':continue
  i=x['id'];need(i not in seen,'duplicate receipt');seen[i]=1
  if 'keys'not in x:skip.append([i,x['reason']]);continue
  l,r=x['keys'];p,s=[w[k]['ref']['file'].split('/')for k in (l,r)]
  if p==s or p[:4]!=s[:4]:skip.append([i,'paths']);continue
  for k in (l,r):
   if k not in idx:
    need(literal(w[k])==q[k],k);idx[k]=project(q[k])
  a,b=[idx[k]['values']for k in (l,r)]
  if min(len(a),len(b))<3 or max(len(a),len(b))>10:skip.append([i,'length']);continue
  v=key([a,b]);link=[i,l,r];d=groups.setdefault(v,dict(id=v,a=a,b=b,links=[]))
  need([d['a'],d['b']]==[a,b],'hash collision');d['links'].append(link)
 return w,list(groups.values()),skip,idx
if __name__=='__main__':
 w,g,s,p=inventory();k=sorted({j for d in g for _,l,r in d['links']for j in(l,r)})
 print('cohort',len(g),'pairs',sum(len(d['links'])for d in g),'files',len(k),'out',collections.Counter(t for _,t in s))
 replay('streams.gz',[p[j]['rule']for j in k]);replay('pairs.gz',g);replay('out.gz',[dict(id=i,reason=v)for i,v in s])
