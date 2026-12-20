#!/bin/bash
# Run read-only, from this version. Optional argument: separate fresh artifacts under R.
set -euo pipefail
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1
py=/data/lint/venv/bin/python
R=$(realpath -e "${1:-.}"); test -d "$R"
sha256sum --quiet -c SHA256SUMS
sha256sum --quiet -c parents
(cd ../splice-v1; bash verify.sh >/dev/null)
(cd ../independence-1255; sha256sum --quiet -c SHA256SUMS; "$py" -B cross.py |cmp - table.tsv)
for name in juris-v1 rulespan-v1; do
  (cd ../"$name"; bash verify.sh "$R/replay/$name" >/dev/null)
  diff -qr ../"$name"/result "$R/replay/$name/result"
done
diff -qr ../rulespan-v1/extra "$R/replay/rulespan-v1/extra"
for name in result pressure scan twin; do diff -qr "$name" "$R/$name"; done
for name in result pressure scan; do sha256sum --quiet -c "$R/$name/bind"; done
"$py" -B twin.py | cmp - "$R/twin/bind"
"$py" -B prepare.py
"$py" -B audit.py
cmp "$R/scan/direct.tsv" ../independence-1255/expanded/out/expressions.tsv
"$py" -B - "$R" <<'PY'
import json,sys,re
from pathlib import Path as P
R=P(sys.argv[1]);A='[propext, Classical.choice, Quot.sound]'
def lines(s):return (R/s).read_text().splitlines()
def axioms(s,names):
    expected=[f"'{n}' depends on axioms: "+('[propext]' if n=='Pressure.eligible' else A) for n in names]
    assert lines(s)==expected,s
for t,mods in [('result',['Driver','Applications','Frontier','FrontierDefs']),('twin',['Driver','Frontier','FrontierDefs']),('pressure',['Pressure'])]:
    assert lines(t+'/kernel')==['replaying '+m for m in mods]
    assert lines(t+'/ok')==['complete']
    if t!='pressure':
        for m in ['Driver','FrontierDefs']:assert not lines(t+'/'+m+'.log')
        axioms(t+'/Frontier.log',['RuleSpan.partialPlan_spec'])
        assert sorted(l.split()[1] for l in lines(t+'/objects'))==sorted(f'{m}.{e}' for m in mods for e in ('olean','c'))
keys=json.load(open('../rulespan-v1/keys.json'))
assert len(keys)==105 and len(set(k for s,k in keys))==105
axioms('result/Applications.log',['UsesFrontier.u'+s[1:] for s,k in keys])
axioms('pressure/axioms',['Pressure.'+s for s in 'eligible needAuthorization needBudget direction efficiency'.split()])
assert lines('twin/output')==[json.load(open('oracle.json'))['trace']+'  native']
assert sorted(l.split()[1] for p in ['pressure/bind','result/bind'] for l in lines(p))==sorted(str(p) for p in P('src').glob('*.lean'))
for p in P('src').glob('*.lean'):
    assert not re.search(r'\b(sorry|sorryAx|admit|axiom|native_decide|implemented_by|extern|unsafe)\b',p.read_text()),p
print('Candidate + 105 applications, 5 controls; 5 modules + 3 in separate compatibility replay. Scan matches previous direct audit.')
PY
"$py" -B oracle.py "$R" |cmp - oracle.json
"$py" -B manifest.py |cmp - manifest.jsonl
sha256sum --quiet -c parents
echo 'Verified: 100 unchanged projections (24 at 85, 76 at zero), 38880 residual records; no new admission.'
