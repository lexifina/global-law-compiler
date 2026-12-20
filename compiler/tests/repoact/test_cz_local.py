"""Printed municipal decisions, including noisy register transcriptions."""
import pytest

from .test_shared_boundaries import _nodes


def _cz(*lines):
    return _nodes('\n\n'.join(['Zastupitelstvo obce vydává tuto vyhlášku:', *lines]),
                  unit='l:cz', lang='cs')[0]


def labels(rows, kind='provision'):
    return [n.get('label_raw') for n, _ in rows if n['kind'] == kind]


@pytest.mark.parametrize('a,b,c,end', [
    ('Článek 1', 'Článek  2', 'Článek 3', 'Účinnost'),
    ('ČI. 1', 'ČI. 2', 'čI. 3', 'Učinnost'),
    ('Čl. 1', 'či. 2', 'Cl. 3', 'Závěrečná ustanovení'),
    ('âl. 1', 'âl. 2', 'âl. 3', 'Závûreãná ustanovení'),
    ('### Článek 1', 'Článek 2', '### Článek 3', 'Účinnost'),
])
def test_municipal_articles_long_inline(a, b, c, end):
    rows = _cz(a + ' Vymezení pojmů', 'První.', b + ' Pravidla ' + 'Druhý odstavec. ' * 14,
               c + ' ' + end, 'Platí od vydání.')
    assert labels(rows) == [x.removeprefix('### ') for x in (a, b, c)]


def test_merged_rate_and_title():
    rows = _cz('Článek 1 Sazba poplatku', 'Tři sazby 100 Kč 200 Kč Článek 2 Osvobození',
               'Dále se osvobozuje.', 'Článek 3 Účinnost', 'Do konce roku.')
    assert labels(rows) == ['Článek 1', 'Článek 2', 'Článek 3']
    assert any(t.startswith('Článek 2 Osvobození') for n, t in rows if n['kind'] == 'provision')


@pytest.mark.parametrize('link', ['k obecně závazné vyhlášce č.1/2020',
                                  'k nařízení AOPK ČR č. 2/2017 Seznam položek'])
def test_printed_attachments(link):
    rows = _cz('Čl. 1 Pravidla', 'Tato vyhláška platí.', 'Čl. 2 Účinnost', 'Platí od vydání.',
               'Příloha č. 1 ' + link, 'První část.', 'Příloha č. 2 ' + link, 'Druhá část.')
    assert labels(rows, 'annex') == ['Příloha č. 1', 'Příloha č. 2']


def test_quoted_repeal_not_in_series():
    rows = _cz('### Čl. 1', 'Dosavadní ustanovení se mění:',
               'Čl. 7 Navýšení poplatku se zrušuje v celém znění.',
               'Čl. 8 Odpovědnost se zrušuje v celém znění.', '### Čl. 2', 'Účinnost')
    assert labels(rows) == ['Čl. 1', 'Čl. 2']


def test_damaged_marks_do_not_supply_unprinted_ordinals():
    rows = _cz('čl. t 1. Obec', 'čl. s Sazba', 'čl. n', 'První.', 'čl. s Osvobození',
               'čl. ts zrušovací ustanovení', 'čl. tn Úěinnost')
    assert not labels(rows)
    assert any(n['kind'] == 'unparsed' and t.startswith('čl. t ') for n, t in rows)


def test_damaged_first_label_before_effective_date():
    rows = _cz('cI I', 'Na základě dohody.', 'ČI. 2 Učinnost', 'Tato vyhláška nabývá účinnosti.')
    assert labels(rows) == ['ČI. 2']
    assert any(n['kind'] == 'unparsed' and t.startswith('cI I') for n, t in rows)


def test_ocr_damaged_gap_not_part_of_preceding_article():
    rows = _cz('či. 1 Stanovení', 'Pravidla obce.', 'cx o', 'I. Podmínky',
               '[nerozpoznaný text]', 'Další text.', 'čI. 3 Účinnost', 'Vyhlášení.')
    assert labels(rows) == ['či. 1', 'čI. 3']
    assert any(n['kind'] == 'unparsed' and t.startswith('cx o') for n, t in rows)


def test_reserve_mark_damage_does_not_imply_section_numbers():
    rows = _cz('81 Vymezení přírodní rezervace', '82 Předmět ochrany',
               '83 Bližší ochranné podmínky', '84 Zrušovací ustanovení', '85 Účinnost',
               'Toto nařízení nabývá účinnosti.', 'Příloha č. 1 k nařízení č. 2/2018')
    assert not labels(rows)
    assert len(labels(rows, 'unparsed')) == 5
    assert labels(rows, 'annex') == ['Příloha č. 1']


def test_dangling_reference_not_a_series():
    rows = _cz('Čl. 1 Pravidla', 'či. 5 Osvobození podmínky stanoví samostatně.',
               'Čl. 2 Účinnost', 'Zde.')
    assert 'či. 5' not in labels(rows)


_EFFECT = 'Tato vyhláška nabývá účinnosti dnem 1. 1. 2020.'


def _last(*tail):
    return _cz('Čl. 1 Pravidla', 'Ustanovení obce.', 'Čl. 2 Účinnost', *tail)


