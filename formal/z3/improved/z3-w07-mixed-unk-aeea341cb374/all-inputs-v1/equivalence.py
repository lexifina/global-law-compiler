# proofimp-z3-20261217-1140
import sys,json,gzip,collections
from pathlib import Path as P
sys.path.insert(0,'../../tools')
from sequence_equiv1 import program,enc,check_answers
assert __debug__
mode,=sys.argv[1:];assert mode in ('prepare','cache','check')
rows=json.load(gzip.open('../sources.json.gz'))['rows']
assert [r['id'] for r in rows]==P('../ids').read_text().splitlines()
stream,qs,proofs=program(rows)
assert len(qs)==45 and len(proofs)==10
for path,b in [('equivalence.smt2',stream),('predictions.jsonl',b''.join(map(enc,qs))),('lemmas.jsonl',b''.join(map(enc,proofs)))]:
    if mode=='prepare':
        with open(path,'xb') as dst:dst.write(b)
    assert P(path).read_bytes()==b
if mode!='prepare':
    cache=check_answers(qs,P('equivalence.out').read_bytes())
    if mode=='cache':
        with open('cache.jsonl','xb') as dst:dst.write(cache)
    assert P('cache.jsonl').read_bytes()==cache
    for mutant in [b'unknown\n',b'sat\n'+P('equivalence.out').read_bytes(),P('equivalence.out').read_bytes().replace(b'unsat',b'sat',1)]:
        try:check_answers(qs,mutant)
        except AssertionError:pass
        else:raise RuntimeError('invalid solver stream accepted')
print(mode,len(qs),'queries',sum(len(p['necessity']) for p in proofs),'private witnesses',[(p['family'],p['n'],p['uses']) for p in proofs])
