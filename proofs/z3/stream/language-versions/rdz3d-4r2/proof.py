# proof-id: pf-f8e147f66064
"""Malta, Method of Service of Judicial Acts Regulations (S.L. 9.22), regulation 13(2): a recent conviction listed among the things to verify.
Whichever word joins the five items, item (e) defeats them. With "or", as printed, a person with a recent conviction for a violent property crime
passes because of it. With "and", only a person with a recent conviction passes. The widest of the three forms.
Here "not" in (b) and in (d) may each reach the first clause only or all of them; all four combinations are proved. The text, the encoding and what is assumed are in ../../../lib/server_check.py.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import server_check

server_check.run(b_free=True, d_free=True)
