from importlib.util import find_spec as _find_spec
from unittest import SkipTest as _SkipTest

if _find_spec("compiler.frontends.taxast") is None:
    raise _SkipTest("compiler.frontends.taxast is not integrated on this branch")

from compiler.frontends.taxast import importer as m


def test_repeated_tail():
    text = 'item ' * 3999 + 'value'
    assert len(text) == m.CAP
    node = {'text': text, 'refs': []}
    assert not m.node_faults(node, text, set(), {})
    assert 'capped_payload' in m.node_faults(node, text + ' plus ' + text[-200:], set(), {})


def check_offset(at):
    node = {'text': 'xArt 2.', 'refs': [{'raw': 'Art 2', 'at': at}]}
    return 'ref_at_wrong' in m.node_faults(node, None, set(), {})


def test_negative_index():
    assert not check_offset(1)
    assert check_offset(-6)


def test_boolean_index():
    assert check_offset(True)
