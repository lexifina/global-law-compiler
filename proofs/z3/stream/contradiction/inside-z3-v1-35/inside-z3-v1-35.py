# proof-id: pf-34b2ef546d30
"""Italy, presidential decree 1835 of 1961 (pay of ploughing and threshing workers), preamble.
Text: "l'accordo collettivo 26 giugno 159, per le retribuzioni dei lavoratori addetti alle operazioni di trebbiatura".
Encoded: the number as printed and the range of four-digit years. Assumed: the word before it names a calendar year.
The same preamble cites elsewhere "l'accordo collettivo 26 giugno 1959", which has the missing digit.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

y = Q.not_a_year('159')
Q.control('the same date with the year 1959, as printed elsewhere in the act', 'sat', y == 1959, y >= 1000, y <= 9999)
Q.done()
