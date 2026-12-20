"""An approval can run much longer than the printed promulgation."""
import pytest

from compiler.frontends.repo_prov import embedded


FILE = 'legislacao/decreto-lei/2009/100/texto.md'
BODY = 'Artigo 8.º\nEntrada em vigor\nO presente decreto-lei entra em vigor amanhã.'
COUNCIL = 'Visto e aprovado em Conselho de Ministros de 30 de Julho de 2009.'
MEMBERS = ' - '.join(['Primeiro Titular da Pasta', 'Segundo Titular do Cargo',
                      'Terceiro Membro do Conselho', 'Quarto Titular da Pasta',
                      'Quinto Titular do Ministério', 'Sexto Titular do Ministério',
                      'Sétimo Titular do Ministério', 'Oitavo Titular do Ministério'])
ISSUE = ('Promulgado em 12 de Setembro de 2009.\nPublique-se.\n'
         'O Presidente da República, Titular da Presidência.\n'
         'Referendado em 15 de Setembro de 2009.\nO Primeiro-Ministro, Titular do Cargo.')
BLOCK = COUNCIL + ' - ' + MEMBERS + '.\n' + ISSUE
CODE = 'ANEXO\nCÓDIGO DE EXEMPLO'


def cuts(layout, block=BLOCK, body=BODY, prefix='', **flags):
    text = prefix + body + '\n' + block
    start = len(prefix.encode())
    c = dict(file=FILE, path=['art:8'], **flags)
    options = dict(last=layout == 'final')
    if layout == 'code':
        text += '\n' + CODE
        options['next_article'] = dict(file=FILE, path=['art:1'], context=['title:i'])
        rest = '\nTÍTULO I\nObjeto\nArtigo 1.º\nRegra geral.'
    elif layout == 'indexed':
        rest = '\nANEXO I\nTabela de preços.\nLinha final.'
        options['next_annex'] = len(text.encode()) + 1
    else:
        rest = ''
    raw = (text + rest).encode()
    parts = embedded.partition_members(raw, start, len(text.encode()), 'provision', c,
                                       unit='n:pt', **options)
    if parts:
        assert b''.join(raw[p['s']:p['e']] for p in parts) == text.encode()[start:]
    return [(p['kind'], raw[p['s']:p['e']].decode().strip()) for p in parts or []]


@pytest.mark.parametrize('layout', ['final', 'indexed', 'code'])
@pytest.mark.parametrize('block', [BLOCK, BLOCK.replace('Conselho de Ministros', 'Conselhos de Ministros')])
def test_council_includes_all_subscribers(block, layout):
    expected = [('provision', BODY), ('signature', block)]
    if layout == 'code':
        expected.append(('annex', CODE))
    assert cuts(layout, block, context=['chap:v'] if layout == 'final' else []) == expected


@pytest.mark.parametrize('layout', ['final', 'indexed', 'code'])
@pytest.mark.parametrize('kwargs', [
    dict(form=True), dict(reserved=True), dict(contents=True), dict(join=True),
    dict(prefix='Artigo 7.º\n«Texto transcrito:\n'), dict(body='Artigo 8.º'),
    dict(body='Artigo 8.º\nO artigo passa a ter a seguinte redação:'),
    dict(block=BLOCK.replace('Sexto Titular', 'Deve cumprir')),
    dict(block=BLOCK.replace('15 de Setembro', '10 de Setembro')),
    dict(block=BLOCK.replace('30 de Julho', '31 de Junho')),
    dict(block=BLOCK.replace('Primeiro-Ministro', 'Diretor')),
    dict(block=BLOCK + '\nArtigo 9.º\nObjeto.'),
])
def test_do_not_move_approval_without_full_evidence(layout, kwargs):
    parts = cuts(layout, **kwargs)
    assert not any(t.startswith('Visto e') for k, t in parts if k == 'signature')


PRE = 'Decreto-Lei n.º 228/76\nde 1 de Abril\nArtigo 1.º\nObjeto.\n'
ARTICLE = 'Art. 2.º A comissão reúne no fim de cada ano.'
OLD = ('Visto e aprovado em Conselho de Ministros. - Primeiro Membro do Conselho - '
       'Segundo Membro do Conselho - Terceiro Membro do Conselho - '
       'Quarto Membro do Conselho - Quinto Membro do Conselho - '
       'Sexto Membro do Conselho - Sétimo Membro do Conselho.\n'
       'Promulgado em 18 de Março de 1976.\nPublique-se.\n'
       'O Presidente da República, TITULAR DA PRESIDÊNCIA.')


def early(body=ARTICLE, block=OLD, prefix=PRE, last=True, **opts):
    raw = (prefix + body + '\n' + block + '\n').encode()
    c = dict(file='legislacao/decreto-lei/1976/228/texto.md', path=['art:2'], **opts)
    parts = embedded.partition_members(raw, len(prefix.encode()), len(raw)-1, 'provision', c,
                                       unit='n:pt', last=last)
    return [(p['kind'], raw[p['s']:p['e']].decode().strip()) for p in parts or []]


@pytest.mark.parametrize('body', [ARTICLE, 'Art. 2.º - 1. Os membros são:\na) Os representantes locais;\n'
                                          'b) Os representantes nacionais.\n2. A comissão reúne anualmente.'])
@pytest.mark.parametrize('block', [OLD, OLD.replace('Sétimo', 'Oitavo'),
                                   OLD.split(' - Segundo')[0] + '.\nPromulgado' + OLD.split('Promulgado')[1]])
def test_inline_decree_subscription(body, block):
    assert early(body, block) == [('provision', body), ('signature', block)]


@pytest.mark.parametrize('kwargs', [
    dict(body='Art. 2.º'), dict(body=ARTICLE.replace('2.º', '5.º')),
    dict(body='Art. 2.º Passa a ter a seguinte redação:'), dict(prefix=PRE + '«'),
    dict(prefix=PRE.replace('/76', '/75')), dict(prefix=PRE.replace('228', '229')),
    dict(block=OLD.replace('Março', 'Janeira')), dict(block=OLD.replace('1976', '1975')),
    dict(block=OLD.replace('Terceiro Membro', 'Determina a aplicação')),
    dict(block=OLD.replace('República', 'Comissão')), dict(block=OLD + '\nNova disposição.'),
    dict(form=True), dict(reserved=True), dict(contents=True), dict(join=True), dict(last=False),
])
def test_no_early_shift_with_weak_or_mismatched_evidence(kwargs):
    assert not any(t.startswith('Visto e') for k, t in early(**kwargs) if k == 'signature')
