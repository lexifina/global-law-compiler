"""The label alone cannot turn a provision into a schedule."""
from fixtures.synth import build
from glcv import checks


def test_typed_address():
    b = build()
    r = b.rows('reference')[1]
    r.update(target_path='#par:1', range_end='#par:2')
    assert all(v['ok'] for v in checks.run_all(b)[0])
    r.update(target_path='#sch:1', range_end='#sch:2')
    result = checks.run_all(b)[0]
    assert 'check raised:' not in str(result)
    assert any(not v['ok'] and v['check']=='C05_references' for v in result)


def test_kind_each_step_and_range_end():
    b = build()
    r = b.rows('reference')[1]
    for path, end, ok in [('#par:1', '#sch:2', False), ('#unknown:1', None, False),
                          ('#art:1', None, False), ('#par:1/para:1', None, True),
                          ('#par:1/sch:1', None, False), ('#par:1/para:1/point:2', None, True)]:
        r.update(target_path=path, range_end=end)
        result = checks.run_all(b)[0]
        assert 'check raised:' not in str(result)
        assert [v['ok'] for v in result if v['check'] == 'C05_references'] == [ok], path


def test_native_schedule_not_provision():
    b = build()
    r = b.rows('reference')[1]
    for n in b.rows('node'):
        if n.get('kind') == 'provision' and n.get('label_raw') in ('§ 1.', '§ 2.'):
            n.update(kind='annex', kind_native='Schedule', label_raw=n['label_raw'][2:-1])
    for kind, ok in [('sch', True), ('par', False), ('art', False)]:
        r.update(target_path=f'#{kind}:1', range_end=f'#{kind}:2')
        result = checks.run_all(b)[0]
        assert 'check raised:' not in str(result)
        assert [v['ok'] for v in result if v['check'] == 'C05_references'] == [ok], kind
