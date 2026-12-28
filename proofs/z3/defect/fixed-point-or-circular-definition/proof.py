# proof-id: pf-a7f9122ff055
"""France, education code articles D341-7 and D341-16: who decides when a pupil changes track and school at once?
Text: D341-7 a change of track with a move to another school "est prononcé dans les conditions fixées à l'article D. 341-16"; D341-16 the pupil follows another
track "en vertu d'un changement prononcé dans les conditions définies au deuxième alinéa de l'article D. 341-7".
Encoded: a and b = the office that decides on the change of track under each article (0 receiving head, 1 present head, 2 regional official); a reference
gives the office of the other article. Assumed: "dans les conditions" also covers who decides. If it covers the procedure only, or if the receiving head
who "autorise" the move decides on both, there is no circle: see the controls. D341-7 now has one paragraph only, so the "second" one no longer exists.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from z3 import *
from claim import always, check, control, done

a, b, a2, b2, own = Ints('a b a2 b2 own'); office = lambda x: And(x >= 0, x <= 2); k = Int('k')
loop = lambda a, b: And(office(a), office(b), a == b, b == a)
for i, name in enumerate(('the receiving head', 'the present head', 'the regional official')): check(f'the two articles are satisfied with {name}', 'sat', loop(a, b), a == i)
check('so they do not name one office', 'sat', loop(a, b), loop(a2, b2), a != a2)
always('for every office k the pair allows k and nothing in it excludes k', Exists([a, b], And(loop(a, b), a == k)), office(k))
r7, r16 = Ints('r7 r16')
check('there is no order in which one article is settled before the other', 'unsat', r7 > r16, r16 > r7)
school, track = Bools('school_change track_change'); joint = And(school, track)
always('an order exists exactly when only one of the two changes', Exists([r7, r16], And(Implies(joint, r7 > r16), Implies(joint, r16 > r7))) == Not(joint))
control('article 16 naming an office itself: one answer', 'unsat', a == b, b == own, a2 == b2, b2 == own, office(own), a != a2)
control('article 7 naming an office itself: one answer', 'unsat', a == own, b == a, a2 == own, b2 == a2, office(own), b != b2)
control('and then an order exists', 'sat', r7 > r16, r16 == 0)
done()
