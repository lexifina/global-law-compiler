"""Final execution lines are distinct from operative and quoted material."""
import pytest
from compiler.frontends.repo_prov import embedded as E

CR = ('n:cr', 'act/articulo-2.md', 'Artículo 2º—Rige a partir de su publicación.',
      'Dado en la Presidencia de la República el veinticinco de febrero del dos mil veinte.')
PT = ('n:pt', 'act/texto.md', 'Art. 2.º O diploma entra em vigor amanhã.',
      'Visto e aprovado em Conselho da Revolução em 14 de Março de 1979.')


def split(unit, file, body, line, *, last=True, **flags):
    raw = (body + '\n' + line).encode()
    info = dict(path=['art:2'], file=file, **flags)
    parts = E.split_file(raw, 0, len(raw), 'provision', info, unit=unit, last=last)
    if parts:
        assert E._covers(raw, 0, len(raw), parts)
    return parts or []


@pytest.mark.parametrize('case', [CR, PT])
def test_final_line(case):
    parts = split(*case)
    assert [p['kind'] for p in parts] == ['provision', 'signature']
    assert parts[0]['orig'] and parts[0]['s'] == 0
    assert parts[0]['e'] == parts[1]['s'] == len((case[2] + '\n').encode())


@pytest.mark.parametrize('args,flags', [
    (CR, dict(last=False)), (PT, dict(form=True)),
    ((CR[0], 'articulo-3.md', *CR[2:]), {}),
    ((*CR[:2], '# Artículo 2.', CR[3]), {}),
    ((*CR[:3], 'Comuníquese, etc.'), {}),
    ((*PT[:3], PT[3] + '\nArtigo 3.º Disposições finais.'), {}),
    ((*CR[:3], PT[3]), {}),
])
def test_not_execution(args, flags):
    assert not any(p['kind'] == 'signature' for p in split(*args, **flags))


MINUTES = 'Visto e aprovado em Conselho de Ministros. - Primeiro Signatário - Segundo Signatário.'
PRESIDENT = 'Publique-se.\nO Presidente da República, TITULAR DO CARGO.'
ISSUE = 'Promulgado em 16 de Junho de 1997.\n' + PRESIDENT
EFFECT = 'O presente diploma entra em vigor amanhã.'
ORDER = 'Portaria n.º 1/97\nde 25 de Maio\nManda o Governo da República Portuguesa o seguinte:'
SIGNED = 'Assinada em 22 de Maio de 1997.'
OFFICE = 'Pelo Ministro da Educação, Titular do Cargo.'


@pytest.mark.parametrize('first,approval,tail,move', [
    (EFFECT, MINUTES, ISSUE, True),
    (EFFECT, MINUTES.replace('Ministros.', 'Ministros de 1 de Junho de 1997.'), ISSUE, True),
    (EFFECT, MINUTES, 'Data desconhecida.', False),
    (EFFECT, MINUTES, ISSUE.replace('Junho', 'outro'), False),
    (EFFECT, 'Visto e aprovado em Conselho de Ministros. - 1 - Altera-se a lei.', ISSUE, False),
    ('«' + EFFECT, MINUTES, ISSUE + '»', False),
])
def test_council_line_before_separate_closing(tmp_path, monkeypatch, first, approval, tail, move):
    from compiler.frontends.repo_prov import folder, ids
    file = 'test/texto.md'
    body = 'Artigo 2.º\n' + first
    text = '\n'.join([body, approval, tail])
    (tmp_path / 'test').mkdir()
    (tmp_path / file).write_bytes(text.encode())
    chunks = [dict(path=['art:2'], file=file, label_raw='Artigo 2.º', line_start=1, line_end=3),
              dict(path=['sig'], file=file, label_raw=None, line_start=4, line_end=len(text.splitlines()))]
    monkeypatch.setattr(folder, 'provisions_A', lambda *a: chunks)
    rec = dict(unit='n:pt', act='test', path='test', root=str(tmp_path), title='Test', work='w:n:pt/test',
               expression='current', holding='n:pt', retrieved_from='file:test', licence='test',
               official_url=None, commit='0' * 40, print_derived=None)
    out = {}
    folder.emit_act(out, rec, ids, 'test', {})
    own = [(n['kind'], text.encode()[a:b].decode().strip()) for n in out['node']
           if n['kind'] in ('provision', 'signature') for _, a, b, _ in n['segments']]
    assert own == [('provision', body if move else body + '\n' + approval),
                   ('signature', approval + '\n' + tail if move else tail)]


def closing(first, tail, **flags):
    text = first + '\n' + tail
    raw = text.encode()
    info = dict(path=['text'], file='test/texto.md', **flags)
    pieces = E.split_file(raw, 0, len(raw), 'provision', info, unit='n:pt')
    if pieces:
        assert E._covers(raw, 0, len(raw), pieces)
    return [raw[p['s']:p['e']].decode().strip() for p in pieces or () if p['kind'] == 'signature']


@pytest.mark.parametrize('tail', [SIGNED + '\n' + OFFICE, SIGNED + '\n' + OFFICE + '\n(ver documento original)',
                                 SIGNED + '\n' + PRESIDENT, ISSUE, MINUTES + '\n' + ISSUE,
                                 'Aprovada em 22 de Maio de 1997.\nO Presidente da Assembleia, Titular do Cargo.'])
def test_standalone_order_with_enacting_colon(tail):
    assert closing(ORDER + '\n' + EFFECT, tail) == [tail]


@pytest.mark.parametrize('body,tail,flags', [
    (EFFECT, SIGNED + '\n' + OFFICE, {'form': True}),
    (EFFECT, SIGNED + '\n' + OFFICE, {'contents': True}),
    ('«' + EFFECT, SIGNED + '\n' + OFFICE, {}),
    ('O artigo passa a ter a seguinte redação:\n' + EFFECT, SIGNED + '\n' + OFFICE, {}),
    (EFFECT, SIGNED + '\n' + OFFICE + '\nAnexo à Portaria n.º 1/97', {}),
    (EFFECT, SIGNED + '\n' + EFFECT, {}),
    (EFFECT, SIGNED + '\n' + OFFICE + '\nRegulamento', {}),
    (EFFECT, SIGNED.replace('Maio', 'outro') + '\n' + OFFICE, {}),
    ('', SIGNED + '\n' + OFFICE, {}),
])
def test_nonterminal_or_quoted_order(body, tail, flags):
    assert not closing(ORDER + '\n' + body, tail, **flags)


def test_enumeration_then_dated_circular():
    body = 'CIRCULAR N° 1-2022\nSe emiten los siguientes lineamientos:\n1. El texto se publica en lugar visible.'
    dateline = 'San José, 10 de enero de 2022.'
    assert [p['kind'] for p in split(*CR[:2], body, dateline)] == ['provision', 'signature']
    assert not split(*CR[:2], body, dateline, last=False)
    assert not split(*CR[:2], body, dateline + '\nANEXO')


@pytest.mark.parametrize('block', [
    SIGNED + '\n' + OFFICE[:-1] + ', Secretário de Estado do Ensino.',
    SIGNED + '\n' + PRESIDENT + '\nReferendado em 25 de Maio de 1997.\n'
    'O Primeiro-Ministro, Ministro de Estado, Titular do Cargo.',
])
def test_delegated_office(block):
    assert closing(ORDER + '\n' + EFFECT, block) == [block]


@pytest.mark.parametrize('line', [CR[3], PT[3]])
def test_closing_inside_quotation(line):
    case = CR if line == CR[3] else PT
    assert not split(*case[:2], '«' + case[2], line)


PORTARIA = ORDER.replace('Governo da República Portuguesa', 'Governo, pelo Ministro da Educação,')


