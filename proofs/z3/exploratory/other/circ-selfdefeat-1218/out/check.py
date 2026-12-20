# proof-id: pf-385398c50617
from itertools import combinations
from fractions import Fraction as F
parents = frozenset('AB')
states = [frozenset(c) for i in range(3) for c in combinations('AB',i)]
single, pair = (1080*F(s) for s in ('0.825','0.75'))
def name(s): return ''.join(sorted(s)) or '-'
def fixed(r, mode='actual', ar=None, verbose=False):
    solutions=[]
    for entitled in states:
        accepted=set()
        for person,retirement in [('A',ar),('B',r)]:
            counted={'actual':entitled,'include':entitled|{person},
                     'filers':parents,'single':{person}}[mode]
            limit=pair if len(counted)>1 else single
            if retirement is None or retirement<limit: accepted.add(person)
        if verbose: print(name(entitled),'->',name(accepted))
        if accepted==entitled: solutions.append(name(entitled))
    return solutions
print('solo, joint per parent:',single,pair)
assert fixed(864,verbose=True)==[]
for mode,expect in [('actual',[]),('include',['A']),('filers',['A']),('single',['AB'])]:
    result=fixed(864,mode)
    print(mode,result,'both marginal:',fixed(864,mode,864))
    assert result==expect
for r in range(1201):
    assert fixed(r)==(['AB'] if r<810 else [] if r<891 else ['A'])
    assert fixed(r,'include')==(['AB'] if r<810 else ['A'])
pass  # a local setup line (host or path) is not published
for gross in [single,pair]: print('gross',gross,'B increment if entitled',max(0,gross-864))

# Test the separate outsider convention without silently equating it
# with provisional inclusion. Holding A certain masks the difference.
def outsiders(ar):
    return [name(s) for s in states if s=={
        x for x,r in [('A',ar),('B',864)]
        if r is None or r < (single if s=={x} else pair)}]
assert outsiders(None)==['A'] and outsiders(864)==['-','A','B']
print('outsider 75%',outsiders(None),'both marginal:',outsiders(864))
# Initial month m=0, applications cover m. These guards do not
# independently give entitlement when (1)(D) fails.
def window(covered,prior,new_disqualifying_retirement,married,died):
    assert not prior
    return covered and not (new_disqualifying_retirement or married or died)
assert window(True,False,False,False,False)
assert not window(False,False,False,False,False)
assert not window(True,False,False,False,True)
cap=1080*F('1.50')
assert 1080<=1643
# Only the stipulated first band, no other beneficiaries. Return gross,
# then supplement (if any) for B. B's retirement is on a separate record.
def benefits(s,files):
    late=[x for x in s if any(files[x]>0 and files[x]>files[y] for y in s-{x})]
    gross={x:(pair if len(s)>1 else single) for x in s}
    if late:
        early,=s-set(late)
        gross={early:single,late[0]:cap-single}
    assert sum(gross.values())<=cap
    return late,gross,max(0,gross.get('B',0)-864)
for s in states:
    late,gross,extra=benefits(s,{'A':0,'B':0})
    assert not late
    print('roster',name(s),'gross',sum(gross.values()),'A paid',gross.get('A',0),'B incl retirement',864+extra)
assert benefits(parents,{'A':0,'B':1})[:2]==(['B'],{'A':891,'B':729})
assert benefits(parents,{'A':1,'B':0})[:2]==(['A'],{'B':891,'A':729})
assert not benefits(parents,{'A':1,'B':1})[0]
print('first-month guards; cap',cap,'; late allocation 891/729 both orders OK')

# One claimant at a time. Without a restart this tests a different rule:
# give each a provisional place alongside previous approvals; then freeze.
def sequential(order,ar):
    awards=set()
    for x in order:
        r={'A':ar,'B':864}[x]
        if r is None or r < (pair if awards else single): awards.add(x)
    return name(awards)
for ar,expected in [(None,['A','AB']),(864,['A','B'])]:
    results=[sequential(o,ar) for o in ('AB','BA')]
    assert results==expected
    print('freeze AB vs BA, A retirement',ar,results)
    assert all(x not in fixed(864,'actual',ar) for x in results)
assert set(fixed(864,'include',864))=={'A','B'}
assert not set(fixed(864,'include',864)) & {'-','AB'}
# Exhaust independent classifications of the one disputed test.
for outside in [False,True]:
    ok=[name(s) for s in states if 'A' in s and
        (('B' in s)==(864<pair if 'B' in s else outside))]
    print('outsider passes:',outside,'solutions:',ok)
    assert ok==([] if outside else ['A'])
# Worker initially eligible through death in 2026, before December.
assert 1200<=1286 and 1200*F('0.9')==1080
# Alternate scheduled result without prior entitlement priority.
assert single-pair==81 and single-864==27
print('first-band PIA 1080; A difference 81; marginal solo increment 27')

# Section 402(j)(1),(3): only prior months can be waived here.
# zero_cert means zero CAUSED by protection of an earlier certification.
def waived(month, application, elected, zero_cert):
    return month < application and (elected or zero_cert)
assert all(not waived(0,0,e,z) for e in [False,True] for z in [False,True])
assert waived(0,1,False,True) and waived(0,1,True,False)
assert not waived(0,1,False,False)
# Counterfactual: count positive parent payments instead of entitlements.
# A certainly receives one; enumerate both possible statuses for B and
# both possible count classes. Use that class for both test and amount.
rows=[]
for b in (False,True):
    for two in (False,True):
        rate=pair if two else single
        increment=max(rate-864,0) if b else 0
        if b==(864<rate) and two==(increment>0): rows.append((b,two))
assert not rows
print('same-month retroactive waiver unavailable; positive-payment count:', rows)
