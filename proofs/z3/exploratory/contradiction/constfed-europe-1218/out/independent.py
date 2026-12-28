# proof-id: pf-26adae302d3c
"""Five constitutional clauses of Belgium, Germany, Austria and Switzerland against the rule a court applied: where exactly do the two answers part?
Text (constitutions in the held texts): Belgium article 159 "ne ... appliqueront ... qu'autant qu'ils seront conformes aux lois"; Germany articles 5(2) and
19(3); Switzerland article 121(3)-(5); Austria article 141(1) "auf das Verfahrensergebnis von Einfluss war". Courts: Belgian Constitutional
Court 18/2012; BVerfG 1 BvR 2150/08 and 1 BvR 1916/09; Federal Supreme Court 6B_209/2018; Austrian Constitutional Court W I 6/2016.
Encoded: for each clause the answer of its words alone and the answer of the court's rule, over the facts that either one uses.
Assumed: the words are read as a complete answer. Each court gave reasons for reading them otherwise; a difference here is not a finding of error.
The vote figures are those of W I 6/2016, paragraphs 509 and 510.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

def part(name, words, court, where, near):
    """The two answers differ exactly in the case `where`; `near` is that case with one fact changed."""
    check(f'{name}: the answers can differ', 'sat', words != court)
    always(f'{name}: they differ exactly in one kind of case', (words != court) == where)
    control(f'{name}: with one fact changed they agree', 'unsat', near, words != court)

lawful, kept, criminal = Bools('lawful effects_kept criminal_charge')
part('Belgium, an annulled decree whose effects are kept', Not(lawful), And(Not(lawful), Or(Not(kept), criminal)), And(Not(lawful), kept, Not(criminal)), And(Not(lawful), kept, criminal))
general, youth, honour, history, safeguards = Bools('general_law youth honour nazi_glorification other_safeguards')
part('Germany, a law on opinions that is not general', And(Or(general, youth, honour), safeguards), And(Or(general, youth, honour, history), safeguards),
     And(Not(Or(general, youth, honour)), history, safeguards), And(history, safeguards, honour))
foreign, robbery, hardship, public = Bools('foreign listed_conviction severe_hardship public_interest_prevails')
part('Switzerland, expulsion after a listed conviction', And(foreign, robbery), And(foreign, robbery, Or(Not(hardship), public)), And(foreign, robbery, hardship, Not(public)), And(foreign, robbery, hardship, public))
domestic, suitable, eu, link = Bools('domestic suitable_right eu_seat link_to_germany')
part('Germany, rights of a company from another EU state', And(domestic, suitable), And(suitable, Or(domestic, And(eu, link))), And(Not(domestic), suitable, eu, link), And(Not(domestic), suitable, eu, Not(link)))
breach, changed, possible = Bools('breach changed_result could_change_result')
coherent = Implies(changed, possible)
check('Austria: the answers can differ', 'sat', coherent, And(breach, changed) != And(breach, possible))
always('Austria: they differ exactly when the breach could have changed the result and did not', (And(breach, changed) != And(breach, possible)) == And(breach, possible, Not(changed)), coherent)
control('Austria: a breach that did change it', 'unsat', coherent, breach, changed, And(breach, changed) != And(breach, possible))

# Switzerland once more: no order satisfies both at that point
order = Bool('expel')
check('Switzerland: an order fits both rules', 'unsat', foreign, robbery, hardship, Not(public), order == And(foreign, robbery), order == And(foreign, robbery, Or(Not(hardship), public)))
# Austria: how many votes had to move
ROWS = [(5208,8341,265),(4201,3193,204),(1305,2138,55),(1955,2258,119),(2217,2637,103),(3757,6119,266),(686,890,51),(1457,1375,89),(2312,3626,247),(7596,7903,402),(3785,2831,178)]
loser, winner, void, moved, lead = Ints('loser winner void moved lead')
table = [loser == Sum([r[0] for r in ROWS]), winner == Sum([r[1] for r in ROWS]), void == Sum([r[2] for r in ROWS]), lead == 2251517 - 2220654]
always('the eleven districts give 34,479, 41,311 and 1,979 votes, 77,769 together', And(loser == 34479, winner == 41311, void == 1979, loser + winner + void == 77769), table)
always('moving votes of the winner reverses the result exactly from 15,432 on', (lead - 2 * moved < 0) == (moved >= 15432), table, moved >= 0)
check('that many were in the exposed pool', 'sat', table, moved == 15432, moved <= winner)
control('one vote fewer leaves it', 'unsat', table, moved == 15431, lead - 2 * moved < 0)
done()
