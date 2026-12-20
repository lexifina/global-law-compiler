"""Column prints: lower-case statute citations vs explicit paragraph displays."""
import pytest

from .test_ordinals import read
from .test_series import paths


@pytest.mark.parametrize('cite', [
    'art. 47 § 4a ustawy z dnia 29 sierpnia 1997 r. – Ordynacja',
    'art. 47§ 4a ustawy z dnia 29 sierpnia 1997 r.',
    'art. 28 § 4 i art. 47 § 4a ustawy z dnia 29 sierpnia 1997 r.',
    'art. 6a 11 ustawy z dnia 15 listopada 1984 r.',
])
def test_statute_reference_does_not_displace_resolution(cite):
    text = f'Na podstawie\n{cite}\n## § 1.\nTekst w\n{cite}\n## § 2.\nTekst.\n## § 3.\nTekst.'
    assert paths(text, 'pl') == ['par:1', 'par:2', 'par:3']
    assert [l for k, l, _ in read('l:pl-test', text) if k == 'provision'] == ['§ 1.', '§ 2.', '§ 3.']


@pytest.mark.parametrize('prefix', ['Art.', 'art.'])
def test_statute_in_operative_text(prefix):
    text = (f'{prefix} 1. Zgodnie z art. 47 § 4a ustawy z dnia 20 maja 2000 r.\n'
            f'## § 1.\nTekst.\n## § 2.\nTekst.\n{prefix} 2. Cel.\n## § 1.\nTekst.')
    assert paths(text, 'pl') == ['art:1', 'art:2']


ISSUE = 'DZIENNIK URZĘDOWY\nWOJEWÓDZTWA PODKARPACKIEGO\nTREŚĆ:\nPoz.:\nUCHWAŁY RAD MIEJSKICH:\n'
TITLES = ['§ 1.', '§ 2.', '§ 3.', '§    7.', '§    4.', '§ 5.', '§ 6.', '§ 7.', '§ 8.']


def printed(prefix=ISSUE, body='1.    Zawarcie umowy.', unit='l:pl-test'):
    rows = read(unit, prefix + '\n'.join('## ' + t + '\n' + body for t in TITLES))
    return [l for k, l, _ in rows if k == 'provision']


def test_explicit_two_column_out_of_order_labels_in_issue():
    assert printed() == TITLES


@pytest.mark.parametrize('prefix,body,unit', [
    ('', '1. Zawarcie umowy.', 'l:pl-test'),
    (ISSUE, '1. Zawarcie umowy.', 'l:de-test'),
    (ISSUE, 'ust. 1 pkt 3', 'l:pl-test'),
    (ISSUE.replace('TREŚĆ:', ''), 'Tekst.', 'l:pl-test'),
])
def test_no_repair_without_issue_and_body(prefix, body, unit):
    assert not any('    ' in s for s in printed(prefix, body, unit) if s)


FIRST = '## § 1.\nTekst.\n## § 2.\nTekst.\nUZASADNIENIE\nUwagi.\n'
ACT = ('UCHWAŁA Nr XXIX/169/08\nRADY MIEJSKIEJ W DUKLI\nz dnia 11 grudnia 2008 r.\n'
       'Na podstawie art. 7\n## § 1.\nTekst.\n## § 2.\nTekst.')


@pytest.mark.parametrize('authority', ['RADY MIEJSKIEJ W DUKLI', 'RADY POWIATU DĘBICKIEGO'])
def test_journal_in_same_chunk_ends_explanation(authority):
    rows = read('l:pl-test', FIRST + ISSUE + ACT.replace('RADY MIEJSKIEJ W DUKLI', authority))
    assert [l for k, l, _ in rows if k == 'provision'] == ['§ 1.', '§ 2.'] * 2
    assert any(t == 'Uwagi.' for k, l, t in rows if k == 'note')
    assert any(t.startswith(ISSUE) for k, l, t in rows if k == 'preamble')


@pytest.mark.parametrize('prefix,act,unit', [
    ('', ACT, 'l:pl-test'),
    (ISSUE, ACT.replace('RADY ', 'rady '), 'l:pl-test'),
    (ISSUE, ACT.replace('UCHWAŁA Nr', 'UCHWAŁA z dnia'), 'l:pl-test'),
    (ISSUE, ACT, 'l:de-test'),
    (ISSUE.replace('TREŚĆ:', ''), ACT, 'l:pl-test'),
])
def test_explanation_continues_without_new_journal_and_act(prefix, act, unit):
    rows = read(unit, FIRST + prefix + act)
    assert [l for k, l, _ in rows if k == 'provision'] == ['§ 1.', '§ 2.']
