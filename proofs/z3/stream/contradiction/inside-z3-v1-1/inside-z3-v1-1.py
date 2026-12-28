# proof-id: pf-8b24d34efd4f
"""France, order of 25 June 1980 (fire safety in public buildings), article CO 1.
Text: "à moins de 8 mètres au-dessus du sol" ... "à plus de 8 mètres au-dessus du sol" (height of the lowest floor of the last storey).
Encoded: the two rows for buildings divided in the traditional way, item a. Assumed: no other row of item a takes in the value.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

Q.gap(8, 'metres')
