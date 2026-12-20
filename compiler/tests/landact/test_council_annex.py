"""A county decision and the regulations printed behind its execution table."""
import pytest
from .test_adapter import all_pass, bundle, rec


SEAL = '\nPREȘEDINTE,\n\nSECRETAR GENERAL AL JUDEŢULUI,\n\n'
COVER = '''
 Anexa nr.{}
 la Hotărârea nr.20/22.04.2024
 a Consiliului Județean Exemplu

 REGULAMENT DE ORGANIZARE ŞI FUNCŢIONARE
 CENTRU
'''
BODY = '''# Hotărâre

F-PG 15.07      1

## Art.1.

Art.1. Se aprobă regulamentul.

## Art.2.

Art.2. Comunicarea deciziei.
''' + SEAL + '''PROCEDURI ADMINISTRATIVE OBLIGATORII, ulterioare adoptării

Data publicării

F-PG 15.07      2
''' + COVER.format(1) + '''
F-PG 15.07      3

## ARTICOLUL 1

 ARTICOLUL 1
 Definiţie
 (1) Regulamentul stabileşte condiţiile.

## ARTICOLUL 2

 ARTICOLUL 2
 Beneficiarii serviciilor sociale
 (6) Beneficiarii:
 c) prima categorie;
F-PG 15.07      4
 c) a doua categorie.
''' + SEAL + COVER.format(2) + '''
1. Scopul
F-PG 15.07      5
2. Organizare
''' + SEAL.replace('\n\nSECRETAR', '\n    SECRETAR')


def read(text=BODY, unit='s:ro-test'):
    data = ('---\ntitle: Hotărâre\n---\n\n' + text).encode()
    store, _ = bundle([(rec('a', unit=unit), data)])
    all_pass(store)
    return [(n, b'\n'.join(data[a:b] for _, a, b, _ in n['segments']).decode()) for n in store.rows('node')]


def test_main_and_attached_series_have_separate_addresses():
    rows = read()
    first, second = [(n, t) for n, t in rows if n['kind'] == 'annex']
    assert [n['label_raw'] for n, t in (first, second)] == ['Anexa nr.1', 'Anexa nr.2']
    main, last, a, b = [(n, t) for n, t in rows if n['kind'] == 'provision']
    assert a[0]['parent_key'] == b[0]['parent_key'] == first[0]['node_key']
    assert last[0]['ext']['path'] == ['art:2'] and 'Comunicarea' in last[1]
    assert b[0]['ext']['path'] == ['ann:1', 'art:2'] and b[1].count('c) ') == 2
    assert '2. Organizare' in second[1]
    assert all('PREȘEDINTE' not in t for n, t in (last, b, second))
    assert any('Beneficiarii serviciilor' in t and n['parent_key'] == b[0]['node_key']
               for n, t in rows if n['kind'] == 'heading')
    assert any(n['kind'] == 'note' and 'PROCEDURI' in t for n, t in rows)


def test_separated_caption_and_both_printed_items():
    rows = read(BODY.replace('\n Beneficiarii serviciilor', '\n\n Beneficiarii serviciilor'))
    assert any(t == 'Beneficiarii serviciilor sociale' and n['kind'] == 'heading' for n, t in rows)


def test_numbered_form_footers_are_not_law():
    rows = read()
    assert [n['kind'] for n, t in rows if 'F-PG' in t and n['kind'] != 'instrument'
            and not (n['kind'] == 'annex' and n['label_raw'] == 'Anexa nr.1')] == ['furniture'] * 5


@pytest.mark.parametrize('old,new', [(' ARTICOLUL 2\n Beneficiarii', ' ARTICOLUL 3\n Beneficiarii'),
                                     ('1. Scopul', '1-a Scopul'),
                                     ('ARTICOLUL 2', 'ARTICOLUL 4'), ('Anexa nr.2', 'Anexa nr.3'),
                                     ('Anexa nr.2\n la Hotărârea nr.20', 'Anexa nr.2\n la Hotărârea nr.21'),
                                     ('PROCEDURI ADMINISTRATIVE', 'DATE'), ('PREȘEDINTE,', 'Text')])
def test_require_consistent_display_echo_and_both_covers(old, new):
    assert old in BODY
    assert not any(n.get('ext', {}).get('path') == ['ann:1', 'art:1'] for n, _ in read(BODY.replace(old, new)))


def test_scoped_to_council_layout():
    assert not any(n.get('ext', {}).get('path') == ['ann:1', 'art:1'] for n, _ in read(unit='s:es-test'))


def test_a_gap_in_page_numbers_is_not_a_proven_run():
    rows = read(BODY.replace('15.07      4', '15.07      9'))
    assert not any(n.get('ext', {}).get('role') == 'folio' and 'F-PG' in t for n, t in rows)
