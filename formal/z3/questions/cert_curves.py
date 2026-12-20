"""Compare kernel truth search, certificate replay, solver and algorithm on identical propositions."""
from kernel_vote import *
import sat_trace,path_vote,logic,fast,sys,json
os.environ.update(JURIS_LEAN=str(root/'release/bin/lean'),JURIS_CADICAL=str(root/'release/bin/cadical'))

def samples():
 def rows(edges):return [[str(v) for e in edges for v in e]]
 for n in (2,5,9,16,48,128,384):
  # a->b->c-> ... . final demand negated; alternative positive witness
  for case in ('conflict','chain'):
   c=case=='conflict'
   if c or n in (2,16,128,384):
    cs=[[1]]+[[-i,i+1] for i in range(1,n)]+[[-n] if c else [n]]
    yield 'feasibility',case,n,[list(map(str,a)) for a in cs]
    yield 'clocks',case,n,rows([(i,i+1,-1) for i in range(n-1)]+[(n-1,0,n-1-int(c))])
    yield 'replacement',case,n,[[str(int(c)*n),str(n) if not c else '0']]+rows([(i,i+1) for i in range(n)])
    yield 'recursion',case,n,rows([(i,i+1) for i in range(n-1)]+[(n-1,0 if c else n)])
 # directed syntactic citation edges in document order; omit self matches and repeated pairs.
 for z in json.loads((root/'sizes.json').read_text()):
  es=list(dict.fromkeys((a,b) for a,b in z['edges'] if a!=b))
  if es:yield 'recursion',z['cc'],len(es),rows(es)
 # branching refutation vs exhaustive table; extra at-least constraints only
 for n in (2,3,4,5,6):
  v=lambda i,j:str(i*n+j+1)
  cs=[[v(i,j) for j in range(n)] for i in range(n+1)]+[['-'+v(i,j),'-'+v(k,j)] for i in range(n+1) for k in range(i) for j in range(n)]
  yield 'feasibility','pigeon',n,cs

def main(path):
 path=root/path
 seen={r['hash'] for r in map(json.loads,path.open())} if path.exists() else set()
 for k,c,n,r in samples():
  h=digest([k,c,n,r]);op=T[k]['op'];a=typecheck(op,r)
  if h in seen:continue
  out={}
  def ready():
   while os.getloadavg()[0]>=88:time.sleep(10)
  ready()
  for tag,f in [('primary',lambda:fast.solve(op,a)),('replay',lambda:fast.replay(op,a,sum(map(len,r))))]:
   t=time.process_time();b=f();out[tag]=dict(bit=b,cpu=round(time.process_time()-t,6),kb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
  ready()
  out['witness']=sat_trace.certify(a,limit=6) if op=='sat' else path_vote.vote(op,r,limit=6)
  ready()
  answers,s=batch([(k,r)],limit=6);out['table']=dict(s,bit=answers[0]);out['table']['stats']=out['table'].pop('steps')
  row=dict(hash=h,name=k,source=c,n=n,words=sum(map(len,r)),answers=out)
  with path.open('a') as f:f.write(canonical(row)+'\n')
  assert {z['bit'] for z in out.values()}-{None}=={out['primary']['bit']},h

if __name__=='__main__':main('cert_curves.jsonl')
