# proof-id: pf-c31f42816580
"""DR Congo, decree 22/13 of 9 April 2022 (Fonds de Solidarité de Santé), article 17.
Text: "composé de cinq membres ... : - un délégué du Président de la République ; - un délégué du Ministère de l'Emploi, Travail et Prévoyance
Sociale ; - un délégué des travailleurs ; - un représentant des employeurs."
Held text: dr-congo-law/decrets/2022/22-13-organisation-fonctionnement-etablissement-public-fonds/art-017.md, with these words.
Encoded: one member for each of the four listed seats, each "un"; the stated total is five. Assumed: the list is complete, as "comme suit" says.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

seats = Q.z3.Ints('president ministry workers employers'); total = Q.z3.Sum(seats)
one_each = [s == 1 for s in seats]
Q.check('four seats of one member make five', 'unsat', one_each, total == 5)
Q.check('they make four', 'sat', one_each, total == 4)
Q.differ(5, 4, 'the number of members')
extra = Q.z3.Int('missing')
Q.check('exactly one member is missing from the list', 'unsat', one_each, total + extra == 5, extra != 1)
Q.control('one more seat in the list', 'sat', one_each, extra == 1, total + extra == 5)
Q.done()
