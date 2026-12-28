# proof-id: pf-9ff562abca6e
"""Comoros, labour code (law 12-12/AU of 2012), article 233: a judgment is final and open to appeal at once.
Text: "rendus en premier et dernier ressort, sauf du chef de la compétence, lorsque le chiffre de la demande n'excède pas
150. 000 francs. Au-dessus de 60.000 francs, les jugements sont susceptibles d'appel".
Encoded: x is the amount claimed; a judgment on the merits; "final" means not open to appeal (article 234: "sans qu'il y ait lieu à appel").
Article 234: where a counterclaim or a set-off exceeds the limit of the last resort, the whole judgment is open to appeal.
Assumed: no such counterclaim or set-off; neither sentence is an exception to the other; the text has no "toutefois", and each amount reaches outside the other's range.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

x, top, floor = Ints('x top floor'); appeal, merits = Bools('appeal merits')
final = lambda t: Implies(And(merits, x <= t), Not(appeal))
opened = lambda f: Implies(And(merits, x > f), appeal)
clash = lambda t, f: And(*[Not(substitute(And(final(t), opened(f)), (appeal, BoolVal(v)))) for v in (True, False)])

always('for any two amounts, no answer fits both sentences exactly when floor < x <= top', clash(top, floor) == And(floor < x, x <= top), merits)
always('so the two sentences can live together for all claims only if top <= floor', Implies(ForAll([x], Not(And(floor < x, x <= top))), top <= floor), top >= 0)
T, F = 150000, 60000
check('60,000 to 150,000 francs: no judgment on the merits can satisfy both', 'unsat', merits, x > F, x <= T, final(T), opened(F))
always('and only there', clash(T, F) == And(x > F, x <= T), merits)
check('a claim of 100,000 francs is such a case', 'sat', merits, x == 100000, clash(T, F))
control('first sentence alone', 'sat', merits, x == 100000, final(T))
control('second sentence alone', 'sat', merits, x == 100000, opened(F))
control('both sentences with one amount, 150,000', 'unsat', merits, clash(T, T))
control('a judgment on jurisdiction is outside the clash', 'sat', Not(merits), x == 100000, final(T), opened(F))
done()
