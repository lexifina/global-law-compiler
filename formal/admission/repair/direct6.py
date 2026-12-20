"""Subset parser & direct reductions. Answers never supplied to dispatch.
For pinned audited formulas with sorts from declaration headers and single.py.
No z3 import. Not an SMT validator or a general decision procedure.
"""
from plain import *
from fractions import Fraction as Q
from itertools import product
HEAD=json.load(open('declarations6.json'))

def tree(s):
 st=[[]]
 for t in re.findall(r'[()]|[^\s()]+',s):
  if t=='(':st.append([])
  elif t==')':
   need(len(st)>1 and st[-1],'syntax');part=st.pop();st[-1].append(part)
  else:st[-1].append(t)
 need(len(st)==1,'syntax');return st[0]

def inline(t,env):
 if type(t)is str:
  if t in env:return env[t]
  if t in ('true','false'):return t=='true'
  if re.fullmatch(r'\d+(?:\.\d+)?',t):return Q(t)
  return t
 op,*a=t
 if op=='let':
  defs,body=a;patch={v:inline(p,env) for v,p in defs};need(len(defs)==len(patch)and not (patch.keys()&env.keys()),'binder')
  return inline(body,env|patch)
 if type(op)is list:need(op==['_','at-least','2'],'pb');op='atleast2'
 return (op,*[inline(x,env) for x in a])

def free(t):
 if type(t)is tuple:return set().union(*map(free,t[1:]))
 return {t} if type(t)is str else set()

def calc6(t,e):
 if type(t)is str:return e[t]
 if type(t)is not tuple:return t
 op=t[0];a=[calc6(v,e)for v in t[1:]]
 if op=='ite':b,x,y=a;return x if b else y
 if op=='not':b,=a;return not b
 if op=='and':return all(a)
 if op=='or':return any(a)
 if op=='atleast2':return sum(a)>=2
 if op=='=>':b,c=a;return not b or c
 if op=='xor':b,c=a;return b!=c
 if op=='=':return len(set(a))==1
 if op=='distinct':return len(set(a))==len(a)
 if op in ['<','>','<=','>=']:
  return all({'<':x<y,'>':x>y,'<=':x<=y,'>=':x>=y}[op] for x,y in zip(a,a[1:]))
 if op=='-':return -a[0]if len(a)==1 else a[0]-sum(a[1:])
 if op=='+':return sum(a)
 if op=='*':
  r=1
  for x in a:r*=x
  return r
 if op in ('mod','div'):
  x,y=a;need(y>0,'denominator');return x%y if op=='mod' else x//y
 raise Reject('unknown '+op)

def terms(t):
 # affine non-branching terms only
 if not free(t):return {},calc6(t,{})
 if type(t)is str:return {t:Q(1)},Q(0)
 op,*a=t
 if op=='*':
  x,y=a
  if free(x):x,y=y,x
  need(not free(x),'product');v=calc6(x,{});c,k=terms(y)
  return {i:b*v for i,b in c.items()},k*v
 need(op in ('+','-'),'term');c={};k=0
 for i,x in enumerate(a):
  h,l=terms(x);v=-1 if op=='-' and (i or len(a)==1) else 1
  k+=v*l
  for n,y in h.items():c[n]=c.get(n,0)+v*y
 return {n:y for n,y in c.items() if y},k

def cuts(t,D,R):
 if type(t)is not tuple:return
 op,*a=t
 if op in ('<=','>=','<','>','=','distinct') and any(D[n]!='Bool' for n in free(t)):
  need(len(a)==2 or op not in ('=','distinct'),'arity')
  if a==[('mod','c',Q(100)),Q(0)] and op=='=':
   need(D=={'c':'Int'},'mod sort');return
  # ite only in single:omit with two constant arms and a unary cut in its test
  if any(type(x)is tuple and x[0]=='ite' for x in a):
   for x in a:
    if not free(x):continue
    need(type(x)is tuple and x[0]=='ite' and not free(x[2])and not free(x[3]),'branch')
    cuts(x[1],D,R)
   return
  for x,y in zip(a,a[1:]):
   c,k=terms(('-',x,y))
   if c:
    need(len(c)==1,'crossing');(n,v),=c.items();R[n].add(-k/v)
  return
 need(op in ('or','and','=>','xor','atleast2','not','=','distinct'),'connective')
 for x in a:cuts(x,D,R)

