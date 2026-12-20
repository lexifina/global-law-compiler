"""A Bulgarian assembly rulebook and separately numbered financial rules."""
import pytest
from compiler.frontends.repo_prov import embedded


FILE = 'pravilnik/2018/dv011-1234/full-text.md'
TEXT = '''ПРАВИЛНИК
за организацията и дейността на Народното събрание
Глава първа
ОБЩИ ПОЛОЖЕНИЯ
Чл. 1. Разпоредба.
(2) Разпоредба.
Глава втора
ПРАВИЛА
Раздел I
Правно положение
Чл. 2. Разпоредба.
ДОПЪЛНИТЕЛНИ РАЗПОРЕДБИ
§ 1. Разпоредба.
ЗАКЛЮЧИТЕЛНИ РАЗПОРЕДБИ
§ 2. Правилникът влиза в сила днес.
Правилникът е приет от 40-то Народно събрание.
Председател на Народното събрание:
Приложение към чл. 2, ал. 1
Методология
Данни
Приложение към правилника
Финансови правила по бюджета на Народното събрание
Чл. 1. Разпоредба.
Чл. 2. Разпоредба.'''


def split(t=TEXT, unit='n:bg', **kw):
    c = dict({'file': FILE, '_members': {}, 'path': ['text-text']}, **kw)
    data = ('№\n' + t).encode()
    a = len('№\n'.encode())
    ps = embedded.split_file(data, a, len(data), 'provision', c, unit=unit)
    if ps:
        assert embedded._covers(data, a, len(data), ps)
    return ps or [], data


@pytest.mark.parametrize('join', [' ', '\n'])
def test_restart_in_own_annex(join):
    ps, data = split(TEXT.replace('Приложение към', 'Приложение' + join + 'към'))
    assert [p['kind'] for p in ps] == ['preamble', 'heading', 'provision', 'heading', 'heading',
                                        'provision', 'heading', 'provision', 'heading', 'provision',
                                        'signature', 'annex', 'annex']
    assert [p['printed_division'] for p in ps if p['kind'] == 'heading'] == [
        'Глава първа', 'Глава втора', 'Раздел I', 'ДОПЪЛНИТЕЛНИ РАЗПОРЕДБИ', 'ЗАКЛЮЧИТЕЛНИ РАЗПОРЕДБИ']
    assert data[ps[-3]['s']:ps[-3]['e']].decode().startswith('Правилникът е приет')
    assert [p['kind'] for p in ps[-2]['children']] == ['heading', 'note']
    ch = ps[-1]['children']
    assert [x['kind'] for x in ch] == ['heading', 'provision', 'provision']
    assert [(p['path'], p['label']) for p in ps + ch if p['kind'] == 'provision'] == [
        (['art:1'], 'Чл. 1.'), (['art:2'], 'Чл. 2.'), (['par:1'], '§ 1.'), (['par:2'], '§ 2.'),
        (['ann:2', 'art:1'], 'Чл. 1.'), (['ann:2', 'art:2'], 'Чл. 2.')]


@pytest.mark.parametrize('kw', [dict(file='zakon/2018/dv011-1234/full-text.md'),
                                dict(path=['art:1']), dict(unit='n:rs'), dict(context=[]),
                                *[dict(_members={addr: None}) for addr in ('art:2', 'par:2', 'ann:2')]])
def test_no_second_scope_for_existing_members(kw):
    ps, _ = split(**kw)
    assert not [p for p in ps if 'path' in p]


@pytest.mark.parametrize('old,new', [('§ 2.', '§ 4.'), ('§ 1.', '§ 1а.'), ('Чл. 2.', 'Чл. 5.'),
                                     ('Правно положение', 'Чл. 3. Разпоредба.'),
                                     ('Данни', 'Чл. 9б. Разпоредба.'),
                                     ('Финансови правила', 'Чл. 2. Разпоредба.\nФинансови правила'),
                                     ('Председател на Народното събрание:', '')])
def test_no_partial_restart(old, new):
    ps, _ = split(TEXT.replace(old, new))
    assert not [p for p in ps if 'path' in p]


def test_member_index_reserves_nested_annex_addresses():
    m = embedded._member_index([('x', b'', '', '', b'x', '')], {'x': [{'path': ['ann:2', 'art:1']}]})
    assert 'ann:2' in m
    assert not split(_members=m)[0]
