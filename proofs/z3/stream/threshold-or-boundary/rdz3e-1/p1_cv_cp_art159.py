# proof-id: pf-8bebdc3c57d9
"""Cabo Verde, penal code (decree-law 4/2003, republished 2015 and 2021), article 159: a prison term that cannot be set.
Text: "será punido com pena de prisão de 6 a 4 anos".
Encoded: the term is any real number of months, at least 72 and at most 48.
Assumed: "anos" belongs to both figures; read as "6 meses a 4 anos" the range would not be empty (6 to 48 months, the control).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from bands import reversed_range

reversed_range(72, 48, 'months', 6)
