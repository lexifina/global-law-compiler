"""Ruling topics and the court's own orders. Minimal excerpts, no party data."""
import pytest
from compiler.tests.courts2.test_topic_wrap import labels
from compiler.tests.courts2.test_printed_labels import check, HR, TR


@pytest.mark.parametrize('topics,prose', [
    (['ATLETA PROFISSIONAL DE FUTEBOL. CESSÃO TEMPORÁRIA. RESPONSABILIDADE DO CLUBE CEDENTE\n'
      'PELO RECOLHIMENTO DO FGTS'], 'Insurge-se o Reclamado ...'),
    (['I) AGRAVO DE INSTRUMENTO', '1) TRANSCENDÊNCIA POLÍTICA – RESPONSABILIDADE SUBSIDIÁRIA'],
     'Tratando-se ...'),
    (['2.1. PRELIMINAR DE NULIDADE POR NEGATIVA DE PRESTAÇÃO JURISDICIONAL. ALEGAÇÃO GENÉRICA.\n'
      'DESCUMPRIMENTO DO ART. 896, § 1º-A, III e IV, da CLT'], 'Conforme relatado, ...'),
    (['REGIME 12 X 36 - HORAS EXTRAS HABITUAIS - SÚMULA Nº 85, IV, DO TST\n\n-\n\nINAPLICABILIDADE'],
     'Eis ...'),
])
def test_ruling_topic(topics, prose):
    result = labels('\n\n'.join([*topics, prose]))
    for topic in topics:
        assert result.get(topic) == 'heading'
    assert result[prose] == 'paragraph'


def test_quoted_questions_with_mixed_delimiters():
    text = HR.replace('Prvostupanjskom', '''1. Navodi glase:

„1. Da li se ... polici?

2. Da li su ništetne odredbe ... uplate premije?" pozivajući se na ... („Narodne novine“ br. ...).

2. Na prijedlog nije odgovoreno.

3. Prvostupanjskom''')
    check('hr-vsrh', text, {'1. Navodi': '1.', '2. Na prijedlog': '2.', '3. Prvostupanjskom': '3.'})


RESULT = TR + 'KARAR SONUCU:\nAçıklanan nedenlerle;\n'


def test_order_after_unmarked_disposition():
    check('tr-danistay', RESULT + '''Davanın ... kararının BOZULMASINA,
2. Yeniden bir karar verilmek üzere dosyanın ... karar verildi.
''', {'2. Yeniden': '2.'})


@pytest.mark.parametrize('gap', ['…', ' …', '….'])
def test_redacted_order(gap):
    check('tr-danistay', RESULT + f'''1.Temyiz isteminin reddine,
2{gap} Bölge İdare Mahkemesi ... kararının ONANMASINA,
3. 2577 sayılı ... karar verildi.
''', {'1.Temyiz': '1.', '2' + gap: '2', '3. 2577': '3.'})


def test_inline_order_not_reference():
    check('tr-danistay', RESULT + '''1. Davalının temyiz isteminin reddine,
2. Dava konusu 3. İdare Mahkemesi kararının ONANMASINA, 3. Temyiz giderlerinin istemde bulunan üzerinde bırakılmasına,
4. Dosyanın anılan Mahkeme'ye gönderilmesine,
5. 2577 sayılı ... karar verildi.
''', {'1. Davalının': '1.', '2. Dava': '2.', '3. Temyiz': '3.', '4. Dosyanın': '4.', '5. 2577': '5.'})


def test_interrupted_topic_number():
    topic = '1. NULIDADE. 2\n\n.\n\nTURNOS ININTERRUPTOS DE REVEZAMENTO. 3) INTERVALO INTRAJORNADA'
    assert labels(topic + '\n\nTrata-se de recurso.')[topic] == 'heading'


def test_wrapped_chamber_not_order():
    check('tr-danistay', RESULT + '''1.Temyiz isteminin reddine,
2… Bölge İdare Mahkemesi
3. Vergi Dava Dairesinin … kararının ONANMASINA,
3. 2577 sayılı ... karar verildi.
''', {'1.Temyiz': '1.', '2…': '2', '3. 2577': '3.'})


def test_hr_furniture_not_arithmetic():
    from compiler.frontends.courts2 import common, rules_hr
    src = HR.replace('Prvostupanjskom', '-2 -\n\n-2 -3 = -5\n\nPrvostupanjskom').encode()
    us, result = common.segment(src, rules_hr, {'court_id': 'hr-vsrh'})
    kinds = {t: k for (_, _, t), (_, k) in zip(us, result['labels'], strict=True)}
    assert kinds['-2 -'] == 'note'
    assert kinds['-2 -3 = -5'] == 'paragraph'
