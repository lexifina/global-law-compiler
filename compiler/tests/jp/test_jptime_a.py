"""Corrected period boundaries must describe a possible interval."""
import pytest

@pytest.mark.parametrize('period', ['2024-02-30..', '2025-01-01..2024-01-01', '2024-01-01..2024-13-03', '2024-1-1..'])
def test_invalid_correction_period(period):
    from compiler.frontends.jp_git import versions as v
    c = dict.fromkeys(v.COLS, '')
    c.update(sha='a'*40, files=[], order=1, authored='2026-11-01', committed='2026-11-01',
             act_path='X', kind='correction', corrects='X '+period)
    t = v.build([c])
    assert len(t['source']) == 1
    assert t['quarantine'] and t['quarantine'][0]['revision'] == c['sha'], t['version']
    assert not t['expression'] and not t['version']
    assert t['quarantine'][0]['evidence'] == c['corrects']


@pytest.mark.parametrize('period', ['2024-02-29..', '2024-02-29..2024-03-01'])
def test_leap_day_correction(period):
    from compiler.frontends.jp_git import versions as v
    c = dict.fromkeys(v.COLS, '')
    c.update(sha='a'*40, files=[], order=1, authored='2026-11-01', committed='2026-11-01',
             act_path='X', kind='correction', corrects='X '+period)
    t = v.build([c])
    assert not t['quarantine']
    assert t['version'][0]['valid_from'] == '2024-02-29'
    assert t['version'][0]['valid_to'] == (period.split('..')[1] or None)

@pytest.mark.parametrize('kind,day', [('baseline','2023-02-29'), ('day_law','2024-13-01')])
def test_bad_in_force(kind, day):
    from compiler.frontends.jp_git import versions as v
    c = dict.fromkeys(v.COLS, '')
    c.update(sha='a'*40, files=[], order=1, authored='2026-11-01', committed='2026-11-01',
             act_path='X', kind=kind, in_force=day)
    t = v.build([c])
    assert t['quarantine'][0]['evidence'] == day
    assert len(t['source']) == 1 and not t['version'] and not t['expression']
