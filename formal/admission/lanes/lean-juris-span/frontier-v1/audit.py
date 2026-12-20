from pathlib import Path as P
import sys
if not __debug__:raise SystemExit(1)
original=P('../independence-1255/expanded/Direct.lean').read_text()
imports,body=original.split('open Lean Meta',1)
probe=P('Audit.in').read_text()
text=imports+probe+'\nopen Lean Meta\n'+body.replace('4000000 in','12000000 in').replace('for n in pool do inspectOne n pool','for n in pool do inspectOne n pool\n  for n in pool.push ``RuleSpan.partialPlan_spec do Probe.challenge n')
p=P('Probe.lean')
if sys.argv[1:]==['new']:p.open('x').write(text)
else:assert p.read_text()==text
