import pytest
canon = pytest.importorskip('compiler.frontends.scripts.labels').canon


@pytest.mark.parametrize('bad,good,key', [('十十','二十','20'), ('十百','百十','110'), ('万万','二万','20000')])
def test_multiplier_order(bad, good, key):
    def label(s):
        return canon('ja-Jpan/1', '第'+s+'条')
    assert label(good) == key
    assert label(bad) is None
