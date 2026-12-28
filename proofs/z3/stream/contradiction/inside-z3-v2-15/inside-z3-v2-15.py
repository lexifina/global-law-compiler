# proof-id: pf-b0786d144aa3
"""Tennessee Code, section 57-4-301 (2020 release), yearly tax of a limited service restaurant.
Text: "(i) At least 30% of gross sales $2,000 (ii) At least 20% but not more than 30% of gross sales $3,000".
Held text: united-states-tennessee-law/code/title-57-chapter-004/sec-057-004-301.md, (b)(1)(W), with these words; row (iii) starts again at "not more than 20%".
Encoded: the upper end of row (ii) and the lower end of row (i). At exactly 30% both sums are due.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

Q.overlap(30, 'percent')
