"""Puts this folder on sys.path so the tests can import the local helper _lp_util in any collection order."""
import os, sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)
