import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# the family tests emit with the reference profile; test_corekeys.py passes the core key module explicitly
os.environ.setdefault("GLC_LANDACT_KEYS", "ref")
