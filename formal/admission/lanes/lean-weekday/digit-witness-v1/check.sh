#!/bin/bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c upstream.sha
for x in ../direct ../digit-v1 ../digit-review-v1; do (cd "$x"; sha256sum --quiet -c SHA256SUMS); done
cmp results.sha ../direct/results.sha
(cd result; sha256sum --quiet -c ../results.sha)
(cd ../direct; python3 -B direct.py verify | cmp - audit.tsv)
python3 -B gen.py verify
grep '  .*\.lean$' proof.sha | sha256sum --quiet -c -
python3 -B - <<'PY'
import sys,pathlib,re
sys.path.insert(0,'..')
from axiom_report import report
read=lambda x:pathlib.Path(x).read_text()
assert read('negative.kernel')=='replaying Negative\n' and read('bound.kernel')=='replaying Bound\n'
assert not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe|extern|implemented_by)\b',read('Negative.lean')+read('Bound.lean'))
assert read('Negative.lean').startswith('import Steps\n')
ax=read('negative.ax'); cases=['Negative.'+r.split('\t')[0] for r in read('cases.tsv').splitlines()]
assert len(set(cases))==len(cases)==10
for c in cases:
 assert report(ax,c)[1]==['propext','Quot.sound']
assert ax==''.join(report(ax,c)[0]+'\n' for c in cases)
for name,n in [('Control',78),('Replay',12)]:
 assert read(f'result/Flip{name}.reject').count('error:')==n
print('PASS archived hashes vs fresh rebuild, 90 signs rejected, 10 semantic negatives bound, axiom lists exact')
PY
(cd premise; grep -v '\.olean$' hashes | sha256sum --quiet -c -)
cmp premise/WeakControl.ax result/DirectControl.ax
cmp premise/WeakReplay.ax result/DirectReplay.ax
python3 -B - <<'PY'
import sys,pathlib,re
sys.path.insert(0,'..')
from axiom_report import report
read=lambda x:pathlib.Path('premise',x).read_text()
for m in ('WeakDays','WeakControl','WeakReplay','Necessary'):
 assert read(m+'.kernel')=='replaying '+m+'\n'
 assert not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe|extern|implemented_by)\b',read(m+'.lean'))
for m,names in [('WeakDays',['Transition.week','expanded','Transition.dayProof']),('Necessary',['Necessary.remove'+i for i in '023456'])]:
 ax=read(m+'.ax')
 for name in names:
  expected=['propext','Quot.sound'] if name in ('expanded','Necessary.remove6') else ['propext','Classical.choice','Quot.sound']
  assert report(ax,name)[1]==expected
 assert ax==''.join(report(ax,c)[0]+'\n' for c in names)
print('PASS seven atom probes, all 90 fixture reports unchanged, four kernel transcripts and axiom lists exact')
PY
python3 -B - <<'PY'
from pathlib import Path
import re
weak=Path('premise/WeakDays.lean').read_text()
for module,start,endweak,endparent in [('Civil','def leap ','def greg ','def greg '),('Civil','def ordinal ','theorem weekday_spec ','end Juris'),('Steps','inductive Elapsed ','theorem daysPos ','end Transition')]:
 parent=Path('../digit-v1/src/'+module+'.lean').read_text()
 def body(src,end):
  assert src.count(start)==1
  rem=src.split(start)[1]; assert end in rem
  return rem.split(end)[0].split()
 assert body(weak,endweak)==body(parent,endparent)
print('PASS source alignment: leap, decidability, monthDays, ordinal, Elapsed (whitespace normalized)')
PY
