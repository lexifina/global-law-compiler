import re,collections
N='[一二三四五六七八九十百千]+'
A=rf'第({N})条((?:の{N})*)'
ref=re.compile(A+rf'第({N})項');start=re.compile('(?m)^'+A+'　');mark=re.compile('(?m)^([０-９]+)　')
def num(n):
 a=b=0
 for ch in n:
  if ch in '十百千':a+=(b or 1)*10**(' 十百千'.index(ch));b=0
  else:b='〇一二三四五六七八九'.index(ch)
 return a+b
def tag(m):return '-'.join(str(num(n)) for n in [m[1]]+m[2].split('の')[1:])
def count(i,t):
 s=list(start.finditer(t));ms=[int(m[1]) for m in mark.finditer(t)]
 if len(s)==1 and tag(s[0])==i.split('#art:')[-1] and ms==list(range(2,len(ms)+2)) and '削除' not in t:return len(ms)+1
 return 0
def scan(T,D):
 by=collections.defaultdict(list);c=collections.Counter();out=[]
 for a,t in T.items():by[t].append(a)
 for i,t in D.items():
  n=count(i,t);a=i.split('#')[0]
  if not n:continue
  c['valid']+=1
  for m in ref.finditer(t):
   h=t[:m.start()];u=re.sub(r'（(?:明治|大正|昭和|平成|令和)[^（）]{1,48}号）$','',h);f='named'
   target=next((by[u[-k:]] for k in range(min(len(u),70),2,-1) if u[-k:] in by),[])
   if not target and re.search(r'(?m)^(?:第'+N+'条(?:の'+N+')*|[０-９]+)　$',h.split('\n')[-1]):target=[a];f='internal'
   if len(target)!=1:continue
   j=target[0]+'#art:'+tag(m);c[f]+=1
   if j not in D:continue
   b=count(j,D[j]);c[f,'resolved']+=bool(b)
   if b and b<num(m[3]):out.append([f,i,j,(T[target[0]]+h[len(u):] if f=='named' else '')+m[0],b])
  for m in re.finditer(rf'(?m)^([０-９]+)　前({N})項',t):
   c['back']+=1
   if int(m[1])<=num(m[2]):out.append(['back',i,i,m[0],n])
  for line in t.splitlines():
   maps={}
   for m in re.finditer(r'([^、。 「」]{2,45}中)「([^「」]{2,50})」とあるのは「([^「」]{1,60})」',line):
    c['maps']+=1;k=(m[1],m[2])
    if maps.setdefault(k,m[3])!=m[3]:out.append(['maps',i,i,m[0],n])
 return c,sorted(out)

def shortlist(T,D):
 stat,rows=scan(T,D)
 return [r for r in rows if r[0] in ('named','internal') and r[-1]>=2]