def points(s,r):
 if s=='Bool':return [False,True]
 a=sorted(r)
 if not a:return [0]
 z=[a[0]-1,*a,*[(b+c)/2 for b,c in zip(a,a[1:])],a[-1]+1]
 # In Int take both neighbours of each root; no rounding for Real
 if s=='Int':return sorted({k//1+d for k in a for d in (-1,0,1)})
 need(s=='Real','sort');return sorted(z)

def parts(t):return sum(map(parts,t[1:]),[]) if type(t)is tuple and t[0]=='and' else [t]
def reduce6(t,D):
 need(free(t)<=D.keys(),'symbols');D={n:D[n]for n in sorted(free(t))}
 # Known substitutions before unary analysis (old vs new).
 fixed={}
 for x in parts(t):
  if type(x)is tuple and x[0]=='=' and len(x)==3:
   l,r=x[1:]
   if type(l)is str and not free(r):fixed[l]=calc6(r,{})
 if set(D)==set(fixed):
  b=calc6(t,fixed);need(type(b)is bool,'truth');return b,'evaluate',fixed,1
 if not all(v=='Bool'for v in D.values()):
  if set(D)in ({'r','a','x'},{'v','x'}) or any(n.startswith('|')for n in D):return graph(t,D)
 R={n:set() for n in D};cuts(t,D,R);n=0
 grids=[points(s,R[k])for k,s in D.items()]
 if D=={'c':'Int'}:grids=[sorted({j+i for j in grids[0]for i in range(-100,101)})]
 for p in product(*grids):
  e=dict(zip(D,p));n+=1;b=calc6(t,e);need(type(b)is bool,'truth')
  if b:return True,'truth'if not any(R.values())else'cuts',e,n
 return False,'truth'if not any(R.values())else'cuts',{},n

def graph(t,D):
 typ,=set(D.values());need(typ in ('Int','Real'),'type')
 # Difference bounds u-v <= c or < c, integral weights. Strict rational
 # bounds can be tightened by 1/(V+1): every simple cycle has <= V edges.
 # Any positive integral slack stays positive, zero with strict becomes negative.
 step=1 if typ=='Int' else Q(1,len(D)+2)
 edges=[]
 for x in parts(t):
  op,*a=x;need(op in ('<','<=','>','>='),'order')
  for y,z in zip(a,a[1:]):
   if op.startswith('>'):y,z=z,y
   c,k=terms(('-',y,z));need(k==int(k),'weight')
   u=[n for n,j in c.items()if j==1];v=[n for n,j in c.items()if j==-1]
   need(len(u)<=1 and len(v)<=1 and len(c)==len(u)+len(v),'difference')
   edges.append(((u or [None])[0],(v or [None])[0],-k-(step if len(op)==1 else 0)))
 dis={n:0 for n in [*D,None]}
 for _ in range(len(dis)):
  change=False
  for u,v,k in edges:
   if dis[u]>dis[v]+k:dis[u]=dis[v]+k;change=True
  if not change:
   e={n:dis[n]-dis[None]for n in D};need(calc6(t,e)is True,'potential')
   return True,'path',e,len(edges)
 return False,'path',{},len(edges)

def parse(f,s,header):
 D={};a=[]
 for x in tree(header+'\n'+s):
  if f.startswith('single:'):a.append(x);continue
  if x[0]=='declare-const':
   _,n,v=x;need(n not in D and v in ('Bool','Int','Real'),'declaration');D[n]=v
  else:
   op,b=x;need(op=='assert','expected assertion')
   if type(b)is list and b[0]=='exists':
    need(f=='first:Z2'and b[1]==[['r','Real']]and 'r'not in D and not a,'binder');D['r']='Real';b=b[2]
   a.append(b)
 need(a,'empty');t=inline(['and',*a],{})
 if f.startswith('single:'):
  D={n:'Bool'if f[7:] in ('reach','fixed','sat')else'Int'for n in free(t)}
 return t,D

def replay6(r):
 f=r['family'];e=json.loads(r['evidence']);s=r['statement'];single=f.startswith('single:');block=''
 if not single:
  h=HEAD[e['file']];need(h['sha']==e['sha'] and s==e['formula'],'source formula');block=h['decl']
 got=[];cert=[]
 for q in (json.loads(s) if single else [s]):
  t,D=parse(f,q,block);sat,m,w,n=reduce6(t,D)
  got.append('sat'if sat else'unsat');cert.append(dict(method=m,tested=n if m!='path'else None,edges=n if m=='path'else None,assignment={i:str(v)for i,v in w.items()} if sat else None))
 if single:
  if f=='single:fixed':need(len(got)==(2 if got[0]=='sat'else 1),'models');answer=got!=['sat','unsat']
  else:ans,=got;answer=ans==('unsat'if f[7:]in ('diff','cycle','sat','empty')else'sat')
  need(answer is e['answer'] is e['python'] and got==[v['status'] for v in e['attacks']],(f,answer,got,e['answer'],e['python'],[v['status'] for v in e['attacks']]))
 else:
  need(got==[e['r']],'stored');answer=got[0]
 need(got==[v['status']for v in e['double']]==[v['second']for v in e['double']],'double')
 return dict(id=r['id'],family=f,statement_sha=H(s.encode()),reported=answer,status=got,cert=cert,codes=r['codes'],lane='deck/control'if single else 'coupled'if f in ('nation:N6','nation:T1')else 'direct')

def run():
 out=[]
 for r in rows():
  if not r['family'].startswith(('nation:','intl:','first:','single:')):continue
  try:out.append(replay6(r))
  except Exception:print(r['id'],r['statement'][:300]);raise
 c=collections.Counter((q['lane'],q['cert'][0]['method'],'L017'in q['codes']) for q in out)
 need(len(out)==711,'all');print(c)
 if sys.argv[1:]==['write']:
  need(not Path('direct6.gz').exists(),'exists');write('direct6.gz',out)
 if sys.argv[1:]!=['test']:need(out==list(map(json.loads,gzip.open('direct6.gz'))),'drift')
if __name__=='__main__':run()
