"""Exact typed structural equality after sharing a fixed foundation, no approximate matching."""
import collections,hashlib,json,os,pathlib,re,subprocess,tempfile
import pyarrow.parquet as pq
P=pathlib.Path
sha=lambda x:hashlib.sha256(x).hexdigest()
enc=lambda x:json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
S=P('src'); L=P('tool/bin/lean').resolve(); F=(S/'formal').resolve()
CUT=dict(Test1=50,Bands=50,Six=50,Test2=20,Seats=20,Calendar=34,Test3=34,Test3Wrong=28,Test4=37,Resolve=37,Week=74,Test5=74,Core=151)
def data():
 rows=pq.read_table(S/'proofs/repair/base.parquet',columns=['id','kind','statement','codes','evidence'],use_threads=False).to_pylist()
 D=collections.defaultdict(list)
 for r in rows:
  if r['kind']=='Lean': D[r['statement']].append(r)
 assert sum(map(len,D.values()))==338
 groups=[l for l in D.values() if len(l)>1]; assert len(groups)==33
 assert sum(len(l)-1 for l in groups)==61
 return groups

def sources(groups):
 d=collections.defaultdict(dict)
 for l in groups:
  for r in l:
   e=json.loads(r['evidence']);n=e['name'];p=S/e['path']
   assert e['id']==r['id']==f"{e['path']}:{n}" and e['statement']==r['statement']
   assert re.fullmatch(r'[A-Za-z0-9_]+',n) and n not in d[p]
   assert p.read_text().splitlines()[e['line']-1].startswith('theorem '+n+' ')
   assert sha(p.read_bytes())==e['sha']
   d[p][n]=r['id']
 return d

def excerpt(p):
 lines=p.read_bytes().splitlines(keepends=True); k=CUT.get(p.stem,len(lines))
 b=b''.join(lines[:k]); assert len(lines)>=k
 return b

def run(b,names):
 with tempfile.TemporaryDirectory(dir='.') as dr:
  base='Witness13';p=P(dr)/(base+'.lean')
  text=b+b'\n'+b''.join(b'#print axioms '+n.encode()+b'\n' for n in names)
  p.write_bytes(text)
  def cmd(*args):
   q=subprocess.run([str(L),'-j1',*args],env=dict(os.environ,PATH=f"{L.parent}:{os.environ['PATH']}",LEAN_PATH=f"{F}:{P(dr).resolve()}"),cwd=dr,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=55)
   if q.returncode or b'PANIC' in q.stdout or b'sorryAx' in q.stdout or b'warning: declaration uses' in q.stdout:raise ValueError(q.stdout[:420],q.stdout[-270:])
   return q.stdout
  out=cmd('-o',base+'.olean',base+'.lean')
  for n in names: assert re.search("'"+n+"' (?:depends on axioms:|does not depend on any axioms)",out.decode()),out[:250]
  obs=cmd('--run',P('Shape13.lean').resolve(),*names)
  vals={}
  for n,v in map(json.loads,obs.splitlines()):
   assert n in names and n not in vals and v[0]=='meaning'
   v[2].sort(key=enc)
   vals[n]=v
  assert vals.keys()==set(names)
  return vals,dict(lean=sha(text),stdout=sha(out),dump=sha(obs))

def build():
 G=data(); results={}; logs={}
 for p,ns in sorted(sources(G).items()):
  b=excerpt(p); v,h=run(b,ns); logs[str(p)]=dict(h,bytes=len(b),prefix_sha=sha(b),source_sha=sha(p.read_bytes()))
  for n,i in ns.items():results[i]=v[n]
 out=[]
 for l in G:
  a,=[r for r in l if 'L009' not in r['codes']]; can=a['id']; u=results[can]
  for r in l:
   i=r['id'];v=results[i]; eq=u==v
   if not eq:
    s,t=({enc(x) for x in row[2]} for row in [u,v]); print('mismatch',i[:66],can[:66],u[1]==v[1],len(s-t),len(t-s),next(iter(s-t),b'')[:90])
   out.append(dict(id=i,representative=can if eq else i,statement_sha=sha(a['statement'].encode()),semantic_sha=sha(enc(v)),local=sum(x[0]=='local' for x in v[2]),shared=sum(x[0]=='shared' for x in v[2])))
 print('roots',len(out),'merges',sum(r['id']!=r['representative'] for r in out))
 return dict(logs=logs,rows=out)
if __name__=='__main__':
 raw=enc(build())+b'\n';p=P('merge13.json')
 if p.exists():assert p.read_bytes()==raw
 else:p.write_bytes(raw)
