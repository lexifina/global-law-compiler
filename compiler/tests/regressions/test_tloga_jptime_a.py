"""Corrected period boundaries must describe a possible interval."""
import pytest

@pytest.mark.parametrize('period', ['2024-02-30..', '2025-01-01..2024-01-01', '2024-01-01..2024-13-03'])
def test_invalid_correction_period(period):
    from compiler.frontends.jp_git import versions as v
    c = dict.fromkeys(v.COLS, '')
    c.update(sha='a'*40, files=[], order=1, authored='2026-11-01', committed='2026-11-01',
             act_path='X', kind='correction', corrects='X '+period)
    t = v.build([c])
    assert len(t['source']) == 1
    assert t['quarantine'] and t['quarantine'][0]['revision'] == c['sha'], t['version']
