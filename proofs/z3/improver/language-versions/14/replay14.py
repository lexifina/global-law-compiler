# proof-id: pf-05c1c5a31ab1
"""Five language versions of European acts that differed from the others, and the corrigenda that repaired them.
1. Finnish, regulation 261/2004 article 5(1)(c)(iii): "or" for "and". 2. Romanian, same place: at least one hour early for at most one hour early.
3. Romanian, directive 2016/680 article 30(1): reasons owed when the notice is made within 72 hours, for when it is not. 4. Spanish, directive 2009/110
article 11(4)(c): more than a year before the end of the contract, for more than a year after it. 5. Dutch, directive 2011/65 article 3(5): cables of
at least 250 volts, for less than 250.
Encoded: each version as a condition on real numbers without limits; reference is the English or German text.
Assumed: the corrigendum is taken as published; courts read all versions together, so the difference is one of wording, not of the rule in force.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

def version(name, reference, first, corrected, difference, domain=()):
    domain = list(domain)
    always(f'{name}: the first version differs exactly when {difference[0]}', (reference != first) == difference[1], domain)
    check(f'{name}: such a case exists', 'sat', domain, difference[1])
    control(f'{name}: the corrected version differs nowhere' + (' (trivial: it has the words of the reference)' if reference.eq(corrected) else ''), 'unsat', domain, reference != corrected)

early, late, notice = Reals('hours_early hours_late days_notice'); short = notice < 7; days = [notice >= 0]
version('Finnish 261/2004', And(short, early <= 1, late < 2), And(short, Or(early <= 1, late < 2)), And(short, early <= 1, late < 2),
        ('exactly one of the two times is kept', And(short, (early <= 1) != (late < 2))), days)
version('Romanian 261/2004', And(short, early <= 1, late < 2), And(short, early >= 1, late < 2), And(short, early <= 1, late < 2),
        ('departure is not exactly one hour early', And(short, late < 2, early != 1)), days)
hours = Real('hours')
version('Romanian 2016/680', hours > 72, hours <= 72, Not(hours <= 72), ('always: every notice', BoolVal(True)), [hours >= 0])
asked, end = Reals('asked end')
version('Spanish 2009/110', asked - end > 1, end - asked > 1, asked - end > 1, ('the request is more than a year away from the end', Or(asked - end > 1, end - asked > 1)))
volts = Real('volts')
version('Dutch 2011/65', volts < 250, volts >= 250, volts < 250, ('always: every cable', BoolVal(True)), [volts > 0])
done()
