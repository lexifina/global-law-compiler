"""Execution matter belongs to a closing sibling, not the last article."""
import pytest

from compiler.frontends.landact.closing import close_provision


@pytest.mark.parametrize('tail', [
    'Brasília, em 11 de novembro de 1960; 139º da Independência e 72º da República.',
    'Ouro Preto, Patrimônio Cultural Mundial, 27 de maio de 2021, trezentos e nove anos.',
    'Dada en la Sala de Sesiones del Honorable Concejo Deliberante de la ciudad de San\n'
    'Francisco, a los cinco días del mes de setiembre del año dos mil dos.-',
    'Fait à Gbadolite, mars 2023\nPour le Gouverneur de province',
    'Fait à Paris, le 12 mars 2023',
])
def test_dated_close(tail):
    text = 'Art. 10\nDisposición final.'.encode()
    data = text + b'\n\n' + tail.encode()
    assert close_provision(data, (0, len(data))) == ((0, len(text)), [('trailing', len(text)+2, len(data), {})])


def test_inline_execution():
    text = 'Article 7 : Le présent acte sera publié.'.encode()
    tail = 'En foi de quoi, ont apposé leur signature au bas du présent Acte.\n\nPour la République du Bénin'
    data = text + b' ' + tail.encode()
    assert close_provision(data, (0, len(data))) == ((0, len(text)), [('trailing', len(text)+1, len(data), {})])


@pytest.mark.parametrize('text', [
    'Article 3. Le formulaire comprend :\n\n« Fait à Paris, le 12 mars 2023 ».',
    'Art. 8º\n\nBrasília, em 11 de novembro de 1960, não era sede do órgão.',
    'Article 3. En foi de quoi, un document sera remis.',
])
def test_body(text):
    data = text.encode()
    assert close_provision(data, (0, len(data))) == ((0, len(data)), [])
