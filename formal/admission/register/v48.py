'''Separate label and position calculation, as S. In V use independent byte ownership, set subtraction and enumeration of all subsets for optimum.'''
import s45
from s45 import *
g=R/'rv'
def check():
 cov,cases,_=s45.check();sc=s45.g
 assert(g/'Streams.lean').read_bytes()==(sc/'Streams.lean').read_bytes()
 apps=(sc/'AppsS.lean').read_text().replace('SpanProof','MaskProof').replace('AppsS','AppsV').replace('theorem t','theorem v').replace(' : S',' : M').replace(':= span',':= mask');assert (g/'AppsV.lean').read_text()==apps
 run=(sc/'RunS.lean').read_text().replace('import Consumer','import ConsumerV').replace('  diagnostic ','  traceV ');assert run==(g/'RunV.lean').read_text()
 expected=[];srcs={r[1]:r[0] for r in cases.values()};countries={r['source']['sha256']:r['source']['cc']for r in map(json.loads,gzip.open(s/'inputs.gz'))}
 for l in run.splitlines():
  if not l.startswith('  traceV '):continue
  tag=l.split('"')[1];key=tag[:64];kind=tag[64:];t=srcs[key];cc=countries[key];a,b=find(t,cc)[0]
  if kind=='!':t=t[:a]+'_'*(b-a)+t[b:]
  if kind=='+':t+='\n'
  _,rows=calculate(t,cc);hits=[r for z,r,w in rows if z=='H'];n=len(hits);assert n<=6;positions={};lo=[];hi=[]
  for i,r in enumerate(hits):
   _,start,_,end,*_=r.split(',');lo.append(int(start));hi.insert(0,int(end)-1)
   for j in range(int(start),int(end)):
    assert j not in positions;positions[j]=i
  f=len(t.encode());hi.extend([0,0,f]);prev=set();D=[];Q=[]
  for addresses in ([],lo[:1],hi[:1],lo,hi,lo+hi):
   ids=[positions[p] for p in addresses if p in positions];new=set(ids)
   D.append('\t'.join(map(str,[len(new),len(prev&new),':'.join(hits[i]for i in ids),':'.join(v for i,v in enumerate(hits)if i not in new)])));prev=new
  for den in range(1,9):
   for v in range(den+1):
    failures=[]
    for i,hit in enumerate(hits):
     p,q,z=hit.split(',')[-3:];cmp=int(p)*den-v*int(q)
     if cmp>0 or (cmp==0 and z=='true'):failures.append(i)
    opt=min(len(m) for j in range(n+1)for m in itertools.combinations(range(n),j)if not set(failures)-set(m));assert opt==len(failures)
    for budget in range(n+1):
     fail=hits[failures[budget]]if budget<opt else '-';Q.append(f'{v},{den},{budget}\t{opt}\t{fail}');cov['short' if budget<opt else 'enough']+=1
  if not kind:orig=[D,Q]
  for x,new,old in zip('DQ',[D,Q],orig):
   if kind:assert (old==new)==(kind=='+');cov[kind+x]+=1
   expected.extend(x+'\t'+tag+'\t'+v for v in new)
 pay=('\n'.join(expected)+'\n').encode();assert len(expected)==15362 and gzip.open(g/'got.gz').read()==pay
 return cov,cases,pay
if __name__=='__main__':
 c,_,p=check();print(c,H(p))
