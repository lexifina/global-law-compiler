"""Only the all-record fact stream. This process cannot use archived answers as inputs."""
from pathlib import Path
import io,sys,gzip,json,hashlib,time,resource
from collections import Counter
root=Path('../formal-bulk/main/results'); modes=['seq','band','cal','week']; H=lambda b:hashlib.sha256(b).hexdigest()
def shards():return sorted(root.glob('b00[0-5]/*/*/done.json'))
def qlist(facts):
 for j,f in enumerate(facts):
  what=f[0]
  if what=='D':
   _,a,b,y,m,d,fmt=f;yield 'cal',a,b,[5,y,m,d],None
  elif what=='L':
   _,starts,ns,style=f
   assert len(ns)==len(starts) and 4<=len(ns)<=80 and len(set(starts))==len(ns)
   yield 'seq',starts[0],None,[1,*ns],[starts,style]
  elif what=='W':
   _,a,start,v=f; kind,p,b,y,m,d,fmt=facts[j-1];assert j and kind=='D' and p==start
   yield 'week',a,b,[11,y,m,d,v],None
  elif what=='I':
   rows=f[1];assert 4<=len(rows)<=120
   for x,y in zip(rows,rows[1:]):
    yield 'band',x[0],y[1],[2,*x[2:],*y[2:]],[x[1],y[0]]
def require(ok,msg):
 if not ok:raise ValueError(msg)
def main():
 require(__debug__,'no -O'); paths=shards();require(len(paths)==2048,'coverage')
 tic=time.monotonic();cpu=time.process_time(); n=0; counts=Counter();scored=Counter();ledger=[]
 out={m:open(m+'.wire','wb',1024*1024) for m in modes}; idx=gzip.open('questions.gz','wb',compresslevel=1)
 for z,path in enumerate(paths):
  p=path.parent;meta=json.loads(path.read_bytes())
  assert meta['part']=='local' and meta['cc']=='pl' and meta['version']=='938fd18650d684c968ca56ce68bf'
  facts=(p/'facts.gz').read_bytes(); keys=(p/'hash').read_bytes()
  bind=[str(p.relative_to(root)),meta['version'],meta['part'],meta['unit'],meta['sig'],H(keys),H(facts)]
  edition=H(json.dumps(bind,separators=(',',':')).encode());ledger.append([edition,bind])
  for f in out.values():f.write(b'@ '+edition.encode()+b'\n')
  size=0; qs=Counter(); seen={m:set() for m in modes};last=0
  with gzip.GzipFile(fileobj=io.BytesIO(facts)) as src:
   for row in src:
    fp,k,l,act,i,seq,path_,no,gone,nums,events=json.loads(row)
    assert l=='pl' and k=='local' and keys[16*size:16*(size+1)].hex()==fp
    size+=1;n+=1; fields={}
    for mode,a,b,op,more in qlist(events):
     qs[mode]+=1;seen[mode].add(fp)
     fields.setdefault(mode,[]).append(','.join(map(str,op[1:])))
     idx.write((json.dumps([z,size,fp,mode,a,b,op,more],separators=(',',':'))+'\n').encode())
    bare=fp.encode()+b'\n'
    for m,f in out.items():f.write((fp+' '+' '.join(fields[m])+'\n').encode() if m in fields else bare)
  f=meta['formal'];assert size==f['facts'].get('provision',0)==len(keys)/16,(z,size)
  for m in modes:
   key='fb'+m+'|pl'
   assert qs[m]==f['questions'].get(key,0) and len(seen[m])==f['scored'].get(key,0),(z,m)
   counts[m]+=qs[m];scored[m]+=len(seen[m])
  if z%200==0:print(z,n,round(time.monotonic()-tic,2),flush=True)
 for f in out.values():f.close()
 idx.close();Path('editions.json').write_text(json.dumps(ledger)+'\n')
 result=dict(provisions=n,questions=counts,scored=scored,parts=len(ledger),cpu=time.process_time()-cpu,wall=time.monotonic()-tic)
 print(result);Path('projection.json').write_text(json.dumps(result)+'\n')
if __name__=='__main__':main()
