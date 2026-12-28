# proof-id: pf-c0df4ea78e5f
"""Mexico, Sonora, Ley de Hacienda del Estado, article 302.
Text: "un núcleo de población inferior a 10,000 habitantes" ... "núcleos de población superior a 10,000 habitantes".
Encoded: the reduced class (rural, under) and the class it is measured against (over). Assumed: no other rule places a town of the exact size.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

Q.gap(10000, 'inhabitants')