@pytest.mark.parametrize('office,portfolio', [
    ('Pelo Ministro', 'da Educação'), ('O Ministro', 'do Ambiente'),
    ('Pela Ministra', 'das Finanças'), ('A Ministra', 'da Saúde'),
    ('Pelo Ministro', 'da Agricultura, Pescas e Alimentação'),
])
def test_signature_with_repeated_portfolio(office, portfolio):
    last = f'{office} {portfolio}, Titular do Cargo, Secretário de Estado do Ensino.'
    block = f'Ministério {portfolio}.\n{SIGNED}\n{last}\n(ver documento original)'
    assert closing(PORTARIA + '\n' + EFFECT, block) == [block]
    assert closing(ORDER + '\n' + EFFECT, block) == [block]


@pytest.mark.parametrize('body,block', [
    ('', 'Ministério da Educação.\n' + SIGNED + '\n' + OFFICE),
    (EFFECT[:-1], 'Ministério da Educação.\n' + SIGNED + '\n' + OFFICE),
    (EFFECT, 'Ministério da Saúde.\n' + SIGNED + '\n' + OFFICE),
    (EFFECT, 'Ministério da Educação.\n' + SIGNED + '\n' + OFFICE[:-1] + ', regulamento anexo.'),
    (EFFECT, 'Ministério da Educação.\n' + SIGNED + '\n' + OFFICE + '\n1. Só depois se aplica.'),
    ('«' + EFFECT, 'Ministério da Educação.\n' + SIGNED + '\n' + OFFICE + '»'),
])
def test_unconfirmed_portfolio(body, block):
    assert not closing(ORDER + '\n' + body, block)
    assert not closing(PORTARIA + '\n' + body, block)


@pytest.mark.parametrize('case', [CR, PT])
def test_completed_quotation_before_operative_article(case):
    body = '«Texto\ncompleto.»\n' + case[2]
    assert [p['kind'] for p in split(*case[:2], body, case[3])] == ['provision', 'signature']


def _pt_article(minutes, issue=ISSUE, *, prefix='', **flags):
    body = 'Artigo 2.º\n' + EFFECT + '\n'
    raw = (prefix + body + minutes + '\n' + issue).encode()
    info = dict(path=['art:2'], file='x/texto.md', **flags)
    start = len(prefix.encode())
    parts = E.partition_members(raw, start, len(raw), 'provision', info, unit='n:pt') or []
    if parts:
        assert E._covers(raw, start, len(raw), parts)
        assert parts[0]['orig'] and parts[0]['s'] == start
    return [raw[p['s']:p['e']].decode() for p in parts if p['kind'] == 'signature']


@pytest.mark.parametrize('minutes', [MINUTES, MINUTES.replace('Ministros.', 'Ministros de 1 de Junho de 1997.')])
@pytest.mark.parametrize('prefix', ['', 'Artigo 1.º\n«Texto anterior.»\n'])
def test_council_inside_terminal_article(minutes, prefix):
    assert _pt_article(minutes, prefix=prefix) == [minutes + '\n' + ISSUE]


def test_council_inside_prior_quotation():
    assert not _pt_article(MINUTES, prefix='Artigo 1.º\nÉ transcrito:\n«')


@pytest.mark.parametrize('flags', [dict(contents=True), dict(form=True), dict(reserved=True)])
def test_council_structured_members(flags):
    assert not _pt_article(MINUTES, **flags)


def test_approval_without_signers():
    assert _pt_article('Visto e aprovado em Conselho de Ministros. - Anexo I.') == [ISSUE]


AGRI = 'da Agricultura, Pescas e Alimentação'
FIN = 'Pelo Ministro das Finanças, Titular do Cargo, Secretária de Estado do Orçamento.'
AG = 'O Ministro ' + AGRI + ', Titular do Cargo.'
ED = 'A Ministra da Educação, Titular do Cargo.'
PR = ('Decreto do Presidente da República n.º 1/97\n'
      'O Presidente da República decreta, nos termos da Constituição, o seguinte:')
REF = 'Referendado em 23 de Maio de 1997.\nO Primeiro-Ministro, Titular do Cargo.'


@pytest.mark.parametrize('group,offices', [
    ('Ministérios das Finanças e ' + AGRI, [FIN, AG]),
    ('Ministérios ' + AGRI + ', das Finanças e da Educação', [AG, FIN, ED]),
    ('Secretarias de Estado do Orçamento e da Cultura', ['O Secretário de Estado do Orçamento, Primeiro Titular.',
                                                       'A Secretária de Estado da Cultura, Segundo Titular.']),
    ('Ministério ' + AGRI, ['Pelo Ministro ' + AGRI + ', Primeiro Titular, Secretário de Estado Adjunto do Ministro '
                             + AGRI + '.']),
])
def test_collective_order(group, offices):
    block = group + '.\n' + SIGNED + '\n' + ' - '.join(offices)
    assert closing(ORDER + '\n' + EFFECT, block) == [block]


@pytest.mark.parametrize('offices', [
    [FIN], [FIN, FIN], [ED, FIN], [FIN, ED, AG], [FIN, ED[:-1]],
    [FIN, 'A Ministra da Educação, Titular do Cargo, fica sem efeito esta portaria.'],
    [FIN, ED + '\nArtigo 2.º'], [FIN, ED + ' - Aplica-se a lei.'],
])
def test_group_requires_all_offices_in_order(offices):
    block = 'Ministérios das Finanças e da Educação.\n' + SIGNED + '\n' + ' - '.join(offices)
    assert not closing(ORDER + '\n' + EFFECT, block)


@pytest.mark.parametrize('first,last', [(PR, REF + ' - ' + ED),
                                        (PR.replace(' decreta', ', ouvido o Governo, decreta'), REF)])
def test_countersigned_presidential_decree(first, last):
    block = SIGNED.replace('Assinada', 'Assinado') + '\n' + PRESIDENT + '\n' + last
    assert closing(first + '\n' + EFFECT, block) == [block]


@pytest.mark.parametrize('tail', [REF + ' - A disposição aplica-se.', REF + ' - ' + ED + ' - ' + AG,
                                  REF.replace('Primeiro-Ministro', 'Diretor') + ' - ' + ED])
def test_countersignature_needs_both_offices(tail):
    assert not closing(PR + '\n' + EFFECT, SIGNED + '\n' + PRESIDENT + '\n' + tail)


@pytest.mark.parametrize('separate', [True, False])
@pytest.mark.parametrize('section', [True, False])
def test_subscription_precedes_annex(tmp_path, monkeypatch, separate, section):
    from compiler.frontends.repo_prov import folder, ids
    file = 'test/texto.md'
    body = 'Artigo 2.º\n' + EFFECT
    block = '\n'.join([MINUTES, ISSUE, REF])
    annex = 'ANEXO I\nTabela de preços.\nLinha final.'
    text = '\n'.join([body, block, '', annex])
    (tmp_path / 'test').mkdir()
    (tmp_path / file).write_bytes(text.encode())
    chunks = [dict(path=['art:2'], file=file, label_raw='Artigo 2.º', line_start=1,
                   line_end=8 if separate else 12, context=['cap:ii'] if section else [])]
    if separate:
        chunks.append(dict(path=['ann:i'], file=file, label_raw='ANEXO I', line_start=10, line_end=12))
    monkeypatch.setattr(folder, 'provisions_A', lambda *a: chunks)
    rec = dict(unit='n:pt', act='test', path='test', root=str(tmp_path), title='Test', work='w:n:pt/test',
               expression='current', holding='n:pt', retrieved_from='file:test', licence='test',
               official_url=None, commit='0' * 40, print_derived=None)
    out = {}
    folder.emit_act(out, rec, ids, 'test', {})
    own = [(n['kind'], text.encode()[a:b].decode().strip()) for n in out['node']
           if n['kind'] in ('provision', 'signature') for _, a, b, _ in n['segments']]
    assert own == [('provision', body), ('signature', block)]
    assert any(n['kind'] == 'annex' for n in out['node'])


