# proof-id: pf-766f1ebceb57
"""Two boards renewed by fractions that do not exist.
1. Philippines, republic act 3849, sections 1 and 4: 27 + 12 + 4 appointed members, of whom "one-third ... shall serve for one year, one-third for two years and
one-third for three years".
2. Colombia, law 152 of 1994, article 10: terms of eight years, half renewed every four; with an odd number the renewed part is "el que resulte de aproximar
el cociente al número entero siguiente" (rounded up), so two renewals ask for more seats than there are.
Encoded: n members, any number; whole people.
Assumed: 1: "the members appointed under this Act" are the 43 and not the two ex officio members. 2: nobody leaves early and n stays the same; the
paragraph of article 10 settles only the first renewal.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

n, a, b, c = Ints('n first second third'); parts = [a >= 0, b >= 0, c >= 0, a + b + c == n]
always('three equal parts of n people exist exactly when n is a multiple of three', Exists([a, b, c], And(a + b + c == n, 3 * a == n, 3 * b == n, 3 * c == n)) == (n % 3 == 0), n >= 0)
check('Philippines: 43 members have no thirds', 'unsat', parts, n == 27 + 12 + 4, 3 * a == n, 3 * b == n, 3 * c == n)
control('42 members have', 'sat', parts, n == 42, 3 * a == n, 3 * b == n, 3 * c == n)
control('43 members as 14, 14 and 15', 'sat', parts, n == 43, a == 14, b == 14, c == 15)
up = (n + 1) / 2                                                # half of n, rounded up
always('Colombia: two renewals within eight years ask for more than n seats exactly when n is odd', (2 * up > n) == (n % 2 == 1), n >= 1)
check('Colombia: so an odd council cannot renew twice without ending a term early', 'unsat', n >= 1, n % 2 == 1, a == up, b == up, a + b <= n)
control('an even council can', 'sat', n == 34, a == up, b == up, a + b <= n)
control('an odd council can if the second renewal is rounded down', 'sat', n == 33, a == up, b == n / 2, a + b <= n)
done()
