# proof-id: pf-3d92ae7d734c
"""Kenya, Mining Act 2016, sections 11(1), 11(2) and 30(5). The same proof as stream/language-versions/rdz3a-1/proof.py, which this file runs; it keeps its own id.
An earlier version also asked whether an undischarged bankrupt "still may hold after discharge": that check assumed the opposite of its own premise and
proved nothing, so it is gone.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
import runpy
runpy.run_path(str(Path(__file__).resolve().parents[2] / 'stream/language-versions/rdz3a-1/proof.py'))
