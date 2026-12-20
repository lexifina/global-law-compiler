# proof-id: pf-491ecceec28e
# Run beside citations, shared wll_z3 on PYTHONPATH. Exact source contexts: prereg/.
import hashlib,json,sys,re,z3 as z,wll_z3 as w
P=json.load(open('citations')); seed=int(sys.argv[1]); job='z3s-fo0530z13-190640'
for p in P:assert hashlib.sha256(p['quoted'].encode()).hexdigest()==p['sha256']
a,b=[p['quoted'] for p in P[:2]]
assert 'seluruhnya berjumlah' in a and 'Pasal 14\nayat (2) terdiri dari :' in b
word={'dua puluh delapan':28,'tujuh':7,'empat':4,'tiga':3,'dua':2}
def counts(t):
 pairs=re.findall(r'berjumlah (\d+) \(([a-z ]+)\) orang',t)
 assert all(int(n)==word[v] for n,v in pairs);return [int(n) for n,v in pairs]
T,=counts(a);q=counts(b);assert len(q)==8
# All nonempty subsets of a-h. Every possible roster projects to these
# counts, regardless of eligibility, affiliations or other offices.
M=range(1,256);x={m:z.Int('members_'+str(m)) for m in M};total=z.Sum(list(x.values()))
sectors=[z.Sum([x[m] for m in M if m>>j&1]) for j in range(8)]
base=[v>=0 for v in x.values()];parts=[v==n for v,n in zip(sectors,q)]
def run(name,A,show,expect):
 tag='DKI2014:'+name
 key=w.formula_key_memo(A,tag+'|min=');hit=w.memo_get(key)
 r,v=w.check_sat(A,show=show,seed=seed,job=job,tag=tag,use_memo=(seed==17))
 assert r==expect;print(seed,name,r,key,'prior',bool(hit),{k:i for k,i in (v or {}).items() if i!='0'})
# Construct actual ordinary appointment files for SAT checks. Distinct new
# nominees, one affiliation each is sufficient here, never required above.
# Day offsets after promulgation, term time measured in whole years at start.
day,year=z.Ints('day yearsElapsed'); facts=[day>=0,year==0,year>=0,year<4];choices=[]
for i in range(T):
 g=z.Int('sector%d'%i);choices.append(g);age=z.Int('age%d'%i)
 citizen,local,integrity,vision,example,leader,christian=z.Bools(' '.join(s+str(i) for s in
 'citizen jakarta integrity vision example leader christian'.split()))
 eligible=z.And(citizen,local,age>=35,age<=65,integrity,vision,example,leader,christian)
 proposal=z.Int('proposed_by%d'%i);chair_proposes,decision=z.Bools('proposal%d decree%d'%(i,i))
 facts.extend([g>=-1,g<8,eligible,proposal==g,chair_proposes,decision])
 # construct every appointed person with nomination from own delegation
 # and Chair's proposal and decision; governor confirms organisation below.
 if i==0: # even allow PGI secretary within PGI, meeting art 18 criteria
  facts.extend([g==0,age>=45,*z.Bools('PGIhead degree meetingChosen secretaryProposed secretaryDecision')])
facts.append(z.Bool('governorDecree'))
for m in M:
 j=m.bit_length()-1
 facts.append(x[m]==(z.Sum([z.If(g==j,1,0) for g in choices]) if m==1<<j else 0))
# g=-1 is an unused candidate. Give a constructive order for each SAT
# witness to break permutation symmetry. Never constrain UNSAT by this.
def witness(name,clauses,groups):
 A=base+facts+clauses+[v==g for v,g in zip(choices,groups)]
 run(name,A,[x[1<<i] for i in range(8)]+[day,year]+[z.Int('age%d'%i) for i in range(T)],'sat')
standard=[j for j,n in enumerate(q) for _ in range(n)]
witness('facts',[],standard+[-1]);witness('no_total',parts,standard+[-1]);witness('no_breakdown',[total==T],standard+[0])
run('both',base+parts+[total==T],[],'unsat')
for j in range(8):witness('omit_'+chr(97+j),parts[:j]+parts[j+1:]+[total==T],standard+[j])