@pytest.mark.parametrize('signed', [
    ['| X v. r. starostka | Y v. r. místostarostka |'],
    ['| X v.r. primátor | Y v.r. náměstek primátora |'],
    ['| Mgr. X v. r. | | Ing. Y v. r. |', '| starosta | | místostarosta |'],
    ['| __________ | __________ |', '| X v.r. místostarosta | Y v.r. starostka |'],
    ['…………… ……………', 'X v. r. Y v. r.', 'starosta místostarosta'],
    ['Ing. X v.r. Y v.r.', 'místostarostka obce starostka obce'],
    ['X v. r.', 'starosta', 'Y v. r.', 'místostarosta'],
    ['JUDr. X Ing. Y místostarosta starosta'],
    ['.','..................................', 'X', '...................', 'Y', 'starosta', 'místostarosta'],
    ['_____ _____ Ing. X Y v.r.', 'místostarosta starosta obce'],
    ['X v.r. primátor města', 'Ing. Y v.r. náměstek primátora města'],
])
def test_paired_offices_and_publisher_notes(signed):
    note = '<sup>1)</sup> § 10 zákona o místních poplatcích'
    rows = _last(_EFFECT, *signed, 'Vyvěšeno na úřední desce dne: 1.1.2020', note)
    assert [n['kind'] for n, _ in rows[-2:]] == ['furniture', 'note']
    assert rows[-2][1].startswith(signed[0]) and rows[-1][1] == note
    assert labels(rows) == ['Čl. 1', 'Čl. 2']


@pytest.mark.parametrize('signed', [
    '………………………… ……………… Bc. X Ing. Y místostarosta starostka',
    '...................... .................. X Y místostarosta starosta',
    'Ing. X Mgr. Y starosta města Z místostarosta města Z',
    'RNDr. X , v. r . primátor města Z Ing. Y, v. r. 1. náměstek primátora města Z',
])
def test_inline_paired_offices(signed):
    rows = _last(_EFFECT + ' ' + signed, 'Vyvěšeno: 3.1.2020', 'Sejmuto:')
    assert labels(rows) == ['Čl. 1', 'Čl. 2']
    assert rows[-1][0]['kind'] == 'furniture' and rows[-1][1].startswith(signed)


def test_inline_citations_before_execution():
    note = '1)§ 34 zákona č. 1/2000 Sb., ve znění pozdějších předpisů. 2)Zákon č. 2/2000 Sb.'
    signed = 'Ing. X v. r. Y v. r. místostarosta starosta Vyvěšeno: 2. 5. 2011 Sňato: 20. 5. 2011'
    rows = _last(_EFFECT.rstrip('.') + ' ' + note + ' ' + signed)
    assert [n['kind'] for n, _ in rows[-2:]] == ['note', 'furniture']
    assert rows[-2][1].rstrip() == note and rows[-1][1] == signed


@pytest.mark.parametrize('tail', [
    ['Starosta a místostarosta vydají oznámení.'],
    ['(3) Starosta místostarosta', 'Vyvěšeno bude rozhodnutí.'],
    ['Starosta', 'místostarosta', 'Čl. 3 Pravidla', 'Oddíl.'],
    ['| starosta | místostarosta |', 'Obec zajistí provádění.'],
    ['Starosta místostarosta jsou oprávněni jednat.'],
])
def test_offices_in_body_remain(tail):
    rows = _last(_EFFECT, *tail)
    assert not labels(rows, 'furniture')


def test_repeated_regional_folios_after_effective_date():
    a = 'Částka 2/2012 Věstník právních předpisů Ústeckého kraje Strana 44'
    b = 'Strana 45 Věstník právních předpisů Ústeckého kraje Částka 2/2012'
    rows = _last(_EFFECT, a, b)
    assert rows[-1][0]['kind'] == 'furniture' and rows[-1][1].startswith(a)


def test_trailing_citations_with_joined_section_mark():
    rows = _last(_EFFECT, 'Mgr. X, MBA. v.r.', 'starosta', 'Y, v.r.', 'místostarosta', '11§ 14a zákona')
    assert rows[-2][0]['kind'] == 'furniture' and rows[-2][1].startswith('Mgr.')
    assert rows[-1][0]['kind'] == 'note' and rows[-1][1].startswith('11§')


def test_inline_execution_and_reference_list():
    rows = _last(_EFFECT + ' RNDr. X , v. r . primátor města Z Ing. Y, v. r. 1. náměstek primátora města Z',
                 '54', 'ODKAZY', '1) § 3 zákona')
    assert rows[-2][0]['kind'] == 'furniture' and rows[-2][1].startswith('RNDr.')
    assert rows[-1][0]['kind'] == 'note' and rows[-1][1].startswith('ODKAZY')


def test_printed_citation_then_regional_signatures():
    rows = _last('Toto naﬁízení nab˘vá úãinnosti patnáct˘m dnem.', r'1\) § 45 zákona',
                 'Ing. X v. r. hejtman', 'Ing. Y v. r. námûstek hejtmana')
    assert [n['kind'] for n, _ in rows[-2:]] == ['note', 'furniture']
    assert rows[-2][1].startswith('1') and rows[-1][1].startswith('Ing.')
