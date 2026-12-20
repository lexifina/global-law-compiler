"""Only close on divisions after the provision, not its opening divisions."""
import pytest

from compiler.frontends.repo_prov import embedded as E


def split(text, addr):
    a = text.encode()
    pieces = E.split_file(a, 0, len(a), 'provision', {'path': [addr]}) or []
    if pieces:
        assert E._covers(a, 0, len(a), pieces)
        assert sum(bool(p.get('orig')) for p in pieces) == 1
    return [(p['kind'], a[p['s']:p['e']].decode()) for p in pieces]


@pytest.mark.parametrize('addr,prefix,headings,body', [
    ('art:46', [], ['## Capítulo VI\n\n## Impostos directos', '## Secção I\n\n## Imposto sobre o rendimento'],
     '# Artigo 46.º\n\n### Alteração ao Código\nO artigo passa a ter a redação seguinte.'),
    ('sec:10', [], ['## Part 2 — Worker checks', '## Division 1 — Applications'],
     '### 10. Making an application\n(1) An applicant must give notice.'),
    ('sec:014', [], ['## PART 4 FINANCIAL STATEMENTS', '## CHAPTER 1 Financial statements of group entities'],
     'Interpretation (Chapter 1)\n\n14. In this Chapter a statement means an annual account.'),
    ('art:12', [('note', '## 11.\u2005§ Ellenőrzésre jogosult.')],
     ['## III. Fejezet\n\n## A PSZICHOLÓGIAI ALAPELLÁTÁS', '## 6. A pszichológiai alapellátás'],
     '12.\u2005§ (1) A tanács feladatai.'),
    ('art:8', [('note', '(REFORMADA, P.O. 2022)')], ['SECCIÓN SEGUNDA\nSUBSECRETARÍA DE GOBERNACIÓN'],
     'Artículo 8o. Por la prestación de servicios.'),
    ('art:7', [], ['CAPÍTULO I\nDE LA SECRETARÍA', 'SECCIÓN PRIMERA\nDIRECCIÓN GENERAL'],
     'Artículo 7o. Por la prestación de servicios.'),
    ('art:1', [('heading', 'ÜNİVERSİTESİ MERKEZİ YÖNETMELİĞİ')],
     ['BİRİNCİ BÖLÜM\nAmaç, Kapsam, Dayanak ve Tanımlar'], 'Amaç\nMADDE 1 – (1) Bu Yönetmeliğin amacı.'),
    ('art:4', [('heading', 'ANEXO DA RESOLUÇÃO')], ['CAPÍTULO I\nDAS FINALIDADES', 'Seção I\nDos Objetivos'],
     'Art. 4º Para os fins desta Seção.'),
    ('art:1', [('preamble', '\n'.join(['Considerando lo siguiente.'] * 16))],
     ['CAPÍTULO 1\nDisposiciones Generales'], 'Artículo 1°—Las disposiciones del reglamento.'),
    ('art:1', [('preamble', 'Se acuerda lo siguiente:')], ['CAPÍTULO I: Del ámbito de aplicación'],
     'ARTÍCULO 1º.- En conformidad con el acuerdo.'),
])
def test_own_label_after_divisions(addr, prefix, headings, body):
    expect = prefix + [('heading', t) for t in headings] + [('provision', body)]
    assert split('\n\n'.join(t for k, t in expect), addr) == expect


@pytest.mark.parametrize('addr,text', [
    ('sec:92', '# Section 92: Return of person\n\nSection 93 applies if—\n(a) a person requests it.'),
    ('sec:28', 'Amendment of section 240.\nSection 240 of the Act is hereby amended as follows:-\n(1) by substituting words.'),
    ('text-text', 'Local Law\nSection 1. Section 1-01 of the rules is amended by adding the following\ndefinitions.'),
    ('art:1', '# Articolul I\nSe modifică și va avea următorul cuprins:\nCapitolul I\nDispoziții generale\nArticolul 1\nDomeniu.'),
    ('text', 'Regulations\n## PART I Title and Interpretation\nMarginal note: Title\n1 These rules apply.\n' + 'Body.\n' * 250),
])
def test_citation_or_amendment_not_trailing_division(addr, text):
    assert not split(text, addr)


@pytest.mark.parametrize('other', ['Artículo 1-2.', 'Artículo 1.2.', 'Artículo 11.', 'Véase Artículo 1.',
                                   'Artículo 2. Aplicación del 1.'])
