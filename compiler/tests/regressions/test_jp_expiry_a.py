"""End-of-law events and repository paths are not positive text or law IDs."""
import pytest


def event(kind, path):
    from compiler.frontends.jp_git import versions as v
    c = dict.fromkeys(v.COLS, '')
    c.update(sha='a'*40, files=['cabinet-order/2016/216/art-001.md'], order=1,
             authored='2018-04-01T00:00:00Z', committed='2026-11-01T00:00:00Z',
             act_path=path, kind=kind, in_force='2018-04-01',
             revision='428CO0000000216_20180401_000000000000000')
    return v, c


@pytest.mark.parametrize('kind', ['baseline', pytest.param('expiry', marks=pytest.mark.xfail(reason="FLAG-10244", raises=AssertionError, strict=False))])
def test_end_is_not_new_text(kind):
    v, c = event(kind, '428CO0000000216 cabinet-order/2016/216')
    rows = v.build([c])
    if not (rows['source'][0]['revision'] == c['sha']):
        pytest.fail('fixture control failed')
    if not (rows['version'] or rows['quarantine']):
        pytest.fail('fixture control failed')
    positive = [r for r in rows['version'] if r['assertion'] == 'text_in_force'
                and r['valid_from'] == c['in_force'] and not r['valid_to']]
    assert bool(positive) == (kind == 'baseline')


@pytest.mark.parametrize('prefix', [pytest.param('', marks=pytest.mark.xfail(reason="FLAG-10245", raises=AssertionError, strict=False)), '428CO0000000216 '])
def test_revision_law_with_directory(prefix):
    v, c = event('expiry', prefix+'cabinet-order/2016/216')
    assert v.law_of(c) == '428CO0000000216'
