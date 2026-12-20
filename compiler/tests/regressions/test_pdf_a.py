"""Indonesian divisions do not change level with casing."""
from importlib.util import find_spec as _find_spec
from unittest import SkipTest as _SkipTest

if _find_spec("compiler.frontends.pdffam") is None:
    raise _SkipTest("compiler.frontends.pdffam is not integrated on this branch")

from compiler.frontends.pdffam.labels import classify


def test_bab_roman():
    for chapter in ('BAB I', 'Bab I'):
        assert classify(chapter + ' KETENTUAN UMUM')[:2] == ('division', 4)
    assert classify('Pasal 1')[:2] == ('provision', None)
