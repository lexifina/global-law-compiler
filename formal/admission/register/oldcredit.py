# • reattribute the official-page sample separately from planted contests
from pathlib import Path as P
import hashlib,json,collections,gzip
import pyarrow.parquet as pq
b=P('proofs/register');f=b/'credit.json'; C=collections.Counter
d=json.loads(f.read_bytes());d['credit']=[r for r in d['credit'] if not r['stage'].startswith('discovery:')]
def read(p):
 d['credit_sources'][str(p)]=hashlib.sha256(P(p).read_bytes()).hexdigest();return str(p)
def rows(p):return list(map(json.loads,(gzip.open if str(p).endswith('gz')else open)(read(p))))
a=pq.read_table(read('detect/ledger/findings.parquet'),columns=['scope','origin','found','nominated','wave','status'],use_threads=False).to_pylist()
for status in ['official','copy']:
 A=[r for r in a if r['scope']=='law'and r['status']==status];assert A
 def counts(k):return {m:sum(m in r[k]for r in A)for m in ['Z3','Lean']}
 print(status,len(A),counts('nominated'),counts('found'))
 d['credit'].append(dict(stage='discovery: '+status,records=len(A),shortlisted=counts('nominated'),credited=counts('found'),credit='Ledger tally after review, not proof of correctness.'))
 if status=='official':sel={r['origin']:r for r in A if r['wave']==5}
p=P('waves/w05');E=rows(p/'evidence.jsonl');read(p/'formal/zcheck.py');O={r['id']for r in rows('detect/inputs/official.jsonl')if r['wave']==5 and r['official']=='same text'};assert set(sel)==O and len(O)==10
A=rows(p/'formal/alarms.jsonl.gz');L=rows(p/'formal/discovery.lock.gz');N=collections.Counter();R=[]
for r in E:
 i=r['id']
 if i not in sel:continue
 a,h=r['files'][:2];match=lambda q:q['doc']['file']==a and q['second']['file']==h
 loc=[x for x in L if match(x['question'])];assert len(loc)==1
 z=loc[0];rules=z['question']['rules'];x,y=(rules[k][0][0]for k in ['a','b']);assert rules==dict(a=[[x,x]],b=[[y,y]],mode='either')
 alarms=[k for k in A if match(k)];flag=x!=y
 assert flag==('Z3'in sel[i]['nominated'])==('Z3'in r['pipeline']) and len(alarms)==int(flag)
 assert 'Z3'not in sel[i]['found'];N.update(sel[i]['found']);R.append(dict(id=i,slot=[x,y],receipt=z['receipt'],alarm=flag,other=sel[i]['found']))
assert len(R)==10 and sum(z['alarm'] for z in R)==9;print('w5',N)
d['credit'].append(dict(stage='discovery: wave 05 same text',records=len(R),fixed_slot_flags=9,script_on_same_slots=9,solver_only=0,other_shortlists=N,none_left=sum(not z['other'] for z in R),credit='The formal arm picks a paired slot, preferring unequal numbers BEFORE solving. Comparing those integers reproduces all ten signs. One formal-only nomination; credit the pairing, not the solver. The separate script arm did not have all the same slots. Shortlists overlap. Ten official-page matches, not ten proven legal errors.',checks=R))
f.write_text(json.dumps(d,indent=1))
reg=pq.read_table(b/'audit.parquet',columns=['kind','id','evidence'],use_threads=False);M={r['id']:json.loads(r['evidence'])for r in reg.to_pylist() if r['kind']=='Z3' and r['id'].startswith(('single:','detect:'))}
for name,prefix in [('method','single:'),('detect','detect:')]:
 rs=rows(b/(name+'.jsonl'));m=C()
 for r in rs:
  if r.get('attacks')==[]:m['abstain']+=1;continue
  old=M.pop(prefix+r['id']);old={k:v for k,v in old.items() if k not in ('partial_insensitive','double','routing')};m['match' if r==old else 'changed']+=1
 print(name,m);assert not m['changed']
assert not M
