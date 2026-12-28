# proof-id: pf-88c4af73a74d
"""Iowa, Des Moines County, zoning ordinance of 2022, article 1 (definitions).
Text: a carport is enclosed "on not more than two sides"; a building is "enclosed by walls on at least two sides".
Encoded: the number of enclosed sides. Two definitions may both apply, so this shows only that a structure enclosed on
exactly two sides meets both tests; it is not by itself a contradiction. The earlier note called the second term a garage.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

Q.overlap(2, 'enclosed sides')
