from pathlib import Path
import sys
sys.path.insert(0,'../tools');from first_cells1 import plan
with Path('cells.smt2').open('xb')as f:f.write(plan()[0])
