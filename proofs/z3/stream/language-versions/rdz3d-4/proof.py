# proof-id: pf-704afb06b624
"""Malta, Method of Service of Judicial Acts Regulations (S.L. 9.22), regulation 13(2): a recent conviction listed among the things to verify.
Whichever word joins the five items, item (e) defeats them. With "or", as printed, a person with a recent conviction for a violent property crime
passes because of it. With "and", only a person with a recent conviction passes. Widened in rdz3d-4r and rdz3d-4r2.
Here "not" in (b) reaches only the bankruptcy and in (d) only the public officer. The text, the encoding and what is assumed are in ../../../lib/server_check.py.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import server_check

server_check.run()
