"""Necessary but NOT sufficient mechanical preflight. No grade, pass or Q.
A trusted reviewer reconstructs the dataflow, staging and typed text claims.
Inputs to screen(): see boundary_tests.toy(). External identity checks required.
"""
import json,hashlib
class Stop(ValueError):pass

def require(ok,why):
 if not ok:raise Stop(why)
def J(o):return json.dumps(o,sort_keys=True,separators=(',',':'),allow_nan=False)
def digest(b):return hashlib.sha256(b).hexdigest()

def field(raw,file,start,end,role,value):
 require(file in raw and type(raw[file])is bytes,'unknown file');b=raw[file]
 require(type(start)is int and type(end)is int and 0<=start<end<=len(b),'span')
 require(type(role)is str and role and value is not None,'empty')
 try:b[:start].decode();b[start:end].decode();b[end:].decode()
 except UnicodeError:raise Stop('utf8')
 return dict(file=file,start=start,end=end,sha=digest(b),slice=digest(b[start:end]),role=role,value=value)

def screen(raw,a,b,graph):
 require(a and sorted(map(J,a))==sorted(map(J,b)),'readings differ or empty')
 for f in a:
  z=field(raw,**{k:f[k]for k in ('file','start','end','role','value')})
  require(J(z)==J(f),'changed binding')
 # Inline all edges (including software/configuration inputs) in this DAG.
 # Only raw text is common; authenticate all other roots independently.
 require('text'not in graph,'untrusted root');cache={'text':{'text'}}
 def deps(k,path):
  if k in cache:return cache[k]
  require(k not in path and k in graph,'cycle or missing node')
  require(type(graph[k])is list,'edge type')
  u={k}
  for q in graph[k]:u.update(deps(q,path|{k}))
  cache[k]=u;return u
 for k in list(graph)+['a','b','observed','expected','statement','review']:deps(k,set())
 require(cache['a']&cache['b']=={'text'},'same reading')
 require(cache['expected']&cache['observed']=={'text'},'dependent prediction')
 require({'a','b'}<=cache['statement'] and 'statement' in cache['observed'],'dead reading')
 require({'observed','expected'}<=cache['review'],'no comparison')

def check_twins(ds):
 seen=set()
 for key,x,y,z,a,b,c in ds:
  require(key and key not in seen,'duplicate');seen.add(key)
  require(all(type(v)is bool for v in (x,y,z,a,b,c)),'not boolean')
  require(x==z!=y and (x,y,z)==(a,b,c),'no stable and flip')
 require(len(seen)>=20,'coverage')

def distinct(ds):
 keys={J(args) for origin,args in ds if origin=='live'}
 require(len(keys)>=100,'coverage');return len(keys)

def route(task):
 if task in ['fixed','dummy','literal','trivial-interval','sample','unconditional-path']:return 'plain'
 if task in ['search','consistency','cycles','population','optimisation','time','equivalence']:return 'audit'
 return 'hold'
