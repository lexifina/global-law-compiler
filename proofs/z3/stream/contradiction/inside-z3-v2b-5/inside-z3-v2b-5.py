# proof-id: pf-3590c922d60b
"""Argentina, Coronel Pringles, tax ordinance 4865/2023, article 46.
Text: "Sepulturas de mayores de 3 años de edad" ... "Sepulturas menores de 3 años de edad".
Encoded: the two rows as printed. Assumed: no other row of the provision takes in the value.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

Q.gap(3, 'years')
