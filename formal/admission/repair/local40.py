from pathlib import Path as P
import itertools as it,json,os,sys,subprocess,hashlib
for l in P('pre40.sha').read_text().splitlines():
 h,p=l.split(); assert hashlib.sha256(P(p).read_bytes()).hexdigest()==h
source=P('Local40.lean').read_text()
s=source+'\nopen Slice40\nset_option maxRecDepth 4096\n'
def ls(t):return '['+','.join(t)+']'
def num(t):return ls(map(str,t))
def clause(c):return ls(f'({abs(v)-1},{str(v>0).lower()})' for v in c)
def db(cs):return '#'+ls(map(clause,cs))
expected=[];results=[]
for ix,r in enumerate(json.loads(P('r31/panels.json').read_text())):
 n=len(r['groups']);k=r['k']; lower=k-1
 diffs=[[j+1 for j in range(n) if len({col[j] for col in pair})==2] for pair in it.combinations(r['columns'],2)]
 a=diffs+[[ -i for i in c] for c in it.combinations(range(1,n+1),k)]
 steps=r['trace']; t=ls('('+clause(c)+','+num(h)+')' for c,h in steps)
 hints={i for c,h in steps for i in h}; use=sorted(hints & set(range(len(a))))
 mask=[c if j in use else [n+1,-n-1] for j,c in enumerate(a)]
 s+=f'''def a{ix} : DB := {db(a)}
def ss{ix} : List ProofStep := {t}
example : ∀ v : State, ∃ i ∈ refs ss{ix}, ∃ c, a{ix}[i]? = some c ∧ ∀ l ∈ c, v l.1 ≠ l.2 :=
 localize ss{ix} a{ix} (by decide +kernel)
'''
 # Dynamically confirm both control outcomes. Out-of-range and nonunit hints are not silently dropped.
 def probe(d,t,truth):
  global s
  s+=f'#eval replay {db(d)} {t}\n'; expected.append(str(truth).lower())
 probe(a,t,True);probe(mask,t,True);probe(a,'[]',False)
 probe(a,'[([],['+str(len(a))+'])]',False)
 hit=[]
 for bits in it.product((False,True),repeat=n):
  fail=[j for j in use if all(bits[abs(l)-1]!=(l>0) for l in a[j])]
  assert fail;hit.append(fail)
 essential=[]
 for j in use:
  if [j] in hit:
   essential.append(j)
   d=mask[:]; d[j]=[n+1,-n-1];probe(d,t,False)
 # Minimal subcover by deletion (not minimum-cardinality).
 core=use[:];witness={}
 for i in use:
  smaller=[j for j in core if i!=j]
  if all(set(v)&set(smaller) for v in hit):core=smaller
 for j in core:
  i=next(i for i,v in enumerate(hit) if set(v)&set(core)=={j});witness[j]=format(i,'0%db'%n)
 results.append(dict(panel=ix,k=k,db=len(a),diffs=len(diffs),assignments=len(hit),used=use,essential=essential,irreducible=core,delete_witness=witness))
res=json.dumps(results,sort_keys=True,indent=1)+'\n'
for file,val in [('slices40.json',res),('Apply40.lean',s)]:
 if 'emit' in sys.argv:P(file).write_text(val)
 else:assert P(file).read_text()==val
q=subprocess.run([os.environ['L'],'-j1','--stdin'],input=s,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=35)
if q.returncode:print(q.stdout[:740]);sys.exit(1)
lines=q.stdout.splitlines()
for th in ['localize','transport']:
 lines.remove("'Slice40."+th+"' depends on axioms: [propext, Classical.choice, Quot.sound]")
assert lines==expected,lines[:4]
print('terms',len(lines),lines.count('true'),lines.count('false'))
for r in results:print(r['panel'],r['db'],len(r['used']),len(r['essential']),len(r['irreducible']),r['assignments'])
