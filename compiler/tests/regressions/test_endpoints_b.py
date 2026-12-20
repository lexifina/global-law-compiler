"""With one dated self tree and an exhaustive list, both endpoints must exist."""
from fixtures.synth import build
from glcv import checks


def check_part(field):
    b = build()
    r = b.rows('reference')[1]
    assert r['resolution']=='self' and r['static_date']=='2020-02-01'
    r.update(target_path='#par:1',range_end='#par:2')
    assert all(x['ok'] for x in checks.run_all(b)[0])
    r[field]='#par:999999'
    rows = checks.run_all(b)[0]
    assert 'check raised:' not in str(rows) and not all(x['ok'] for x in rows)


def test_self_path():
    check_part('target_path')


def test_self_end():
    check_part('range_end')
