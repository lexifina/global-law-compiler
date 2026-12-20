"""Characters which occur only in non-content markup are not exact legal text."""
from importlib.util import find_spec as _find_spec
from unittest import SkipTest as _SkipTest

if _find_spec("compiler.frontends.taxast") is None:
    raise _SkipTest("compiler.frontends.taxast is not integrated on this branch")

from compiler.frontends.taxast.spans import EXACT, check


def test_comment_tail():
    assert check("rate 100 --> 5", "<p>rate</p><!-- hidden > 100 --><p>5</p>") not in EXACT


def test_html_script():
    assert check("Tax 100 5", "<p>Tax</p><script>100</script><p>5</p>") not in EXACT


def test_html_style():
    assert check("rate 100 5", "<p>rate</p><style>100</style><p>5</p>") not in EXACT
