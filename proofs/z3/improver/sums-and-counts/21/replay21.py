# proof-id: pf-daf4024b7d82
"""Norway, constitution article 59 and election act sections 11-7 and 11-8: exactly when the 19 levelling seats can be given (extends z3281).
Text: the seats go "mellom de registrerte politiske partiene som har stilt liste i alle valgdistriktene og har fått minst fire prosent"; 11-7(5): a party with more
district seats than its share is set aside with its votes and seats, and the count is done again.
Encoded: any number of parties, each registered or not, with lists everywhere or not, and its votes. 169 seats, 150 of them given in the districts.
Assumed: a party that qualifies has a list in every district, so a seat can be placed in each.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

Party = DeclareSort('Party'); u, v = Consts('u v', Party); registered, everywhere, kept = (Function(n, Party, BoolSort()) for n in ('registered', 'everywhere', 'kept'))
votes = Function('votes', Party, IntSort()); T = Int('T'); gate = lambda u: And(registered(u), everywhere(u), 25 * votes(u) >= T)
winner = Function('winner', IntSort(), Party); d = Int('d'); given = ForAll([d], Implies(And(d >= 1, d <= 19), gate(winner(d))))
check('nobody qualifies: not one seat can be given', 'unsat', ForAll([u], Not(gate(u))), given)
check('somebody qualifies: giving that party all 19 fits the rule on who may have them', 'unsat', gate(v), ForAll([d], winner(d) == v), Not(given))
# 11-7(5): after the last recount every party still in the count has a share of at least its district seats. Sums over parties.
share, inside, aside, others = Ints('share_of_kept seats_of_kept seats_of_those_set_aside seats_of_the_rest')
count = [inside >= 0, aside >= 0, others >= 0, inside + aside + others == 150, share == 169 - aside - others]
always('for any number of parties: those kept in the count always get exactly 19 more than their district seats', share - inside == 19, count)
check('and someone is always kept: the parties set aside cannot all have more seats than their shares', 'unsat', count, inside == 0, aside > 169 - others)
def poll(*parties, blank=0):
    total = sum(p[2] for p in parties) + blank
    return any(r and all_ and 25 * n >= total for r, all_, n in parties)
from claim import equal
equal('exactly 4% (400 of 10,000) is enough', poll((False, True, 9600), (True, True, 400)), True)
equal('one vote less is not', poll((False, True, 9601), (True, True, 399)), False)
equal('all votes but lists in 18 districts is not', poll((True, False, 10000)), False)
equal('ten blank votes counted in, 400 of 10,010 is not', poll((False, True, 9600), (True, True, 400), blank=10), False)
control('the rule without "registered": an unregistered group could have them', 'sat', Not(registered(v)), everywhere(v), 25 * votes(v) >= T, ForAll([d], winner(d) == v),
        ForAll([d], And(everywhere(winner(d)), 25 * votes(winner(d)) >= T)))
control('without the recount of 11-7(5) the extra seats need not be 19', 'sat', inside >= 0, aside >= 0, inside + aside == 150, share == 169, share - inside != 19)
done()