@pytest.mark.parametrize('prefix,line,extra,flags', [
    ('Artigo 1.º\n«', 'ANEXO I', '', {}), ('', 'ANEXO I', '', {'form': True}),
    ('', 'ANEXO I', '', {'reserved': True}), ('', 'ANEXO I', '', {'contents': True}),
    ('', 'ANEXO I', '', {'join': True}), ('', 'ANEXO I', '\nArtigo 3.º\nFica revogado o regime anterior.', {}),
])
def test_no_approval_shift_past_structure(prefix, line, extra, flags):
    signatures = _pt_article(MINUTES, ISSUE + '\n' + REF + extra + '\n' + line + '\nTabela de preços.',
                             prefix=prefix, **flags)
    assert all(not part.startswith('Visto e') for part in signatures)


MINISTRY = 'Ministério da Educação.\n' + SIGNED + '\n' + OFFICE
SEE = '(ver documento original)'
CARTA = 'Anexo a que se refere o n.º 1.º da Portaria n.º 1/97'


@pytest.mark.parametrize('title,body', [
    ('ANEXO', SEE), ('MAPA ANEXO', 'Universidade Aberta\n' + SEE),
    (CARTA, 'Carta de reserva\nMunicípio de Lisboa\n' + SEE),
    ('Anexo à Portaria n.º 1/97', 'Curso especializado\n1 - Estudos.\n2 - Exames.'),
    ('Anexo à Portaria n.º 1/97, de 25 de Maio', 'Regulamento do curso.'),
    ('Mapa anexo à Portaria n.º 1/97', SEE), ('Mapa a que se refere o n.º 2.º da Portaria n.º 1/97', SEE),
])
def test_order_attachment(tmp_path, monkeypatch, title, body):
    _attachment(tmp_path, monkeypatch, PORTARIA + '\n' + EFFECT, MINISTRY, title, body)


def _attachment(tmp_path, monkeypatch, first, signed, title, body):
    from compiler.frontends.repo_prov import folder, ids
    text = '\n'.join((first, signed, title, body))
    data = text.encode()
    (tmp_path / 'test').mkdir()
    (tmp_path / 'test/texto.md').write_bytes(data)
    chunks = [dict(path=['text'], file='test/texto.md', label_raw=None,
                   line_start=1, line_end=len(text.splitlines()), context=[])]
    monkeypatch.setattr(folder, 'provisions_A', lambda *a: chunks)
    rec = dict(unit='n:pt', act='test', path='test', root=str(tmp_path), title='Test', work='w:n:pt/test',
               expression='current', holding='n:pt', retrieved_from='file:test', licence='test',
               official_url=None, commit='0' * 40, print_derived=None)
    out = {}
    folder.emit_act(out, rec, ids, 'test', {})
    rows = [n for n in out['node'] if n['kind'] in ('signature', 'provision', 'annex')]
    assert [n['kind'] for n in rows] == ['provision', 'signature', 'annex']
    assert rows[0]['ext']['path'] == ['text']
    assert rows[2]['label_raw'] == title and rows[2]['label_source'] == 'text'
    assert len({n['parent_key'] for n in rows}) == 1
    assert [b''.join(data[s:e] for _, s, e, _ in n['segments']).decode().strip() for n in rows] == [
        first, signed, title + '\n' + body]


@pytest.mark.parametrize('tail,flags', [
    (CARTA, {}), (CARTA.replace('1/97', '2/97') + '\n' + SEE, {}),
    ('ANEXO I\n' + SEE + '\nANEXO II\n' + SEE, {}), ('ANEXO\nArtigo 1.º\nRegra.', {}),
    ('ANEXO\n«Indicação»', {}), ('ANEXO\nMAPA II\n' + SEE, {}),
    ('ANEXO\n' + SEE, {'form': True}), ('ANEXO\n' + SEE, {'contents': True}),
    ('ANEXO\n' + SEE, {'join': True}), ('ANEXO\n' + SEE, {'context': ['chap:i']}),
])
def test_uncertain_or_nested_attachment(tail, flags):
    assert not closing(PORTARIA + '\n' + EFFECT, MINISTRY + '\n' + tail, **flags)


@pytest.mark.parametrize('last', ['', '\n' + REF, '\n' + REF + ' - ' + ED,
                                 '\n' + REF.replace('O Primeiro-', 'Pelo Primeiro-')])
def test_decree_with_printed_publication_reference(last):
    block = SIGNED.replace('Assinada', 'Assinado') + '\n' + PRESIDENT + last + '\n110123456'
    assert closing(PR + '\n' + EFFECT, block) == [block]


@pytest.mark.parametrize('number', ['000000000', '11012345', '1101234567', '110123456.',
                                    '110123456\nAnexo', '110123456\n110123457'])
def test_not_a_publication_reference(number):
    block = SIGNED.replace('Assinada', 'Assinado') + '\n' + PRESIDENT + '\n' + number
    assert not closing(PR + '\n' + EFFECT, block)


def test_reference_does_not_certify_an_incomplete_execution():
    block = SIGNED.replace('Assinada', 'Assinado') + '\n' + PRESIDENT + '\n110123456'
    assert not closing(PR + '\n' + EFFECT, block.replace('Publique-se.\n', ''))
    assert not closing(PR + '\n' + EFFECT, block.replace('Presidente da República', 'Diretor'))
    assert not closing(PR, block)
    assert not closing(PR + '\n' + EFFECT, block, form=True)
    assert not closing(PR + '\n«' + EFFECT, block)
    assert not closing(ORDER + '\n' + EFFECT, block)


ONE = 'Visto e aprovado em Conselho de Ministros de 1 de Junho de 1997. - Primeiro Titular do Cargo.'


@pytest.mark.parametrize('minutes', [ONE, ONE.replace('Primeiro Titular do Cargo', 'Um Outro Titular')])
def test_dated_council_single_signer(minutes):
    assert _pt_article(minutes) == [minutes + '\n' + ISSUE]


@pytest.mark.parametrize('minutes,issue', [
    (ONE.replace('Ministros de 1 de Junho de 1997', 'Ministros'), ISSUE),
    (ONE.replace('Primeiro Titular do Cargo', 'Anexo I'), ISSUE),
    (ONE.replace('Primeiro Titular do Cargo', 'É o referido no Anexo'), ISSUE),
    (ONE, ISSUE.rsplit('\n', 1)[0]),
    (ONE, ISSUE.replace('Presidente da República', 'Ministro das Finanças')),
    (ONE, ISSUE + '\nOutra matéria.'),
])
def test_no_single_signer_block(minutes, issue):
    assert minutes + '\n' + issue not in _pt_article(minutes, issue)


def test_single_signer_quote_or_form():
    assert not _pt_article(ONE, prefix='Artigo 1.º\nTranscrição:\n«')
    assert not _pt_article(ONE, form=True)
    assert not _pt_article(ONE, reserved=True)


SCIENCE = 'da Ciência, Inovação e Ensino Superior'
COURSE = 'da Ciência e do Ensino Superior'
GRAPH = '(ver quadro no documento original)'
SHEET = 'QUADRO N.º 1\n1.º semestre\n' + GRAPH
PLAN = 'Curso de especialização\n' + SHEET + '\n' + SHEET.replace('1', '2')


def _minister(portfolio=SCIENCE, male=False):
    call, office = ('pelo Ministro ', 'O Ministro ') if male else ('pela Ministra ', 'A Ministra ')
    return (f'Portaria n.º 1/2004\nde 27 de Outubro\nManda o Governo, {call}{portfolio}, o seguinte:\n' + EFFECT,
            f'{office}{portfolio}, Titular do Cargo, em 12 de Outubro de 2004.')


@pytest.mark.parametrize('first,signed,body', [
    (*_minister(), 'Escola Superior\nCurso profissional\n' + GRAPH),
    (*_minister(), 'Licenciatura em Arquitectura\nQUADRO N.º 5\n5.º ano\n' + GRAPH),
    (*_minister(COURSE, True), PLAN), (*_minister(COURSE, True), 'Instituto Politécnico\n' + GRAPH),
])
def test_inline_dated_attachment(tmp_path, monkeypatch, first, signed, body):
    _attachment(tmp_path, monkeypatch, first, signed, 'ANEXO', body)


