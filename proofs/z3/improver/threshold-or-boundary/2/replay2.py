# proof-id: pf-307dd70364be
"""France, decree 91-155 article 42: exactly two years of service have two notice periods.
Text: "1° Huit jours pour les agents qui ont moins de six mois de services ; 2° Un mois pour ceux qui ont au moins six mois et au plus deux ans de services ;
3° Deux mois pour ceux qui ont au moins deux ans de services."
Encoded: service in months as any real number, with two years = 24 months.
Assumed: the periods are alternatives, not added together; the held text is the version in force from 1 October 2025.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

x, a = Reals('months a'); first, second, third = x < 6, And(x >= 6, x <= 24), x >= 24
two = Or(And(first, second), And(first, third), And(second, third))
always('two periods apply exactly at 24 months', two == (x == 24), x >= 0)
always('no length of service is left out', Or(first, second, third), x >= 0)
always('for every limit a, "at most a" and "at least a" both take in exactly a', And(x <= a, x >= a) == (x == a))
control('2° with "moins de deux ans": no length has two', 'unsat', x >= 0, x >= 6, x < 24, third)
control('and none is left out', 'unsat', x >= 0, Not(Or(first, x < 24, third)))
control('3° with "plus de deux ans": no length has two', 'unsat', second, x > 24)
done()
