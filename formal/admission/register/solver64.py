# recompile admissible row sets against all bits, not a new kit receipt
import hashlib
from pathlib import Path as P
assert __debug__
b=P('proofs/register/verify64.py').read_bytes();assert hashlib.sha256(b).hexdigest()=='74a03191e482f6267998e0db8c0ac9c4e0cbf4c7fb1024a9365aa422de3dcd18'
exec(compile(b.split(b'source=[')[0],'verify64.py','exec'))
assert H(P('kit/formal/schema.py').read_bytes())=='8c88825e5b6d1c9945af6f7179ab320f228638891ec98f390df1744b56358eb5' and H(P('kit/formal/solver.py').read_bytes())=='0c5d2d4e02728fe6c8344fe9297f5180537922b23d1af1632712fa38b8f5b4db'
from formal.schema import validate
from formal.solver import compile_rules,z
assert z.get_version_string()=='4.15.4'
x=z.Int('case');tested={};stats=C.Counter();types=C.Counter();start=time.process_time()
for (_,r),(rec,token,probes) in zip(map(json.loads,gzip.open(p/'records.gz')),json.loads(gzip.decompress(raw))['drops'],strict=True):
 assert rec==r['receipt'];q=r['question'];l,h=q['domain'];t=q['template'];rr=q['rules']
 for (field,index,variant),(f,i,label,plus,minus,unk) in zip(edits(t,rr),probes,strict=True):
  assert field==f and index==i
  try:validate(t,variant)
  except ValueError as e: stats['invalid',label]+=1;types[t,'invalid']+=1;continue
  key=json.dumps([t,l,h,variant],sort_keys=True,separators=(',',':'));stats['valid',label]+=1;types[t,'valid']+=1
  if key in tested:continue
  tests=compile_rules(t,variant,x);bits=mask(t,variant,l,h);assert set(tests)==set(bits);diffs=[]
  for name,v in bits.items():
   spans=[]
   while v:
    low=v&-v;end=(v+low)&~v;assert end>low
    spans.append(z.And(x>=l+low.bit_length()-1,x<=l+end.bit_length()-2));v-=end-low
   diffs.append(z.Xor(tests[name],z.Or(*spans)))
  sv=z.Solver();sv.set(timeout=2000);sv.add(x>=l,x<=h);assert sv.check()==z.sat;assert sv.check(z.Or(*diffs))==z.unsat;tested[key]=len(diffs)
assert sum(stats.values())==17707
print(stats,types,len(tested),sum(tested.values()),time.process_time()-start)