def test_not_own_label(other):
    a = ('(ANTERIOR)\nCAPÍTULO I\nGenerales\n' + other + ' Texto.').encode()
    assert E._label_below(a, 0, len(a), {'path': ['art:1']}) is None


def test_turkish_member_continues_with_new_divisions():
    parts = [('heading', 'İKİNCİ BÖLÜM\nÜrün ve Benzer Ürün'),
             ('provision', 'Ürün\nMADDE 7 – (1) Tanımlar.'),
             ('heading', 'ÜÇÜNCÜ BÖLÜM\nHükümler'),
             ('provision', 'Açıklamalar\nMADDE 8 – (1) Metin.'),
             ('provision', 'MADDE 9 – (1) Metin.')]
    assert split('\n'.join(t for k, t in parts), 'art:7') == parts


def test_repeated_article_in_signed_attachment_keeps_main_article():
    body = 'Art. 4º Esta Resolução entra em vigor em janeiro.'
    title = 'POLÍTICA DE SEGURANÇA, ANEXA À RESOLUÇÃO Nº 1'
    second = 'Art. 4º Para os fins desta política.'
    a = (body + '\nDiretoria\n' + title + '\nCAPÍTULO I\nDAS FINALIDADES\nSeção I\nDos Objetivos\n' + second).encode()
    ps = E.split_file(a, 0, len(a), 'provision', {'path': ['art:4']})
    assert E._covers(a, 0, len(a), ps)
    assert [p['kind'] for p in ps] == ['provision', 'signature', 'annex']
    assert ps[0]['orig'] and ps[0]['e'] == len(body.encode())
    children = ps[-1]['children']
    assert [c['kind'] for c in children] == ['heading', 'heading', 'heading', 'provision']
    assert children[-1]['path'] != ['art:4']
    assert a[children[-1]['s']:].decode() == second


def test_already_open_article_is_not_carried_text():
    s = 'Art. 4º Texto.\nCAPÍTULO I\nSeção I\nArt. 4º Texto citado.'
    assert not E._label_below(s.encode(), 0, len(s.encode()), {'path': ['art:4']})


# The attachment has its own hierarchy, including headings *after* its
# first provision. A division marker alone is not enough to close a list.
BR_BODY = 'Art. 4º Para os fins desta política:\nI - recurso: ativo;\nII - incidente: fato indesejado.'
BR_DIV = 'Seção III\nDas Referências Legais e Normativas'


def attached(body=BR_BODY, tail=BR_DIV):
    a = ('Art. 4º Esta Resolução entra em vigor em janeiro.\nDiretoria\n'
         'POLÍTICA DE SEGURANÇA, ANEXA À RESOLUÇÃO BCB Nº 1\nCAPÍTULO I\nDAS FINALIDADES\n'
         'Seção I\nDos Objetivos\n' + body + '\n' + tail + '\n').encode()
    ps = E.split_file(a, 0, len(a), 'provision', {'path': ['art:4']})
    assert E._covers(a, 0, len(a), ps)
    children = ps[-1]['children']
    assert [c['kind'] for c in children[:4]] == ['heading'] * 3 + ['provision']
    assert children[3]['path'] == ['art:4', 'ann:1', 'art:4']
    assert children[3]['label'] == 'Art. 4º'
    return [(p['kind'], a[p['s']:p['e']].decode()) for p in children[3:]]


@pytest.mark.parametrize('tail', [BR_DIV, 'SEÇÃO II\nDOS PRINCÍPIOS'])
def test_following_division_in_signed_attachment(tail):
    assert attached(tail=tail) == [('provision', BR_BODY), ('heading', tail)]


@pytest.mark.parametrize('body,tail', [
    ('Art. 4º O texto passa a ter a seguinte redação:', BR_DIV),
    ('Art. 4º «Texto transcrito.', BR_DIV), (BR_BODY, 'Seção III'),
    (BR_BODY, BR_DIV + '.'), (BR_BODY, BR_DIV + '\nNovo texto.'),
    (BR_BODY, 'Seção III do capítulo anterior\nNovas Regras'),
    (BR_BODY, 'Seção III\nArt. 5º Texto'),
])
def test_no_following_division_in_incomplete_or_quoted_attachment(body, tail):
    assert attached(body, tail) == [('provision', body + '\n' + tail)]
