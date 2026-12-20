import os, sys
# compiler/tests (for the fetched harness package glcv) and this folder (shared test helpers)
here = os.path.dirname(os.path.abspath(__file__))
for p in (os.path.dirname(here), here):
    if p not in sys.path:
        sys.path.insert(0, p)
