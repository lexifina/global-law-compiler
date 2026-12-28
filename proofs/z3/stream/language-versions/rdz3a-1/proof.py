# proof-id: pf-ff569c1c8b7e
"""Kenya, Mining Act 2016, sections 11(1), 11(2) and 30(5): three lists whose joining word or sense is wrong.
Text: "(1) ... a person who— (a) is of sound mind; (b) has attained the age of eighteen years; (c) is an undischarged bankrupt; (d) has the required
technical capacity ...; and (e) is not otherwise disqualified"; "(2) ... a company which— (a) is registered and established in Kenya; (b) has not commenced
voluntary winding up ...; (c) is not subject to winding up by a court ...; or (d) is not in liquidation"; section 30(5) "shall not be qualified ... if that
person— (a) is an undischarged bankrupt; (b) suffers from physical or mental infirmity ...; and (c) has been convicted of an offence whose term of
imprisonment exceeds six months."
Encoded: each item as printed. The comparison lists are: 11(1) with (c) turned round, 11(2) joined by "and", 30(5) joined by "or".
Section 147(1)(e) lets a mineral right be suspended or revoked if the holder "is adjudged bankrupt". Assumed: an undischarged bankrupt has been adjudged bankrupt.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done
from lists import joined, turned_item, every, some, turned

age, months = Reals('age months')
sound, undischarged, adjudged, able, artisanal, barred = Bools('sound undischarged adjudged able artisanal barred_otherwise')
L1 = dict(a=sound, b=age >= 18, c=undischarged, d=Or(able, artisanal), e=Not(barred)); D1 = [age >= 0, Implies(undischarged, adjudged)]
turned_item(L1, 'c', D1, [sound, age == 18, Not(adjudged), able, Not(barred)])
check('11(1): everyone the printed list admits meets the ground of revocation in section 147(1)(e)', 'unsat', D1, every(L1), Not(adjudged))
control('11(1): with (c) turned round, that is no longer so', 'sat', D1, every(turned(L1, 'c')), Not(adjudged))

registered, voluntary, court, liquidation = Bools('registered voluntary court liquidation')
L2 = dict(a=registered, b=Not(voluntary), c=Not(court), d=Not(liquidation))
both, either = joined(L2)
always('11(2): the printed "or" refuses only a foreign company in both windings-up and in liquidation', Not(either) == And(Not(registered), voluntary, court, liquidation))
for name, link in (('no link', BoolVal(True)), ('winding up means liquidation', Implies(Or(voluntary, court), liquidation))):
    check(f'11(2), {name}: a company in court winding up is admitted', 'sat', link, court, liquidation, registered, either, Not(both))
    check(f'11(2), {name}: a sound foreign company is admitted', 'sat', link, Not(registered), Not(voluntary), Not(court), Not(liquidation), either, Not(both))

infirm, convicted = Bools('infirm convicted')
G = dict(a=undischarged, b=infirm, c=And(convicted, months > 6)); D3 = [months >= 0, Implies(Not(convicted), months == 0)]
joined(G, D3)
check('30(5) as printed: one ground missing, not excluded', 'unsat', D3, every(G), Not(And(*G.values())))
control('30(5): a sentence of exactly six months is no ground under either word', 'unsat', D3, months == 6, Not(undischarged), Not(infirm), some(G))
done()
