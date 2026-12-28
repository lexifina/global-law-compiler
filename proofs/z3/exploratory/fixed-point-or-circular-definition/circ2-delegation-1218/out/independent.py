# proof-id: pf-1976c432b69e
"""Taiwan, Constitutional Court Procedure Act article 30 as amended in 2024: how many judges can strike down a statute, among them article 30 itself?
Text: 30(1) two thirds of the judges in office take part and more than half agree; 30(2) "不得低於十人" (at least ten take part) and "不得低於九人" (at least nine
agree to a declaration of unconstitutionality); 30(5), (6) a separate count where more than seven are recused
("超過七人以上", read as eight or more; the other reading, seven, is asked too).
Encoded: judges in office, recused, otherwise excluded, taking part and in favour, as whole numbers. Assumed: no more than 15 seats (Additional Articles,
article 5). Decided: judgment 114-Hsien-Pan-1 of 2025; the court left article 30(2) aside on constitutional grounds, which this count does not contain.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

S, R, E, P, Y = Ints('seated recused excluded taking_part in_favour'); N = S - R - E
counts = [S >= 0, S <= 15, R >= 0, E >= 0, N >= 0, P >= 0, P <= N, Y >= 0, Y <= P]
share = And(3 * P >= 2 * N, 2 * Y > N)                      # 30(1): two thirds take part, more than half agree
few = And(N >= 7, P == N, 4 * Y >= 3 * N)                   # 30(5), (6): more than seven recused, at least seven left, all take part, three quarters agree
strike = If(R > 7, few, And(share, P >= 10, Y >= 9))         # 30(2): ten take part, nine agree

always('a declaration is possible exactly with ten judges who can vote, or with 15 in office of whom eight are recused', Exists([P, Y], And(*counts, strike)) == Or(And(N >= 10, R <= 7), And(S == 15, R == 8, E == 0)), S >= 0, S <= 15, R >= 0, E >= 0, N >= 0)
check('with eight in office no vote strikes anything down', 'unsat', counts, S == 8, strike)
few7 = And(N >= 7, P == N, 4 * Y >= 3 * N)
check('nor if "超過七人以上" in 30(5) already means seven recused', 'unsat', counts, S == 8, If(R >= 7, few7, And(share, P >= 10, Y >= 9)))
check('nine in office do not help', 'unsat', counts, S == 9, strike)
check('ten who all take part, nine in favour, do', 'sat', counts, S == 10, R == 0, E == 0, P == 10, Y == 9, strike)
control('without 30(2) five of eight are enough', 'sat', counts, S == 8, R == 0, E == 0, share, P == 6, Y == 5)
control('with 30(2) kept and only the count of those in office lowered to five, still nothing', 'unsat', counts, S == 8, E == 3, strike)
done()
