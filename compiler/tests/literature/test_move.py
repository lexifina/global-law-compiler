"""USLM User Guide: copied words do not establish continuity of identity."""
from compiler.ids.keys import pexpr_key
from compiler.ids.lineage import event, Lineage


def test_equal_copy_is_not_proof_of_move():
    assert pexpr_key('same words') == pexpr_key('same  words')
    row = event('law', 'before', 'after', 'moved', ['1'], ['2'], None,
                'text_comparison', {'text': 'a'*64, 'start': 0, 'end': 10}, confidence=1000)
    assert not Lineage([row]).accepted('law', 'before', 'after')


def test_publisher_move_survives_number_change():
    row = event('law', 'before', 'after', 'renumbered', ['1'], ['2'], None,
                'publisher_marks', {'scheme': 'publisher', 'value': 'stable-id'})
    assert Lineage([row]).accepted('law', 'before', 'after') == [row]