INTRO, END = _minister()
ATTACHED = '\nANEXO\n' + PLAN


@pytest.mark.parametrize('first,end,tail,flags', [
    (INTRO, END.replace(SCIENCE, COURSE), ATTACHED, {}),
    (INTRO, END.replace('A Ministra', 'O Ministro'), ATTACHED, {}),
    (INTRO, END.replace('12 de Outubro','31 de Junho'), ATTACHED, {}),
    (INTRO, END.replace('Outubro', 'XXX'), ATTACHED, {}),
    (INTRO, END.replace('Titular do Cargo', 'titular'), ATTACHED, {}),
    (INTRO, END, ATTACHED.replace('ANEXO', 'ANEXO I'), {}),
    (INTRO, END, ATTACHED.replace('QUADRO N.º 2', 'QUADRO N.º 1'), {}),
    (INTRO, END, ATTACHED.replace(GRAPH, '...'), {}),
    (INTRO, END, ATTACHED + ATTACHED, {}), (INTRO, END, ATTACHED.replace('QUADRO', 'Mapa'), {}),
    (INTRO, END, ATTACHED.replace('Curso', '«Curso»'), {}), ('«' + INTRO, END, ATTACHED, {}),
    (INTRO[:-1], END, ATTACHED, {}), (INTRO + '\nO seguinte:', END, ATTACHED, {}),
    (INTRO, END, ATTACHED, {'form': True}), (INTRO, END, ATTACHED, {'contents': True}),
    (INTRO, END, ATTACHED, {'join': True}), (INTRO, END, ATTACHED, {'context': ['chap:i']}),
])
def test_ambiguous_dated_order(first, end, tail, flags):
    assert not closing(first, end + tail, **flags)


DECREE = ('Decreto-Lei n.º 4/97\nde 12 de Junho\nConsiderando a situação:\n'
          'Nos termos da alínea a) do n.º 1 do artigo 201.º da Constituição, o Governo decreta o seguinte:')
SOLE = 'Artigo único\nAplicação\n1 - A decisão aplica-se no território nacional.\n2 - ' + EFFECT
DATED = MINUTES.replace('Ministros.', 'Ministros de 1 de Junho de 1997.')
SUBSCRIPTION = '\n'.join([DATED, ISSUE, REF])


def _decree(first=DECREE, article=SOLE, closing=SUBSCRIPTION, **flags):
    data = '\n'.join([first, article, closing]).encode()
    info = dict(dict(file='test/texto.md', path=['text'], _members={}), **flags)
    parts = E.split_file(data, 0, len(data), 'provision', info, unit='n:pt') or []
    if parts:
        assert E._covers(data, 0, len(data), parts)
    return parts, [(p['kind'], data[p['s']:p['e']].decode().strip()) for p in parts]


@pytest.mark.parametrize('first, article, closing', [
    (DECREE, SOLE, SUBSCRIPTION),
    (DECREE, 'Artigo único\n' + EFFECT, SUBSCRIPTION),
    (DECREE, SOLE, SUBSCRIPTION.replace('Segundo Signatário', "Segundo d'Exemplo Signatário")),
    (DECREE.replace('Decreto-Lei', 'Decreto'), SOLE,
     SUBSCRIPTION.replace('Promulgado', 'Assinado') + '\n123456789'),
])
def test_decree_with_a_single_printed_article(first, article, closing):
    parts, owned = _decree(first, article, closing)
    assert owned == [('preamble', first), ('provision', article), ('signature', closing)]
    assert (parts[1]['path'], parts[1]['label']) == (['art:1'], 'Artigo único')


@pytest.mark.parametrize('first,article,closing,flags', [
    (DECREE, SOLE, SUBSCRIPTION, dict(_members={'art:1': None})),
    (DECREE, SOLE, SUBSCRIPTION, dict(file='test/text.md')),
    (DECREE, SOLE, SUBSCRIPTION, dict(form=True)),
    (DECREE, SOLE, SUBSCRIPTION, dict(context=['ann:i'])),
    (DECREE.replace('Governo', 'Diretor'), SOLE, SUBSCRIPTION, {}),
    (DECREE, '«' + SOLE + '»', SUBSCRIPTION, {}),
    (DECREE, SOLE + '\nArtigo 2.º\n' + EFFECT, SUBSCRIPTION, {}),
    (DECREE, SOLE + '\nArtigo único\n' + EFFECT, SUBSCRIPTION, {}),
    (DECREE, SOLE.replace('Aplicação', 'Passa a ter a seguinte redação:'), SUBSCRIPTION, {}),
    (DECREE, SOLE, SUBSCRIPTION.replace('Primeiro-Ministro', 'Diretor'), {}),
    (DECREE, SOLE, SUBSCRIPTION.replace('Publique-se.', 'Publique-se o presente documento.'), {}),
    (DECREE, SOLE, SUBSCRIPTION.replace('Segundo Signatário', 'Após a aprovação da lei'), {}),
    (DECREE, SOLE, SUBSCRIPTION + '\n' + EFFECT, {}),
    (DECREE, SOLE, SUBSCRIPTION + '\n12345678', {}),
])
def test_decree_requires_distinct_unoccupied_address_and_complete_block(first, article, closing, flags):
    parts, _ = _decree(first, article, closing, **flags)
    assert not any(p.get('path') == ['art:1'] for p in parts)


_SEAL = ("Ordiniamo che il presente decreto, munito del sigillo dello Stato, sia inserto nella raccolta "
         "ufficiale delle leggi e dei decreti del Regno d'Italia, mandando a chiunque spetti di osservarlo "
         "e di farlo osservare.\n\nDato a Roma, addi' 2 marzo 1924.\n\nFIRMA.\n\nSigla.\n\nVisto, il Guardasigilli: Sigla.")
_REGISTER = ("Registrato alla Corte dei conti, addi' 14 marzo 1924.\n\n"
             'Atti del Governo, registro 222, foglio 83. - Sigla.')
_BODY = 'Art. 2.\n\nLa disposizione entra in vigore il giorno della pubblicazione.'


def _royal(body=_BODY, seal=_SEAL, *, suffix='', number=2, last=True, **kw):
    data = (body + '\n\n' + seal + suffix).encode()
    path = 'art:' + str(number)
    c = dict(path=[path], file=f'normativa/regio-decreto/1924/11/art-{number:03}.md', _members={path: data})
    c.update(kw)
    return E.split_file(data, 0, len(data), 'provision', c, last=last, unit='n:it') or []


@pytest.mark.parametrize('number,seal,register', [
    (1, _SEAL, True), (2, _SEAL, False),
    (2, _SEAL.replace('1924.', '1924 - Anno IV'), True),
    (2, _SEAL.replace('raccolta', 'Raccolta').replace('il Guardasigilli', 'Il guardasigilli'), False),
])
def test_sealed_decree(number, seal, register):
    body = _BODY.replace('Art. 2.', 'Articolo unico.') if number == 1 else _BODY
    suffix = '\n\n' + _REGISTER if register else ''
    data = (body + '\n\n' + seal + suffix).encode()
    parts = _royal(body, seal, suffix=suffix, number=number)
    assert [p['kind'] for p in parts] == ['provision', 'signature'] + (['note'] if register else [])
    assert parts[0]['orig'] and E._covers(data, 0, len(data), parts)
    assert [data[p['s']:p['e']].decode() for p in parts] == [body, seal] + ([_REGISTER] if register else [])


