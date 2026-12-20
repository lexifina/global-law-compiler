# proof-id: pf-ebd489c5b55d
"""Countermodels for the previous-year limb and for narrowing the inquiry."""
from z3 import *

def exhaust(s,variables):
    found=[]
    while True:
        verdict=s.check()
        if verdict==unsat: return sorted(found)
        assert verdict==sat
        m=s.model(); row=[is_true(m.eval(v,model_completion=True)) for v in variables]
        found.append(''.join(str(int(x)) for x in row))
        s.add(Or([v!=x for v,x in zip(variables,row)]))

# The firm opens in 2025; no prior staff at all. It has 15 continuing
# workers throughout 2025/26. Each qualifying calendar week must have at
# least 15 each working day. Pick any 20 full weeks in each year. With the
# stable annual relationship stipulated, every other week has the same
# headcount, so these witnesses give an exact reduction, not a sampling test.
def years(mode,prior,under15=False):
    s=Solver(); H=Bools('H25 H26'); T=Bools('T25 T26')
    for y in range(2):
        n=14 if under15 and y==1 else 15
        workers=[Bool('E%d_%d'%(y,i)) for i in range(n)]
        # Which employer is meant at the point of counting? Resolve it
        # at the year worked, at evaluation (below), or outside the Act.
        for e in workers: s.add(e==H[y])
        number=Sum([If(e,1,0) for e in workers]) if mode!='relationships' else n
        s.add(T[y]==(number>=15))
        earlier=False if not y else H[y] if mode=='at evaluation' else T[0]
        s.add(H[y]==Or(T[y],earlier))
    if prior is not None: s.add(H[0]==prior)
    return exhaust(s,H)
print('Annual status pairs: 2025 then 2026')
for mode in ['year worked','at evaluation','relationships']:
    for prior in [None,False,True]:
        print(mode,'given 2025',prior,years(mode,prior))
assert years('year worked',None)==['00','01','11']
assert years('year worked',False)==['00','01']
assert years('year worked',True)==['11']
assert years('at evaluation',True)==['10','11']
assert years('relationships',None)==['11']
assert years('year worked',True,True)==['11'] # current roster drops to 14
print('Prior qualifying year, 14 now, year worked:',years('year worked',True,True))

# Second statutory route to coverage, plus disability-vs-function inquiry.
# Only pre-offer questions of these two kinds, not entrance exams.
# Change the industry, exclusion and agency predicates separately.
commerce,excluded,agent,agency,union,joint,disability,person=Bools(
    'industry excluded agent employmentAgency laborOrganization jointCommittee disabilityQuestion person')
H,C,B,reg=Bools('employer covered barred regulation')
base=[H==And(Not(excluded),Or(agent,And(person,commerce,If(H,15,0)>=15))),
      C==Or(H,agency,union,joint),B==And(C,disability),reg==And(C,disability),reg==B]
# Agent = agent of an independently qualifying principal. An independent
# alternative route is a different case, not an extra fact about the seller.
flags=[commerce,excluded,agent,agency,union,joint,disability,person]
def check(changes):
    s=Solver();s.add(*base)
    s.add(*[f==(v if f not in changes else not v) for f,v in
            zip(flags,[True,False,False,False,False,False,True,True])])
    return exhaust(s,[H,C,B])
print('Toggle one fact: employer, covered, question barred')
for f in [None]+flags:
    changes=[] if f is None else [f]
    rows=check(changes);print(f,rows)
    assert rows=={'None':['000','111'],'industry':['000'],'excluded':['000'],
      'agent':['111'],'employmentAgency':['011','111'],'laborOrganization':['011','111'],
      'jointCommittee':['011','111'],'disabilityQuestion':['000','110'],'person':['000']}[str(f)]
