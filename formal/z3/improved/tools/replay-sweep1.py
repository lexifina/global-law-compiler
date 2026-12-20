"""run under nice 12 from improved/z3. No parallel checks."""
from pathlib import Path as P
import json,subprocess as sp,sys,gzip,hashlib,collections
assert __debug__
d=P(sys.argv[1]); runner=P(__file__).with_name('checks-sweep1.sh')
H=lambda b:hashlib.sha256(b).hexdigest()
def snap():return {str(f):H(f.read_bytes()) for path in [P('tools'),*P().glob('z3-*')] for f in path.rglob('*') if f.is_file()}
expected={k:v for v,k in [x.split('  ',1) for x in (d/'baseline.sha').read_text().splitlines()]}
assert snap()==expected
assert all(x.name in ['tools','sweeps'] or x.name.startswith('z3-') for x in P().iterdir())
# Every cache consumer is independently compared, not merely the first occurrence.
seen={}; failures=[];sc=collections.Counter(); n=0; allout=set()
with (d/'streams.jsonl').open('x') as fw:
 for f in sorted(P().glob('z3-*/**/*.smt2')):
  h=expected[str(f)]; out=f.with_suffix('.out') if f.name!='queries.smt2' else f.with_name('answers.out')
  allout.add(out); b=gzip.decompress((d/'replay'/(h+'.gz')).read_bytes()); ans=b.splitlines()
  c={s:ans.count(s.encode()) for s in ['sat','unsat']}; checks=f.read_bytes().count(b'(check-sat')
  ok=out.read_bytes()==b and checks==sum(c.values())>0 and not any(w in b for w in (b'unknown',b'error',b'unsupported'))
  if not ok:failures.append(str(f))
  print(json.dumps(dict(file=str(f),out=str(out),input_hash=h,answer_hash=H(b),checks=checks,cache_hit=h in seen,ok=ok,**c)),file=fw)
  seen[h]=c;sc.update(c);n+=1
assert allout==set(P().glob('z3-*/**/*.out')) and set(seen)=={f.stem for f in (d/'replay').iterdir()}
print('streams',n,'unique',len(seen),sum((collections.Counter(c) for c in seen.values()),collections.Counter()),'expanded',sc,failures,flush=True)
paths=sorted(P().glob('z3-*/**/SHA256SUMS')); dirs={f.parent for f in paths}
assert dirs=={x for path in P().glob('z3-*') for x in [path,*path.rglob('*')] if x.is_dir()}
for f in paths:sp.run(['sha256sum','--quiet','-c',f.name],cwd=f.parent,check=True)
with (d/'checks.jsonl').open('x') as fw:
 for f in paths:
  res=sp.run(['timeout','85','bash',str(runner),str(f.parent)],stdout=sp.PIPE,stderr=sp.STDOUT)
  print(json.dumps(dict(path=str(f.parent),rc=res.returncode,out=res.stdout.decode(errors='replace'))),file=fw,flush=True)
  if res.returncode: failures.append(str(f.parent));print(f.parent,res.returncode,res.stdout[-450:],flush=True)
assert snap()==expected
print(len(paths),'paths; total failures',len(failures),'unchanged',len(expected))
assert not failures
