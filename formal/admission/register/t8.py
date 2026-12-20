'''Independent checker for locked decimal-stream plan. Work from bytes; no producer imports.'''
import collections as C,json,gzip,hashlib,unicodedata as U,itertools,sys,subprocess as sp,os,time,re
from pathlib import Path as P
if not __debug__:raise RuntimeError()
root=P('/data/lint/work');os.chdir(root)
g=P('proofs/register/r8');r=P('proofs/repair');H=lambda b:hashlib.sha256(b).hexdigest()
keys='absent omitted lists omission duplicate doubled jump adjacent'.split()
def data(x):return list(map(json.loads,gzip.open(r/(x+'.gz'))))
def scan(buf):
 vals=[];state=False
 for c in buf.decode('utf-8'):
  if U.category(c)!='Nd':state=False;continue
  if not state:vals.append(0)
  state=True;vals[-1]=10*vals[-1]+U.decimal(c)
 return vals

def evaluate(a,b):
 # quantification by positions and common elements; no Lean or producer predicates
 def missing(xs,z):return all(x!=z for x in xs)
 return [missing(a,b[0]),any(missing(a,z)for z in b),not all(missing(a,z)==missing(b,z)for z in a+b),
  len(a)+1==len(b)and any(all(x==b[j+(i<=j)]for j,x in enumerate(a))for i in range(len(b))),
  any(a[i]==a[j]for i,j in itertools.combinations(range(len(a)),2)),
  any(a[i]==a[i+1]for i in range(len(a)-1)),any(x+1<y for x,y in zip(a,a[1:])),any(y<x for x,y in zip(a,a[1:]))]

def load():
 W={w['key']:w for w in data('windows')};src={};names=set();digests=set()
 def raw(k):
  if k not in src:
   w=W[k];f=w['ref'];p=P(f['file']);assert not p.is_absolute() and '..'not in p.parts and p.parts[0]=='corpora';b=(root.parent/p).read_bytes();assert H(b)==f['sha']==f['span']and not f['start']and len(b)==f['end']==f['size'] and b.decode()==w['text'];src[k]=b
  return src[k]
 requests=[];targets=[];seen=set();groups=C.defaultdict(list);calls={};actual={};recv=set();routing=C.Counter();maps=C.defaultdict(set);pairs=data('pairs');reviews=iter(data('review'));docs=C.defaultdict(set)
 def exercise(d,a,b,report):
  i=d['id'];assert i not in seen and re.fullmatch('[0-9a-f]{64}',i);seen.add(i);result=evaluate(a,b)
  assert (d['a'],d['b'],d['tags'])==(a,b,result)
  req=' '.join([i,*[','.join(str(y)for y in x)for x in [a,b]]]);out=i+' '+''.join(str(int(x))for x in result);requests.append(req);targets.append(out);active=[k for k,x in zip(keys,result)if x];assert report==dict(id=i,answer=out,request=req,active=active);return result,active
 for d,pred,rep in zip(pairs,data('pred'),data('live'),strict=True):
  i=d['id'];a,b=d['a'],d['b'];assert 3<=len(a)<=10 and 3<=len(b)<=10 and pred['id']==i and d['links'];assert (tuple(a),tuple(b))not in calls;calls[tuple(a),tuple(b)]=i
  result,tags=exercise(pred,a,b,rep);actual[i]=result
  priority=next((n for n,z in zip(('opening','directional','set','one more'),result)if z),'sequence' if tags else 'unflagged')
  for q,l,t in d['links']:
   fa,fb=[W[k]['ref']['file']for k in (l,t)];assert fa!=fb and fa.split('/')[:4]==fb.split('/')[:4];x,y=raw(l),raw(t);assert scan(x)==a and scan(y)==b;names.update([fa,fb]);digests.update([H(x),H(y)]);recv.add(q);docs[i].add((l,t));routing.update(tags);assert next(reviews)==dict(receipt=q,left=l,right=t,call=i,priority=priority,tags=tags)
  for k,v in zip(keys,[[b[0],a],[a,b],[a,b],[a,b],[a],[a],[a],['StreamQ.drop',a]]):groups[k,json.dumps(v)].append(i)
 assert next(reviews,None)==None and len(pairs)==474
 print(len(names),'names',len(digests),'hashes',len(recv),'receipts',routing)
 edits=data('edits');controls=iter(zip(data('controls'),data('planted'),strict=True));dist=C.defaultdict(set)
 for e in edits:
  l,t=e['left'],e['right'];inp=[raw(l),raw(t)];s=e['side'];tag=e['tag'];ix=keys.index(tag);assert s in [0,1];dist[tag].add(H(inp[s]))
  for ty in ['source','stable','fault']:
   z=inp.copy()
   if ty!='source':
    x=e[ty];assert x['source']==[l,t][s] and 0<=x['start']<=x['end']<=len(z[s]);z[s]=z[s][:x['start']]+x['insert'].encode()+z[s][x['end']:];assert H(z[s])==x['after'] and z[s]!=inp[s]
   v=list(map(scan,z));assert v==e['after' if ty=='fault'else 'before'];d,p=next(controls);b,_=exercise(d,*v,p);assert b==e['changed' if ty=='fault'else 'expected'] and (b[ix]!=e['expected'][ix])==(ty=='fault')
 assert next(controls,None)==None and len(edits)==256
 print('flips and controls unique primary files',{k:len(d)for k,d in dist.items()})
 return locals()

def replay(d):
 exe=P.home()/'.elan/toolchains/leanprover--lean4---v4.35.0/bin/lean';assert H(exe.read_bytes())=='bf8d54e4714cc4b03d3f6bb34c83b7202b87e49c8bfcbff6895c085bb90ceb38'
 t=time.monotonic();p=sp.run([exe,'-j1','--run','Queue.lean'],cwd=g,input='\n'.join(d['requests'])+'\n',text=True,capture_output=True,timeout=65,env=dict(os.environ,LEAN_PATH='.'))
 assert not p.returncode and p.stdout.splitlines()==d['targets'] and not p.stderr,(p.returncode,p.stderr[:200],p.stdout[:200]);print('runtime',len(d['targets']),round(time.monotonic()-t,4))
if __name__=='__main__':
 d=load();replay(d)
