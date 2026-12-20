import os, sys
# the verifier's harness (compiler/tests/glcv, fetched untracked) is imported as top-level `glcv`
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
