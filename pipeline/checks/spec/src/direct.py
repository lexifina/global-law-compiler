"""A second comparison, no archived verdicts or new program needed. Reconstruct the
new program's entire stdout SHA from the old executable, using the frozen ledger."""
import json,hashlib,gzip,io,resource,time,subprocess,sys
from pathlib import Path
from collections import Counter

def require(x):
 if not x:raise ValueError('stale digest, invalid row or incomplete replay')
sha=hashlib.sha256
old=Path('baseline/old'); oldhash='5b9e56b039b6d63db914b3b55b6c038431b76c053e87cf403635cfd6949c9ecf'
require(sha(old.read_bytes()).hexdigest()==oldhash)
reference=Path('receipts')
ledger=gzip.decompress((reference/'editions.json.gz').read_bytes())
require(sha(ledger).hexdigest()==sys.argv[1])
mode={1:b'seq',2:b'band',5:b'cal',11:b'week'}
order=tuple(mode)
# Separate translation from the event vectors to Replay.vote inputs.
def votes(events):
 for j,e in enumerate(events):
  if e[0]=='L':yield 1,e[2]
  if e[0]=='D':yield 5,e[3:6]
  if e[0]=='I':
   prev=None
   for row in e[1]:
    if prev:yield 2,prev+row[2:]
    prev=row[2:]
  if e[0]=='W':
   require(j and events[j-1][0]=='D' and events[j-1][1]==e[2]);yield 11,events[j-1][3:6]+[e[3]]
t0=time.monotonic();t1=time.process_time()
N=0;counts=Counter();flags=Counter();oldtime=oldcpu=0
cmdhash=sha();replyhash=sha();inputs={k:sha() for k in order};out={k:sha() for k in order}
for edition,info in json.loads(ledger):
 d,ver,scope,unit,sig,keysha,factsha=info
 require(sha(json.dumps(info,separators=(',',':')).encode()).hexdigest()==edition)
 require(ver=='938fd18650d684c968ca56ce68bf' and scope=='local')
 p=Path('../formal-bulk/main/results')/d
 keys=(p/'hash').read_bytes();facts=(p/'facts.gz').read_bytes()
 require(sha(keys).hexdigest()==keysha and sha(facts).hexdigest()==factsha)
 enc=edition.encode();suffix={}
 for k in order:
  inputs[k].update(b'@ '+enc+b'\n')
  suffix[k]=b' '+mode[k]+b' edition=formal-bulk-v2/snapshot/'+enc+b' day=unknown subject=extracted-facts completeness=copy-unverified reading=printed savings=all-unchecked\n'
 batch=bytearray();jobs=[];i=0
 for line in gzip.GzipFile(fileobj=io.BytesIO(facts)):
  row=json.loads(line);key=keys[i:i+16].hex();i+=16
  require(key==row[0] and row[1:3]==['local','pl']);N+=1
  nums={};parts=[]
  for k,fields in votes(row[-1]):
   parts.append(k);counts[k]+=1
   words=[str(v) for v in fields]
   batch.extend((str(k)+' '+' '.join(words)+'\n').encode())
   nums.setdefault(k,[]).append(','.join(words))
  key=key.encode()+b' ';jobs.append((key,parts))
  for k in order:inputs[k].update((key+' '.join(nums[k]).encode() if k in nums else key[:-1])+b'\n')
 require(i==len(keys));cmdhash.update(batch)
 if batch:
  # Batch by shard; use the original main and convert only the outer record format.
  start=time.monotonic();child=resource.getrusage(resource.RUSAGE_CHILDREN)
  answers=subprocess.run([old],input=batch,stdout=subprocess.PIPE,timeout=35,check=True).stdout
  oldtime+=time.monotonic()-start;after=resource.getrusage(resource.RUSAGE_CHILDREN)
  oldcpu+=after.ru_utime-child.ru_utime+after.ru_stime-child.ru_stime
 else:answers=b''
 replyhash.update(answers);bits=iter(answers.splitlines())
 for key,tags in jobs:
  replies={}
  for k in tags:
   b=next(bits);require(b in (b'0',b'1'));flags[k]+=int(b);replies[k]=replies.get(k,b'')+b
  for k in order:out[k].update(key+replies.get(k,b'?no-question')+suffix[k])
 require(next(bits,None) is None)
require(N==5261343 and sha(old.read_bytes()).hexdigest()==oldhash)
for k in order:
 m=mode[k].decode();out[k].update(f'end {m} {N}\n'.encode())
 rec=json.loads((reference/(m+'.bench.json')).read_text())
 require(inputs[k].hexdigest()==rec['inputs'] and out[k].hexdigest()==rec['stdout'])
 print('matched',m,N,counts[k],flags[k],out[k].hexdigest())
print('old',oldhash,cmdhash.hexdigest(),replyhash.hexdigest(),sum(counts.values()),sum(flags.values()))
print('old including shard startup and pipes',oldtime,oldcpu,'total',time.monotonic()-t0,time.process_time()-t1+oldcpu)
