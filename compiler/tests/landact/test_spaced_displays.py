"""Padding inside a publisher's explicit marker is not a boundary veto."""
import pytest
from .test_ordinals import read


def labels(unit, *titles):
    rows = read(unit, '\n\n'.join('## ' + title + '\n\nTekst.' for title in titles))
    return [l for k, l, s in rows if k == 'provision']


@pytest.mark.parametrize('unit,titles', [
    ('l:id-test', ['Pasal 1', 'Pasal    2', 'Pasal 3']),
    ('l:pl-test', ['§ 1.', '§    2.', '§ 5.']),
    ('l:pl-test', ['§ 1.', '§    2.', '§ 3.']),
])
def test_padded(unit, titles):
    assert labels(unit, *titles) == titles


@pytest.mark.parametrize('unit,titles', [
    ('l:id-test', ['Pasal 1', 'Pasal    2', 'Pasal 4']),
    ('l:id-test', ['Pasal 1', 'Pasal    2 ayat (2)', 'Pasal 3']),
    ('l:pl-test', ['§ 1.', '§    9.', '§ 3.']),
    ('l:pl-test', ['§ 1.', '§    2. ust. 2', '§ 3.']),
])
def test_no_inference(unit, titles):
    assert labels(unit, *titles) == titles[::2]
