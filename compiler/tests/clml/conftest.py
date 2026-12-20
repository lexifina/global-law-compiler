"""Import paths for these tests: compiler/tests (family modules and the fetched harness glcv), compiler and the
repository root (so both `frontends.clml` and `compiler.frontends.clml` import)."""
import os, sys
_tests = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for p in (_tests, os.path.dirname(_tests), os.path.dirname(os.path.dirname(_tests))):
    if p not in sys.path:
        sys.path.insert(0, p)
