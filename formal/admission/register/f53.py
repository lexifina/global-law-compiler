'''Closed vocabulary and offsets as S. Independent enumeration via sets of remaining votes, not record highs. No legal readings.'''
import s45
from s45 import *
g=R/'rf'
def tags(t,cc):return calculate(t,cc)[0]
def marks(xs):
 out={};pos=off=0
 for t,f in xs:
  end=pos+len(t);right=off+len(t.encode())
  if f:
   p,q,k=f;key=f'{pos},{off},{end},{right},{p},{q},{str(k=="strict").lower()}'
   out[key]=(off,right,Fraction(p,q),k=='strict')
  pos=end;off=right
 return out
def view(hits,b,c):
 remain=set(range(c+1));rows={}
 for key,(_,_,f,isopen) in hits.items():
  lo=b*f
  fail={n for n in remain if n<lo or n==lo and isopen}
  if not fail:continue
  a=min(fail);z=max(fail)+1;assert fail==set(range(a,z));rows[key]=(a,z);remain-=fail
 return rows
def trace(xs):
 out=[];hs=marks(xs);largest=0
 for b in (0,1,2,4,7,11,12,13):
  for c in (b//2,b):
   d=view(hs,b,c);largest=max(largest,len(d));line=f'{b},{c}\t';out.append(('I',line+str(sum(z-a for a,z in d.values()))+'\t'+':'.join(f'{k},{a},{z}'for k,(a,z)in d.items())))
   starts=[x[0]for x in hs.values()];ends=[x[1]-1 for x in hs.values()]
   for cuts in [starts[:1],ends[-1:],starts]:
    pruned={k:v for k,v in hs.items()if all(p<v[0]or p>=v[1] for p in cuts)};after=view(pruned,b,c)
    out.append(('P',line+str(after==d).lower()+'\t'+':'.join(after)))
 return out,largest
def check():
 cov,cases,_=s45.check();sc=s45.g;assert(g/'Streams.lean').read_bytes()==(sc/'Streams.lean').read_bytes()
 run=(sc/'RunS.lean').read_text().replace('import Consumer','import ConsumerF').replace('  diagnostic ','  traceF ')
 countries={r['source']['sha256']:r['source']['cc']for r in map(json.loads,gzip.open(s/'inputs.gz'))};sources={v[1]:name for name,v in cases.items()}
 original=list(cases);lines=[];apps=['import FrontProof','import Streams','namespace AppsF','open RuleSpan Streams'];expected=[]
 for l in run.splitlines():
  lines.append(l)
  if not l.startswith('  traceF '):continue
  tag=l.split('"')[1];key=tag[:64];kind=tag[64:];cc=countries[key];name=sources[key];t,_,pieces,_=cases[name];a,b=find(t,cc)[0]
  def push(xs,tag):
   vv,m=trace(xs);expected.extend(f'{z}\t{tag}\t{r}'for z,r in vv)
   if m>=2:cov['pair'+tag[64:]]+=1
   if name=='s92'and len(tag)==64:assert m==2
   return vv
  if kind:
   v=push(tags(t[:a]+'_'*(b-a)+t[b:]if kind=='!' else t+'\n',cc),tag)
   for col in 'IP':
    f=lambda x:[r for z,r in x if z==col];assert(f(v)==f(old))==(kind=='+');cov[kind+col]+=1
  else:
   old=push(pieces,key);i=original.index(name);window=(original*2)[i:i+4];wt='('+' ++ '.join(window)+')'
   lines.append('  traceF '+j(key+'w')+' '+wt);push(sum([cases[u][2]for u in window],[]),key+'w')
   for k in range(1,11):
    for z,x in [('f',name),('w',wt)]:apps.append(f'theorem {z}{name[1:]}_{k:02d} : F{k:02d} {x} := front{k:02d} {x}')
 assert lines==(g/'RunF.lean').read_text().splitlines();assert apps+['end AppsF']==(g/'AppsF.lean').read_text().splitlines()
 pay=('\n'.join(expected)+'\n').encode();assert len(expected)==16640 and gzip.open(g/'got.gz').read()==pay
 return cov,cases,pay
if __name__=='__main__':
 c,_,p=check();print(c,H(p))
