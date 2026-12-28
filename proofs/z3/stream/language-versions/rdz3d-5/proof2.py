# proof-id: pf-7068575aaa51
"""Tanzania, Political Parties Act (Cap. 258), sections 6B and 10A: the listed conditions are met only by an undischarged bankrupt.
Text: "A person shall qualify to apply for registration of a political party if- (a) ... citizen of the United Republic by birth and both parents ...; (b) ... of sound
mind; (c) that person is undischarged bankrupt having been declared by the court ...; (d) ... eighteen years; (e) ... read and write in Kiswahili or English;
and (f) ... within five years ... has not been convicted".
Section 10A: "qualified to contest for election or nomination as a leader ... if that person is- (a) a citizen ... twenty one years and ... can read and write ...; (b) a
member ...; (c) ... has not been convicted ...; (d) ... of sound mind; (e) undischarged bankrupt ...; and (f) disqualified from holding public office".
Encoded: each item as printed, joined by "and"; an undischarged bankrupt has been declared bankrupt and not discharged.
Assumed: no claim about who is in fact refused, nor that turning the item round is the only possible correction.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done
from lists import turned_item, every, without, turned

age = Real('age')
by_birth, parents, citizen, sound, literate, convicted, member, barred, declared, discharged = Bools('by_birth parents citizen sound literate convicted member barred declared discharged')
undischarged = And(declared, Not(discharged)); D = [age >= 0, Implies(discharged, declared), Implies(by_birth, citizen)]
plain = [by_birth, parents, sound, literate, Not(convicted), Not(declared)]
s6b = dict(a=And(by_birth, parents), b=sound, c=undischarged, d=age >= 18, e=literate, f=Not(convicted))
printed, meant = turned_item(s6b, 'c', D, plain + [age == 18])
check('6B: someone never declared bankrupt meets the list', 'unsat', D, printed, Not(declared))
check('6B: a discharged bankrupt meets the list', 'unsat', D, printed, discharged)
s10a = dict(a=And(citizen, age >= 21, literate), b=member, c=Not(convicted), d=sound, e=undischarged, f=barred)
printed, meant = turned_item(s10a, 'ef', D, plain + [age == 21, member, Not(barred)])
control('10A: "not" added to (e) only, the list still needs a person barred from office', 'unsat', D, every(turned(s10a, 'e')), Not(barred))
control('10A: "not" added to both, it does not', 'sat', D, every(turned(s10a, 'e', 'f')), Not(barred))
always('6B: the list says exactly "the other five conditions, and an undischarged bankrupt"', every(s6b) == And(every(without(s6b, 'c')), declared, Not(discharged)), D)
always('10A: the list says exactly "the other four conditions, undischarged and barred"', every(s10a) == And(every(without(s10a, 'e', 'f')), declared, Not(discharged), barred), D)
done()
