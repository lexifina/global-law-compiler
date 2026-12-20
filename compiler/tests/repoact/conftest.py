import os, sys
# put compiler/tests on the path so the tracked harness (compiler/tests/glcv) imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# the family tests emit with the reference profile; test_corekeys.py passes the core key module explicitly
os.environ.setdefault("GLC_REPOACT_KEYS", "ref")