@pytest.mark.parametrize('case', [
    {'body': 'Art. 2.'}, {'body': 'Art. 2.\nIl testo è il seguente:'},
    {'body': _BODY + '\nArt. 3.\nÈ abrogata la disposizione.'}, {'body': _BODY + '\n«Nuovo testo.'},
    {'body': _BODY.replace('Art. 2.', 'Articolo unico.')}, {'number': 1}, {'last': False}, {'form': True},
    {'contents': True}, {'context': ['ann:1']}, {'file': 'allegati/art-002.md'}, {'_members': {}},
    {'_members': {'art:2': None}}, {'suffix': '\n\nAGGIORNAMENTO (1)\nNuovo testo.'},
    {'suffix': '\n\n' + _REGISTER.replace('registro 222', 'capitolo')},
    {'seal': _SEAL.replace('marzo', 'maggio prossimo')}, {'seal': _SEAL.replace('inserto', 'esaminato')},
    {'seal': _SEAL.replace('Sigla.', 'È abrogato il decreto.')}, {'seal': _SEAL.split('Visto,')[0]},
])
def test_unconfirmed_seal(case):
    seam = len(case.get('body', _BODY).encode()) + 2
    assert not any(p['kind'] == 'signature' and p['s'] == seam for p in _royal(**case))


LIST = '2.º A proposta inclui os seguintes elementos:\na) Nome da instituição;\nb) Local de instalação.'
NUMBERED = '1.º São estabelecidas as condições de instalação.\n' + LIST + '\n3.º ' + EFFECT


@pytest.mark.parametrize('body', [
    NUMBERED,
    NUMBERED.replace('2.º', '2.º\n').replace(' A proposta', 'A proposta'),
    NUMBERED.replace('1.º São estabelecidas as condições de instalação.',
                     '1.º Os limites são os seguintes:\n' + SEE),
    NUMBERED.replace('3.º', '3.º Os prazos são os seguintes:\na) Um ano;\nb) Dois anos.\n4.º'),
])
def test_list_inside_order_with_matching_issuer(body):
    assert closing(PORTARIA + '\n' + body, MINISTRY) == [MINISTRY]


def test_list_before_attachment(tmp_path, monkeypatch):
    _attachment(tmp_path, monkeypatch, PORTARIA + '\n' + NUMBERED, MINISTRY,
                'Anexo à Portaria n.º 1/97, de 25 de Maio', 'Limites gerais.\n' + SEE)


@pytest.mark.parametrize('edit', [
    'A norma passa a ter a seguinte redação:', 'É aditada a seguinte disposição:',
    'O anexo tem os seguintes elementos:', 'São introduzidos os seguintes elementos:',
    '«A proposta inclui os seguintes elementos:', 'A proposta inclui os seguintes elementos:»',
])
def test_list_or_insert_not_established(edit):
    assert not closing(PORTARIA + '\n' + NUMBERED.replace(LIST.split(' ', 1)[1].split('\n')[0], edit), MINISTRY)


@pytest.mark.parametrize('bad', [LIST.replace('b)', 'c)'), LIST.replace('a)', 'A)'),
                                 LIST.replace('b) Local', 'Artigo 2.º\nLocal'),
                                 LIST.replace('a)', '«a)'), LIST.replace('b) Local de instalação.', '')])
def test_list_requires_ordered_evidence(bad):
    assert not closing(PORTARIA + '\n' + NUMBERED.replace(LIST, bad), MINISTRY)


@pytest.mark.parametrize('tail', [OFFICE, MINISTRY.replace('Educação.', 'Cultura.'), MINISTRY + '\nAnexo'])
def test_listing_alone_not_sufficient(tail):
    assert not closing(PORTARIA + '\n' + NUMBERED, tail)


def test_conditions_of_presidential_order():
    body = ('O presente indulto é concedido sob as seguintes condições resolutivas:\n'
            'a) Cumprir as obrigações;\nb) Não infringir as normas aplicáveis.')
    tail = SIGNED.replace('Assinada', 'Assinado') + '\n' + PRESIDENT + '\n' + REF
    assert closing(PR + '\n' + EFFECT + '\n' + body, tail) == [tail]
    assert not closing(PR + '\n' + EFFECT + '\n' + body.replace('b)', 'c)'), tail)
    assert not closing(PR + '\n' + EFFECT + '\n' + body, tail.split('\nReferendado')[0])


REG = 'reglamentos/entidad/2005/reglamento/articulo-2.md'
EFFECT_CR = 'Artículo 2º—Rige a partir de su publicación en el Diario Oficial La Gaceta.'
PLACE = 'San José, 29 de junio del 2005.'


def regulation(body=EFFECT_CR, line=PLACE, *, members=None, **flags):
    raw = (body + '\n' + line).encode()
    if members is None:
        members = {'art:1': b'...', 'art:2': raw}
    return split('n:cr', REG, body, line, _members=members, **flags)


@pytest.mark.parametrize('line', [PLACE, 'San José, 26 de enero del 2006',
                                  'San José, 09 de setiembre del 2005.', 'San José, 29 de febrero del 2004.'])
def test_last_regulation_date(line):
    article, date = regulation(line=line)
    assert article['kind'] == 'provision' and article['orig'] and date['kind'] == 'signature'
    assert article['e'] == date['s'] == len((EFFECT_CR + '\n').encode())


@pytest.mark.parametrize('kw', [dict(line='San José, 29 de febrero del 2005.'),
                                dict(line=PLACE + ' Anexo'), dict(body=EFFECT_CR[:-1]),
                                dict(body='Artículo 2º—'), dict(body=EFFECT_CR.replace('2º', '1º')),
                                dict(body='Artículo 2º—Sustitúyase el artículo: ' + EFFECT_CR),
                                dict(body=EFFECT_CR.replace('Rige', '«Rige')), dict(body='TÍTULO I\n' + EFFECT_CR),
                                dict(members={}), dict(members={'art:2': b'different'}),
                                dict(last=False), dict(join=True), dict(form=True), dict(reserved=True),
                                dict(contents=True), dict(context=['art:1'])])
def test_not_a_regulation_date(kw):
    assert all(p['kind'] != 'signature' for p in regulation(**kw))


def test_regulation_with_following_article():
    assert not regulation(members={'art:2': (EFFECT_CR + '\n' + PLACE).encode(), 'art:10': b'...'})


STATUTE = 'leyes/2019/9754/articulo-2.md'
FINAL_CR = ('ARTÍCULO 2- Transparencia y rendición de cuentas.\n'
            'El informe incluirá lo siguiente:\na) Los gastos de administración;\nb) Los intereses.\nRige a partir de su publicación.')
GIVEN = ('Dado en la Presidencia de la República, San José, a los dos días del mes '
         'de octubre del año dos mil diecinueve.')
PUBLISH = 'Ejecútese y publíquese.'


def statute(body=FINAL_CR, line=GIVEN, order=PUBLISH, *, members=None, file=STATUTE, **flags):
    line += '\n' + order
    raw = (body + '\n' + line).encode()
    if members is None:
        members = {'art:1': b'...', 'art:2': raw}
    return split('n:cr', file, body, line, _members=members, **flags)


@pytest.mark.parametrize('line,order', [(GIVEN, PUBLISH), (GIVEN.replace('José,', 'José'), PUBLISH.upper()),
                                        (GIVEN.replace('dos días', 'veintidós días'), PUBLISH[:-1])])
def test_presidency_and_publication(line, order):
    article, execution = statute(line=line, order=order)
    assert article['kind'] == 'provision' and article['orig'] and execution['kind'] == 'signature'
    assert article['e'] == execution['s'] == len((FINAL_CR + '\n').encode())


@pytest.mark.parametrize('kw', [dict(body='ARTÍCULO 2-'), dict(body=FINAL_CR.replace('2-', '3-')),
                                dict(body=FINAL_CR.replace('Transparencia', '«Transparencia')),
                                dict(body=FINAL_CR.replace('El informe', 'Artículo 3- El informe')),
                                dict(body=FINAL_CR.replace('El informe', 'Se reforma el artículo 3: El informe')),
                                dict(body=FINAL_CR[:-1]), dict(line=GIVEN.replace('octubre', 'ejemplo')),
                                dict(order=PUBLISH + ' Anexo'), dict(order='Publíquese.'),
                                dict(members={}), dict(members={'art:2': b'...'}), dict(file=REG),
                                dict(body=FINAL_CR.replace('b)', 'c)')),
                                dict(last=False), dict(join=True), dict(form=True), dict(contents=True),
                                dict(reserved=True), dict(context=['art:1'])])
