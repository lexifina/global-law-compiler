import json,gzip,hashlib,sys,copy
from pathlib import Path
if not __debug__:raise RuntimeError
def H(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):
 out={}
 for x in json.load(open(p)):
  assert x['id'] not in out;out[x['id']]=x
 return out
def answer(op,a):
 if op=='next':
  l,s=a;assert l and s==l[0];return all(y-x==1 for x,y in zip(l,l[1:]))
 if op=='distinct':return len(set(a))==len(a)
 if op=='equal':return a[0]==a[1]
 assert op=='sum';return sum(a[0])==a[1]
def calc(i,W,A,D):
 d=W[i];w,op,n,s=i.split(':');assert i==d['id'];base=i.rsplit(':',1)[0]+':'+('held' if w=='w07' else str(1-int(s)));p=W[base];x=p['args'];y=d['args']
 assert d['refs']==p['refs'] and d['spans']==p['spans'] and p['id']==base
 q=lambda a:'sat'if answer(op,a)else'unsat'
 assert q(x)==p['query'] and q(y)==d['query']
 if w=='w07':
  evidence='v5';assert d['scenario']==s and p['scenario']=='held'
  u=[t['value']for t in p['spans'][0]];assert len(u)>1
  def pack(v):return [v,u[0]] if op=='next' else v
  assert x==pack(u);v=list(range(u[0],u[0]+len(u)));j,=[k for k in range(len(u)) if u[k]!=v[k]]
  assert j==p['controlled_slot'] and p['printed']==u[j] and p['repaired']==v[j] and q(pack(v))=='sat' and q(x)=='unsat'
  assert y==pack(v if s=='clean'else u) and s in ('clean','one_change');a,b=u[j],v[j];kind='replace once' if s=='clean'else 'identical to print after inverse edit'
 elif base in A or base in D:
  assert w=='w01' and d['scenario']=='derived' and p['scenario']=='printed'
  if base in A:assert A[base]['args']==x;evidence='v20'
  else:assert D[base]['n']==x and D[base]['disposition']=='printed pair only';evidence='v32'
  if op=='equal':a,t=x;j=0;assert y[1]==t
  else:assert op=='sum' and y[0]==x[0];a=x[1];t=sum(x[0]);j=1
  b=t+1 if a==t else t;assert y[j]==b and q(x)!=q(y);kind='increment' if a==t else 'substitute comparator'
 else:
  assert i=='w01:equal:6:1';return dict(base=base,status='blocked: calendrical manual')
 return dict(base=base,packet=evidence,rule=kind,index=j,operand_before=a,intermediate=b,after=b if y!=x else a,same=x==y,status='derived only')

def run():
 assert H('pre36.sha')=='1d1dbb3e3026d4b5bf0ea77e0e1088507a8a39012ab3f7a7276f3ead56ee7691'
 for l in open('pre36.sha'):
  h,p=l.split();assert H(p)==h
 W,A,D=map(load,['wave5.json','bind20.json','adjudicate32.json']);ids=[r['id']for r in map(json.loads,gzip.open('ledger26.gz','rt')) if r['detail'].get('L008')=='ledger20: generated control'];out={};fails=0
 for i in ids:
  out[i]=calc(i,W,A,D)
  if 'packet'not in out[i]:continue
  for n in range(4):
   f=copy.deepcopy(W[i]);b=out[i]['base']
   if n==0:f['query']='?'
   if n==1:f['args']=[[],1000]if ':sum:' in i or ':next:'in i else [999,1000]
   if n==2:f['refs']=[]
   if n==3:f['spans']=[]
   try:calc(i,{**W,i:f},A,D)
   except AssertionError:fails+=1;continue
   raise ValueError(i,n)
 assert len(out)==33 and sum(t.get('same',False)for t in out.values())==12 and fails==128
 p=Path('links36.json');s=json.dumps(out,sort_keys=True)+'\n'
 if sys.argv[1]=='emit':p.with_suffix('.new').write_text(s);p.with_suffix('.new').rename(p)
 else:assert p.read_text()==s
 print('32 derived, 12 equal to base, 1 blocked, 128 rejected')
if __name__=='__main__':run()
