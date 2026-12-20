"""The final subscription file can continue into an approved attachment."""
import pytest

from compiler.frontends.repo_prov import embedded as em


MINISTRY = '# Aprovação, promulgação e assinaturas\n\n'
ISSUED = 'Aprovada pelo Conselho de Ministros, aos 10 de Maio de 2022.\nPublique-se.\nA Primeira-Ministra, A. Silva.'
STRATEGY = 'Estratégia Nacional de Desenvolvimento Urbano 2023 – 2035'
DIRECTIVE = 'Directiva de Revisores Especialistas Independentes dos Estudos'
HEADER = 'Cabo Verde — 13 de maio de 2024 1111'
CV_TITLE = 'ANEXO (A que se refere o artigo 1.º) NOTA CONCEPTUAL'
SEAL = 'O Presidente da República, A. Silva.'
ANN = 'ANEXO {} A QUE SE REFERE O ARTIGO {}.º DO REGIME JURÍDICO DOS OIC'
BASE = 'decretos-legislativos-presidenciais'
ART = '# Artigo 1.º (Objeto)\n\n'


def split(cc, series, text, members, *, last=True, **kw):
    a = (text + '\n').encode()
    year = 2024 if cc == 'cv' else 2022
    c = dict(file=f'{series}/{year}/015-aprova/formula-final.md', path=['sig'], _members=members, **kw)
    parts = em.split_file(a, 0, len(a)-1, 'signature', c, unit='n:'+cc, last=last) or []
    if parts:
        assert em._covers(a, 0, len(a)-1, parts)
        assert parts[0]['orig']
    return [(p['kind'], a[p['s']:p['e']].decode(), p.get('label')) for p in parts]


def strategy(issued=ISSUED, caption=STRATEGY, sub='Sumário Executivo', related=STRATEGY,
             *, occupied=False, cc='mz', **kw):
    first = (ART + f'É aprovada a {related}, em anexo, que é parte integrante da presente Resolução.').encode()
    members = {'art:1': first}
    if occupied:
        members['ann:i'] = None
    sig = '# Fórmula final\n\n'+issued
    body = caption+'\n\n'+sub+'\n\nA Estratégia Nacional inicia em Janeiro.'
    return split(cc, 'resolucoes', sig+'\n\n\n'+body, members, **kw), sig, body


def test_approved_strategy():
    parts, sig, body = strategy()
    assert parts == [('signature', sig, None), ('annex', body, None)]


def test_approved_directive():
    sig = MINISTRY+'Aprovado pelo Ministro da Terra, em 3 de Outubro de 2022. — A Ministra da Terra, A. Silva.'
    body = DIRECTIVE+'\n\nI. Disposições Gerais\n\n1. Objecto A presente directiva estabelece os procedimentos.'
    first = '# Artigo 1.º (É aprovada de Revisores Especialistas Independentes)\n\ne os respectivos anexos, que são parte integrante do presente Diploma Ministerial.'
    assert split('mz', 'diplomas-ministeriais', sig+'\n\n'+body, {'art:1': first.encode()}) == [
        ('signature', sig, None), ('annex', body, None)]
    assert not split('mz', 'diplomas-ministeriais', sig+'\n\n'+body, {'art:1': None})


@pytest.mark.parametrize('change', [dict(issued=ISSUED[:-1]+':'), dict(issued=ISSUED.replace('10', '32')), dict(sub='Montantes'), dict(related='Estratégia de educação'),
                                    dict(caption='«'+STRATEGY), dict(issued='«'+ISSUED), dict(occupied=True),
                                    dict(last=False), dict(form=True), dict(contents=True), dict(cc='pt'), dict(join=True)])
def test_no_strategy(change):
    assert not strategy(**change)[0]


def test_gazette_page_before_referenced_concept():
    sig = MINISTRY+'Aprovada em Conselho de Ministros, aos 30 de abril de 2024. ─ O Primeiro-Ministro, A. Silva.'
    body = CV_TITLE+' SUBVENÇÃO DE INSTALAÇÃO DE SISTEMA ENQUADRAMENTO/JUSTIFICAÇÃO A instalação é elegível.'
    first = (ART+'A presente Resolução aprova a subvenção, conforme a nota conceptual publicada em anexo à presente Resolução.').encode()
    text = sig+'\n\n'+HEADER+' '+body
    assert split('cv', 'resolucoes', text, {'art:1': first}) == [
        ('signature', sig, None), ('furniture', HEADER, None), ('annex', body, 'ANEXO')]
    for bad in [text.replace('1111', '…'), text.replace('13 de maio', '29 de abril'), text.replace('1.º)', '2.º)'), text.replace('ANEXO', '«ANEXO')]:
        assert not split('cv', 'resolucoes', bad, {'art:1': first})


def ao():
    members, attachments = {}, []
    for n, roman, caption in [(50, 'I', 'Prospecto Simplificado'), (51, 'II', 'Prospecto Completo')]:
        members[f'art:{n}'] = f'# Artigo {n}.º ({caption})\nOs elementos constam do Anexo {roman}.'.encode()
        attachments.append(ANN.format(roman, n)+'\n'+caption.upper()+'\nDados do investidor.')
    return members, attachments, SEAL+' '+' '.join(attachments)+'\n'+SEAL


def test_prospectuses():
    members, ann, text = ao()
    assert split('ao', BASE, text, members) == [('signature', SEAL, None), ('annex', ann[0], 'ANEXO I'),
                                               ('annex', ann[1], 'ANEXO II'), ('signature', SEAL, None)]


@pytest.mark.parametrize('bad', ['name', 'duplicate', 'gap', 'quote', 'article', 'title', 'body', 'end'])
def test_do_not_split_unproven_series(bad):
    members, ann, text = ao()
    if bad == 'name':
        text = text[:-4]+'x.'
    elif bad == 'duplicate':
        text = text.replace('ANEXO II ', 'ANEXO I ')
    elif bad == 'gap':
        text = text.replace('ANEXO II ', 'ANEXO III ')
    elif bad == 'quote':
        text = text.replace(' ANEXO II', ' «ANEXO II')
    elif bad == 'article':
        members['art:51'] = None
    elif bad == 'title':
        text = text.replace('PROSPECTO COMPLETO', 'AGENDA')
    elif bad == 'body':
        text = text.replace('Dados do investidor.', 'Diz o seguinte:')
    else:
        text = text.split('\n'+SEAL)[0]
    assert not split('ao', BASE, text, members)


def test_reverse_reference_to_numbered_paragraph():
    members, ann, _ = ao()
    a = ANN.format('III', 57).replace(' O ARTIGO', ' O N.º 1 DO ARTIGO')
    members['art:57'] = '# Artigo 57.º (Prospecto)\nOs dados definidos no Anexo III, sem prejuízo.'.encode()
    ann.append(a+'\nPROSPECTO\nNome.')
    text = SEAL+' '+' '.join(ann)+'\n'+SEAL
    result = split('ao', BASE, text, members)
    assert [p[2] for p in result] == [None, 'ANEXO I', 'ANEXO II', 'ANEXO III', None]
    members['art:57'] = members['art:57'].replace(b'III', b'II')
    assert not split('ao', BASE, text, members)
