# proof-id: pf-e63c8a80e1ac
# Independently assign institutional permissions as sets; no proof-file inputs.
from itertools import product

def test(label, claim):
    print('PASS' if claim else 'FAIL', label)
    if not claim: raise SystemExit(1)

# One event = (object, forum, ground, time); full Cartesian bar vs observed rulings.
objects = {'shield','appointment','tribunal','listed insertion','ordinary executive action'}
events = set(product(objects, ['SC','HC'], ['structure','procedure'], ['before','after']))
observed = {('appointment','SC','structure','after'),('tribunal','SC','structure','after')}
blocked = {e for e in events if e[0] != 'ordinary executive action'}
test('both adjudications forbidden by printed shield', observed <= blocked)
test('no shared yes/no assignment', not any(observed <= allowed and not blocked & allowed
    for allowed in (set(combo) for combo in [[],list(observed)[:1],list(observed)[1:],observed])))
remainingBars = blocked - {e for e in events if e[0] in objects - {"ordinary executive action"}}
test("disable shield: both possible", observed.isdisjoint(remainingBars))
forums = {'SC136','HC226','HC227','SC32'}
remaining = forums - {'HC226','HC227','SC32'}
test('special leave does not retain local review', remaining == {'SC136'} and 'HC226' not in remaining)
test('preserve core jurisdiction', {'HC226','HC227'} <= (remaining | {'HC226','HC227','SC32'}))
files = [set(),{'commission'},{'panel'},{'panel','commission'}]
test('recommendation disagreements', [i for i,x in enumerate(files) if
     ('commission' in x) != ('panel' in x)] == [1,2])
# domain: newly challenged listed rights violations or already upheld listed violations
from datetime import date
dates = [date(1973,4,23),date(1973,4,24),date(2001,1,1)]
entries = set(product(dates,['core','ordinary'],['upheld','fresh']))
removed = {e for e in entries if e[0] >= dates[1]} - {e for e in entries if 'ordinary' in e or 'upheld' in e}
test('exact lost entries among twelve', removed == {(d,'core','fresh') for d in dates[1:]})
# Argentina. Of all 16 files only three lack a complete pair after both triggers.
bench=set(product(['waiting','elapsed'],[74,75],['none','new'],['no','yes']))
expired={x for x in bench if x[:2]==('elapsed',75)}
renewed={x for x in bench if x[2:]==('new','yes')}
test('three files split by competence',expired-renewed=={
 ('elapsed',75,'none','yes'),('elapsed',75,'none','no'),('elapsed',75,'new','no')})
# Ontario: start with all due, subtract released files. 3 legal states,
# 4 suspension states and 2 choices each of class and personal remedy.
ca=set(product(['in','out'],['breach','saved','override'],
    ['pending','denied','expired','unsupported'],['released','bound']))
bound={f for f in ca if f[-1]=='bound'}
struck={f for f in ca if f[:2]==('in','breach')}
now=bound-struck
later=bound-{f for f in struck if f[2]!='pending'}
test('Ontario precise additional obligation',later-now=={('in','breach','pending','bound')})
test('Ontario domain and containment',len(ca)==48 and len(now)==20 and now<later)
# Sets of possible statutory mandates supporting the delayed rule.
grants=set(product([0,1],repeat=5)) # appoint, tenure, connection, prohibition, transition
eligible={g for g in grants if g[3:]==(0,1)}
strict={g for g in eligible if g[1]}
defer=eligible-{g for g in eligible if not g[1] and 0 in (g[0],g[2])}
test('sole added mandate',defer-strict=={(1,0,1,0,1)} and strict<defer)
allForums=forums|{'industrial','ordinary'}
saved={'industrial','SC136','SC32'}
test('statute versus constitutional minimum', saved-remaining=={'industrial','SC32'} and
     (allForums-saved)=={'HC226','HC227','ordinary'})
test('statute after partial invalidity',allForums-(saved|{'HC226','HC227'})=={'ordinary'})
