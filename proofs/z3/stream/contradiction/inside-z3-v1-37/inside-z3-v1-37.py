# proof-id: pf-315c64e393e5
"""Poland, Solina, resolution XX/186/08 of 17 July 2008, contents list of the gazette issue as held with the act.
Text: "Komisarza Wyborczego w Krośnie z dnia 28 lipca 12008 r. ... w dniu 27 lipca 2008 r".
Encoded: the number as printed and the range of four-digit years. Assumed: the word before it names a calendar year.
The line belongs to the contents list of the gazette, not to the resolution itself.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

y = Q.not_a_year('12008')
Q.control('the same date with the year 2008, as in the rest of the line', 'sat', y == 2008, y >= 1000, y <= 9999)
Q.done()
