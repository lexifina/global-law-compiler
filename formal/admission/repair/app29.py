from read18 import *
from bridge18 import table,series
from collections import Counter

def ordinary(a):
 def n(x):return sum(x>=l and (h is None or x<=h)for l,h in a)
 probes={1}|{v for l,h in a for v in [max(1,l),max(1,l-1),h, None if h is None else h+1]if v is not None}
 return all(n(x)==1 for x in probes)

def main():
 tests={};exp={};diagnostic={};sigs=[]
 def add(name,rows,expected=None):
  # Rows use 1-based positive populations. Raw malformed shapes go directly to model below.
  need(name not in tests,'id');lit=table(rows);tests[name]=lit;ok=ordinary(rows);exp[name]=int(ok)
  need(expected in (ok,None),'oracle '+name)
 for k,f,b in inputs():
  src=parse(k,f,b);need(src==json.load(open('read18.json'))[k],'drift');rows=src['rows']
  a=[series(k,r)for r in rows];add(k,a,k!='br');add('reverse_'+k,a[::-1],k!='br')
  add('empty_'+k,a+[(6,4),(10,9)],k!='br');add('extra_'+k,a+a[:1],False)
  if k=='br':
   # Only upper cuts and unaffected starts are fixed. Interval II and final floors are variables.
   l=a[0][1];u=a[-2][1];v=a[:];v[1]=(l+1,v[1][1]);v[-1]=(u+1,None)
   lit=table(v).replace('⟨'+str(l)+',','⟨k-1,').replace('⟨'+str(u)+',none','⟨last-1,none');need('k-1'in lit and 'last-1'in lit,'variable locations')
   sigs.append(f'example (k last : Nat) : (∀ x, count {lit} x = 1) ↔ k = {l}+1 ∧ last = {u}+1 := Edge29.inverse k last')
   for p in [1,2,l-1,l,l+1,l+2,v[1][1]+1,u+2]:
    for q in [1,l,u-1,u,u+1,u+2]:
     t=a[:];t[1]=(p,t[1][1]);t[-1]=(q,None);add(f'var_{p}_{q}',t,p==l+1 and q==u+1)
   # Preserve words vs digit tension: do not treat changes to the Brazilian digit alone as textual readings.
   continue
  for j,r in enumerate(rows[1:],1):
   w=r['atoms'][0];s,e=w['start'],w['end'];n=w['n'];sep='.'if b'.'in b[s:e]else ' '
   for delta in [-1,0,1]:
    changed=b[:s]+format(n+delta,',').replace(',',sep).encode()+b[e:]+(b'\n'*(j+1)if delta==0 else b'')
    changed_read=parse(k,f,changed);t=[series(k,y)for y in changed_read['rows']]
    want=a[:];want[j]=(a[j][0]+delta,a[j][1]);need(t==want and H(changed)!=H(b),'changed parse')
    case=f'text_{k}_{j}_{delta+1}';add(case,t,delta==0);diagnostic[case]=H(changed)
 add('multiplicity',[(1,1),(1,1),(2,2),(3,None)],False)
 add('void',[],False);add('unbounded',[(1,None)],True);add('two',[(1,None),(5,None)],False)
 add('four',[(1,10),(11,200),(201,100000),(100001,None)],True)
 # Same projected table → one consumer call. Keep link to every input, including stable text perturbations.
 cache={};calls={}
 for key,lit in tests.items():
  i=cache.setdefault(lit,len(cache));calls[key]=i
 vals={calls[k]:v for k,v in exp.items()};need(len(vals)==len(cache) and all(vals[calls[k]]==exp[k] for k in exp),'duplicate disagreement')
 out=sigs+['private def outcomes29 (b : List Band) : Nat := if Edge29.scan b then 1 else 0']
 # Keep #eval short, parse only lines with explicit result tag.
 for i in range(0,len(cache),10):
  block=list(cache)[i:i+10];out.append('#eval IO.println ("out29=" ++ toString (List.map outcomes29 ['+','.join(block)+']))')
 return '\n'+'\n'.join(out)+'\n',dict(calls=calls,expected=exp,mutants=diagnostic,distinct=len(cache))
if __name__=='__main__':
 inc,d=main(); print('inputs',len(d['expected']),'distinct',d['distinct'],'mutants',len(d['mutants']),len(set(d['mutants'].values())))
 for p,x in [('Apps29.inc',inc),('oracle29.json',json.dumps(d,sort_keys=True)+'\n')]:
  if sys.argv[1:]==['emit']:
   with open(p,'x')as f:f.write(x)
  need(Path(p).read_text()==x,'oracle')
 if sys.argv[1:]!=['emit']:
  b=Path('replay29.log').read_text();lines=[json.loads(line[6:])for line in b.splitlines() if line.startswith('out29=')];v=sum(lines,[])
  need(len(v)==d['distinct'] and all(type(x)==int and x in (0,1)for x in v),'counts')
  need({k:v[i]for k,i in d['calls'].items()}==d['expected'],'outcome')
  need('error' not in b and 'warning' not in b,'compile')
  for n in ['scan_correct','exact_iff','inverse']:
   need(f"'Edge29.{n}' depends on axioms: [propext, Classical.choice, Quot.sound]" in b,'axioms')
  print('matches',Counter(d['expected'].values()),'distinct',Counter(v))
