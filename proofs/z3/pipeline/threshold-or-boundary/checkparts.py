# proof-id: pf-d7c2f3b70038
"""Five stated totals against their parts.
Text: Chad, constitution of 2018 article 158, 43 members of the Supreme Court: one president, 9 + 8, 4 + 3, 6 + 5 and 4 + 3; Algeria, constitution article
186, 12 members: 4 + 1 + 1 + 6; Coban (Guatemala), market regulation 2020 article 7, "treinta y seis (36) metros"; Cameroon, Law 2024-008 article 170,
"trois (05) mois"; Chad, article 131, "quatre (14) mois".
Encoded: the total is the sum of the parts; a number word and the figure after it state one number. Assumed: the parts are all of them.
The Chadian constitution of 29 December 2023 replaced that of 2018: article 136 now says "quatre mois" and article 168 "quarante-et-un membres" (1 + 20 + 20), so both
Chadian readings are of a former text.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from z3 import *
from claim import always, check, control, done

total, rest = Ints('total rest'); parts = {}
def stated(place, values, figure):
    p = IntVector('p', len(values)); given = [a == b for a, b in zip(p, values)] + [total == Sum(p + [IntVal(0)])]; fits = sum(values) == figure
    check(f'{place}: the figure {figure} {"fits" if fits else "does not fit"} the parts {values}', 'sat' if fits else 'unsat', given, total == figure)
    always(f'{place}: the parts allow {sum(values)} and nothing else', total == sum(values), given)
    if fits: control(f'{place}: {figure + 1} does not', 'unsat', given, total == figure + 1)
    else: control(f'{place}: the figure {sum(values)} would', 'sat', given, total == sum(values))
for row in [('Supreme Court of Chad', [1, 9, 8, 4, 3, 6, 5, 4, 3], 43), ('Constitutional Court of Algeria', [4, 1, 1, 6], 12), ('Coban, stall depth', [30, 6], 36), ('Cameroon, article 170', [3], 5), ('Chad, article 131', [4], 14)]: stated(*row)
always('one missing part can make up any smaller sum: a mismatch needs all parts to be listed', Exists([rest], And(rest > 0, total == 42 + rest)), total > 42)
done()
