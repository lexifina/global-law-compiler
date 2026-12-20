"""FLAG-70310: run records keep the full parser commit, never an abbreviation."""
from compiler.frontends.un_pdf import run

H = 'e0abc93' + '1' * 33


def test_full_given_kept():
    assert run.full_commit(H.upper(), None) == H


def test_abbreviation_resolved_from_head():
    assert run.full_commit('e0abc93', H) == H


def test_abbreviation_without_matching_head_is_none():
    assert run.full_commit('e0abc93', None) is None
    assert run.full_commit('e0abc93', 'f' * 40) is None


def test_head_used_when_nothing_given():
    assert run.full_commit(None, H) == H
    assert run.full_commit(None, 'e0abc93') is None
