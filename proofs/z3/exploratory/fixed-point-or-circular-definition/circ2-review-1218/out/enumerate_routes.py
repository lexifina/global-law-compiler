# proof-id: pf-25acc80f1abc
"""United States, 28 U.S.C. section 1631: two courts of appeals that each send the same appeal to the other (Christianson v. Colt, 486 U.S. 800).
Text: a court that "finds that there is a want of jurisdiction ... shall, if it is in the interest of justice, transfer such action or appeal to any other such
court ... in which the action or appeal could have been brought". Sections 1294, 1295(a)(1) give patent cases to the Federal Circuit, others to the region.
Encoded: view_F, view_R = the court each of the two thinks competent; keeps(c) = court c lets an earlier transfer stand. Assumed: two courts, one appeal, no
mandate from above. The full rules, with the exceptions the Court named, are in transfer.py.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

Court, (F, R) = EnumSort('Court', ['Federal', 'Regional']); view = Function('view', Court, Court); keeps = Function('keeps', Court, BoolSort()); c, d = Consts('c d', Court)
at = Function('holder', IntSort(), Court); k = Int('k')
moves = lambda c, first=BoolVal(False): And(view(c) != c, Or(first, Not(keeps(c))))
endless = ForAll([c], moves(c))
always('the appeal can move for ever exactly when each court thinks the other competent and neither lets the transfer stand', endless == And(view(F) == R, view(R) == F, Not(keeps(F)), Not(keeps(R))))
always('if both hold the same view, one of them keeps the appeal', Exists([c], view(c) == c), view(F) == view(R))
true = Const('competent_court', Court)
always('two opposite transfers are never both right', Not(And(true == R, true == F)))
control('if a court must respect the first transfer, one move is the last', 'unsat', view(F) == R, view(R) == F, keeps(R), moves(F, BoolVal(True)), moves(R))
control('with a mandate naming the court the views no longer matter', 'unsat', ForAll([c], view(c) == true), endless)
always('and at every step k the holder is the other court', And(at(k + 1) != at(k), Implies(at(k + 2) != at(k + 1), at(k + 2) == at(k))), at(k + 1) == view(at(k)), endless)
done()
