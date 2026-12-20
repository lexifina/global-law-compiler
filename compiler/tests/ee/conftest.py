import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "frontends"))
sys.path.insert(0, str(ROOT.parent))          # repository root: import compiler.frontends.ee_git
sys.path.insert(0, str(ROOT / "tests"))        # untracked harness from tools/fetch_harness.sh (glcv)
CORPUS = pathlib.Path(__import__("os").environ.get("GLC_EE_CORPUS", "/data/lint/corpora/estonia-law"))
import os
HISTORY = pathlib.Path(os.environ.get("GLC_EE_HISTORY", "/data/lint/ast-inputs/estonia-law.git"))