def test_not_a_presidency_execution(kw):
    assert all(p['kind'] != 'signature' for p in statute(**kw))


REFORM_CR = ('ARTÍCULO 2- Se reforma el artículo 65 de la ley. El texto es el siguiente:\n'
             'Artículo 65- Se presentará la declaración en el plazo indicado.\n'
             'Rige a partir de su publicación.')


def test_execution_does_not_relabel_replacement():
    article, execution = statute(body=REFORM_CR)
    assert article['kind'] == 'provision' and article['orig'] and execution['kind'] == 'signature'
    assert article['e'] == execution['s'] == len((REFORM_CR + '\n').encode())


@pytest.mark.parametrize('body', [REFORM_CR.replace('65-', '66-'), REFORM_CR.replace('65-', '65- «'),
                                  REFORM_CR.replace('Rige', 'Artículo 66- Rige'),
                                  REFORM_CR.replace('Rige', 'No rige'), REFORM_CR.replace('Artículo', '> Artículo')])
def test_replacement_not_delimited(body):
    assert all(p['kind'] != 'signature' for p in statute(body=body))


TREATY = 'Artigo único\nÉ aprovado o Acordo entre as Partes sobre Cooperação.'
SIGNED_BLOCK = SUBSCRIPTION.replace('Promulgado', 'Assinado')
TREATY_FRONT = 'ACORDO ENTRE AS PARTES SOBRE COOPERAÇÃO\nAs Partes acordam no seguinte:'


def treaty(approval=TREATY, block=SIGNED_BLOCK, front=TREATY_FRONT, *, before='',
           first='Artigo 1', addr='art:1', file='texto.md', **flags):
    body = '\n'.join([approval, block, front])
    source = (before + body + '\n' + first + '\nAplicação').encode()
    start, end = len(before.encode()), len((before + body).encode())
    c = dict(path=['art:único'], file=file, **flags)
    parts = E.partition_members(source, start, end, 'provision', c, last=False,
                                unit='n:pt', next_article=dict(path=[addr], file=file))
    if parts:
        assert E._covers(source, start, end, parts)
        assert parts[0]['orig']
        return [(p['kind'], source[p['s']:p['e']].decode().strip()) for p in parts]


@pytest.mark.parametrize('approval,block,front,first', [
    (TREATY, SIGNED_BLOCK, TREATY_FRONT, 'Artigo 1'),
    ('Artigo único. É aprovado o Protocolo de Cooperação.', SIGNED_BLOCK,
     'PROTOCOLO DE COOPERAÇÃO\nAs Partes acordam no seguinte:', 'Artigo 1.º'),
    ('Artigo único. É aprovada, para ratificação, a Convenção contra a Discriminação.',
     SIGNED_BLOCK.replace('Assinado', 'Ratificado'),
     'CONVENTION CONTRE LA DISCRIMINATION\nLes Parties sont convenues de ce qui suit:', 'Article 1'),
])
def test_treaty_after_decree_execution(approval, block, front, first):
    assert treaty(approval, block, front, first=first) == [
        ('provision', approval), ('signature', block), ('preamble', front)]


@pytest.mark.parametrize('kw', [dict(form=True), dict(join=True), dict(before='«Texto:\n'),
    dict(file='outro.md'), dict(addr='art:2'), dict(first='Artigo 2'), dict(block=ISSUE),
    dict(block=SIGNED_BLOCK.replace('Assinado em', 'Exemplo em')), dict(approval='Artigo único'),
    dict(front=TREATY_FRONT.replace('ACORDO', 'PROTOCOLO')), dict(front='ANEXO'),
    dict(front=TREATY_FRONT + '\nArtigo 2.º\nUma disposição.'),
    dict(approval=TREATY.replace('aprovado', 'alterado'))])
def test_treaty_requires_independent_approval_and_following_article(kw):
    assert not treaty(**kw)


MK_RULE = ('# Член 2\nОвој правилник влегува во сила осмиот ден од денот на објавувањето во '
           '„Службен весник на Република Северна Македонија“.')
MK_OFFICES = 'Министер Министер за образование и наука, за внатрешни работи, А, с.р. Б, с.р.'
MK_HOST = ('n:mk', 'pravilnik/2019/issue/art-002.md')


@pytest.mark.parametrize('line', [MK_OFFICES, 'Министер за труд и\nМинистер за финансии, социјална политика, А, с.р. Б, с.р.'])
def test_joint_subscription_unchanged(line):
    pieces = split(*MK_HOST, MK_RULE, line)
    assert [p['kind'] for p in pieces] == ['provision', 'signature']
    assert pieces[0]['orig'] and pieces[1]['s'] == len((MK_RULE + '\n').encode())
    assert (MK_RULE + '\n' + line).encode()[pieces[1]['s']:pieces[1]['e']] == line.encode()


@pytest.mark.parametrize(('body', 'line'), [
    (MK_RULE.replace('Член 2', 'Член 3'), MK_OFFICES),
    (MK_RULE.replace('Овој', '„Овој'), MK_OFFICES),
    (MK_RULE, MK_OFFICES.replace('с.р.', '...')),
    (MK_RULE, MK_OFFICES + '\nЧлен 3'),
    ('# Член 2', MK_OFFICES),
    (MK_RULE, MK_OFFICES.replace('за образование', 'Член 3')),
])
def test_joint_subscription_needs_complete_article(body, line):
    assert not split(*MK_HOST, body, line)


@pytest.mark.parametrize('flags', [dict(form=True), dict(join=True), dict(context=['ann:1']), dict(last=False)])
def test_joint_subscription_not_template(flags):
    assert not split(*MK_HOST, MK_RULE, MK_OFFICES, **flags)


_TN_CREDITS = 'decrets/2019/0000-0999/0100-repartition-des-credits-octroi-de-credits-complementaires/fr/fin.md'
_TN_SIGN = 'Tunis, le 18 mars 2019.\nLe Chef du Gouvernement\nNom Prénom'
_TN_TABLES = [
    'TABLEAU "A" : VIREMENT DE CREDITS DE PARTIE A PARTIE\nET D\'ARTICLE A ARTICLE',
    'TABLEAU "B" : REPARTITION DES CREDITS COMPLEMENTAIRES',
    'TABLEAU "C" : REPARTITION DES CREDITS D\'ENGAGEMENT ET DES CREDITS DE PAIEMENT',
    'TABLEAU "D" : CREDITS D\'ENGAGEMENT ET CREDITS DE PAIEMENT COMPLEMENTAIRES',
]


def _fiscal_rows():
    blocks = [_TN_SIGN]
    for i, title in enumerate(_TN_TABLES):
        blocks.append(title + " POUR L'ANNEE 2018\nTITRE " + ('I' if i < 2 else 'II') + '\n(En Dinars)\n'
                      'Numéros des Parties Numéros des Articles Désignation des chapitres, parties et articles\n'
                      'CHAPITRE 1 : PREMIER SERVICE\n2 Moyens des services 50 000\nTOTAL DU CHAPITRE 1 = 50 000\n'
                      'CHAPITRE 2 : SECOND SERVICE\n1 Etat 90 000\nTOTAL GENERAL = 140 000')
    return '\n\n'.join(blocks)


def _fiscal(text, file=_TN_CREDITS, last=True, **kw):
    A = text.encode()
    c = dict(path=['fin'], file=file, **kw)
    return E.split_file(A, 0, len(A), 'signature', c, unit='n:tn', last=last) or []


@pytest.mark.parametrize('block', [_TN_SIGN, 'Tunis, le 18 mars 2019.\nPour Contreseing\nLe ministre des finances\n'
                                    'Nom Prénom Le Chef du Gouvernement\nPrénom Nom'])
