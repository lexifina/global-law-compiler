# proof-id: pf-e650dcba9b6a
from z3 import *
print('Z3',get_version_string())
# Stable roster in both years; positions outside roster have no service relation.
def solve(n,mode='text',eligible=True,other=False,question=True):
    H,C,B=Bools('employer covered barred')
    E=[Bool(f'e{i}') for i in range(n)]
    s=Solver()
    for e in E:
        s.add(e == (True if mode=='ordinary employer in (4)' else H))
    counted=n if mode in ['relationship count','payroll count'] else Sum([If(e,1,0) for e in E])
    s.add(H==And(eligible,counted>=15), C==Or(H,other), B==And(C,question))
    if mode=='seed one': s.add(E[0])
    if mode=='least': s.add(Not(H)) # empty is fixed in isolated text case
    if mode=='greatest': s.add(H==(eligible and n>=15))
    if mode=='regulation': s.add(H==(Sum([If(e,1,0) for e in E])>=15),*[e==H for e in E])
    ans=[]
    while True:
        r=s.check()
        if r==unsat: break
        assert r==sat
        m=s.model(); vals=[is_true(m.eval(v)) for v in [H,C,B]+E]
        ans.append((int(vals[0]),sum(vals[3:]),int(vals[1]),int(vals[2])))
        s.add(Or([v!=a for v,a in zip([H,C,B]+E,vals)]))
    return sorted(ans)
print('employer, #statutory employees, covered, inquiry barred; exhausted to UNSAT')
for mode in ['text','regulation','least','greatest','seed one','ordinary employer in (4)','relationship count','payroll count']:
    print(mode,solve(15,mode))
for flag in [dict(eligible=False),dict(other=True),dict(question=False)]: print(flag,solve(15,**flag))
print('14 seed',solve(14,'seed one'),'14 ordinary',solve(14,'ordinary employer in (4)'))
for n in range(1,18):
    a=solve(n); assert len(a)==1+(n>=15)
    assert solve(n,'relationship count')==[max(a)]
    if n>=14: print('stable roster',n,a)
# Two unrelated corporations with separate rosters. Is having SOME covered
# private firm in the world sufficient? A is fixed on, B may vary.
A,B=Bools('A B'); s=Solver()
for h,n in [(A,40),(B,15)]: s.add(h==(If(h,n,0)>=15))
s.add(A)
for b in [False,True]:
    print('40 covered; 15 covered?',b,s.check(B==b)); assert s.check(B==b)==sat
# Let a challenger change any of the 15 factual relationship classifications.
# Each has a payroll entry; contested relationship example isolates proxy error.
R=[Bool('r'+str(i)) for i in range(15)]
N=Sum([If(r,1,0) for r in R]); H=Bool('H')
for mode in ('facts only','count facts','count payroll'):
    s=Solver()
    count={'facts only':If(H,N,0),'count facts':N,'count payroll':15}[mode]
    s.add(H==(count>=15))
    for n in (14,15):
        print(mode,n,'distinct relationships; H=false,true:',s.check(N==n,Not(H)),s.check(N==n,H))
# A genuinely applicable external mandate for the same conduct would bind
# regardless of the status of this firm under Title I.
for external in (False,True):
    s=Solver();s.add(H==(If(H,15,0)>=15),Not(Or(H,external)))
    print('independent ban',external,'any unbarred assignment?',s.check())
