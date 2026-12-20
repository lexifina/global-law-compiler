# proof-id: pf-a7f9122ff055
from z3 import *
print('Z3',get_version_string())
H,O,D=0,1,2
names=['host','origin','general official']
a,b,school=Ints('article7 article16 transfer')
written,advice,prior,move,record,ok=Bools('written advice prior move record ok')
# Necessary scope tests, not sufficient conditions for these other procedures.
level,course,exam,proposal,qualification=Ints('level course exam proposal qualification')
# level 1 première / 2 terminale; course 0 listed GT / 1 individual / 2 end pro
# exam 0 no resit / 1 failed bac and requesting move to retake
# proposal 0 advice only / 1 formal aligned / 2 formal divergent
# qualification 0 none / 1 CAP
triggers=[And(level==2,proposal==1),And(level==2,proposal==2),
          course==1,exam==1,Or(qualification==1,course==2),proposal==2]
facts=[level,course,exam,proposal,qualification]
def state(row):return And(*[x==n for x,n in zip(facts,row,strict=True)])
actual=state([1,0,0,0,0])
for name,t,w in zip(['341-11','341-12','341-14','341-20','333-18','L331-8 disagreement'],
                    triggers,[[2,0,0,1,0],[2,0,0,2,0],[1,1,0,0,0],[2,0,1,0,0],[1,0,0,0,1],[2,0,0,2,0]],strict=True):
    s=Solver();assert s.check(actual,t)==unsat and s.check(state(w),t)==sat
    print(name,'scope: dossier unsat / changed facts sat')
def check(label,expected,*,pin=None,kind='cross',missing=None,literal=False,split=False,signers=None):
    s=Solver();s.add(actual)
    cross=kind!='same'
    for x in [a,b]:s.add(x>=0,x<=2)
    for x in [written,advice,prior,move,record]:s.add(x==(str(x)!=missing))
    # Scope confined to ordinary listed switch with none of the special triggers.
    s.add(Not(Or(*triggers)))
    if kind=='same':s.add(a==O,school==O)
    elif kind=='general':s.add(a==D,school==D) # host opinion given
    else:
        s.add(school==(3 if kind=='regional' else H))
        if not split:s.add(a==b)
        if not literal and not split:s.add(b==a)
    if pin is not None:s.add(a==pin)
    # Forward to the competent office, without assuming that forwarding is approval.
    forwarded=Int('destination');s.add(forwarded==a)
    if signers is None:signers=[O] if not cross else [H]
    gate=And(written,advice,record,Or(*[a==i for i in signers]))
    if cross:gate=And(gate,prior,move,school==H)
    s.add(ok==gate)
    found=[]
    for i in range(3):
        for verdict in [False,True]:
            r=s.check(a==i,ok==verdict)
            assert r in (sat,unsat)
            if r==sat:found.append((i,verdict))
    assert found==expected,(label,found)
    print(label,', '.join(names[i]+(' YES' if v else ' NO') for i,v in found))
all3=[(H,True),(O,False),(D,False)]
check('original / restored',all3)
check('missing pinpoint (no return)',all3,literal=True)
check('conditions only, no office referral',all3,split=True)
check('unified act / implicit host',all3[:1],pin=H)
check('extend origin authority',all3[1:2],pin=O)
check('borrow general office',all3[2:],pin=D)
check('ordinary general regime',all3[2:],kind='general')
check('regional transfer override',[(H,False),(O,False),(D,False)],kind='regional')
check('same school',[(O,True)],kind='same')
check('both heads approve',[(H,True),(O,True),(D,False)],signers=[H,O])
check('host and general official approve track',[(H,True),(O,False),(D,True)],signers=[H,D])
for p in ['written','advice','prior','move','record']:
    check('host reading without '+p,[(H,False)],missing=p,pin=H)
# Query transition relation. A node with an applicable direct allocation stops.
for label,cross,change,agri,live,lookup,import_host,expect in [
 ('as enacted / restored',1,1,1,1,1,0,unsat),('literal today',1,1,1,0,1,0,sat),
 ('procedural only',1,1,1,1,0,0,sat),('host via transfer',1,1,1,1,1,1,sat),
 ('same school',0,1,1,1,1,0,sat),('same track',1,0,1,1,1,0,sat),
 ('general control',1,1,0,1,1,0,sat)]:
    s=Solver();r7,r16=Ints('r7 r16');forward,back=Bools('forward back')
    s.add(forward==bool(cross and change and agri and lookup),
          back==bool(cross and change and agri and lookup and live and not import_host))
    s.add(Implies(forward,r7>r16),Implies(back,r16>r7))
    assert s.check()==expect
    print('strict descent',label,expect)
# Challenge the field separation with a finite least-support construction.
# At depth zero only a direct designation counts. At depth n+1 allow
# one more reference, never transferring an answer between distinct fields
# unless the unified reading is enabled. Two nodes: two rounds suffice.
for label,local,unify,general,regional,expected in [
 ('paired',0,0,0,0,[]),('one act',0,1,0,0,[H]),('internal',1,0,0,0,[O]),
 ('general supplement',0,0,1,0,[D]),('broad 341-20',0,0,0,1,[])]:
    s=Solver();x,y=[[[Bool(f'{node}_{i}_{d}') for i in range(3)] for d in range(4)] for node in 'xy']
    for i in range(3):
        s.add(x[0][i]==bool((local and i==O) or (general and i==D)),
              y[0][i]==bool(unify and not regional and i==H))
        for d in range(3):
            s.add(x[d+1][i]==Or(x[d][i],And(not local,y[d][i])),
                  y[d+1][i]==Or(y[d][i],And(not local,x[d][i])))
    assert s.check()==sat
    assert s.check(Or(*[z[2][i]!=z[3][i] for z in [x,y] for i in range(3)]))==unsat
    assert [i for i in range(3) if s.check(x[2][i])==sat]==expected
    print('supported track office',label,expected)
# Historical admissions: destination, post-seconde placement and alternatives.
intoS,startedS,strictS,strictSTAV,stage,option,eligible=Bools('intoS startedS strictS strictSTAV stage option eligible')
s=Solver();s.add(eligible==If(intoS,Or(Not(strictS),startedS),Or(Not(strictSTAV),Not(startedS))))
case=And(intoS,Not(startedS),Not(stage),Not(option))
assert s.check(case,eligible,Not(strictS),strictSTAV)==sat
assert s.check(case,eligible,strictS)==unsat
assert s.check(Not(intoS),startedS,strictSTAV,eligible)==unsat
assert s.check(case,Or(stage,option))==unsat
print('STAV to S admissible on ordinary-entry reading; exclusive prior placement bars either switch; no stage or option')
# Two separate applications versus a simultaneous one. Schools offer
# both series for this test. Each step uses its own applicable branch.
midSchool,midTrack=Ints('midSchool midTrack')
# H=0,O=1 ; STAV=0, S=1
for label,ms,mt,signer in [('transfer first',H,0,H),('track first',O,1,O)]:
    s=Solver();s.add(midSchool==ms,midTrack==mt)
    def mixed(u,v,w,z):return And(u!=w,v!=z)
    joint=Or(mixed(O,0,midSchool,midTrack),mixed(midSchool,midTrack,H,1))
    s.add(a==If(midTrack==1,O,H))
    assert s.check()==sat and s.check(Or(joint,a!=signer))==unsat
    assert s.check(mixed(O,0,H,1))==sat
    print(label,'no mixed step; track by',names[signer])
