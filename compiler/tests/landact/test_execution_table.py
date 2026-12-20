"""Shared openings require layout-specific evidence for execution."""
import pytest

from compiler.frontends.landact import closing


@pytest.mark.parametrize('block', [
    ['## IN WITNESS WHEREOF the parties have signed.'],
    ['Given under my hand', 'this 12th day of May 2022.'],
    ['Ausgefertigt:', 'Bonn, 21. Mai 1993'],
    ['Nơi nhận:', 'Văn phòng'], ['CHỦ TỊCH', '---'],
    ['Nơi nhận: ' + 'Văn phòng; ' * 50],
    ['Ditetapkan di Jakarta', 'pada tanggal 11 Juli', '2020'],
    ['Publíquese y cúmplase.'], ['Dado en la ciudad de Córdoba.'],
    ['Fait à Paris, en deux exemplaires.'],
    ['En fe de lo cual, los delegados firman.'],
    ['Done at Geneva, 11 February 2002.'],
    ['Firmado en Roma, a 18 de mayo de 1998.'],
])
def test_opening(block):
    assert closing._execution(list(enumerate(block)), 0, block[0])


@pytest.mark.parametrize('block', [
    ['Given under my hand in the prescribed form.'],
    ['Ausgefertigt ist das Papier.'], ['Ausgefertigt:', 'im Auftrag'],
    ['Nơi nhận:'] + ['text'] * 60, ['BỘ TRƯỞNG'],
    ['Ditetapkan di dalam undang-undang.', 'pada tanggal yang ditetapkan.'],
    ['By order of the court the applicant shall apply before 2019.'],
    ['Done at the expense of the owner.'], ['Dada en garantía por el titular.'],
    ['Firmado en blanco por la parte.'], ['Je certifie les renseignements.'],
    ['Fait à défaut de demande expresse.'], ['Comuníquese el informe mensual.'],
])
def test_not_an_opening(block):
    assert not closing._execution(list(enumerate(block)), 0, block[0])


@pytest.mark.parametrize('lead', [
    'In witness whereof', 'En foi de quoi', 'En fe de lo cual',
    'Done at Geneva', 'Fait à Paris',
])
@pytest.mark.parametrize('sep', [' ', '\u00a0', '\u202f', '\u2009', '\u3000', '  ', '\t'])
def test_opening_view_does_not_move_cuts(monkeypatch, lead, sep):
    # Isolate the downstream guards even when the installed table still
    # recognises single spaces only. The opening must qualify in that table.
    body = 'Article 1. Règle applicable à la section ３.\n'.encode()
    tail = lead.replace(' ', sep) + ', on the first day of December in the year 2024.'
    lang = closing.execution_line(' '.join(tail.split()), closing._LANGS)
    assert lang
    monkeypatch.setattr(closing, 'execution_line', lambda text, langs: lang if text == tail else None)
    raw = body + tail.encode()
    _, cuts = closing.close_provision(raw, (0, len(raw)))
    assert [(kind, start, end) for kind, start, end, _ in cuts] == [('trailing', len(body), len(raw))]


def test_opening_view_keeps_physical_limit(monkeypatch):
    tail = 'Done at' + ' ' * 182 + 'Geneva, 2024.'
    monkeypatch.setattr(closing, 'execution_line', lambda text, langs: 'en')
    assert not closing._execution([(0, tail)], 0, tail)
