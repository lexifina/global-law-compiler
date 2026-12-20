"""Frozen SMT syntax only. No text or application claims. Preserve every old flag."""
from direct6 import *
import copy,itertools
from groups16 import groups

def flat(x):
 if type(x)is tuple and x[0]=='and':
  for v in x[1:]:yield from flat(v)
 else:yield x

def language(r):
 f=r['family'];s=r['statement']
 if f.startswith('w01:'):return inline(tree(s)[0],{}),{'n':'Int'}
 if f.startswith('single:'):q,=json.loads(s);return parse(f,q,'')
 h=HEAD[json.loads(r['evidence'])['file']];return parse(f,s,h['decl'])

def powers(n):return range(1<<n)
def subset(x,i):return x&i==x
def minima(U):return sorted(i for i in U if not any(j!=i and subset(j,i) for j in U))
def pick(i,A):return tuple(v for j,v in enumerate(A) if (i>>j)&1)
def listbits(i,A):return list(pick(i,range(len(A))))

# Alternate proof of coverage: pure order on finite named elements =>
# distinct rank permutation suffices (strict atoms only, positive); one
# representative per unary integer comparison region; total boolean cubes.
def replay(A,D):
 names=sorted(D);order=any(n.startswith('|')for n in names)
 if order:
  need(all(type(x)is tuple and x[0]=='<' and len(x)==3 and all(type(n)is str and D[n]=='Int'for n in x[1:])for x in A),'order')
  space=itertools.permutations(range(len(names)))
 else:
  cuts={n:{0}for n in names if D[n]!='Bool'}
  def inspect(t):
   if type(t)is bool or type(t)is str and D[t]=='Bool':return
   op,*a=t
   if op in ('not','and','or','=>'):
    for x in a:inspect(x)
   elif op in ('=','distinct') and all(type(x)is bool or type(x)is str and D[x]=='Bool'for x in a):return
   else:
    need(op in ('<=','<','>','>=','=') and len(a)>=2,'grammar')
    for x,y in zip(a,a[1:]):
     n,k=(x,y) if type(x)is str else (y,x)
     need(D[n] in ('Int','Real') and type(k)is Q and k.denominator==1,'unary')
     cuts[n].update([int(k)-1,int(k),int(k)+1])
  for v in A:inspect(v)
  for n,s in cuts.items():
   if D[n]=="Real":
    z=sorted(s);s.update(Q(a+b,2) for a,b in zip(z,z[1:]))
  space=product(*[(False,True) if D[n]=='Bool'else sorted(cuts[n]) for n in names])
 seen=set();count=0
 for p in space:
  e=dict(zip(names,p));seen.add(sum(1<<k for k,x in enumerate(A) if calc6(x,e)));count+=1
 return seen,count

def derive(i,t,D):
 A=list(flat(t));full=(1<<len(A))-1;space,count=replay(A,D)
 no=set();ok={}
 for mask in powers(len(A)):
  p=('and',*pick(mask,A));sat,_,w,_=reduce6(p,D)
  need(sat==any(subset(mask,j)for j in space),'subquery')
  if sat:
   e={n:w.get(n,False if s=='Bool'else 0)for n,s in sorted(D.items())};need(calc6(p,e),'bad witness')
   ok[mask]={n:str(x)for n,x in e.items()}
  else:no.add(mask)
 cores=minima(no);edits=minima({full^x for x in ok})
 need(all(any(subset(c,m)for c in cores)==(m in no) and any(subset(d,full^m)for d in edits)==(m in ok)for m in powers(len(A))),'frontiers')
 q='sat' if full in ok else 'unsat'
 return dict(id=i,atoms=list(map(repr,A)),sorts=D,probes=count,subsets=full+1,q=q,cores=[listbits(c,A) for c in cores],corrections=[dict(delete=listbits(d,A),witness=ok[full^d])for d in edits])

def note(f):
 if f.startswith('intl:B'):return 'Tail requires here and not here even with both supplied facts removed.'
 return {'first:Z4':'Two incompatible old assignments; isolate alternative assumptions, never assert both.',
 'first:Z6':'special required as well as excluded; no threshold choice helps.',
 'intl:E3':'Check tail separately: either literal true or conjunction of a formula and negation of its De Morgan equivalent.',
 'single:cycle':'Strict order cycle only; not evidence of factual conflict.',
 'single:reach':'Path forces the denied endpoint; no extracted factual value.',
 'nation:F2':'Integer zero fits, guard alone decides.', 'nation:F3':'515 fits, guard alone decides.',
 'nation:X1':'Typed links only. Distinct ends impossible with shared root; possible in two free components. No input grounding.',
 'w01:replay':'Membership of supplied n in [1,30] only. No month or event validated.'}[f]
def final():
 lock={x.split()[0]for x in open('held37.locks')};g=groups()
 ids={x['id'] for x in map(json.loads,gzip.open('ledger26.gz')) if x['kind']=='Z3'and set(x['codes'].split())&set('L001 L006 L012 L015 L019'.split())}
 old={x['id']:x for src in ['route4','direct6']for x in map(json.loads,gzip.open(src+'.gz')) if x['id'] in ids}
 out={};bad=collections.Counter()
 for r in rows():
  i=r['id']
  if i not in ids:continue
  need(g[i] in lock,'group');f=r['family'];t,D=language(r);d=derive(i,t,D);s=H(r['statement'].encode())
  need(s==old[i]['statement_sha'] and [d['q']]==(old[i]['status']if 'status'in old[i]else [old[i]['query']]),'mismatch')
  if f.startswith('intl:'):
   tail=t[-1];want=f=='intl:E3'and type(tail)is bool
   need(reduce6(tail,D)[0]==want,'tail');d['tail_sat']=want
  d.update(sha=s,reason=note(f),decision='hold');need(i not in out,'duplicate');out[i]=d
  for field,v in [('cores',d['cores']+[[]]),('q','changed'),('corrections',[]),('sha',''),('atoms',[]),('decision','accept')]:
   try:accept(d,d|{field:v})
   except Reject:bad[field]+=1
   else:raise AssertionError(field)
 need(set(out)==ids,'uncovered')
 print(len(ids),sum(d['probes']for d in out.values()),sum(d['subsets']for d in out.values()),sum(len(d['cores']) for d in out.values()),sum(len(d['corrections']) for d in out.values()),collections.Counter(d['q']for d in out.values()),bad)
 path=Path('explain37.json');emit=sys.argv[1:]==['emit']
 if emit:
  with path.open('x') as p:json.dump(out,p,sort_keys=True)
 accept(out,json.loads(path.read_bytes()))
def accept(d,got):need(json.dumps(d,sort_keys=True)==json.dumps(got,sort_keys=True),'changed')
if __name__=='__main__':final()