def test_tn_fiscal_annexes_after_subscription(block):
    text = _fiscal_rows().replace(_TN_SIGN, block)
    A = text.encode()
    parts = _fiscal(text)
    assert [p['kind'] for p in parts] == ['signature'] + ['annex'] * 4
    assert E._covers(A, 0, len(A), parts) and parts[0]['orig']
    assert A[:parts[0]['e']].decode() == block
    for annex, title in zip(parts[1:], _TN_TABLES):
        heading, table = annex['children']
        assert heading['kind'] == 'heading' and table['kind'] == 'table'
        assert A[heading['s']:heading['e']].decode() == title + " POUR L'ANNEE 2018"
        assert A[table['s']:table['e']].startswith(b'TITRE I')
        assert A[table['s']:table['e']].count(b'CHAPITRE') == 3


@pytest.mark.parametrize('src,repl', [('2018', '2017'), ('TITRE I', 'TITRE II'), ('(En Dinars)', ''),
                                      ('TABLEAU "B"', 'TABLEAU "D"'), ('TABLEAU "C"', '«TABLEAU "C"'),
                                      ('TOTAL GENERAL = 140 000', 'Suite'), ('Tunis, le', 'Fait le'),
                                      ('2 Moyens', 'Article 2. Dépenses\n2 Moyens'),
                                      ('1 Etat', 'Formulaire à remplir : ______\n1 Etat')])
def test_tn_uncertain_fiscal_boundaries(src, repl):
    assert not _fiscal(_fiscal_rows().replace(src, repl, 1))


def test_tn_other_members_and_continuations():
    text = _fiscal_rows()
    assert not _fiscal(text, file=_TN_CREDITS.replace('decrets', 'lois'))
    assert not _fiscal(text, last=False) and not _fiscal(text, form=True)
    assert not _fiscal(text + '\nArticle premier. La loi est publiée.')


def test_fiscal_labels_and_flattened_tables(tmp_path, monkeypatch):
    from compiler.frontends.repo_prov import folder, ids
    text = _fiscal_rows()
    fn = tmp_path / _TN_CREDITS
    fn.parent.mkdir(parents=True)
    fn.write_bytes(text.encode())
    rel = _TN_CREDITS.rsplit('/', 1)[0]
    chunks = [dict(path=['fin'], file=_TN_CREDITS, label_raw=None, line_start=1,
                   line_end=len(text.splitlines()))]
    monkeypatch.setattr(folder, 'provisions_A', lambda *a: chunks)
    rec = dict(unit='n:tn', act=rel, path=rel, root=str(tmp_path), title='Test', work='w:n:tn/' + rel,
               expression='current', holding='n:tn', retrieved_from='file:test', licence='test',
               official_url=None, commit='0' * 40, print_derived=None)
    out = {}
    folder.emit_act(out, rec, ids, 'test', {})
    root, member, signature, *rest = out["node"]
    assert member["kind"] == "division" and member["parent_key"] == root["node_key"]
    assert signature["parent_key"] == member["node_key"]
    assert signature['kind'] == 'signature' and len(rest) == 12
    for i in range(4):
        annex, heading, table = rest[3*i:3*i+3]
        assert annex['kind'] == 'annex' and annex['parent_key'] == member['node_key']
        assert annex.get('label_raw') == 'TABLEAU "' + 'ABCD'[i] + '"' and annex['label_source'] == 'text'
        assert table['parent_key'] == heading['parent_key'] == annex['node_key']
        assert table['quality'] == 'table_flattened'


_RS_FINAL = ('V. ПРЕЛАЗНЕ И ЗАВРШНЕ ОДРЕДБЕ\n\n# Члан 9.\n\n'
             'Овај правилник ступа на снагу осмог дана од дана објављивања у '
             '"Службеном гласнику Републике Србије".')
_RS_SIGN = '\nБрој 12-11/20\nУ Београду, 5. јула 2020. године\nМинистар,\nИме Презиме, с.р.'
_RS_LIST = ('\nПрилози\nНАПОМЕНА ИЗДАВАЧА: Правилником о изменама Правилника '
            'замењени су прилози.\nПрилог 1 - Списак\nПрилог 2 - Подаци')


def _regulation(text, *, last=True, unit='n:rs', **kw):
    c = dict(path=['art:9'], file='pravilnik/2020/11-12/clan-009.md', _members={})
    c.update(kw)
    raw = text.encode()
    return E.split_file(raw, 0, len(raw), 'provision', c, last=last, unit=unit)


@pytest.mark.parametrize('suffix,extra', [('', []), (_RS_SIGN, ['signature']),
        (_RS_SIGN + _RS_LIST, ['signature', 'heading', 'note', 'annex', 'annex'])])
def test_regulation_display_above_article(suffix, extra):
    raw = (_RS_FINAL + suffix).encode()
    pieces = _regulation(raw.decode())
    assert pieces and E._covers(raw, 0, len(raw), pieces)
    assert [p['kind'] for p in pieces] == ['heading', 'provision'] + extra
    assert pieces[0]['role'] == 'division_heading' and pieces[0]['printed_division'] == 'V.'
    assert pieces[1]['orig'] and pieces[1]['label'] == 'Члан 9.'
    assert raw[pieces[1]['s']:pieces[1]['e']] == _RS_FINAL.split('\n\n', 1)[1].encode()
    if 'annex' in extra:
        assert [p['label'] for p in pieces[-2:]] == ['Прилог 1', 'Прилог 2']
        assert pieces[4]['role'] == 'editorial'


def test_regulation_opening_display():
    text = 'I. ОСНОВНЕ ОДРЕДБЕ\n# Члан 1.\nОвим правилником уређује се поступак.'
    pieces = _regulation(text, path=['art:1'], file='pravilnik/2020/11-12/clan-001.md')
    assert pieces and pieces[1]['orig'] and pieces[1]['label'] == 'Члан 1.'


@pytest.mark.parametrize('changed', [_RS_FINAL.replace('V.', 'V.1.'), _RS_FINAL + '\n# Члан 10.\nТекст.',
    _RS_FINAL.replace('Овај', '„Овај'), _RS_FINAL + _RS_SIGN.replace('2020.', '2021.'),
    _RS_FINAL + _RS_SIGN + _RS_LIST.replace('Прилог 2', 'Прилог 3'),
    _RS_FINAL + _RS_SIGN + '\nПрилог 1 - Образац'])
def test_regulation_uncertain_tail(changed):
    assert not _regulation(changed)


def test_regulation_member_identity():
    for kw in [dict(last=False), dict(unit='l:rs'), dict(form=True), dict(context=['q1']),
               dict(path=['art:8']), dict(file='pravilnik/2020/11-12/clan-008.md')]:
        assert not _regulation(_RS_FINAL, **kw)


def test_regulation_folder_trimmed_member():
    raw = (_RS_FINAL + _RS_SIGN + _RS_LIST + '\n').encode()
    c = dict(path=['art:9'], file='pravilnik/2020/11-12/clan-009.md', _members={})
    parts = E.split_file(raw, 0, len(raw)-1, 'provision', c, unit='n:rs')
    assert parts and len(parts) == 7 and E._covers(raw, 0, len(raw)-1, parts)
    assert not E.split_file(raw + b'more', 0, len(raw)-1, 'provision', c, unit='n:rs')


@pytest.mark.parametrize('clause', [
    'São os indicados no anexo à presente portaria.',
    'Os cursos constam do anexo a esta portaria.',
    'Os cursos são os constantes em anexo a esta portaria.',
    'O requerimento poderá ser substituído por impresso de modelo a fixar pela comissão.',
    'Indicarão o seu representante e respectivo substituto ao procurador da República.',
    'Os que pretendam alterar a candidatura que já hajam realizado devem entregar o documento.',
    'São destinatários de suspensão ou revogação de subsídios.',
    'Está inscrito em alternativa no plano de estudos.',
])
def test_list_with_subject_not_inserted_legislation(clause):
    body = NUMBERED.replace('São estabelecidas as condições de instalação.', clause)
    assert closing(PORTARIA + '\n' + body, MINISTRY) == [MINISTRY]


