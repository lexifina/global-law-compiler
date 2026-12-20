"""Int×Int is the complete key. No flags, deltas, labels, witnesses or source positions go to Lean."""
from pairs import CONFIG,sha,gzip,json,Counter,Path,time
from collections import defaultdict
import subprocess,resource,os
H=lambda p:sha(Path(p).read_bytes())
def lines(p):return {s[66:]:s[:64] for s in Path(p).read_text().splitlines()}
read=lambda p:json.loads(Path(p).read_bytes())
def save(p,x):
 p=Path(p);t=p.with_suffix('.tmp');t.write_text(json.dumps(x,sort_keys=True,separators=(',',':'))+'\n');t.replace(p)
def audit():
 # These are historical independent audit receipts for the functions, not a grade for this consumer.
 seal='proofs/register/admissions8.sha';j='proofs/register/j8.sha';ext=Path('../..')
 assert H(ext/seal)=='2877b59dce80ffaa25ae270b9a52cc03123f81aa481b604bc650f6bec26d9748'
 a=lines(ext/seal);assert H(ext/j)==a[j];pins=lines(ext/j)
 k='formal/Juris/Literal.lean';m='proofs/register/r8/Juris/Literal.olean'
 assert H(ext/k)==H('Juris/Literal.lean')==pins[k]
 assert H('Juris/Literal.olean')==pins[m];c=lines('build.sha')
 assert all(H(p)==v for p,v in c.items());p=next(p for p in c if p.endswith('/bin/lean'));assert pins[p]==c[p]
 info={}
 for name in ('jump','duplicate'):
  path=f'proofs/register/results8/{name}.log';card=f'proofs/gate/stream/{name}.json'
  assert all(H(ext/f)==a[f] for f in [path,card,'proofs/register/align8.md'])
  r=json.loads((ext/path).read_text().splitlines()[-1]);q=r['quality']
  assert r['result']=='PASS' and r['manifest']==a[j] and q['q']>=80 and q['excellent'] and q['failed']==[] and r['id']==k+':'+name+'_spec'
  info[name]=dict(id=r['id'],external_receipt=path,hash=a[path],historical=q)
 return dict(register=H(ext/seal),manifest=a[j],source=pins[k],olean=pins[m],build=H('build.sha'),exe=c['steps'],functions=info)

def stage(d,b):
 root=Path('..')/d;n,v,files=CONFIG[d];p=Path('fold')/(n+b+'.json.gz');z=json.loads(gzip.decompress(p.read_bytes()));idx=read(root/'index'/(b+'.json'));roll=read(root/'roll'/(b+'.json'))
 marker=(root/'delivered'/b).read_text();st=idx['status'];assert st[0]==marker and roll['stamp']==st[1]
 for file,stats in [('packets/'+b+'.tgz',st[1]),('facts/'+b+'.tar',st[2])]:
  x=(root/file).stat();assert [x.st_size,x.st_mtime_ns]==stats
 assert z['stamp']==dict(marker=marker,version=v,checker=H('pairs.py'),code={x:H(root/(x+'.py')) for x in files})
 assert z['b']==b and z['t']==n;keys=sorted([r[0],r[1],r[-1]] for r in idx['units']);assert sha(json.dumps(keys).encode())==z['sig']
 assert len(roll['rows'])==z['totals']['units']==len(keys)
 q=Counter();s=Counter();f=Counter();nh=0
 for r in roll['rows']:
  assert r['version']==v
  for a,ck in [(q,'questions'),(s,'scored')]:a.update({k:w for k,w in r['formal'][ck].items() if k.startswith(n+'|')})
  f.update(r['formal']['facts']);nh+=r['hits'].get(n,0)
 items=f['label' if d=='broad' else 'labels'];assert s==z['s'] and q==z['q'] and items==z['totals']['items'] and f['L']==z['totals']['groups']
 assert items-f['L']==sum(r[2] for r in z['rows']) and nh==sum(r[4] for r in z['rows']) and q.total()==sum(r[3]+r[4] for r in z['rows'])
 assert all(0<=a and 0<=h and a+h<=t and type(i)==type(j)==int for i,j,t,a,h in z['rows'])
 return z,H(p)

