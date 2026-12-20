"""Physical topic boundaries and the two lower-case ordinal indicators."""
import pytest
from compiler.frontends.courts2 import common as c, rules_br_tst as br


def labels(body):
    d = ('ACÓRDÃO\nVistos, relatados os autos.\nÉ o relatório.\nVOTO\n2. MÉRITO\n'
         + body + '\nISTO POSTO\nACORDAM os julgadores.').encode()
    units, result = c.segment(d, br, {'court_id': 'br-tst'})
    assert b''.join(d.split()) == b''.join(b''.join(d[a:b].split()) for a, b, _ in units)
    assert all(d[a:b] == w.encode() for a, b, w in units)
    return {w: k for (_, _, w), (s, k) in zip(units, result['labels'], strict=True) if s == 'reasoning'}


@pytest.mark.parametrize('gap', ['\n', '\n\n'])
@pytest.mark.parametrize('start,wrap', [
    ('2.1. CONDIÇÕES DE TRABALHO.', 'NR-16 DA PORTARIA Nº 3.214/78.'),
    ('2.1 – TRANSCENDÊNCIA. DIREITO DE AÇÃO.', 'RESOLUÇÃO Nº 185/2017 DO TRIBUNAL.'),
    ('RESPONSABILIDADE SUBSIDIÁRIA. ARTIGO 71, §', '1º, DA LEI 8.666/1993.'),
    ('HONORÁRIOS ADVOCATÍCIOS. RECURSO DA', '1ª RECLAMADA. LEI Nº 9.099/95.'),
])
def test_printed_ordinals(gap, start, wrap):
    topic = start + gap + wrap
    result = labels(topic + '\n\nExamina-se a questão.')
    assert result[topic] == 'heading'
    assert result['Examina-se a questão.'] == 'paragraph'


@pytest.mark.parametrize('following', [
    'PER RELATIONEM. A negativa de seguimento ao agravo não foi fundamentada.',
    'DA DECISÃO. 1. Na hipótese, não há omissão.',
    '1º, nos termos da lei aplicável.',
    'SÚMULA 333/TST. Não se conhece do pedido.',
    '(ARTIGO 192 DA CLT). É possível concluir.',
])
def test_no_truncated_heading(following):
    partial = 'NULIDADE POR NEGATIVA DE PRESTAÇÃO JURISDICIONAL. FUNDAMENTAÇÃO'
    result = labels(partial + '\n' + following)
    assert result[partial] == 'paragraph'


def test_under_merits_with_detached_full_stop():
    topic = 'ESTABILIDADE ACIDENTÁRIA. SÚMULA Nº 378, II, DO TST\n\n.'
    result = labels(topic + '\n\nEm consequência, defiro.')
    assert result[topic] == 'heading'
    assert result['Em consequência, defiro.'] == 'paragraph'


def test_separate_numbered_reason():
    topic = '2.1. HORAS EXTRAS. PERÍODO NOTURNO'
    assert labels(topic + '\n1. No julgamento, foi decidido.')[topic] == 'heading'


@pytest.mark.parametrize('suffix,rest', [
    ('LEI N°', '13.015/2014. EXAME DOS AUTOS. Neste caso, julga-se.'),
    ('LEI', '13.467/2017. Não há dúvida.'),
    ('LEI', 'Nº 13.467/2017. Houve regular prosseguimento.'),
    ('SÚMULA', '333/TST. TRANSCENDÊNCIA. Reconhecida a questão.'),
    ('SÚMULA', 'N.º 333 DO TST. A decisão deve ser mantida.'),
    ('INSTRUÇÃO NORMATIVA Nº', '39/2016 DO TRIBUNAL. Nada se decide.'),
    ('ACÓRDÃO (TEMA', '1.046). Examinada a questão.'),
    ('JULGAMENTO (STF - RE', '123456). Nada se decide.'),
    ('EMENDA CONSTITUCIONAL', '103/2019. A decisão foi revista.'),
])
def test_no_heading_with_reference_left_over(suffix, rest):
    partial = 'RECURSO DE REVISTA. INCIDÊNCIA DA ' + suffix
    result = labels(partial + '\n' + rest)
    assert result[partial] == 'paragraph'
    assert result[rest] == 'paragraph'


@pytest.mark.parametrize('head,last', [
    ('2.1. RECURSO DE REVISTA (DANO MORAL', ')'),
    ('2.1. HORAS EXTRAS. NÃO', 'CONHECIMENTO.'),
    ('2.1. AGRAVO. INSTRUÇÃO NORMATIVA Nº', '39/2016 DO TST.'),
    ('2.1. AGRAVO. LEI N.º', '13.467/2017.'),
    ('2.1. HORAS EXTRAS. ARTIGO', '71, § 1º, DA LEI 8.666/93.'),
])
def test_topic_ends_with_reference_or_detached_word(head, last):
    full = head + '\n' + last
    result = labels(full + '\nNo caso, há controvérsia.')
    assert result[full] == 'heading'
    assert result['No caso, há controvérsia.'] == 'paragraph'


def test_new_numbered_heading_not_attached():
    result = labels('I. AGRAVO DE INSTRUMENTO\n1. CONHECIMENTO\nNo caso, há controvérsia.')
    assert result['I. AGRAVO DE INSTRUMENTO'] == result['1. CONHECIMENTO'] == 'heading'


@pytest.mark.parametrize('text', [
    '1) TRANSCENDÊNCIA JURÍDICA',
    'II) RECURSO DE REVISTA',
    '2.2) HONORÁRIOS ADVOCATÍCIOS (LEI Nº 13.467/2017)',
])
def test_parenthesis_in_label(text):
    assert labels(text + '\nNo caso, há controvérsia.')[text] == 'heading'


def test_label_does_not_balance_open_parenthesis():
    text = '1) RECURSO DE REVISTA (TRABALHO'
    assert labels(text + '\nNoturno). Examinados os autos.')[text] == 'paragraph'


@pytest.mark.parametrize('next_heading', ['1. CONHECIMENTO', '2) MÉRITO', '2.2) HORAS EXTRAS'])
def test_new_numbered_heading_after_reference_word(next_heading):
    text = 'II) RECURSO DE REVISTA. VIGÊNCIA DA LEI'
    assert next_heading in labels(text + '\n' + next_heading + '\nNo caso, há controvérsia.')


def test_lettered_subtitle_after_closing_bracket():
    text = 'II – RECURSO DE REVISTA DA RECLAMADA (EMPRESA\nRECORRENTE\n)'
    result = labels(text + '\na) Conhecimento\nExaminados os autos.')
    assert result[text] == result['a) Conhecimento'] == 'heading'


def test_roman_reason_after_heading():
    text = 'RECURSO DE REVISTA. NÃO\nCONHECIMENTO.'
    result = labels(text + '\nI. A questão foi decidida anteriormente.')
    assert result[text] == 'heading'
    assert result['I. A questão foi decidida anteriormente.'] == 'paragraph'


def test_caps_period_after_heading():
    text = 'RECURSO DE REVISTA. FUNDAMENTAÇÃO PER'
    assert labels(text + '\nRELATIONEM. A questão foi decidida anteriormente.')[text] == 'paragraph'
