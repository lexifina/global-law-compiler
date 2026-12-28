# proof-id: pf-9db98be2c05b
"""Lists whose printed labels repeat one: 13 places in the laws of ten countries.
Text: the labels of each list, in printed order, as a reader took them from the held text (place named in PLACES).
Encoded: a list numbered in order has label first + i in place i. Duplicate: two places with one label.
Assumed: the labels are one list on one level (checked by the reader), and a list counts up by one. The five places marked "held copy" were not compared with
an official print, so the repeat may be a slip of the copy.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from z3 import *
from claim import always, check, control, done

PLACES = [
    ('South Africa, constitution section 35(2)(f), older Xitsonga edition', 'i i iii iv'), ('COMESA gazette vol. 28 no. 28 (2023), council direction 46', 'a b c c d e f'),
    ('Romania, Giurgiu, decision 166 of 2026 article 6, annex', 'a b c c d e f g h'), ('South Africa, Free State Act 6 of 2009 section 4', '1 2 3 3 4'),
    ('Pakistan, Balochistan Act 7 of 2026 section 5', 'i ii iii iv v vi vi'), ('Uganda, Capital Markets licensing regulations 2025, schedule 1 form 3', 'i ii ii'),
    ('Saint Lucia, constitution order of 1978, schedule 1 part I', 'i ii iii v v vi vii viii ix'), ('COMESA gazette vol. 28 no. 28 (2023), council directions', '48 49 50 50 51 52 53'),
    ('Guatemala, constitution article 183 (held copy)', 'h i j k k m n'), ('Nigeria, Electricity Act section 84 (held copy)', 'i i iii iv'),
    ('India, central gazette of 24 July 2026 (held copy)', '1 2 3 3 4'), ('Malawi, Sectional Titles Act 2024 section 50 (held copy)', '3 4 4'), ('Nigeria, constitution section 208 (held copy)', '3 4 4')]
ROMAN = 'i ii iii iv v vi vii viii ix x'.split()

def numbers(labels):
    if labels[0].isdigit(): return [int(x) for x in labels]
    return [ROMAN.index(x) + 1 for x in labels] if all(x in ROMAN for x in labels) else [ord(x) - 96 for x in labels]

first, i, j, n = Ints('first i j n')
always('in a list of any length numbered in order no label repeats', Implies(first + i == first + j, i == j), i >= 0, j >= 0)
label = Function('label', IntSort(), IntSort())
always('a step of one everywhere gives label first + i: the step from i to i + 1', label(i + 1) == first + i + 1, i >= 0, label(i) == first + i, label(i + 1) == label(i) + 1)
for place, text in PLACES:
    held = numbers(text.split()); p = IntVector('p', len(held)); printed = [a == b for a, b in zip(p, held)]
    in_order = [p[k] == first + k for k in range(len(held))]; wrong = Sum([If(p[k] == first + k, 0, 1) for k in range(len(held))])
    check(f'{place}: the printed labels are numbered in order, from any first label', 'unsat', printed, in_order)
    check('they are all different', 'unsat', printed, Distinct(*p))
    least = min(sum(v != f + k for k, v in enumerate(held)) for f in range(held[0] - len(held), held[0] + len(held) + 1))
    check(f'{least} label(s) have to change', 'sat', printed, wrong == least); check('fewer are not enough', 'unsat', printed, wrong < least)
    control('the same list numbered in order passes', 'sat', [p[k] == held[0] + k for k in range(len(held))], in_order, Distinct(*p))
done()
