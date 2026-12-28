# proof-id: pf-f634cf88e918
"""Spain, royal decree 927/1988, articles 41 and 42: an irrigation community of exactly 3,000 hectares cannot name its representative.
Text: 41 c) each community "con superficie mayor de 3.000 hectáreas", table "3.000 y 10.000 hectáreas | 2"; 41 d) "la agrupación de las restantes",
"0 y 3.000 hectáreas | 1"; 42.1 c) communities "con superficie mayor de 3.000 hectáreas designarán sus propios representantes";
d) each "con superficie propia inferior a 3.000 hectáreas ... designará un compromisario".
Encoded: h hectares, any real number, of the only irrigation community of a board. It has seats under article 41 and two ways to fill them under article 42.
Assumed: no other community, so nobody else sends an elector; with other communities the group is elected without a voice for this one.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

h, a, b = Reals('hectares a b'); names, elects = h > 3000, h < 3000
def filled(large): return Or(And(large, names), And(Not(large), elects))
for reading, large in (('the text of 41 c)', h > 3000), ('its table', h >= 3000)):
    always(f'{reading}: the seats cannot be filled exactly at 3,000 hectares', Not(filled(large)) == (h == 3000), h > 0)
    seats = If(large, 2, 1)
    check(f'{reading}: yet seats are given there', 'sat', h == 3000, seats >= 1, Not(filled(large)))
always('at that size the community neither names nor elects, whichever part of article 41 applies', And(Not(names), Not(elects)) == (h == 3000), h > 0)
always('for all limits a and b, "over a" and "under b" leave out some size exactly when b <= a', Exists([h], And(Not(h > a), Not(h < b))) == (b <= a))
control('42.1 d) read as "3,000 or less": filled', 'unsat', h == 3000, Not(Or(And(h > 3000, names), And(Not(h > 3000), h <= 3000))))
control('42.1 c) read as "3,000 or more", with the table: filled', 'unsat', h == 3000, Not(Or(And(h >= 3000, h >= 3000), And(h < 3000, elects))))
control('2,999 hectares: filled', 'unsat', h == 2999, Not(filled(h > 3000)))
control('3,001 hectares: filled', 'unsat', h == 3001, Not(filled(h > 3000)))
done()
