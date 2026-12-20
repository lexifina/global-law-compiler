"""Boundary composition: the shared heading sets are evidence, not all-caps heuristics."""
import pytest
from compiler.tests.landact.test_division_tails import close_provision, split


@pytest.mark.parametrize('tail', [
    '## 제3장 총칙', '## Hoofdstuk 3. De vergadering', 'CAPÍTULO PRIMERO\nDE LA LEY',
    '## Chapitre 2bis. - Les services', '## Subpart AB—Applications', 'BAB II KETENTUAN UMUM',
    '## Abschnitt 4\nSchlussbestimmungen', 'Záró rendelkezések',
    'CAPÍTULO III\nEL ACCESO A LOS EMPLEOS ' + 'DE LA ADMINISTRACIÓN ' * 8 + 'DEL PAÍS',
])
def test_shared_heading(tail):
    assert split('Art. 12. Texto.',tail) == ['head']


@pytest.mark.parametrize('tail', [
    'Schedule 1\n\nEuropean acts amending the order\n\nPart 1\nRegulations',
    'SCHEDULE\nArticles added to the order\nPart I\nArticles',
    'SCHEDULE 1\nCODE OF GOOD PRACTICE\nON THE HANDLING OF ANIMALS\nPART I: REQUIREMENTS\n[1] Text.',
    '_______________________\n\n   Reg. 2                   FORM A\n\n   (As substituted)\nChapter 88:02',
])
def test_scheduled_table_or_form(tail):
    assert split('Section 40. The Regulations apply.',tail) == ['annex']


@pytest.mark.parametrize('tail', [
    'CAPÍTULO II de la norma anterior.', '## Section 1. No vehicle shall remain.',
    'Hoofdstuk 2, eerste lid, van het besluit.', 'Schedule 1\ncontains information.\nPart 1 applies.',
    '## 제1장 총칙\n1. A clause.', '“Amendments\n## Hoofdstuk 3. De vergadering”',
    'Dado en garantía por el deudor.', 'Dada en prenda, la cosa debe restituirse.',
    'REQUIREMENTS\nSCHEDULE\nA schedule is filed.\nPart 1',
])
def test_no_new_cuts(tail):
    d = ('Art. 1. Texto.\n'+tail).encode()
    assert close_provision(d, (0,len(d))) == ((0,len(d)), [])


def test_furniture_after_caption():
    assert split('Art. 1. Texto.', 'CAPÍTULO II\nDO REGIME\n\nAssinado por 1 pessoa: A\n'
                 'Para verificar a validade das assinaturas, consulte o documento.') == ['head','trailing']


def test_furniture_inside_caption():
    assert split('Art. 1. Texto.', 'CAPÍTULO II\n\nAssinado por 1 pessoa: A\n'
                 'Para verificar a validade das assinaturas, consulte o documento.\n\n2\nDO REGIME') == [
                 'head','trailing','head']


def test_unclosed_quote_before_division():
    assert split('## MADDE 6\n“(p) (Ek: MK- 1) Uygulama.\nYazışma sağlamak.',
                 'ÜÇÜNCÜ BÖLÜM\nSon Hükümler') == ['head']


def test_announcement_after_transitional_clause():
    assert split('Art. 4. Texto.', 'TRANSITORIOS\nPRIMERO.- Se deroga.\nDado en el recinto oficial de cabildo '
                 'en sesión del día 12 de junio de 2024.') == ['head','disp','trailing']


def test_dated_place_after_regional_disposition():
    assert split('Art. 4. Texto.', 'Disposición final única. Entrada en vigor\n\nVigencia.\n\n'
                 'Santiago de Compostela, 8 de abril de 2019\nSecretaría') == ['disp','trailing']


def test_galician_dispositions():
    assert split('Art. 4. Texto.', 'Disposición adicional única. Obxecto\nTexto.\n\n'
                 'Disposición derradeira primeira. Desenvolvemento\nTexto.\n\n'
                 'Disposición derradeira segunda. Entrada en vigor\nTexto.\n\n'
                 'Santiago de Compostela, 8 de abril de 2019\nSecretaría') == ['disp']*3 + ['trailing']


@pytest.mark.parametrize('tail', ['São Miguel do Oeste –SC, 05 de dezembro de 2019.',
                                  'Dado en el recinto oficial de cabildo del Ayuntamiento, en sesión\n'
                                  'ordinaria del día 12 de junio de 2025.'])
def test_wrapped_or_punctuated(tail):
    assert split('Art. 2. Texto.', tail) == ['trailing']


def test_execution_after_unterminated_effective_date():
    body = 'Art. 17. Redação:\n“Art. 11. Esta Lei entra em vigor na data de sua publicação.'.encode()
    tail = 'Água Doce, 06 de março de 2018.\nPrefeito'.encode()
    data = body + b'\n\n' + tail
    assert close_provision(data, (0, len(data))) == (
        (0, len(body)), [('trailing', len(body)+2, len(data), {})])


@pytest.mark.parametrize('tail', [
    '“Art. 11. Esta Lei entra em vigor na data de sua publicação.\n\nÁgua Doce, 06 de março de 2018.\nPrefeito”',
    '“(p) (Ek: MK- 1) Bölüm.\nÜÇÜNCÜ BÖLÜM\nSon Hükümler”',
    'Section 22. This is an operative sentence.', 'Section 2.32.010 General provisions',
    'Assinado por 1 pessoa: A\nO contrato será válido.',
    '## 제3장 총칙\n(1) The order is published.',
    'A disposição\nDisposición final tercera. Texto.',
])
def test_no_extended_cuts(tail):
    d = ('Art. 1. Texto.\n'+tail).encode()
    assert close_provision(d, (0,len(d))) == ((0,len(d)), [])
