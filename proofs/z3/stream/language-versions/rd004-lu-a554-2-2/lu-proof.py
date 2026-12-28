# proof-id: pf-77fa03efda12
"""Luxembourg, law of 7 August 2023 on housing aid (A554), articles 2 and 8: how much of another home may a household own?
Text: article 2 "les membres de la communauté domestique peuvent être pleins propriétaires ou usufruitiers jusqu'à un tiers d'un seul autre logement";
article 8 "4° les membres de la communauté domestique n'ont aucun autre logement", which uses the term that article 2 defines.
Encoded: shares of one other home as fractions of D parts: T parts held by the household together, M by its largest holder.
The first sentence has two readings: a third for the household together (3T <= D) or a third for each member (3M <= D).
Not covered: a dwelling integrated in the home, and a derogation from point 4° for social reasons (article 8).
Assumed: nothing about which reading was meant; ownership and usufruct count alike.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

D, T, M = Ints('D T M'); home = [D >= 1, T >= 0, T <= D, M >= 0, M <= T, (M == 0) == (T == 0)]
together, each = 3 * T <= D, 3 * M <= D
always('the reading "together" is never the wider one', Implies(together, each), home)
always('the readings part exactly when nobody holds over a third and the household does', (together != each) == And(3 * M <= D, D < 3 * T), home)
check('two members with a third each: allowed one by one, refused together', 'sat', home, D == 3, T == 2, M == 1, each, Not(together))
check('no household with fewer parts shows it', 'unsat', home, D < 3, together != each)
check('every such household has two holders or more', 'unsat', home, together != each, M == T)
control('one holder only: the readings agree', 'unsat', home, M == T, together != each)
control('without the sentence on a third, "none together" and "none each" agree', 'unsat', home, (T == 0) != (M == 0))
done()
