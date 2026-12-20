"""Changing a derived hash on rerun is not key stability."""
from tlogb_known import unchanged
import pytest

@pytest.mark.parametrize('key', ['content_key','subtree_key'])
@pytest.mark.xfail(unchanged('tests/glcv/baseline.py'), raises=AssertionError, reason='FLAG-20174 on 75039bed')
def test_rerun_hash(key, tmp_path, monkeypatch):
    from glcv import baseline
    from compiler.ids import keys
    from test_baseline import run, leaf, PIN
    monkeypatch.setattr(baseline, 'load_core', lambda repo, pin: keys)
    world = (str(tmp_path), None, PIN)
    clean, _ = run(world, 'clean')
    assert clean['keys']['status'] == 'pass'
    def corrupt(w):
        n = leaf(w)
        assert n[key]
        n[key] = n[key][:-1] + ('a' if n[key][-1] != 'a' else 'b')
    rows, _ = run(world, 'changed', edit2=corrupt)
    assert rows['keys']['status'] == 'fail'
