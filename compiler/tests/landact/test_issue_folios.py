"""The printed regional header interrupts, but does not replace, enacted words."""
import pytest

from .test_adapter import rec, all_pass
from .test_corekeys import build, ids


GAP = 'Pierwsza część wiersza tekstu      Następna część innej kolumny\n' * 32


def header(i):
    return f'    Dziennik Urzędowy\n Województwa Podkarpackiego Nr 194    - {i} -      Poz.3512'


def sample(headers):
    x, y, z, w, last = headers
    return (f'Wstęp.\n{x}\nZasady.\n## § 1.\nUchwala\n{y}\nsię.\n## § 2.\nTekst.\n{GAP}{z}\n'
            f'Dalszy tekst.\n## § 3.\nKoniec.\nUZASADNIENIE\nUwagi.\n{w}\nDalsze uwagi.\n{last}\n')


def emit(text, unit='l:pl-test'):
    b, _ = build([(rec('r', unit=unit), text.encode())])
    all_pass(b)
    return list(b.rows('node')), {o['address']: o['pexpr'] for o in b.rows('occurrence')}


def folios(rows, text):
    return [text.encode()[a:z].decode() for n in rows if n.get('ext', {}).get('role') == 'folio'
            and n['kind'] == 'furniture' for _, a, z, _ in n['segments']]


@pytest.mark.parametrize('name,dash,suffix', [
    ('Podkarpackiego Nr 194', '-', 'Poz.3512'), ('Podkarpackiego', '-', 'Poz. 3512 i 3513'),
    ('Lubelskiego Nr 26', '–', 'Poz.'), ('Lubelskiego Nr 26', '–', ''),
])
def test_running_headers_in_preamble_article_columns_and_explanation(name, dash, suffix):
    headers = [header(i).replace('Podkarpackiego Nr 194', name).replace('-', dash).replace('Poz.3512', suffix)
               for i in range(1986, 1991)]
    text = sample(headers)
    rows, keys = emit(text)
    assert folios(rows, text) == [h.strip() for h in headers]
    assert keys['par:1'] == ids.pexpr_key('Uchwala się.')
    assert keys == emit(sample([''] * 5))[1]
    for n in rows:
        if n['kind'] not in {'instrument', 'division', 'furniture'}:
            assert all(b'Dziennik' not in text.encode()[a:z] for _, a, z, _ in n['segments'])


@pytest.mark.parametrize('changed', [
    lambda h: h.replace('194', '195'), lambda h: h.replace('Podkarpackiego', 'Lubelskiego'),
    lambda h: h.replace('1988', '1987'), lambda h: h.replace('-', '–'),
    lambda h: h + ' cytowany', lambda h: 'Dziennik Urzędowy\n' + h,
])
def test_uncertain_or_discontinuous_middle_does_not_bridge(changed):
    headers = [header(i) for i in range(1986, 1991)]
    headers[2] = changed(headers[2])
    text = sample(headers)
    assert not folios(emit(text)[0], text)


def test_other_jurisdiction_and_non_columnar():
    text = sample([header(i) for i in range(1986, 1991)])
    assert not folios(emit(text, 'l:de-test')[0], text)
    assert not folios(emit(text.replace(GAP, ''))[0], text)


@pytest.mark.parametrize('following', [GAP, 'UCHWAŁA Nr 19/07\nRADY MIEJSKIEJ\nNa podstawie ustawy.\n'])
def test_column_and_next_instrument_boundaries_never_bisect_confirmed_folio(following):
    headers = [header(i).replace('    -', '                             -') for i in range(1986, 1991)]
    text = sample(headers).replace('się.\n', following)
    rows, keys = emit(text)
    assert folios(rows, text) == [h.strip() for h in headers]
    assert keys['par:1'] == ids.pexpr_key('Uchwala')


def test_folio_alone_before_first_paragraph_is_not_a_preamble():
    headers = [header(i) for i in range(1986, 1991)]
    text = sample(headers).replace('Wstęp.\n', '').replace('Zasady.\n', '')
    rows, _ = emit(text)
    assert folios(rows, text) == [h.strip() for h in headers]
    assert not any(n['kind'] == 'preamble' for n in rows)


def test_wide_running_head_is_not_columnar_prose():
    headers = [header(i).replace('    -', '                             -') for i in range(1986, 1991)]
    rows, keys = emit(sample(headers).replace('się.\n', 'się.\n' + GAP))
    assert keys['par:1'] == ids.pexpr_key('Uchwala się.')
