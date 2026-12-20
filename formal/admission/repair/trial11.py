# No receipt metadata, labels or historical examples. Run unmarked bytes and exact producer predicates.
import sys,os,subprocess,json,hashlib,gzip,base64,z3,functools
from pathlib import Path
if not __debug__:raise RuntimeError('enable asserts')
def pin(f,d):
 b=Path(f).read_bytes();assert hashlib.sha256(b).hexdigest()==d;return b

def parse(b):
 terms=[];i=0
 for line in b.split(b'\n'):
  rest=line.lstrip(b' \t');j=i+len(line)-len(rest)+1;i+=len(line)+1
  if rest.startswith(b'(') and b')' in rest:
   token=rest[1:rest.index(b')')]
   if token.isdigit() and token[:1]!=b'0':terms.append([int(token),j,j+len(token)])
 assert len(terms)>=2
 return terms

def ops(ts):
 p=ts[-2][0];q=ts[-1][0];n=len(ts)
 return [(0,q,n),(1,p,q),(2,q,n),(3,q,p)]

def execute(calls):
 src=pin('Ops11.lean','36a951cb190fab3febc9ba1d5989e847bf6c7b8a68a10f7f1623cc81fd1e31ad')
 raw=pin('ops11.inc','4bc273f886277feab57ab8f48c530587a54bddcb6e0771491265d8d3a1b4b213')
 ns=dict(lru_cache=functools.lru_cache,z=z3);exec(raw,ns)
 code=src+b''.join(f'#eval check {i} {a} {b}\n'.encode()for i,a,b in calls)
 z=dict(zip(calls,[int(ns['zcheck'](('same','unique','bounded','future')[i],a,b))for i,a,b in calls]))
 p=subprocess.run([os.environ.get('L','lean'),'-j1','--stdin'],input=code,capture_output=True,timeout=45)
 assert p.returncode==0 and not p.stderr,(p.stderr[:400],p.stdout[:400]);ls=p.stdout.splitlines()
 assert len(ls)==len(calls) and set(ls)<={b'true',b'false'}
 return z,dict(zip(calls,[int(s==b'true')for s in ls]))

def trial():
 raw=pin('unmarked11.gz','fc2b9b66a43d70c3feb6d1ae01a7c8434f15e97d63ad3a847df80f1230e234f1')
 rows=[];seen=set();pool=set()
 for l in gzip.decompress(raw).splitlines():
  r=json.loads(l);assert sorted(r)==['id','text'];b=base64.b64decode(r['text'],validate=True);k=hashlib.sha256(b).hexdigest()
  assert k==r['id'] and k not in seen;seen.add(k)
  t=parse(b);pool.update(ops(t));rows.append(dict(id=k,terms=t))
 z,lean=execute(sorted(pool));print(len(rows),'inputs',len(pool),'distinct ops; Z3',z3.get_version_string())
 for r in rows:
  for name,obs in [('lean',lean),('z',z)]:r[name]=''.join(str(obs[m])for m in ops(r['terms']))
 return rows
if __name__=='__main__':
 rows=trial();path=Path('observed11.gz')
 if sys.argv[1:]==['write']:
  with gzip.open(str(path)+'.new','xt') as f:
   for d in rows:print(json.dumps(d,separators=(',',':')),file=f)
  assert not path.exists();Path(str(path)+'.new').rename(path)
 with gzip.open(path) as f:assert list(map(json.loads,f))==rows
