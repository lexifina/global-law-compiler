# proof-id: pf-e1316fa5abd8
"""Romania, emergency ordinance 57/2019 (administrative code), articles 116 and 118: the council is neither formed nor called again.
Text: 116(6) a second sitting is called if the number sworn "este mai mic decât primul număr natural strict mai mare decât jumătate";
118(1) the council is formed if it "este mai mare decât primul număr natural strict mai mare decât jumătate" of the members.
116(1) calls the first sitting only if more than t mandates are validated, so with o = t somebody stayed away. 118(4): the prefect then records that the council
is not formed; article 120 has only seats declared vacant filled.
Encoded: n seats (article 112), t = the first whole number above n/2, o = the number sworn at the first sitting.
Assumed: every mandate is valid and nobody refuses the oath, so no seat is vacant and article 120 has nothing to fill;
116(8) and (10) need a first sitting of the council itself, and 116(9) a second ceremony: neither takes place.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

n, o, t = Ints('members sworn t'); first = [n >= 1, t > n - t, 2 * (t - 1) <= n, o >= 0, o <= n]
always('t is the first whole number above half', And(2 * t > n, 2 * (t - 1) <= n, t == n / 2 + 1), first)
recall, formed = o < t, o > t
always('for every council, exactly one count is left out: o = t', And(Not(recall), Not(formed)) == (o == t), first)
always('and that count can occur in every council', And(t >= 1, t <= n), first)
always('it can occur when more than t mandates are validated, as 116(1) asks: at least one person stayed away', And(o < n, t + 1 <= n), first, n >= 3, o == t)
always('no count triggers both rules', Not(And(recall, formed)), first)
check('nine members: five sworn', 'sat', first, n == 9, o == 5, Not(recall), Not(formed))
check('nine members: no other number', 'unsat', first, n == 9, o != 5, Not(recall), Not(formed))
control('four sworn: a second sitting', 'sat', first, n == 9, o == 4, recall)
control('six sworn: formed', 'sat', first, n == 9, o == 6, formed)
control('118(1) read as "more than half": nothing is left out', 'unsat', first, Not(recall), Not(2 * o > n))
control('118(1) read as "at least": nothing is left out', 'unsat', first, Not(recall), Not(o >= t))
done()
