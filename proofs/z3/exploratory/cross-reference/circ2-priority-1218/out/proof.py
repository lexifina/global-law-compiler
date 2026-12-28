# proof-id: pf-850b545f50c1
"""Australia, Personal Property Securities Act 2009 sections 62, 63 and 64: a seller, a purchase lender and an accounts financier each rank ahead of the next.
Text (held act): 62(2) a purchase money interest in inventory "or its proceeds", registered when the goods arrive, has priority over other interests; 63 the
seller's purchase money interest over any other one; 64(1), "despite subsection 62(2)", an interest in an account for new value over the purchase money
interest in it as proceeds, if registered before the latter was perfected and registered; 140 distribution by priority.
Encoded: registration, delivery, sale and advance as ordered moments; each priority as a condition on them; the payment of one fund of 110 on debts of 60, 40
and 80 (thousands). Assumed: valid agreements, one account, no control, no chattel paper, no notice under 64(1)(b) unless stated.
The other readings of sections 55, 59, 61, 63 and 64 and what they lead to are asked one by one; which one a court would take is not decided here.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
import re
import z3 as z
from z3 import *
import claim
from claim import always, control, done, equal

CONTROL = re.compile(r'''^omit |notice also|no new value|repaired order|completely paid elsewhere|^s55 reset''')
def ask(label, want, *facts): return claim.check(label, str(want), *facts, control=bool(CONTROL.search(label)))
from itertools import permutations

def test(label, condition, expected=z.unsat, show=()): ask(label, expected, condition)

# S seller; L acquisition loan; F accounts loan. Event coordinates, not days.
S,L,F=range(3); parties='SLF'
r=z.Ints('regS regL regF'); delivery,sale,advance=z.Ints('delivery sale advance')
rs,rl,rf=r
base=z.And(0<rl,rl<rf,rf<rs,rs<delivery,delivery<sale,sale<advance)
# Goods rights, acquisition loan applied and balance owing at delivery;
# ss19-21: compliant signed instruments, effective filings, no deferred attachment.
# s14(1)(a),(b): purchase price balance and enabling value actually applied.
price,loan,used,unpaid=z.Ints('price loan used unpaid')
facts=z.And(base,price==100000,loan==40000,used==loan,price==used+unpaid)
pm=[unpaid>0,z.And(loan>0,loan==used)]
# ss31-33: authorised resale, identified account, continuing perfection by
# express proceeds description. F has original account security for fresh cash.
perfect=[z.And(pm[i],r[i]<=delivery) for i in (S,L)]
fperfect=z.And(rf<=advance,sale<=advance)
# restricted domain: third party enforceable, same debtor & account, both
# PMSI boxes checked, no control, no chattel paper. 'notice' = fully compliant.
def beats(i,notice=False,new=True):
    return z.And(perfect[i],fperfect,new,
                 z.Or(z.And(rf<delivery,rf<r[i]),notice)) # 64(1)
def ordinary(i,notice=False,new=True):
    return z.And(perfect[i],fperfect,z.Not(beats(i,notice,new))) # 62(2)
sl=z.And(*perfect) # 63(a), only S is seller
lf=ordinary(L); fs=beats(S)
cycle=z.And(sl,lf,fs)
test('feasible facts and all three priorities',z.And(facts,cycle),z.sat,[rl,rf,rs,delivery,sale,advance,used,unpaid])
test('any witness timing loses an edge or adds opposite',z.And(facts,z.Or(z.Not(cycle),ordinary(S),beats(L))))
# Vary registration times; keep other facts and no notice.
wide=z.And(price==100000,loan==40000,used==loan,unpaid==60000,
           z.Distinct(*r),*(z.And(x>0,x<delivery) for x in r),delivery<sale,sale<advance)
test('cycle iff L F S among all prefilings',z.And(wide,z.Xor(cycle,z.And(rl<rf,rf<rs))))
test('both goods filings first; compliant notice only to S',z.And(wide,rs<rf,rl<rf,sl,ordinary(L),beats(S,True)),z.sat,[rs,rl,rf])
rank=z.Ints('rankS rankL rankF')
pairs=[(S,L),(L,F),(F,S)]
def order(edges):return z.And(*[rank[i]<rank[j] for i,j in edges])
test('strict order (even allowing unrelated ties)',z.And(facts,cycle,order(pairs)))
for i in range(3):
    test('unbeaten '+parties[i],z.And(facts,z.Not([fs,sl,lf][i])))
# s59 broad inference, for distinct interests only
p={(i,j):z.Bool('p'+parties[i]+parties[j]) for i,j in permutations(range(3),2)}
closure=z.And(*(p[e] for e in pairs),*(z.Implies(z.And(p[i,j],p[j,k]),p[i,k]) for i,j,k in permutations(range(3))))
test('s59 broad as relation',closure,z.sat,list(p.values()))
test('s59 broad leaves a distinct pair missing',z.And(closure,z.Not(z.And(*p.values()))))
# Allocation in AUD thousands, single fund. If higher creditor short,
# lower creditor receives zero (global priority reading).
due=[60,40,80]; x=z.Ints('payS payL payF')
fund=z.And(sum(x)==110,*(z.And(0<=a,a<=b) for a,b in zip(x,due)))
def pay(edges):return z.And(fund,*(z.Implies(x[j]>0,x[i]==due[i]) for i,j in edges))
test('global waterfall',pay(pairs))
# For each possible enforcing creditor, read s140(2) locally only;
# one higher and one lower. Equivalent orders also test three repairs.
for seq in ['SLF','LFS','FSL']:
    a,b,c=map(parties.index,seq); edges=[(a,b),(b,c),(a,c)]
    test('local enforcer '+seq[1]+' or repaired order '+seq,pay(edges),z.sat,x)
    test('keep cycle and add '+seq,z.And(order(pairs),order(edges)))
# Changed facts; no automatic assignment of a rank if a special rule drops.
test('notice also to L gives FSL',z.And(facts,z.Not(z.And(beats(L,True),fs,sl))))
test('no new value gives SLF',z.And(facts,z.Not(z.And(ordinary(S,new=False),ordinary(L,new=False),sl))))
# s121: each proposes, notices given, each higher party responds in time
# with genuine proposal. Tests only entitlement against that subsection.
reply=z.Bools('replyS replyL replyF')
allowed=[z.Not(z.And(edge,reply[h])) for (h,_),edge in zip(pairs,[sl,lf,fs])]
test('all respond but someone unblocked',z.And(facts,*reply,z.Or(*allowed)))
test('no replies all clear this bar',z.And(facts,*(z.Not(a) for a in reply),*allowed),z.sat)
# Reading tests. Suppose s63 does not operate on the account: first
# filing then supplies L>S under ss32(5),55. Suppose s64(a) requires
# F earlier than ALL: neither displaced. Suppose s64 applies to BOTH
# from one success: both displaced. Test all six linear extensions.
for name,conditions,want in [
 ('s63 excluded', [rl<rs,lf,fs],'LFS'),
 ('collective threshold', [sl,z.Not(z.And(beats(S),beats(L)))],'SLF'),
 ('collective displacement',[sl,z.Or(beats(S),beats(L))],'FSL'),
 ('s55 global reset',[rl<rf,rf<rs],'LFS')]:
    seq=list(map(parties.index,want));edges=list(zip(seq,seq[1:]))
    test(name+' '+want,z.And(facts,*conditions,order(edges),pay(edges)),z.sat,x)
    test(name+' alternative queue',z.And(facts,*conditions,order(edges),z.Or(*[order(list(zip(t,t[1:]))) for t in permutations(range(3)) if list(t)!=seq])))
# Strong reading of 120(4) paying enforcer first vs (5) requiring
# s140 in currency. Check whether both enforcer and direct senior fit.
for i,j in pairs:
    test('full '+parties[j]+' and senior '+parties[i],z.And(fund,x[j]==due[j],x[i]==due[i]),z.sat if due[i]+due[j]<=110 else z.unsat)

# Derive alternatives directly from the registration comparisons rather
# than assuming a replacement queue. For each pair choose one direction.
def compare(s_over_l,f_over_s,f_over_l):
    return z.And(z.If(s_over_l,rank[S]<rank[L],rank[L]<rank[S]),
                 z.If(f_over_s,rank[F]<rank[S],rank[S]<rank[F]),
                 z.If(f_over_l,rank[F]<rank[L],rank[L]<rank[F]))
all_ok=z.And(fs,beats(L)); any_ok=z.Or(fs,beats(L))
for name,pred,expected in [
    ('direct',compare(sl,fs,beats(L)),''),
    ('s63 narrow',compare(rs<rl,fs,beats(L)),'LFS'),
    ('s55 reset',compare(rs<rl,rf<rs,rf<rl),'LFS'),
    ('collective all',compare(sl,all_ok,all_ok),'SLF'),
    ('collective any',compare(sl,any_ok,any_ok),'FSL'),
    ('s61 S yields to L',compare(False,fs,beats(L)),'LFS'),
    ('s61 L yields to F',compare(sl,fs,True),'FSL'),
    ('s61 F yields to S',compare(sl,False,beats(L)),'SLF')]:
    possible=[]
    for q in permutations(range(3)):
        solver=z.Solver(); solver.add(facts,pred,order(list(zip(q,q[1:]))))
        result=solver.check()
        if result==z.unknown:raise RuntimeError(name)
        if result==z.sat:possible.append(''.join(parties[i] for i in q))
    equal('queues left: '+name,possible,[expected] if expected else [])
# s3 highest priority as existence condition; even allowing all possible
# additional edges, no direct defeat may remain for a highest creditor.
test('s3 unbeaten required with arbitrary extra edges',z.And(*(p[e] for e in pairs),
     z.Or(*(z.And(*(z.Not(p[j,i]) for j in range(3) if j!=i)) for i in range(3)))))
# s64(3): credit S with external recovery, AUD cents, no overpayment.
rec=z.Int('externalCents'); cash=z.Ints('sCents lCents fCents')
limits=[6000000-rec,4000000,8000000]
allocation=z.And(rec>=0,rec<=6000000,sum(cash)==11000000,
    *(z.And(v>=0,v<=lim) for v,lim in zip(cash,limits)),
    *(z.Implies(cash[j]>0,cash[i]==limits[i]) for i,j in pairs))
test('s64 partial extra recovery permits global allocation in cents',z.And(allocation,rec<6000000))
test('s64 seller completely paid elsewhere',z.And(allocation,rec==6000000),z.sat,cash)
# After earlier effective replies suppose a blocked party can no longer
# reply. Each party tries once in sequence; a reply bars its junior.
for seq in permutations(range(3)):
    active=[True]*3                                      # worked out step by step, nothing is unknown
    for i in seq:
        j=(i+1)%3
        active[j]=active[j] and not active[i]
    equal('live replies '+' '.join(parties[i] for i in seq)+': parties left',sum(active),1)
# Prove edge minimality and independently derive the tiers from the
# operative predicates, without stipulating a queue in the payout query.
win={(S,L):sl,(L,F):lf,(F,S):fs,(L,S):z.BoolVal(False),
     (F,L):beats(L),(S,F):ordinary(S)}
for i,j in pairs:
    left=[e for e in pairs if e!=(i,j)]
    test('omit '+parties[i]+'>'+parties[j]+' restores strict rank',
         z.And(facts,cycle,order(left)),z.sat,rank)
    test('omit '+parties[i]+'>'+parties[j]+' permits original comparison or tie',
         z.And(facts,cycle,order(left),rank[i]<=rank[j]))
for collector,expected in [(S,[30,0,80]),(L,[60,40,10]),(F,[0,40,70])]:
    def local(rel):
        tier=[z.IntVal(1) if i==collector else z.If(rel[i,collector],0,2) for i in range(3)]
        classified=z.And(*(z.Xor(rel[i,collector],rel[collector,i])
                           for i in range(3) if i!=collector))
        # In this case no two parties in same tier: s140(3) redundant.
        return z.And(classified,z.Distinct(*tier),fund,
           *(z.Implies(z.And(tier[i]<tier[j],x[j]>0),x[i]==due[i])
             for i,j in permutations(range(3),2)))
    label='s140 derived tiers collector '+parties[collector]
    candidate=z.And(facts,local(win))
    test(label,candidate,z.sat,x)
    test(label+' other payout',z.And(candidate,z.Or(*(a!=b for a,b in zip(x,expected)))))
    test(label+' exclusive tiers after broad s59',z.And(closure,local(p)))
done()
