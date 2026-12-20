"""Produce a ledger only after reproducing the Lean run; joins by canonical theorem name."""
import hashlib,subprocess,json
from pathlib import Path as P
r=P('proofs/register');s=json.load(open(r/'tables2.json'));digest=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
assert digest(r/'tables2.py')==s['reader'] and digest(r/'Seams.lean')==s['lean']
for entry in s['inputs'].values():assert digest(P('/data/lint/corpora')/entry['path'])==entry['sha256']
for k,v in s['modules'].items():assert digest(P('formal-wave/wlform-lean/evidence')/(k+'.lean'))==v
out=subprocess.run(['bash','-c','source proofs/env; lean35 proofs/register/Seams.lean'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=145)
if out.returncode:print(out.stdout.decode()[:1100]);out.check_returncode()
assert not out.stdout.strip(),out.stdout[:250]
data={}
for n in ['brHole','brFails','brRepair','largeES','jumps']+['pass'+k for k in s['inputs'] if k!='BR']:
 a=[(i,t)for i,t in enumerate(s['tests']) if n in t or t.get('claim')==n];assert len(a)==21
 count=sum(not t.get(n,t.get('one_row')) for i,t in a)
 data[n]=dict(source=s['inputs'][a[0][1]['cc']],ledger='tables2.json',tests=[i for i,t in a],flips=count,stable=20-count)
print({k:v['flips'] for k,v in data.items()})
(r/'seams.json').write_text(json.dumps(data));(r/'seamstats.json').write_text(json.dumps(dict(single_law_attacks=dict(held_byte_matches=6,distinct_edits=len({e['new_sha256']for e in s['tests'] if 'after'in e}),tests=200,changed=sum(v['flips']for v in data.values()),kernel_examples=291,module=s['lean'],note='Reader reparse plus Lean checks on 10 applications, 20 edits each. Partial fields, not original extraction code. Some edits reused. No dates or general scope validation. The Brazilian repair is synthetic. No promotion.'))))
