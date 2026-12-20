#!/bin/bash
# Read-only replay from validation-v1. Refuse to reuse any changed solver or program input.
set -euo pipefail
sha256sum -c --quiet SHA256SUMS
nice -n12 python3 -B validate.py | cmp - verified.json
nice -n12 python3 -B - <<'PY'
import subprocess,sys,pathlib,json,collections
P=pathlib.Path
r=subprocess.run([sys.executable,'-B','cards.py'],capture_output=True,check=True)
assert r.stdout==P('reviews.jsonl').read_bytes() and r.stderr==P('cores.json').read_bytes()
rows=list(map(json.loads,r.stdout.splitlines()));assert len(set(t['id'] for t in rows))==len(rows)==399
assert all(t['status']=='complete' and t['decision']=='retire' and sorted(t['review'])==['L%03d'%i for i in range(1,20)] for t in rows)
cores=json.loads(r.stderr);uses=collections.Counter()
for row in rows:
    if '#' in row['review']['L013']:uses[row['review']['L013'].split('#')[1]]+=1
assert sorted(uses.values())==[6,97] and set(uses)==set(cores)
for cases in cores.values():
    assert len(cases)==4
    for c in cases:
        for k,(x,a,b,y,z) in c.items():
            assert a<=b and y<=z and not(a<=x<=b or y<=x<=z)
            bits=dict(lower=x>=0,upper=x<=1,no0_0_from=a==0,no0_0_to=b==0,yes0_0_from=y==1,yes0_0_to=z==1)
            assert not bits[k] and all(bits[key] for key in c if key!=k)
print('Rebuilt 399 x 19 review entries; checked 32 drop witnesses for four minimal lock sets in each of two UNSAT forms (103 applications).')
PY
(cd ..; nice -n12 python3 -B ../tools/plain_circle_a1.py | cmp - plain-v1/rows.jsonl)
echo 'Cached induction: SAT UNSAT UNSAT SAT SAT. Validation, reviews and plain replay byte-identical.'
