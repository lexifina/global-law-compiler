import sys,os
os.chdir('/data/lint/work/compose');sys.path.insert(0,os.getcwd())
import binds,hashlib,json,itertools,collections
from pathlib import Path
def var(a):return tuple(a[k] for k in ['subject','measure','unit','when','frame'])
def used(d,fs):
 for f in fs:
  for l in binds.leaves(f):
   a=d['atoms'][l]
   yield (l,a)
D,J,S=binds.sample()
assert len(J)==len(set(J))==189
assert Path('v3/binding.tsv').read_text().splitlines()==['\t'.join(map(str,[i,n,D[n][0],D[n][1],l,r,*v]))for i,(n,l,r,v)in enumerate(S)]
print(hashlib.sha256(Path('v3/binding.tsv').read_bytes()).hexdigest())
C=collections.Counter(); R=[]
for n,l,r,v in J:
 d=D[n][-1];cc=D[n][0];ix=S.index((n,l,r,v)) if (n,l,r,v)in S else -1
 for a in d['answers']:
  q=a['question']
  if {l,r}<=set(q['rules']):
   bg=[d['component'][str(i)][1] for i in a['background_indices']]
   main=[e for _,e in q['test']]
   keys={var(z)for k,b in used(d,bg+main)for z in b.values() if isinstance(z,dict)and'measure'in z}
   if v[1].startswith('present subset'):
    u=v[:1]+('members present',)+v[2:];w=v[:1]+('sitting members',)+v[2:]
    ok=any(b['kind']=='subset'and var(b['var'])==u and var(b['value'])==w and b['op']=='<=' for _,b in used(d,bg))
    C['bridge',ok]+=1
   else:ok=v in keys;C['direct',ok]+=1
   if not ok:R.append((ix,cc,n,l,r,v[1],q['kind'],a['signal']))
print(C,len(R),R[:13])
