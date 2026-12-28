# proof-id: pf-e58fcb322cf1
"""Poland, Bakałarzewo, resolution XXXIII/183/10 of 28 June 2010, annex, footnote 7.
Text: "rozporządzeniem Rady (WE) nr 104/2000 z dnia 17 grudnia 199 r. ... (Dz. Urz. WE L 17 z 21.01.2000".
Encoded: the number as printed and the range of four-digit years. Assumed: the word before it names a calendar year.
The regulation is printed in the journal of 21 January 2000 and has the number 104/2000. One added digit gives fourteen possible years before that
date; 1999 is the one that goes with the journal, which is a reading and not proved here.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

y = Q.not_a_year('199')
Q.control('the same date with the year 1999', 'sat', y == 1999, y >= 1000, y <= 9999)
d = Q.z3.Int('digit')
fits = [d >= 0, d <= 9, Q.z3.Or(y == 1990 + d, y == 1909 + 10 * d, y == 1099 + 100 * d, y == 199 + 1000 * d), y >= 1958, y <= 1999]
years = Q.z3.Or(y == 1959, y == 1969, y == 1979, y == 1989, Q.z3.And(y >= 1990, y <= 1999))
Q.always('one added digit gives a year of the Community before the journal date for these fourteen years only', years == Q.z3.Exists([d], Q.z3.And(fits)))
Q.done()
