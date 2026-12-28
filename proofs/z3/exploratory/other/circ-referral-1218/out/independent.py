# proof-id: pf-23c9ac2442da
"""France, education code articles D341-7 and D341-16: who decides on a change of track when the pupil also changes school? The same as
../../../../defect/fixed-point-or-circular-definition/proof.py, for joint and alternative decisions too.
Text: D341-7 a change of track with a move to another school "est prononcé dans les conditions fixées à l'article D. 341-16"; D341-16 the pupil follows another
track "en vertu d'un changement prononcé dans les conditions définies au deuxième alinéa de l'article D. 341-7".
Encoded: signs, back = whether a decision by a given group (receiving head, present head, both) is good under each article; a reference passes it on.
D341-7 is held as one paragraph, so its "second" one has to be taken as the rule on moves; if it meant the rule for one school only, there would be no circle.
Assumed: "dans les conditions" also covers who decides. If it covers the procedure only, D341-16 names the receiving head and there is no circle.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

signs = Function('signs', BoolSort(), BoolSort(), BoolSort()); back = Function('back', BoolSort(), BoolSort(), BoolSort())
refer = [signs(a, b) == back(a, b) for a in (False, True) for b in (False, True)]; sane = [Not(signs(False, False)), signs(True, True), Implies(signs(True, False), signs(True, True)), Implies(signs(False, True), signs(True, True))]
for name, one, two in [('the receiving head alone', True, False), ('the present head alone', False, True), ('either of them', True, True), ('only both together', False, False)]:
    check(f'fits: {name}', 'sat', refer, sane, signs(True, False) == one, signs(False, True) == two)
always('any sane table for one article is one for both: four answers and no more', Or(*[And(signs(True, False) == a, signs(False, True) == b) for a in (False, True) for b in (False, True)]), refer, sane)
control('if D341-16 names the receiving head for both questions, one answer', 'unsat', refer, sane, back(True, False), Not(back(False, True)), Not(And(signs(True, False), Not(signs(False, True)))))
done()
