"""Comparison controls: decision IDs are not dockets [4]; work is not expression [1]."""
from compiler.ids.keys import pexpr_key


def test_two_provisions_same_words():
    rows = [('A', 'Repealed.'), ('B', 'Repealed.'), ('A', 'In force.')]
    pairs = {(key, pexpr_key(words)) for key, words in rows}
    assert len(pairs) == 3
    assert len({k for k, _ in pairs}) == len({e for _, e in pairs}) == 2


def test_same_docket_not_same_decision():
    rows = [('42', 'ECLI:NL:HR:2020:1'), ('42', 'ECLI:NL:HR:2020:2')]
    assert len({d for d, _ in rows}) == 1
    assert len({i for _, i in rows}) == 2
