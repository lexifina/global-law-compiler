# proof-id: pf-2363277d4e8d
"""Poland, Przecław, resolution III/20/2010 of 30 December 2010, as held with the gazette issue.
Text: "rozporządzenia Ministra Infrastruktury z dnia 26 sierpnia 20013 r. w sprawie wymaganego ...".
Encoded: the number as printed and the range of four-digit years. Assumed: the word before it names a calendar year.
The citing text dates from 2010 or 2011, so 2013 is excluded too; 2003 needs one digit removed.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

y = Q.not_a_year('20013')
drop = Q.z3.Or([y == v for v in (13, 2013, 2003, 2001)])     # 20013 with one digit removed (a leading zero drops out)
m = Q.check('one digit removed gives a year up to 2011', 'sat', drop, y >= 1000, y <= 2011)
Q.check('2013 is later than the citing act', 'unsat', y == 2013, y <= 2011)
Q.control('the same date with the year 2003', 'sat', y == 2003, drop, y >= 1000, y <= 2011)
Q.done()
