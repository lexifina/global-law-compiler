# proof-id: pf-9719c1e8561e
"""Pakistan, Allied Health Professionals Council Act 2022, section 23(1), headed "Disqualification for registration".
Text: "A person shall be qualified for registration in the register, if he: (a) has been convicted ...; or (b) has ... been found guilty of such conduct as is
considered derogatory to his profession". Section 21(1) registers a person with a recognised qualification who has passed the examination or holds a
recognised foreign licence "and who is not disqualified for registration under this Act"; section 22(1) removes one who has "become disqualified".
Encoded: as printed, section 23 disqualifies nobody; as its heading and sections 21 and 22 need it, either ground disqualifies.
Assumed: no other provision of the Act disqualifies anyone (the Act was read for one).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

degree, exam, licence, convicted, guilty = Bools('degree exam licence convicted guilty')
ground = Or(convicted, guilty); fit = And(degree, Or(exam, licence)); D = Function('disqualified', BoolSort(), BoolSort(), BoolSort())
registered = lambda out: And(fit, Not(out))
printed, meant = BoolVal(False), ground
always('as printed, the words "not disqualified" in section 21 refuse nobody', registered(printed) == fit)
check('as printed, the ground for removal in section 22 holds for nobody (the encoding of the printed text, not a result)', 'unsat', printed)
check('as the heading has it, that ground can hold', 'sat', meant)
always('the readings part exactly for a qualified person with a conviction or a finding of guilt', (registered(printed) != registered(meant)) == And(fit, ground))
always('and then the printed text is the one that registers', Implies(registered(printed) != registered(meant), registered(printed)))
for name, only in (('(a) a conviction', And(convicted, Not(guilty))), ('(b) a finding of guilt', And(guilty, Not(convicted)))):
    check(f'{name} alone is enough to part them', 'sat', only, registered(printed), Not(registered(meant)))
c, g = Bools('c g')
rule = [ForAll([c, g], D(c, g) == Or(c, g))]                 # section 23 with "shall not be qualified"
control('with "shall not be qualified" printed, a convicted person is refused', 'unsat', rule, fit, convicted, registered(D(convicted, guilty)))
control('and a person without either ground is not', 'unsat', rule, fit, Not(ground), Not(registered(D(convicted, guilty))))
done()
