# proof-id: pf-1976c432b69e
# Separate labelled-justice enumeration. No symbolic solver, no imports from proof.
from itertools import product
from fractions import Fraction as F
from math import ceil

def test(name,actual,expected):
    if actual!=expected: raise RuntimeError('FAIL %s: %s'%(name,actual))
    print('PASS',name,actual)
# each justice recused, absent, voting no, voting yes
moves=set(); total=0
for row in product('RANY',repeat=8):
    total+=1
    electorate=[v for v in row if v!='R']
    votes=[v for v in electorate if v!='A']
    yes=votes.count('Y'); n=len(electorate)
    moves.add('wait')
    if row.count('R')>=7: # even on more permissive trigger
        if n>=7 and len(votes)==n and yes>=ceil(F(3*n,4)):
            moves.add('invalidate')
    else:
        if len(votes)<10 and yes>n//2: moves.add('decline')
        if len(votes)>=max(10,ceil(F(2*n,3))) and yes>n//2:
            moves.add('interim')
            if yes>=9: moves.add('invalidate')
test('labelled arrangements',total,65536)
test('from operative floor, available move types in abstraction',sorted(moves),['decline','wait'])
# Count actual voting coalitions with three persistent nonparticipants.
for omit in (False,True):
    n=5 if omit else 8
    winners=[row for row in product('NY',repeat=5)
             if F(len(row),n)>=F(2,3) and F(row.count('Y'),n)>F(1,2)]
    test('winning coalitions without floors, denominator '+str(n),len(winners),16 if omit else 0)
# No shared counts or Z3 code. A person may be unseated, recused or available.
# Four physical roles above cover the actual eight. Here finite sets enumerate
# the denominators that could even reach the exceptional vote at any strength.
pairs={(filled,excused) for filled in range(1,16) for excused in range(filled+1)
       if excused>=8 and len(range(excused,filled))>=7}
test('exceptional strength and recusal pairs',sorted(pairs),[(15,8)])
# Independently take closure under prerequisites: either other petition can
# supply prior relief; only an effective judgment can be extended.
for seed in (False,True):
    facts={'independent'} if seed else set()
    edges={'A':{'B','independent'},'B':{'A','independent'},'extension':{'A','B'}}
    while True:
        more={out for out,inputs in edges.items() if inputs & facts}-facts
        if not more:break
        facts.update(more)
    test('grounded results, independent source '+str(seed),sorted(facts),
         ['A','B','extension','independent'] if seed else [])
