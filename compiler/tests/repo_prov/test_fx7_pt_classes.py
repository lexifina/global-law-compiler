"""FX7 (18 Dec 2026) Portugal classes in repo_prov: closing block, recitals preamble, stacked trailing division
headings, printed division/annex labels. Real-document shapes (portaria/1976/233, aviso/2018/6,
portaria/2010/1200 art. 7, lei/2004/42) reduced to their seams."""
from compiler.frontends.repo_prov import embedded, folder

CLOSE = 'Ministério da Indústria e Tecnologia, 24 de Fevereiro de 1976. - O Secretário de Estado da Indústria Ligeira, Luís Filipe de Moura Vicente.'
BODY = 'Portaria n.º 233/76\nManda o Governo aprovar as normas portuguesas seguintes.\nNP-1268 - Especiarias. Gengibre moído.\n'


def cut(text):
    A = text.encode()
    at = embedded.pt_closing_block(A, 0, len(A))
    return None if at is None else A[at:].decode()


def test_dated_subscription_ends_the_text():
    assert cut(BODY + CLOSE + '\n') == CLOSE + '\n'
    assert cut(BODY + CLOSE + '\n111051991\n') == CLOSE + '\n111051991\n'
    tail = '10.ª Delegação da Direcção-Geral da Contabilidade Pública, 10 de Março de 1994. - A Directora, Maria Silva.\n'
    assert cut(BODY + tail) == tail


def test_no_cut_without_date_or_after_list_or_with_formula():
    assert cut(BODY + 'O Ministro da Justiça, João Varela.\n') is None
    assert cut(BODY.replace('seguintes.', 'seguintes:') .rstrip('\n').rsplit('\n', 1)[0] + ':\n' + CLOSE + '\n') is None
    assert cut(BODY + 'Assinado em 3 de Maio de 1990.\n' + CLOSE + '\n') is None       # execution formula: strict rules decide
    assert cut(BODY + '«' + CLOSE + '»\n') is None


RECITALS = ('Portaria n.º 1/90\nConsiderando a necessidade de rever as tabelas;\nConsiderando o parecer da comissão:\n'
            'Manda o Governo, pelo Ministro da Saúde, o seguinte:\n1.º São aprovadas as tabelas anexas.\n')


def test_recitals_and_formula_are_the_preamble():
    A = RECITALS.encode()
    op, single = embedded.pt_recitals(A, 0, len(A))
    assert A[op:].decode().startswith('1.º São aprovadas') and single is None
    B = RECITALS.replace('1.º São aprovadas', 'Artigo único. São aprovadas').encode()
    assert embedded.pt_recitals(B, 0, len(B))[1] == 'Artigo único'


def test_amending_formula_or_articles_below_stay_operative():
    A = RECITALS.replace('o seguinte:', 'que o n.º 2 passe a ter a seguinte redacção:').encode()
    assert embedded.pt_recitals(A, 0, len(A)) is None
    B = RECITALS.replace('1.º São aprovadas', 'Artigo 1.º\nSão aprovadas').replace('anexas.\n', 'anexas.\nArtigo 2.º\nEntra em vigor.\n').encode()
    assert embedded.pt_recitals(B, 0, len(B)) is None


ART7 = ('Artigo 7.º\nTramitação subsequente\n1 - O pedido é decidido em 30 dias.\n'
        'SECÇÃO II\nReconhecimento das qualificações profissionais\nSUBSECÇÃO I\nReconhecimento para o estabelecimento em Portugal\n')


def test_stacked_trailing_division_headings():
    A = ART7.encode()
    heads = embedded.pt_trailing_divisions(A, 0, len(A))
    assert [h['printed_division'] for h in heads] == ['SECÇÃO II', 'SUBSECÇÃO I']
    assert A[heads[0]['s']:heads[0]['e']].decode().strip() == 'SECÇÃO II\nReconhecimento das qualificações profissionais'
    assert embedded.pt_trailing_divisions(ART7.replace('30 dias.', 'seguintes termos:').encode(), 0, len(A) + 7) is None
    assert embedded._pt_next_article(dict(path=['art:7'], file='t'), dict(path=['art:8'], file='t'))
    assert not embedded._pt_next_article(dict(path=['art:7'], file='t'), dict(path=['art:9'], file='t'))


