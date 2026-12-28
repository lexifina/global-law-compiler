# proof-id: pf-b8705e1b1fe5
"""Djibouti, ordinance 77-032/PR on foreign emblems and flags, article 3: a prison term that cannot be set.
Text: "un emprisonnement de 15 à 3 mois".
Encoded: the term is any real number of months, at least 15 and at most 3.
Assumed: "mois" belongs to both figures; read as "15 jours à 3 mois" the range would not be empty (half a month to three months, the control).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from bands import reversed_range

reversed_range(15, 3, 'months', '0.5')
