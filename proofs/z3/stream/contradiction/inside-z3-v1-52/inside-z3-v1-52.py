# proof-id: pf-c421a6a8350f
"""Brazil, Jacinto Machado, decree 124 of 22 October 2025, article 47, item I.
Text: "25 aulas semanais, sendo 4 aulas com duração de 45 minutos cada, e, 1 aula com duração de 40 (trinta) minutos, totalizando 1.000 aulas
anuais, e, 5 atividades educativas (recreio), com duração de 20 (trinta) minutos cada, o que corresponde a 800" (hours a year).
Encoded: two slips, the last lesson (40 or 30) and the break (20 or 30), and the yearly total. Assumed: five school days a week with the same five lessons, one break a day.
The total ties the two together: 1,000 lessons at 25 a week are 40 weeks, and 800 hours follow exactly when lesson and break make 60 minutes, so with both
figures (40 and 20) or with both words (30 and 30, as in decree 130 of 2023), never with one of each.
Corrected 23 December 2026: the second slip had been left out of the quotation, and the total was said to prove the figure 40.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

Q.differ(40, 30, 'the length of the fifth lesson')
Q.differ(20, 30, 'the length of the break')
last, rest, weeks = Q.z3.Ints('last rest weeks')
year = [25 * weeks == 1000, weeks * (5 * (4 * 45 + last) + 5 * rest) == 800 * 60]
Q.always('the yearly total holds exactly when the last lesson and the break make 60 minutes', Q.z3.And(*year) == (last + rest == 60), 25 * weeks == 1000)
Q.check('both figures fit: 40 and 20', 'sat', year, last == 40, rest == 20)
Q.check('both words fit: 30 and 30', 'sat', year, last == 30, rest == 30)
Q.control('the figure for the lesson with the word for the break', 'unsat', year, last == 40, rest == 30)
Q.control('the word for the lesson with the figure for the break', 'unsat', year, last == 30, rest == 20)
Q.done()
