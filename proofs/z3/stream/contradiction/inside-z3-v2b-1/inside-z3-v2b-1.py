# proof-id: pf-4148bb6c52db
"""Argentina, Bariloche, ordinance 2810-CM-16, article 8 (list of services charged).
Text: "transporte regular de menos de 50 Km." (urban) ... "transporte regular de mas de 50 Km." (interurban).
Encoded: the two rows as printed. Assumed: no other row of the provision takes in the value.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

Q.gap(50, 'km')
