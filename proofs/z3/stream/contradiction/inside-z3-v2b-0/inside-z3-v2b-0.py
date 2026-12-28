# proof-id: pf-4e308239d277
"""Honduras, decree 127-2022, article 4 (concrete works).
Text: "Miembros verticales de más de 5 metros de altura" ... "de menos de 5 metros de altura".
Read in full in the held gazette (La Gaceta 36165 of 25 February 2023), in the contract conditions the decree approves. The rule just below, for the walls of box
culverts, says "de menos de 5 metros" and then "de 5 metros o más": there 5 metres has a row, which shows how the pair here was meant.
Encoded: the two rows as printed. Assumed: no other row of the provision takes in the value.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

Q.gap(5, 'metres')
