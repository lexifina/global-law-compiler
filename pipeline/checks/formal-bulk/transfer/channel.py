"""V7 consume exact fact arrays, not sampled decisions. Measured spans, year widths, pointer parsing & word witnesses only."""
from pathlib import Path
import sys,time,subprocess,os,hashlib,gzip,resource,json
from collections import Counter
sha=lambda b:hashlib.sha256(b).hexdigest()
H=lambda p:sha(Path(p).read_bytes())
def saved(p,v):
 p=Path(p);t=p.with_suffix('.new');t.write_text(json.dumps(v,sort_keys=True,separators=(',',':'))+'\n');t.replace(p)
read=lambda p:json.loads(Path(p).read_bytes())
V='115ff98d1f322671ad60d269e973';EXE='3dd7275d9fd28eb81dc2e5cf5c61e4f424af3833be5b3c4795277c6e96cfc5dc'
types=dict(pointer='fbpin',W='fbwritten',M='fbchange',I='fbcorridor',Y='fbyear')
def pin(root,b,exe,mark):
 assert H(exe)==EXE
 return dict(marker=(root/mark/b).read_text(),extract={p:H(root/(p+'.py')) for p in ['wide','route7']},exe=EXE,caller=H(__file__),batch=b,version=V)
def one(b):
 root=Path('transit');exe='consumer/steps';p=Path('transfer/part')/(b+'.json');pins=pin(root,b,exe,'shipped');start=time.process_time();wall=time.monotonic()
 if p.exists() and read(p)['pin']==pins:return
 sig=[];allq=Counter();alerts=Counter();C=Counter();seen={};irec=hashlib.sha256();orec=hashlib.sha256();mapping=hashlib.sha256();queue=[];miss={}
 def flush(hits):
  if not queue:return
  global_batch=list(miss)
  if global_batch:
   raw=''.join(f'{x} {y}\n' for x,y in global_batch).encode()
   proc=subprocess.run([exe],input=raw,capture_output=True,check=True,timeout=120);assert not proc.stderr
   irec.update(raw);orec.update(proc.stdout);rows=proc.stdout.splitlines();assert len(rows)==len(miss)
   for key,line in zip(global_batch,rows):
    a,b,g,h=line.split();assert (int(a),int(b))==key and g in [b'false',b'true'] and h in [b'false',b'true']
    seen[key]=g==b'true',h==b'true'
   miss.clear();C['native_calls']+=1
  for kind,key,ref in queue:
   jump,dup=seen[key];answer=not dup if kind in ('pointer','W','Y') else jump;C[kind]+=1
   if answer:
    assert hits[ref]>0,(kind,'extra native hit');hits[ref]-=1;C[kind+'+']+=1
  queue.clear()
 for path in sorted((root/'results'/b).glob('*/*/done.json')):
  d=read(path);u=path.parent;assert d['version']==V and d['batch']==b and d['unit']==u.name and d['part']==u.parent.name
  sig.append([d['part'],d['unit'],d['sig']]);hits=Counter();s=Counter();n=Counter();q=Counter();A=Counter();last={}
  with gzip.open(u/'hits.gz') as f:
   for r in f:
    h=json.loads(r);k=h['k']
    if k not in types.values():continue
    op=tuple(h['anchor']);assert len(op)==3 and op[0]==(8 if k in ('fbpin','fbwritten') else 3 if k=='fbyear' else 7)
    hits[k,h['fp'],h['lang'],h['a'],h['b'],op]+=1;A[k]+=1
  for k in types.values():assert A[k]==d['hits'].get(k,0)
  alerts.update(A)
  langmap={};visited=set()
  with gzip.open(u/'facts.gz') as f:
   for r in f:
    row=json.loads(r)
    if row[1]=='J':
     fp,_,a,c,x,y,_,_=row;lang=langmap[fp];zs=[['pointer',a,c,x,y]]
    else:
     assert len(row)==10
     fp,lang=row[0],row[2];zs=row[-1];assert langmap.setdefault(fp,lang)==lang
    for z in zs:
     kind=z[0]
     if kind not in types:continue
     k=types[kind];g=k+'|'+lang;q[g]+=1;n[kind]+=1;a,c=z[1:3]
     if last.get(g)!=fp and (kind!='pointer' or (g,fp) not in visited):s[g]+=1;last[g]=fp
     if kind=='pointer':visited.add((g,fp))
     if kind in ('W','pointer'):
      x,y=z[-2:];key=(x,y);op=(8,x,y)
     elif kind=='Y':
      x=z[-1];key=(x,4);op=(3,x,4)
     elif kind=='I':
      x,y=z[3:5];key=(y,x+1);op=(7,x,y)
     else:
      assert kind=='M'
      up,x,y=z[3:];l,h=(x,y) if up else (y,x);op=(7,l+1,h);key=(h,l+2)
     assert type(key[0])==type(key[1])==int
     if key not in seen:miss[key]=None
     ref=k,fp,lang,a,c,op;mapping.update(repr(ref).encode()+b'\n');queue.append((kind,key,ref))
     if len(queue)>=50000:flush(hits)
  flush(hits);assert not +hits
  for kind in types:assert n[kind]==d['formal']['facts'].get(kind,0)
  for target,v in [('questions',q),('scored',s)]:assert v=={g:z for g,z in d['formal'][target].items() if g.split('|')[0] in types.values()}
  allq.update(q)
 assert pins==pin(root,b,exe,'shipped') and sig
 r=resource.getrusage(resource.RUSAGE_CHILDREN)
 saved(p,dict(pin=pins,sig=sha(json.dumps(sorted(sig)).encode()),units=len(sig),q=allq,hits=alerts,count=C,memo_keys=len(seen),channel=[z.hexdigest() for z in (irec,orec,mapping)],cpu=round(time.process_time()-start,3),native_cpu=round(r.ru_utime+r.ru_stime,4),wall=round(time.monotonic()-wall,3)))
 print(b,len(sig),C,len(seen))
if __name__=='__main__':one(sys.argv[1])