def test_attachment_reference_in_lettered_list(tmp_path, monkeypatch):
    body = NUMBERED.replace('Nome da instituição;', 'Nos cursos do anexo à presente portaria: o nome;')
    _attachment(tmp_path, monkeypatch, PORTARIA + '\n' + body, MINISTRY,
                'Anexo à Portaria n.º 1/97, de 25 de Maio', 'Cursos.\n' + SEE)


@pytest.mark.parametrize('clause', [
    'O anexo à presente portaria contém os cursos.', 'Referidos no anexo à portaria anterior.',
    'Referidos no anexo a esta portaria e no anexo seguinte.',
    'No anexo à presente portaria é aditado um ponto.',
    'No anexo à presente portaria, o texto passa a ser este.',
    'É substituído o artigo por impresso de modelo a publicar.',
    'Podem alterar a candidatura e alterar o anexo.',
    'Foi publicada a revogação de normas.', '«Referidos no anexo à presente portaria.»',
])
def test_other_edits_still_block_list_resolution(clause):
    body = NUMBERED.replace('São estabelecidas as condições de instalação.', clause)
    assert not closing(PORTARIA + '\n' + body, MINISTRY)


REGULATION = 'Regulamento de Execução das Bolsas'
APPROVE = (PORTARIA + '\n1.º É aprovado o ' + REGULATION + '.\n'
           '2.º O Regulamento é publicado em anexo à presente portaria e desta faz parte integrante.')
CREATE = ('Portaria n.º 1-B/2000\nde 25 de Maio\nAssim:\n'
          'Manda o Governo, pelos Ministros Adjunto, da Educação e da Economia, que seja criado o Programa, '
          'regulamentado nos termos do anexo à presente portaria e da qual faz parte integrante.')
EXECUTED = ('Em 25 de Maio de 2000.\nO Ministro Adjunto, Titular do Cargo. - '
            'O Ministro da Educação, Outro Titular. - A Ministra da Economia, Terceiro Titular.')


def _indexed_regulation(tmp_path, monkeypatch, order=APPROVE, signed=MINISTRY, title=REGULATION, *,
                        chapter=False, second='SECÇÃO II', flags=None, unit='n:pt', nl='\n', footer=''):
    from compiler.frontends.repo_prov import folder, ids
    (tmp_path / 'test').mkdir()
    f = 'test/texto.md'
    lines = (order + '\n' + signed + '\nANEXO\n' + title).splitlines()
    chunks = [dict(path=['pre'], file=f, line_start=1, line_end=len(lines), context=[], label_raw=None)]
    ctx = ['chap:i'] if chapter else []
    if chapter:
        lines.extend(['CAPÍTULO I', 'Regras gerais', 'SECÇÃO I', 'Admissão'])
    for j, body in enumerate(('A inscrição é obrigatória.', 'O prazo é de dez dias.'), 1):
        start = len(lines)+1
        lines.extend([f'Artigo {j}.º', body])
        if chapter and j == 1:
            lines.extend([second, 'Procedimento'])
        chunks.append(dict(path=[f'art:{j}'], file=f, line_start=start, line_end=len(lines),
                           context=ctx, label_raw=f'Artigo {j}.'))
    if footer:
        lines.extend(['ANEXO I', footer])
        chunks.append(dict(path=['ann:i'], file=f, line_start=len(lines)-1, line_end=len(lines),
                           context=ctx, label_raw='ANEXO I'))
    chunks[1].update(flags or {})
    data = (nl.join(lines) + nl).encode()
    (tmp_path / f).write_bytes(data)
    monkeypatch.setattr(folder, 'provisions_A', lambda *a: chunks)
    rec = dict(unit=unit, act='test', path='test', root=str(tmp_path), title='Test', work='w:' + unit + '/test',
               expression='current', holding=unit, retrieved_from='file:test', licence='test',
               official_url=None, commit='0' * 40, print_derived=None)
    out = {}
    folder.emit_act(out, rec, ids, 'test', {})
    # Segments are byte spans over C01 text, not the raw acquisition.
    text = folder.as_text(data)
    for n in out['node']:
        assert all(h == folder.sha(text) and 0 <= s <= e <= len(text) for h, s, e, _ in n['segments'])
        n['printed'] = b''.join(text[s:e] for _, s, e, _ in n['segments']).decode().strip()
    return out['node']


@pytest.mark.parametrize('nl', ['\n', '\r\n'])
@pytest.mark.parametrize('order,signed,chapter', [(APPROVE, MINISTRY, False), (CREATE, EXECUTED, True)])
def test_attached_regulation_not_in_preamble(tmp_path, monkeypatch, nl, order, signed, chapter):
    nodes = _indexed_regulation(tmp_path, monkeypatch, order, signed, chapter=chapter, nl=nl,
                                footer='Lista de bolsas.' if chapter else '')
    def kinds(k):
        return [n for n in nodes if n['kind'] == k]
    assert [n['printed'] for n in kinds('signature')] == [signed]
    annex = kinds('annex')[0]
    assert annex['label_raw'] == 'ANEXO' and annex['label_source'] == 'text'
    assert kinds('preamble')[0]['printed'] == order.split('\nManda ')[0]
    assert kinds('signature')[0]['parent_key'] == annex['parent_key']
    assert kinds('heading')[0]['printed'] == 'ANEXO\n' + REGULATION
    assert kinds('heading')[0]['parent_key'] == annex['node_key']
    arts = kinds('provision')[-2:]
    assert [a['ext']['path'] for a in arts] == [['art:1'], ['art:2']]
    assert [a['label_raw'] for a in arts] == ['Artigo 1.º', 'Artigo 2.º']
    assert all('identity_pending' not in a['ext'] for a in kinds('provision'))
    assert arts[0]['printed'].endswith('obrigatória.')
    if chapter:
        assert kinds('provision')[0]['printed'] == order.splitlines()[-1]
        chap, sec1, sec2 = [d for d in kinds('division') if d.get('ext', {}).get('step')]
        assert chap['parent_key'] == annex['node_key'] == kinds('annex')[1]['parent_key']
        assert sec1['parent_key'] == chap['node_key'] == sec2['parent_key']
        assert [a['parent_key'] for a in arts] == [sec1['node_key'], sec2['node_key']]
        assert [n['printed'] for n in kinds('heading')[1:4]] == [
            'CAPÍTULO I\nRegras gerais', 'SECÇÃO I\nAdmissão', 'SECÇÃO II\nProcedimento']
    else:
        assert all(a['parent_key'] == annex['node_key'] for a in arts)
        assert [p['label_raw'] for p in kinds('provision')[:2]] == ['1.º', '2.º']
        assert kinds('enacting_words')[0]['printed'] == PORTARIA.splitlines()[-1]


@pytest.mark.parametrize('change', [
    dict(order='«' + APPROVE), dict(title='Regulamento de Outra Matéria'),
    dict(order=APPROVE.replace('aprovado', 'alterado')), dict(signed=MINISTRY.replace('Assinada', 'Editada')),
    dict(order=CREATE, signed=EXECUTED.replace('da Economia', 'do Comércio')),
    dict(order=CREATE, signed=EXECUTED.replace('25 de Maio', '31 de Abril')),
    dict(chapter=True, second='SECÇÃO III'), dict(chapter=True, second='«SECÇÃO II'),
    dict(flags={'contents': True}), dict(flags={'form': True}), dict(flags={'reserved': True}),
    dict(flags={'join': True}), dict(flags={'path': ['art:7']}), dict(unit='n:br'),
])
def test_incomplete_regulation_frame(tmp_path, monkeypatch, change):
    nodes = _indexed_regulation(tmp_path, monkeypatch, **change)
    assert not any(n['kind'] == 'annex' for n in nodes)
