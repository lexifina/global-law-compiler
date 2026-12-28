# proof-id: pf-8c8ebc19b2b1
"""Finland, employees pensions act (395/2006), section 87(2): the event that should trigger a revision of the family pension never happens.
Text: 87(2) "tarkistetaan myös, kun perhe-eläkkeen perusteena olevaan työkyvyttömyyseläkkeeseen lisätään 84 §:n 3 momentin mukaisesti kertakorotus";
81(1) "työkyvyttömyyseläkkeeseen lisätään kertakorotus sen kalenterivuoden alusta, johon mennessä eläkkeen alkamisesta on kulunut viisi
kalenterivuotta"; 84 last paragraph "maksussa olevaan perhe-eläkkeeseen lisätään kertakorotus"; 58 the family pension is paid from the month after
the death; 113(1) a pension is paid to the end of the month in which the right ends.
Encoded: months as whole numbers without limit. s start of the disability pension, d death, e end of the family pension, t the increase, year Y.
Assumed: sections 81(1) and 84 are the only ones that add an increase (the held text was searched for "kertakorotus": sections 34, 92, 94 and 175
name it and add none).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

s, d, e, t, Y, source, target = Ints('s d e t Y source target'); actual = Bool('pension_was_paid')
S81, S84_3, S84a, S84b = 81, 843, 8461, 8462; DISABILITY, FAMILY = 0, 1
def law(paid_after_death=False, s84_to_disability=False, s84_3_adds=False):
    own = And(actual, s <= t, *([] if paid_after_death else [t <= d])); family = And(d + 1 <= t, t <= e)
    goes = DISABILITY if s84_to_disability else FAMILY
    return [e >= d + 1, Or(target == DISABILITY, target == FAMILY), Implies(actual, s <= d), Or(*[source == v for v in (S81, S84_3, S84a, S84b)]), t == 12 * Y,
            Implies(source == S81, And(target == DISABILITY, t >= 12 * (s / 12) + 60, own)), Implies(source == S84_3, BoolVal(s84_3_adds)),
            Implies(source == S84a, And(target == goes, actual, family)), Implies(source == S84b, And(target == goes, Not(actual), family))]
event = [target == DISABILITY, d + 1 <= t, t <= e]           # an increase to the disability pension while the family pension is paid
check('the event under section 84(3), as written', 'unsat', law(), event, source == S84_3)
check('the event from any source, the reference struck out', 'unsat', law(), event)
check('the event with the reference corrected to the last paragraph of section 84', 'unsat', law(), event, Or(source == S84a, source == S84b))
always('any increase to the disability pension is over before the family pension starts', t < d + 1, law(), target == DISABILITY)
for v, name in ((S81, 'section 81'), (S84a, 'section 84, pension was paid'), (S84b, 'section 84, pension was not paid')):
    check(f'an increase under {name} does happen', 'sat', law(), source == v)
control('own pension paid after the death: the event exists', 'sat', law(paid_after_death=True), event)
control('section 84 adding to the disability pension: the event exists', 'sat', law(s84_to_disability=True), event, Or(source == S84a, source == S84b))
control('section 84(3) adding an increase: the event exists', 'sat', law(s84_3_adds=True), event, source == S84_3)
done()
