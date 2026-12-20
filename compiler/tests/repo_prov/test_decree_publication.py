"""A list of annual ceilings is operative, the following publication is not."""
import pytest
from compiler.frontends.repo_prov import embedded as E

FILE = 'legislacao/decreto/1969/49xxx/49001/texto.md'
INTRO = ('Decreto n.º 49001\nUsando da faculdade conferida pela Constituição, '
         'o Governo decreta e eu promulgo o seguinte:\n'
         'Artigo 1.º É autorizada a Direcção-Geral a celebrar contrato para a execução das obras.\n')
OPEN = ('Art. 2.º O encargo resultante da execução do contrato referido no artigo anterior '
        'não poderá, em cada ano, exceder as seguintes quantias:\n')
TABLE = 'Em 1969 ... 5000000$00\nEm 1970 ... 2000000$10\n'
END = 'A importância fixada para o último ano será acrescida do saldo apurado no ano que lhe antecede.\n'
BODY = OPEN + TABLE + '§ único. ' + END
PRES = 'Presidência da República, 29 de Novembro de 1969. - TITULAR DO CARGO.'
OFFICE = 'O Presidente da República, TITULAR DO CARGO.'
SIGNED = ('Primeiro Titular - Segundo Titular - Terceiro do Cargo.\n'
          'Promulgado em 18 de Novembro de 1969.\nPublique-se.\n' + PRES)


def parts(intro=INTRO, body=BODY, closing=SIGNED, filename=FILE, path='art:2', tail='', **flags):
    A = (intro + body + closing).encode()
    start = len(intro.encode())
    c = dict(file=filename, path=[path], **flags)
    pieces = E.split_file(A + tail.encode(), start, len(A), 'provision', c, unit='n:pt')
    if pieces:
        assert E._covers(A, start, len(A), pieces)
    return pieces or []


def check(intro=INTRO, body=BODY, closing=SIGNED, filename=FILE, path='art:2'):
    pieces = parts(intro, body, closing, filename, path)
    assert [p['kind'] for p in pieces] == ['provision', 'signature']
    assert pieces[0]['orig'] and pieces[0]['e'] == pieces[1]['s'] == len((intro + body).encode())


def test_ministers_after_schedule():
    check()


@pytest.mark.parametrize('body', [
    OPEN + '1. Em 1969 - 5000000$00;\n2. Em 1970 - 2000000$10.\n3. ' + END,
    OPEN + '1. Em 1969 ... 5000000$00\n2. Em 1970 ... 2000000$10\n' + END,
    OPEN.replace('O encargo', '- 1. O encargo') + 'a) Em 1969 ... 5000000$00\nb) Em 1970 ... 2000000$10\n2. ' + END,
    OPEN.replace('O encargo', '- 1. O encargo') + TABLE + '2. ' + END,
])
def test_numbered(body):
    check(INTRO.replace('49001', '99/69'), body, SIGNED.replace(PRES, OFFICE),
          'legislacao/decreto/1969/99/texto.md')


@pytest.mark.parametrize('bad', [
    dict(body=''), dict(path='art:3'), dict(tail='\nANEXO'), dict(form=True), dict(join=True),
    dict(context=True), dict(intro=INTRO.replace('Usando', '«Usando')),
    dict(intro=INTRO.replace('49001', '49010')), dict(intro=INTRO.replace('Artigo 1.º', 'Modelo:')),
    dict(filename=FILE.replace('49xxx', '48xxx')), dict(filename=FILE.replace('1969', '1968')),
    dict(body=BODY.replace('1970', '1971')), dict(body=BODY.replace('2000000$10', '(ver documento original)')),
    dict(body=BODY.replace('§ único.', 'Artigo 3.º')), dict(body=BODY.replace('quantias:', 'redacção:')),
    dict(closing=SIGNED.replace('18 de', '31 de')), dict(closing=SIGNED.replace('29 de', '17 de')),
    dict(closing=SIGNED.replace('Publique-se.', '')), dict(closing=SIGNED.replace('Terceiro', 'terceiro')),
    dict(closing=SIGNED + '\nContinua em vigor.'), dict(closing=SIGNED.replace('TITULAR', 'titular')),
])
def test_not_proven(bad):
    assert not any(p['kind'] == 'signature' for p in parts(**bad))


RES = 'legislacao/resolucao-assembleia-nacional/1969/500001/texto.md'
PROM = 'Em nome da Nação, a Assembleia Nacional decreta e eu promulgo a resolução seguinte:\n'
RATIFY = ('Resolução da Assembleia Nacional\nResolução\n' + PROM +
          'É concedida ratificação, pura e simples, aos Decretos-Leis n.os 48001 e 48002.\n')
APPROVE = ('Resolução\nResolução aprovando as contas da Junta do Crédito Público referentes a 1967\n' + PROM +
           'A Assembleia Nacional, depois de tomar conhecimento das contas da Junta do Crédito Público '
           'referentes ao ano de 1967 e do parecer da Comissão de Contas Públicas que sobre elas incidiu, '
           'resolve dar a essas contas a sua aprovação.\n')
ISSUE = 'Primeiro Titular.\nPromulgada em 18 de Novembro de 1969.\nPublique-se.\n'


def test_operative_sentence_retained():
    check('', RATIFY, ISSUE + PRES, RES, 'text')


def test_approval_retained():
    check('', APPROVE, ISSUE + OFFICE + '\nSegundo Titular.', RES.replace('-assembleia-nacional', ''), 'text')


@pytest.mark.parametrize('body,closing', [
    (RATIFY.replace(PROM, PROM.replace('Nação', 'Assembleia')), ISSUE + PRES),
    (RATIFY.replace('É concedida', '«É concedida'), ISSUE + PRES),
    (RATIFY.split('É concedida')[0], ISSUE + PRES), (RATIFY, ISSUE + PRES + '\nANEXO'),
    (APPROVE.replace('1967 e', '1966 e'), ISSUE + OFFICE + '\nSegundo Titular.'),
    (APPROVE, ISSUE + OFFICE + '\nContinua em vigor.'),
])
def test_no_execution_cut(body, closing):
    assert not parts('', body, closing, RES, 'text')


@pytest.mark.parametrize('body,intro', [
    (BODY.replace('no ano que lhe antecede.', 'nos anos que lhe antecedem.'), INTRO),
    (BODY.replace('antecede.', 'anteceder.'), INTRO),
    (OPEN.replace('O encargo', '- 1. O encargo') + TABLE.replace('Em ', 'Ano de ')
     + '2. O saldo apurado em cada ano será adicionado à importância fixada para o ano seguinte.\n', INTRO),
    (BODY, INTRO.replace('o Governo', 'o Governo Provisório')),
])
def test_carry_forward(body, intro):
    check(intro, body)


@pytest.mark.parametrize('body', [
    BODY.replace('Em 1970', 'Ano de 1970'), BODY.replace('Em 1969', '1. Em 1969'),
    BODY.replace('Em 1970', 'b) Em 1970'), BODY.replace('Em 1969', 'Em 1970'),
    BODY.replace('5000000$00', '5000000$'), BODY.replace('2000000$10', '2000000$10. Em 1971'),
    BODY.replace('§ único. ', '4. '), BODY.replace('§ único. ', '«'),
])
def test_open_or_inconsistent(body):
    assert not parts(body=body)