def evaluate(keys,stem):
 # Append only new keys under a pinned build. Validate rows, echo, ordering and uniqueness on load.
 p=Path('memo-'+stem+'.txt');v={};content=p.read_bytes() if p.exists() else b''
 def ingest(raw):
  out=[]
  for r in raw.splitlines():
   a,b,g,h=r.split();k=int(a),int(b);assert k not in v and g in [b'true',b'false'] and h in [b'true',b'false']
   v[k]=g==b'true',h==b'true';out.append(k)
  return out
 if content:
  assert H(p)==p.with_suffix('.sha256').read_text();ingest(content)
 new=sorted(keys-v.keys());ct=0
 if new:
  raw=''.join(f'{a} {b}\n' for a,b in new).encode();t=resource.getrusage(resource.RUSAGE_CHILDREN)
  r=subprocess.run(['./steps'],input=raw,capture_output=True,check=True,timeout=90)
  end=resource.getrusage(resource.RUSAGE_CHILDREN);ct=round(end.ru_utime+end.ru_stime-t.ru_utime-t.ru_stime,6)
  assert not r.stderr and ingest(r.stdout)==new
  tmp=p.with_suffix('.new');tmp.write_bytes(content+r.stdout);tmp.replace(p);p.with_suffix('.sha256').write_text(H(p))
 return v,dict(required=len(keys),fresh=len(new),memo_rows=len(v),memo_sha=H(p),native_cpu=ct)
def difference(x,y,decision):
 # Independently validate using range cardinality and set cardinality; expected vote never goes to Lean.
 return decision != (len(range(x+1,y))!=0,len({x,y})<2)

def run():
 t0=time.process_time();receipt=audit();data={};inputs={};keys=set();foldcpu=0
 for layer,(n,_,_) in CONFIG.items():
  total=Counter();freq=defaultdict(Counter);per={}
  for i in range(78):
   b=f'b{i:03}';z,h=stage(layer,b);inputs[n+b]=h;total.update(z['totals']);foldcpu+=z['cpu']
   for x,y,t,a,u in z['rows']:freq[x,y].update(instances=t,clean=a,hits=u)
   total.update(provisions=sum(z['s'].values()),questions=sum(z['q'].values()),batches=1)
  data[n]=total,freq;keys.update(freq.keys())
 assert difference(4,6,(False,False)) and difference(0,0,(False,False)) and difference(8,7,(True,False))
 cache,memo=evaluate(keys,receipt['build']);summaries={};allq=0;allpair=0;selected=set()
 for n,(total,freq) in data.items():
  for (x,y),r in freq.items():
   j,d=cache[x,y];assert not difference(x,y,(j,d)) and not (j and d)
   a,b,t=r['clean'],r['hits'],r['instances'];total['raw_pairs']+=t
   if a+b:selected.add((x,y));total['selected_keys']+=1
   # Check flags and passes against the computed answers separately. Suppressed cases yield no alerts.
   if j or d:
    prefix='upward' if j else 'equal';total[prefix+'_emitted']+=b;total[prefix+'_held']+=t-b
    assert not a
   elif y<x:total['restarts']+=t;assert not a+b
   else:assert t==a and not b
   total['emitted_hits']+=b;total['emitted_clean']+=a
  total['raw_keys']=len(freq);allq+=total['questions'];allpair+=total['raw_pairs']
  assert total['questions']==total['emitted_hits']+total['emitted_clean']
  assert total['raw_pairs']==total['questions']+total['restarts']+total['upward_held']+total['equal_held']
  summaries[n]=dict(total);print(n,dict(total))
 assert audit()==receipt;save('inputs.json',inputs)
 summary=dict(pins=receipt,totals=summaries,inputs=H('inputs.json'),consumer=H(__file__),launcher=H('go.sh'),fold=H('pairs.py'),fold_cpu=round(foldcpu,4),process_cpu=round(time.process_time()-t0,4),memo=memo,all_questions=allq,raw_pairs=allpair,selected_keys=len(selected),disagreements=0)
 print(memo,allq,allpair,len(selected),summary['fold_cpu']);save('check.json',summary)
if __name__=='__main__':run()
