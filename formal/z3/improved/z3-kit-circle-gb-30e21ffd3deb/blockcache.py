"""exact reset-block cache, historical diagnostic only."""
from pathlib import Path as P
import sys,hashlib,json,subprocess
assert __debug__
prev=P('../z3-kit-circle-mixed-620aacac9972'); here=P('.')
H=lambda b:hashlib.sha256(b).hexdigest()
def need(file,pin):
 b=P(file).read_bytes();assert H(b)==pin;return b
def write(file,data):
 if P(file).exists():assert P(file).read_bytes()==data
 else:
  with open(file,'xb') as f:f.write(data)
seal=need(prev/'SHA256SUMS','4f2f5929e6646d6f9fc6eb9cc159147eda24ef145d37014e177e9083ab4443b9')
pins={f:d for d,f in (s.split() for s in seal.decode().splitlines())}
for f in ['../tools/circle1.py','../tools/circle_rename1.py','../tools/check_circle1.py']:need(f,pins[f])
need('../tools/plain_circle_a1.py','62b36289b8c456a5a320377acb13c2630f687a87cac0a5c996e90ba1e01c99d6')
solver='1bfaf5bbe81fd0b7800500ee08eef426aaabe18f8b9c4c4c32adffcd72f86cd5'
need('../../../../kit/formal/.deps/bin/z3',solver)
head=b'(set-option :print-success false)\n';tail=b'(exit)\n'
def split(raw):
 assert raw.startswith(head) and raw.endswith(tail)
 blocks=[b'; '+x for x in raw[len(head):-len(tail)].split(b'; ')[1:]]
 assert head+b''.join(blocks)+tail==raw
 assert all(b.splitlines()[1]==b'(reset)' and b.count(b'(reset)')==1 and b.count(b'(check-sat)')>0 for b in blocks)
 return blocks
def key(b):return H(solver.encode()+b'\0'+head+b+tail)
def read(bs,r):
 lines=r.splitlines(keepends=True);assert set(lines)<={b'sat\n',b'unsat\n'};d={}
 for b in bs:
  n=b.count(b'(check-sat)');assert len(lines)>=n and key(b) not in d
  d[key(b)]=b''.join(lines[:n]);lines=lines[n:]
 assert not lines;return d
streams={}; misses=[]; cache={}; index=[]
for tag in ['controls','reordered']:
 smt=tag+'.smt2';out=tag+'.out'
 cached=read(split(need(prev/smt,pins[smt])),need(prev/out,pins[out]))
 bs=split(P(smt).read_bytes());streams[tag]=bs
 for b in bs:
  k=key(b);hit=k in cached
  if hit:cache[k]=cached[k]
  else:misses.append(b)
  index.append(dict(stream=tag,key=k,formula=b.splitlines()[0][2:].decode(),hit=hit,checks=b.count(b'(check-sat)')))
assert len(cache)==28 and len(misses)==12
query=head+b''.join(misses)+tail
if sys.argv[1:] == ['query']:sys.stdout.buffer.write(query);sys.exit()
assert sys.argv[1:]==[]
cache.update(read(misses,P('fresh.txt').read_bytes()));assert len(cache)==40
for tag,bs in streams.items():write(tag+'.out',b''.join(cache[key(b)] for b in bs))
write('cache.json',(json.dumps(dict(query=H(query),answer=H(P('fresh.txt').read_bytes()),solver=solver,blocks=index),sort_keys=True)+'\n').encode())
print('cached blocks 28 / 40; fresh statuses',query.count(b'(check-sat)'))
