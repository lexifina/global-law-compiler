"""Second-pass proof exercise only, outside the frozen book. No change to decisions."""
from bank import stream
from cert_more import kernel,head,open_lock,root,canonical,digest
from route import run_locked
import witness as wt,operator as op,collections

def b(v):
 assert isinstance(v,bool);return str(v).lower()

def bit(a):
 assert a in ('F','T');return a=='T'

def natural(t):
 z=int(t);assert 0<=z<=9999;return z

def week(rows,v):
 (d,),(w,)=rows;y,m,d=map(natural,d.split('-'));w=natural(w)
 return f'verifiedClaim (week (y:={y}) (m:={m}) (d:={d}) (w:={w}) (by unfold greg; decide +kernel) (by decide)) {b(v)} := by\n  apply checked; decide +kernel'

def line(rows,v):
 # x[i] copies, or negates, precisely x[i+1]. Last value fixed. An unqualified cycle is NOT this case.
 xs,=rows;z=b(bit(xs[-1]));ss=[]
 for i,t in enumerate(xs[:-1]):
  assert abs(int(t))==i+2;ss.append(b(int(t)<0))
 assert v is False
 params='['+','.join(ss)+'] '+z
 return f'(∃ t, Agrees {params} (follow {params} :: t)) ∧ (∀ xs, Agrees {params} xs → xs = chain {params}) := by\n  obtain ⟨t,_,p⟩ := line {params}; exact ⟨⟨t,p⟩,fun _ h => only h⟩'

def node(tree,env):
 kids='.empty'
 for x in reversed(tree['unless']):kids=f"(.more {node(x,env)} {kids})"
 return f"(.guard {b(wt.meet(tree['when'],env,True))} {kids})"

def program(code,env):
 # Translate B's own postfix record into instructions. Evaluate its atoms independently of A.
 def cmp(k,o,x):
  y=env[k]
  if o=='=':return op.eq(x,y)
  if o=='!=':return op.ne(x,y)
  return {'<=':op.le,'>=':op.ge}[o](int(y),int(x))
 seq=[]
 for cnf,n in code:
  assert 0<=n<=len(seq) and cnf and all(cnf)
  v=b(all(any(cmp(*a) for a in terms) for terms in cnf));kids=seq[len(seq)-n:];del seq[len(seq)-n:]
  seq.append(sum(kids,[])+['.openList']+['.merge']*n+['.closeRule '+v])
 assert len(seq)==1;return '['+','.join(seq[0])+']'

def guard(a,u,t,v,g):
 tree=node(a,u);ins=program(t,v);val=b(g)
 return f'code {tree} [] = {ins} ∧ applyRule {tree} = {val} := by\n  have e : code {tree} [] = {ins} := by rfl\n  refine ⟨e, (exactTrace _ _).mp ?_⟩\n  rw [e]; rfl'

def statements():
 seen=0
 for f,i,q,l,d in stream():
  seen+=1;c=l['candidate'];e=c['evidence'];w=e.get('annotation',{}).get('world');k=c['type']
  if k not in ['weekday','solutions'] and not w:continue
  h=l['sha256'];assert open_lock(l)==c and d['sha256']==h and d['readback']==l['readback'];assert all(d[r]==v for r,v in run_locked(l).items())
  if w:
   t=e['transcript']['trace'];wt.replay(w,t,len(e['docs']))
   for positive,x,y in [(True,'sides','rules'),(False,'orders','orders')]:
    for j,(a,z) in enumerate(zip(w[x],t[y],strict=True)):
     yield h,f,i,k,x,j,guard(a['guard'],w['facts'],z[-1],t['facts'],positive)
  else:yield h,f,i,k,k,0,(week if k=='weekday' else line)(c['rows'],d['check_result'])
 assert seen==502

def main():
 p=root/'substance';decl=head.replace('import Juris','import substance.Transitions\nopen Transition');mapping={};cc=collections.Counter()
 for h,f,i,k,x,j,cl in statements():
  a=[h,x,j];z=digest(a);assert z not in mapping;mapping[z]=dict(lock=h,panel=f,id=i,task=k,field=x,index=j);cc[x]+=1
  decl+=f'theorem q_{z} : {cl}\n#print axioms q_{z}\n'
 kernel(p/'Replay.lean',decl,len(mapping));(p/'mapping.json').write_text(canonical(mapping));print(cc,'from',len(set(x['lock'] for x in mapping.values())),'locks')
if __name__=='__main__':main()
