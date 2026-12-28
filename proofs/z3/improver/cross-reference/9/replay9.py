# proof-id: pf-fafdbbfcec61
"""Norfolk Island, Bankruptcy Act 2006, section 110(2): "Notwithstanding subsection (2)" names itself; what the slip changes.
Text: "(2) Notwithstanding subsection (2) the trustee must, if funds are available after allowing for the costs of administration, effect payment of child
support payments due by a bankrupt after the date of determination of bankruptcy." Subsection (1): with the creditors' consent the trustee may make an
allowance "(c) for the support of the bankrupt and his or her family".
Encoded: may the trustee be bound to pay (must) or not, for each case and each reading: subsection (1) excludes payments without consent or only adds a
power; child support falls under (1)(c) or not; where the two collide the special duty prevails or nothing settles it.
Assumed: the reference was meant for subsection (1); this is the only target that works (last check).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

consent, funds, family, exclusive, special = V = Bools('consent funds family exclusive special'); must = Bool('must'); ref = Int('ref')
def allowed(ref, answer):
    """The answer (bound to pay or not) is a possible one when the clause names subsection `ref` (0: no clause)."""
    barred = And(exclusive, family, Not(consent), ref != 1)
    return If(And(funds, barred), And(special, answer), answer == And(funds, Not(barred)))
yes, no = BoolVal(True), BoolVal(False)
def same(p, q): return And(allowed(p, yes) == allowed(q, yes), allowed(p, no) == allowed(q, no))
stuck = lambda r: And(Not(allowed(r, yes)), Not(allowed(r, no)))
failing = And(exclusive, family, funds, Not(consent), Not(special))
always('no reading gives two answers to one case, so the clause is not a circle', Not(And(allowed(ref, yes), allowed(ref, no))))
always('the printed clause does nothing: the same answers as without it, in every case and reading', same(IntVal(2), IntVal(0)))
always('printed and intended text differ exactly when payment needs consent, there is none, there are funds, and nothing settles the clash', Not(same(IntVal(2), IntVal(1))) == failing)
always('and there the printed text has no answer while the intended one binds the trustee', And(stuck(IntVal(2)), allowed(IntVal(1), yes)), failing)
always('only a reference to subsection (1) repairs it', ref == 1, ForAll(V, same(ref, IntVal(1))))
control('with consent the two texts agree', 'unsat', consent, Not(same(IntVal(2), IntVal(1))))
control('if the special duty prevails they agree', 'unsat', special, Not(same(IntVal(2), IntVal(1))))
control('if subsection (1) only adds a power they agree', 'unsat', Not(exclusive), Not(same(IntVal(2), IntVal(1))))
control('the intended text never leaves a case without an answer', 'unsat', stuck(IntVal(1)))
done()
