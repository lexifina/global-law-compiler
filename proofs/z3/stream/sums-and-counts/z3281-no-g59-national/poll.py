# proof-id: pf-9278ba52e7aa
"""Norway, constitution article 59 and election act section 11-7: 19 seats that only registered parties may have.
Text: 59 "I hvert valgdistrikt skal én representant tildeles utjevningsmandat"; "Utjevningsmandatene fordeles mellom de registrerte politiske partiene som har
stilt liste i alle valgdistriktene og har fått minst fire prosent av de godkjente stemmene i hele riket". Lists may also come from groups that are not registered.
Encoded: any number of parties; a party may take one of the 19 seats only if registered, listed in every district and at 4% or more.
Example: one unregistered group is the only one with approved lists, in all 19 districts.
Assumed: such an election is lawful (the act sets no minimum number of lists). It is an extreme case, not a likely one.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

Party = DeclareSort('Party'); u = Const('u', Party)
registered, everywhere = (Function(n, Party, BoolSort()) for n in ('registered', 'everywhere')); share = Function('share', Party, RealSort())
gets = Function('gets', IntSort(), Party); d = Int('district')
fits = lambda v: And(registered(v), everywhere(v), share(v) >= 4)
given = ForAll([d], Implies(And(d >= 1, d <= 19), fits(gets(d))))       # every district's seat goes to a party that fits
anyone = Exists([u], fits(u))
check('the 19 seats can be given', 'sat', given)
check('for all parties and results: nobody fits, so no district can be served', 'unsat', given, Not(anyone))
check('and whenever somebody fits, the seats are not barred', 'sat', anyone, given)
lone = Const('lone', Party); only = [everywhere(lone), share(lone) == 100, ForAll([u], Implies(u != lone, share(u) == 0))]
check('the example is possible', 'sat', only, Not(registered(lone)))
check('one unregistered group with all votes: no seat of the 19 can be given', 'unsat', only, Not(registered(lone)), d >= 1, d <= 19, fits(gets(d)))
control('the same group registered: all 19 can', 'sat', only, registered(lone), given)
control('the word "registered" struck out: all 19 can', 'sat', only, Not(registered(lone)), ForAll([d], Implies(And(d >= 1, d <= 19), And(everywhere(gets(d)), share(gets(d)) >= 4))))
control('a second, registered party with 4% everywhere: it can take them', 'sat', everywhere(lone), Not(registered(lone)), share(lone) == 96, registered(u), everywhere(u), share(u) == 4, u != lone, given)
T, D = Ints('T D')
always('those 19 of the 169 seats are what is missing: 150 are given in the districts', T - D == 150, T == 169, D == 19)
done()
