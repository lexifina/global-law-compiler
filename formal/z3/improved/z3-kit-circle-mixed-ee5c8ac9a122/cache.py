"""Use exact machine-query cache only. Stage manifest until checked."""
import hashlib, subprocess, sys
from pathlib import Path as P
assert __debug__
prev=P('../z3-kit-circle-mixed-620aacac9972')
def digest(b): return hashlib.sha256(b).hexdigest()
def write(name,b):
    if P(name).exists(): assert P(name).read_bytes()==b,name
    else:
        with open(name,'xb') as fp: fp.write(b)
def need(name,d):
    b=P(name).read_bytes(); assert digest(b)==d,name
    return b
pins=need(prev/'SHA256SUMS','4f2f5929e6646d6f9fc6eb9cc159147eda24ef145d37014e177e9083ab4443b9')
h={f:d for d,f in (line.split() for line in pins.decode().splitlines())}
solver='../../../../kit/formal/.deps/bin/z3'
need(solver,'1bfaf5bbe81fd0b7800500ee08eef426aaabe18f8b9c4c4c32adffcd72f86cd5')
for tool in ('circle1','check_circle1','circle_rename1'):
    f='../tools/'+tool+'.py'; need(f,h[f])
need('../tools/plain_circle_a1.py','62b36289b8c456a5a320377acb13c2630f687a87cac0a5c996e90ba1e01c99d6')
for f in ['controls.smt2','plan.json']:need(f,h[f])
order=subprocess.check_output([sys.executable,'-B','../tools/circle_rename1.py'],input=P('controls.smt2').read_bytes())
assert digest(order)==h['reordered.smt2'];write('reordered.smt2',order)
for name in ('controls.out','reordered.out'):write(name,need(prev/name,h[name]))
# Keep circle1 and its assertions unchanged; trap only its file outputs to prevent replacing a manifest.
source=need('../tools/circle1.py',h['../tools/circle1.py']).decode()
orig="def save(p,s):";assert source.count(orig)==1
source=source.replace(orig,'def unused(p,s):')
def save(p,s):
    if p=='manifest.jsonl':p='candidate.jsonl'
    write(p,s.encode())
sys.argv=['circle1.py','finish'];exec(compile(source,'circle1.py','exec'),{'save':save})
need('observations.json',h['observations.json'])
