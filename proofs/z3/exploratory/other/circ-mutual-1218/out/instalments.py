# proof-id: pf-d577fc76b050
"""Australia, Social Security (Administration) Act 1999 sections 43 and 54: do the smallest instalment and rounding decide between the two partners?
Text: section 43(5AA), (5AB) lift a small daily amount to a minimum, "but more than a nil amount"; section 54(4) lifts an instalment under $1.00 to $1.00.
Encoded: base from basic, supplement and energy parts; the daily rate over 364 days; the minimum; 14 equal days and rounding to the cent.
Assumed: as in proof.py; an instalment exists only where a payment is payable. Neither rule makes a nil rate positive, so both answers stay.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
import re
import z3 as z
from z3 import *
import claim
from claim import always, control, done, equal

CONTROL = re.compile(r'''contrary card|unconditional rounding|named recipient''')
def ask(label, want, *facts): return claim.check(label, str(want), *facts, control=bool(CONTROL.search(label)))
B,F,H,Y,M = Reals('B F H Y M')
ps, basic, energy, minimum = Reals('supplement basic energy minimum')
# Annual components and the minimum instalment rule; no quarterly elections.
base=[F>0,H>=0,minimum>=0,ps>=minimum,basic>=0,energy>=0,B>ps+energy,
      M==minimum+energy,Y==H+2*B+F]
rec=[Bool('receives_'+i) for i in 'AB']
inc=[Bool('raised_'+i) for i in 'AB']
card=[Bool('card_'+i) for i in 'AB']
rate=Reals('dailyA dailyB'); paid=Reals('portionA portionB')
constraints=[]
for i in range(2):
    other=1-i
    half=And(rec[other],inc[other])
    maxrate=B+If(half,F/2,F)
    net=maxrate-(Y-H)/2
    constraints += [364*rate[i]==If(net<maxrate,net,maxrate),
        rec[i]==(rate[i]!=0), # s 44; s 41; first day, no other bar
        inc[i]==(364*rate[i]>B-(Y-H)/2),
        card[i]==rec[i],
        paid[i]==If(And(ps>basic,rate[i]>0,rate[i]<M/364),M/364,rate[i])]
def test(label,extra,want=unsat): ask(label, want, *(base+constraints+extra))
for i in range(2):
    for floor in [False,True]:
        test('sole recipient '+str(i)+' floor binds '+str(floor),
             [rec[i],Not(rec[1-i]),(paid[i]>rate[i])==floor],sat)
test('negative rate or floor changes recipient or card',
     [Or(*[Or(rate[i]<0,(paid[i]>0)!=card[i],rec[i]!=(paid[i]>0)) for i in range(2)])])
test('not exactly one personal card',[card[0]==card[1]])
test('daily total outside instalment rule',
     [364*(paid[0]+paid[1])!=If(And(ps>basic,F/2<M),M,F/2)])
# More demanding rival: even after earmarking protected components.
test('no residual when protected amount below half cap',
     [M<F/2,Or(*[And(rec[i],364*rate[i]<=M) for i in range(2)])])
# Would an express selection rule like SSA 965 or NZ s 72 resolve the fork?
selected=Bool('selectedA')
for choice in [True, False]:
    imposed=[selected==choice, rec[0]==selected,rec[1]==Not(selected)]
    test('named recipient A='+str(choice),imposed,sat)
    test('contrary card after naming A='+str(choice),imposed+[card[0]!=choice])
# Admin 43(3),54: common unsplit 14-day period with constant inputs.
def cents(daily):
    return If(14*daily<1,100,ToInt(1400*daily+RealVal('0.5')))
transfer=[If(rec[i],cents(paid[i]),0) for i in range(2)]
test('rounded transfer changes recipient',
     [Or(*[(transfer[i]>0)!=rec[i] for i in range(2)])])
test('two or zero rounded instalments',[(transfer[0]>0)==(transfer[1]>0)])
for i in range(2):
    test('rounded winner '+str(i),[transfer[i]>=100,transfer[1-i]==0],sat)
test('unconditional rounding pays a nonrecipient',
     [Or(*[And(Not(rec[i]),cents(paid[i])==100) for i in range(2)])],sat)
test('unconditional rounding compatible with statutory recipients',
     [And(*[(cents(paid[i])>0)==rec[i] for i in range(2)])])
done()
