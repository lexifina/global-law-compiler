"""A division title, execution formula or transitory series is not part of an earlier provision."""
import pytest
from compiler.frontends.landact.closing import close_provision


def split(body, tail):
    b = body.encode()
    data = b + b'\n' + tail.encode()
    own, pieces = close_provision(data, (0, len(data)))
    assert data[slice(*own)] == b
    assert pieces[0][1] == len(b)+1
    assert pieces[-1][2] == len(data)
    assert b''.join(data[s:e].replace(b'\n',b'') for _,s,e,_ in pieces) == tail.replace('\n','').encode()
    return [kind for kind,*_ in pieces]


@pytest.mark.parametrize('tail', [
    'CAPÍTULO II\nDOS PRINCÍPIOS DE GESTÃO',
    'Capítulo 2. ACCESO A LOS SERVICIOS',
    'TITULO IV\n\nDE LAS SOLICITUDES\nCAPÍTULO I\nPresentación',
    'Sección 2.ª\nOrdenación del Programa',
    'CAPÍTULO II — DA APLICAÇÃO',
    'CAPITULO ÚNICO\nLA JUNTA GENERAL',
    'İKİNCİ BÖLÜM\nTeşkilat',
    'PART 2—ESTABLISHMENT OF OFFICES\nDivision 1—Establishment',
    '第5章　管理',
])
def test_bare_division(tail):
    assert split('Article 1\nTexte.', tail) == ['head']


@pytest.mark.parametrize('tail', [
    'CAPÍTULO II de outra lei.',
    'Part 7, Division 3 is deleted.',
    'CAPÍTULO II\nOs direitos e deveres são definidos por lei.',
    '“Art. 2\nCAPÍTULO III\nDA CONTRATAÇÃO”',
    'Art. 1º\nREGÍSTRESE, comuníquese al Departamento Ejecutivo.',
    '### Artículo 2º.-\nComuníquese y cúmplase.',
    'PART II\nPRELIMINARY\n1. More text.',
    '第5章の規定による。',
    'PART I\nTHE COMPANY\nThe company shall give notice.',
])
def test_other(tail):
    d = tail.encode() if tail.startswith(('Art.', '#')) else ('Art. 1º\nTexto.\n'+tail).encode()
    assert close_provision(d, (0,len(d))) == ((0,len(d)), [])


@pytest.mark.parametrize('tail', [
    'Zaragoza, 5 de julio de 2012.',
    'Bad Krozingen, den 09.12.2025\nBürgermeister',
    'Schwieberdingen, den 12. November 2025',
    'COMUNÍQUESE Y CÚMPLASE.\nMinistro',
    'Gabinete do Prefeito Municipal,\nConceição do Coité, 03 de agosto de 2022.',
    'Dado en la residencia del Poder Ejecutivo Federal a los catorce días del mes de julio.',
    'Santiago de Compostela, 19 de novembro de 2018\nSecretaría',
])
def test_date(tail):
    assert split('Art. 2º\nEntra em vigor.', tail) == ['trailing']


def test_annex_follows_execution():
    assert split('Article V. Text.', 'IN WITNESS WHEREOF, the undersigned executed this.\n'
                 'DONE at London\nANNEX.   MODIFICATIONS\nCHAPTER I.\nText.') == ['trailing','annex']


def test_transitories():
    assert split('ARTÍCULO 11. Texto.', 'TRANSITORIOS\nPRIMERO. Publíquense.\nSEGUNDO. Se publica.') == [
        'head','disp','disp']
