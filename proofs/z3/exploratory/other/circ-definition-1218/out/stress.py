# proof-id: pf-84f0640d77b4
"""Explicit employer graph; a second consequence not dependent on inquiry law."""
from z3 import And, Bool, Bools, If, Or, Solver, Sum, sat, unsat

def graph(count, independent, ground):
    # Persons: company, its manager (worker zero), remaining workers.
    # Only the company employs anyone. Its manager is also its agent.
    s=Solver()
    principal, agent, covered, inquiry, rejected=Bools('company manager covered inquiry rejection')
    roster=[Bool('member%d'%i) for i in range(count)]
    # Optional different facts: worker zero has a second, independently
    # qualifying employer. Nobody works for the manager personally.
    for i,e in enumerate(roster):
        s.add(e==Or(principal,And(False,agent),i==0 and independent))
    s.add(principal==((count if ground else Sum([If(e,1,0) for e in roster]))>=15))
    s.add(agent==principal,covered==principal)
    applicant,impairment,essential,reason,adverse,asked=Bools('applicant disability functions reason adverse asked')
    s.add(applicant,impairment,essential,reason,adverse,asked)
    # Two distinct fact patterns. Neither requires applicant employee status.
    s.add(inquiry==And(covered,applicant,asked))
    s.add(rejected==And(covered,applicant,essential,impairment,reason,adverse))
    vs=[principal,agent,inquiry,rejected]; result=[]
    for a in [False,True]:
        verdict=s.check(principal==a)
        assert verdict in (sat,unsat)
        if verdict==sat:
            m=s.model(); result.append(''.join(str(int(bool(m.eval(v)))) for v in vs))
            assert s.check(principal==a,Or([v!=m.eval(v) for v in vs+roster]))==unsat
    return result
print('Company, manager as agent, inquiry barred, discriminatory rejection barred')
for n,second,ground,expected in [(15,False,False,['0000','1111']),
                                (15,True,False,['0000','1111']),
                                (15,False,True,['1111']),
                                (14,False,True,['0000'])]:
    rows=graph(n,second,ground); assert rows==expected
    print(n,'second job',second,'relationship count',ground,rows)