def test_printed_labels_unique_only():
    A = 'CAPÍTULO I\nDisposições gerais\nArtigo 1.º\nObjecto\nANEXO\nx\nANEXO\ny\n'.encode()
    i, j = A.index('ANEXO'.encode()), A.rindex('ANEXO'.encode())
    nodes = [dict(kind='division', segments=[['h', 0, i, None]]), dict(kind='annex', segments=[['h', i, j, None]]),
             dict(kind='annex', segments=[['h', j, len(A), None]]),
             dict(kind='provision', label_raw='Artigo 1.º', segments=[['h', 23, 40, None]])]
    folder._printed_labels(nodes, {'h': A})
    assert nodes[0]['label_raw'] == 'CAPÍTULO I' and nodes[0]['label_source'] == 'text'
    assert 'label_raw' not in nodes[1] and 'label_raw' not in nodes[2]


AMEND = ['Artigo 1.º', 'Objeto', 'O presente decreto-lei altera o Decreto-Lei n.º 4/2023.', 'Artigo 2.º', 'Alteração',
         'Os artigos 1.º e 4.º passam a ter a seguinte redação:', '«Artigo 1.º', '[...]', 'O decreto-lei aprova o sistema.',
         'Artigo 4.º', '[...]', 'São elegíveis os projetos.»', 'Artigo 3.º', 'Entrada em vigor', 'Entra em vigor amanhã.']


def _chunks(starts, file='x/texto.md'):
    return [dict(path=['art:%d' % n], file=file, line_start=a, line_end=b) for n, a, b in starts]


def test_quoted_amended_articles_go_back_into_their_article():
    ch = _chunks([(1, 1, 3), (2, 4, 9), (4, 10, 12), (3, 13, 15)])
    out = embedded.pt_merge_operands(ch, AMEND)
    assert [c['path'] for c in out] == [['art:1'], ['art:2'], ['art:3']] and out[1]['line_end'] == 12
    assert out[1]['_operands'] is True
    A = ('\n'.join(AMEND[3:12]) + '\n').encode()
    host, quote = embedded.pt_operand_pieces(A, 0, len(A))
    assert A[host['s']:host['e']].decode().endswith('redação:') and quote['kind'] == 'quote'
    assert A[quote['s']:quote['e']].decode().startswith('«Artigo 1.º')


def test_operands_kept_without_resumed_numbering_or_with_open_quotation():
    assert len(embedded.pt_merge_operands(_chunks([(1, 1, 3), (2, 4, 9), (4, 10, 12), (5, 13, 15)]), AMEND)) == 4
    open_ = AMEND[:11] + ['São elegíveis os projetos.'] + AMEND[12:]
    assert len(embedded.pt_merge_operands(_chunks([(1, 1, 3), (2, 4, 9), (4, 10, 12), (3, 13, 15)]), open_)) == 4


OLD = ['Artigo 1.º O n.º 2 do artigo 3.º e o artigo 4.º passam a ter a seguinte redacção:', 'Art. 3.º - 1 - ...',
       '2 - O juro será pagável semestralmente.', 'Art. 4.º A amortização será feita em dez anuidades.',
       'Art. 2.º Este diploma entra em vigor no dia seguinte.']


def test_unquoted_amended_articles_before_the_next_article():
    out = embedded.pt_merge_operands(_chunks([(1, 1, 1), (3, 2, 3), (4, 4, 4), (2, 5, 5)]), OLD)
    assert [c['path'] for c in out] == [['art:1'], ['art:2']] and out[0]['_operands'] == 'Art. 3.º - 1 - ...'


ORDER = ('Portaria n.º 9/84\nConsiderando a reforma em curso;\nManda o Governo, pelo Ministro da Educação, o seguinte:\n'
         '1.º São criados os cursos de enfermagem.\n2.º Os cursos funcionam a partir de 1985.\nDisposições finais\n'
         '3.º A presente portaria entra em vigor no dia seguinte.\n')


def test_numbered_points_of_an_order():
    A = ORDER.encode()
    out = embedded.pt_points(A, 0, len(A))
    assert [p['kind'] for p in out] == ['preamble', 'provision', 'provision', 'heading', 'provision']
    assert [p.get('label') for p in out if p['kind'] == 'provision'] == ['1.º', '2.º', '3.º']
    assert A[out[3]['s']:out[3]['e']].decode().strip() == 'Disposições finais'
    assert embedded.pt_points(ORDER.replace('2.º Os', '4.º Os').encode(), 0, len(A)) is None
    assert embedded.pt_points(ORDER.replace('o seguinte:', 'que o n.º 2 passe a ter a seguinte redacção:').encode(), 0,
                              len(A) + 40) is None
