import pytest
art_key = pytest.importorskip('compiler.frontends.jp_git.labels').art_key


@pytest.mark.parametrize('bad,good,key', [('第十十条','第二十条','20'), ('第十百条','第百十条','110')])
def test_descending(bad, good, key):
    assert art_key(good) == key
    assert art_key(bad) is None
