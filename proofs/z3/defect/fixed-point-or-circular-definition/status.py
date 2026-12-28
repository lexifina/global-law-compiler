# proof-id: pf-3d33d4a84db2
"""Italy, law 91/1992 article 3-bis, and Kiribati, constitution section 25: two nationality rules that each wait for the other.
Text: Italy: "e' considerato non avere mai acquistato la cittadinanza italiana chi e' nato all'estero ... ed e' in possesso di altra cittadinanza, salvo" the
cases a) to d). Kiribati: a person born there becomes a citizen "unless on that date, not being a person of I-Kiribati descent or a person whose
father is a citizen of Kiribati, he becomes a citizen of some other country", with two provisos (envoy's child, occupying power).
Encoded: it, ki = citizen of Italy, of Kiribati, for a child born in Kiribati with an Italian parent; third = some other nationality.
Assumed: both rules look at the moment of birth and each takes the other state's answer as it is; no other ground of Italian citizenship at birth.
The laws of both states were read in the held texts; how a court or registrar would break the tie is not in them.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from z3 import *
from claim import always, check, control, done

F = parent, excepted, descent, father, envoy, occupied, third = Bools('parent excepted descent father envoy occupied third'); it, ki, it2, ki2 = Bools('it ki it2 ki2')
italy = lambda ki, bar=True: And(parent, Not(And(Or(ki, third), Not(excepted)))) if bar else parent
kiribati = lambda it: Not(Or(envoy, occupied, And(Not(descent), Not(father), Or(it, third))))
rules = lambda it, ki: And(it == italy(ki), ki == kiribati(it))
two = Exists([it, ki, it2, ki2], And(rules(it, ki), rules(it2, ki2), Or(it != it2, ki != ki2)))
open_ = And(parent, Not(Or(excepted, descent, father, envoy, occupied, third)))
always('two answers exactly for a child with an Italian parent, no exception, no local descent or father, no proviso and no third nationality', two == open_)
always('then the child is Italian or a citizen of Kiribati: either answer fits both laws, both or neither do not', And(rules(it, ki) == (it != ki)), open_)
always('no child is left without an answer', Exists([it, ki], rules(it, ki)))
always('outside those cases the answer is one', Implies(And(rules(it, ki), rules(it2, ki2)), And(it == it2, ki == ki2)), Not(open_))
control('a third nationality closes it: neither', 'unsat', parent, third, Not(excepted), Not(descent), Not(father), rules(it, ki), Or(it, ki))
control('case c) or d) of article 3-bis closes it: Italian, not Kiribati', 'unsat', And(parent, excepted, Not(Or(descent, father, envoy, occupied, third))), rules(it, ki), Not(And(it, Not(ki))))
control('local descent closes it: Kiribati, not Italian', 'unsat', And(parent, descent, Not(Or(excepted, envoy, occupied, third))), rules(it, ki), Not(And(ki, Not(it))))
control('without article 3-bis: one answer', 'unsat', it == italy(ki, False), ki == kiribati(it), it2 == italy(ki2, False), ki2 == kiribati(it2), Or(it != it2, ki != ki2))
done()
