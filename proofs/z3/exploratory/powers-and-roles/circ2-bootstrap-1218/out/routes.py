# proof-id: pf-dcf38e2890cc
"""Separate authority, available people, and power to decide in the eight-seat state."""
from z3 import *
mode,operative,defaultPower,governor,commission,drawn,early,extension,necessary,official,prior,expiry,hold,delegates,newPool,mandate,discussion,nextBody,appointment = Bools('specifiedMode operativeMode defaultPower governor commission originalEight formationStage extendFounders necessity official preapproved termExpired holdover proxies freshPool courtCommand discussion successorCommission appointment')
ready,people,votes,participating,proxyCount,direct,other=Ints('ready incumbents yes present proxiesUsed directVotes successorSeats')
# The applicant pool supplies candidates only. 'ready' counts otherwise eligible people
# for a chosen vacant seat. No support shortfall is imposed. A deputy replaces one voter.
def case(functional=False, pool=True, compelled=False, analogy=False, exception=False,
         optional=False, refusal=False, priorApproval=False, isOfficial=True):
    return And(mode, Not(drawn),Not(early),extension==analogy,necessary==exception,
        prior==priorApproval,official==isOfficial, Not(expiry),Implies(hold,expiry),
        people==8+If(hold,1,0),direct>=0,proxyCount>=0,
        Implies(Not(delegates),proxyCount==0),participating==direct+proxyCount,
        participating<=people,votes>=0,votes<=participating,
        mandate==compelled,Implies(mandate,And(participating==people,votes==people)),
        newPool==(not pool),ready>=1, # give even the empty-pool branch successful replenishment
        other==If(nextBody,14,0), # decision is for original commission only
        operative==And(mode,Or(people>=9,And(drawn,early),extension,necessary,Not(official))),
        defaultPower==Not(operative if functional else mode),
        Implies(governor,defaultPower), # one valid appointment; no expiration during the test
        Implies(commission,And(ready>0,Or(And(participating>=9,votes>=9),
            And(Or(extension,And(drawn,early)),votes==8), # sufficient unanimous 3/3/2
            And(Or(necessary,Not(official)),votes==8)))),
        appointment==Or(governor,commission,prior),
        True if optional else appointment, Not(appointment) if refusal else True)

def run(name,expected,*args):
    s=Solver();s.add(*args); got=s.check();print('PASS' if got==expected else 'FAIL',name,':',got)
    if got!=expected: raise SystemExit(1)
    if got==sat:
        m=s.model();print('  '+', '.join(f'{x}={m.eval(x)}' for x in [defaultPower,governor,commission,prior,appointment]))
run('mandatory performance with specified mode',unsat,case())
run('functional mode: Governor can seed',sat,case(functional=True),governor)
run('functional mode: internal acts alone still fail',unsat,case(functional=True),Not(governor))
run('unavailability of original candidates, Auditor fully replenishes',unsat,case(pool=False),newPool)
run('delegation plus mandatory attendance and unanimous yes',unsat,case(compelled=True),delegates,proxyCount==8)
run('recommendations without binding action',unsat,case(),discussion)
run('expired-term holdover cannot follow resignation',unsat,case(optional=True),hold)
run('next commission does not fill a former vacancy',unsat,case(),nextBody,other==14)
run('optional period or excused duty without performance',sat,case(optional=True,refusal=True))
run('optional period does not enable internal performance',unsat,case(optional=True),commission)
run('earlier binding appointment changes case',sat,case(priorApproval=True))
run('judicial necessity permitting unanimous eight',sat,case(exception=True))
run('selection outside both official-action gates',sat,case(isOfficial=False))
run('read later eight as selectors by analogy',sat,case(analogy=True))
