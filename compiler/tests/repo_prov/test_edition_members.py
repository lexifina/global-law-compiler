"""Text-only editions: bind intact printed sequences, never fill a missing number."""
import pytest

from compiler.frontends.repo_prov import embedded as E


TR = 'law/1930/1601/as-enacted.txt'
RO = 'metodologie/sts/2012/04-02/text.md'
TR_RUN = '\nMadde 1 — X.\nMadde 2 — Y.\nMadde 3 — Z.'
RO_RUN = '# Text\nArticolul 1\n(1)\nPrezenta metodologie.\nArticolul 2\nTextul.'


def parse(text, file=TR, unit='n:tr', addr='as-enacted', **kw):
    data = ('ñ.\n' + text).encode()
    c = dict(dict(path=[addr], file=file, _members={}), **kw)
    chunks = E.split_file(data, 4, len(data), 'provision', c, unit=unit) or []
    if chunks:
        assert E._covers(data, 4, len(data), chunks)
        for p in chunks:
            if p.get('label'):
                assert data[p['s']:p['e']].startswith(p['label'].encode())
    return chunks


@pytest.mark.parametrize('num', ['N^:', 'N°_:', 'N o :', 'No:\n', 'No::', 'No;', 'X:', 'N±'])
def test_edition_number_survives_title_noise(num):
    ps = parse('Şehir\nKanun ' + num + ' 1601\nK^L\ntarihi:\nh' + TR_RUN)
    assert [p.get('path') for p in ps] == [None, ['art:1'], ['art:2'], ['art:3']]
    assert [p.get('label') for p in ps[1:]] == ['Madde 1', 'Madde 2', 'Madde 3']


def test_text_export():
    ps = parse(RO_RUN, RO, 'n:ro', 'text')
    assert [p.get('path') for p in ps] == [None, ['art:1'], ['art:2']]
    assert [p['label'] for p in ps[1:]] == ['Articolul 1', 'Articolul 2']


@pytest.mark.parametrize('kw', [dict(file='misc/1601/as-enacted.txt'), dict(unit='n:rs'),
                                dict(file=TR.replace('1601', '1602')), dict(addr='as-published'),
                                dict(context=[]), dict(join=True), dict(contents=True), dict(form=True),
                                dict(_members={'art:2': b'other'}), dict(label_raw='Şehir')])
def test_guard_title(kw):
    assert not parse('Şehir\nKanun N^: 1601\nKabul tarihi:' + TR_RUN, **kw)


@pytest.mark.parametrize('text', [RO_RUN + '\nArticolul 1\nAlt text.', RO_RUN.replace('Textul.', ''),
                                  RO_RUN.replace('(1)\nPrezenta metodologie.\n', ''),
                                  RO_RUN.replace('Prezenta metodologie.', 'va avea următorul cuprins:'),
                                  RO_RUN.replace('2', '4'), RO_RUN.replace('# Text', 'Articole'),
                                  RO_RUN.replace('Articolul 2', 'Articolul 2 se modifică'),
                                  RO_RUN.replace('Articolul 2', 'Articolul 1^1\nA.\nArticolul 2')])
def test_not_flat_text(text):
    assert not parse(text, RO, 'n:ro', 'text')


def test_no_estimated_numbers():
    assert not parse('Şehir\nKanun N^: 1601' + TR_RUN + '\nMadde 1 — W.')


FRAME = 'Kanun No: 1601\nKabul\ntarihi:\n1/12/1930\n'
BODY = 'Madde 1 — Hudut.\nMadde 2—Bu kanun.\nMadde 3 — Bu kanunu.'
SPACED = BODY.replace('2—Bu', '2— Bu')


@pytest.mark.parametrize('title,body', [
    (FRAME, BODY), (FRAME, SPACED.replace('3 — Bu', '3 —Bu')),
    (FRAME, SPACED.replace('1 — Hudut', '1 —İşbu')),
    (FRAME.replace(' No:', '\nNo:'), SPACED),
    (FRAME.replace(' No: ', '\nNo:\n'), BODY),
    (FRAME.replace(' No: ', '\nM: '), SPACED),
])
def test_compact(title, body):
    ps = parse(title + body)
    assert [p['kind'] for p in ps] == ['preamble', *(['provision'] * 3)]
    assert [p['label'] for p in ps[1:]] == ['Madde 1', 'Madde 2', 'Madde 3']
    assert [p['path'] for p in ps[1:]] == [['art:1'], ['art:2'], ['art:3']]


@pytest.mark.parametrize('kw', [dict(file='misc/as-enacted.txt'), dict(file=TR.replace('1601', '1602')),
                                dict(context=[]), dict(form=True), dict(join=True), dict(contents=True),
                                dict(reserved=True), dict(_members={'art:2': None}), dict(label_raw='1')])
def test_local_only(kw):
    assert not parse(FRAME + BODY, **kw)


@pytest.mark.parametrize('text', [
    FRAME + BODY.replace('2—Bu', '4—Bu'),
    FRAME + SPACED + '\nMadde 1—Bu kanun.',
    FRAME + SPACED + '\nMadde 5—Bu kanun.',
    FRAME + SPACED + '\n“\nMadde 4—Bu kanun.\n”',
    FRAME + BODY.replace('Madde 2', '“\nMadde 2') + '”',
    FRAME.replace('1601', '1602') + BODY,
    FRAME.replace(' No:', '\nNo:') + BODY.replace('Madde 2', 'Madde 4'),
    FRAME.replace(' No:', '\nNo:') + BODY + '\nMadde 4 —',
    FRAME + BODY.replace('Hudut.', '____.'),
])
def test_not_a_single_series(text):
    assert not parse(text)
