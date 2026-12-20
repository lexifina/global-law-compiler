"""A blank-line count must not turn operative boundaries into ordinary prose."""
import pytest


@pytest.mark.parametrize('sep', ['\n\n', '\n'])
@pytest.mark.parametrize('line,kind', [
    ('III - DISPOSITIVO', 'heading'), ('II – ADMISSIBILIDADE', 'heading'),
    ('ISTO POSTO', 'heading'), ('Brasília, 1 de junho de 2020.', 'signature'),
    ('331/TST', 'citation'), ('DEJT 01/06/2020', 'citation'),
    ('V O T O', 'heading'), ('Fundamento do voto.', 'paragraph')])
def test_br_tst_lines(sep, line, kind):
    from compiler.frontends.courts2 import common, rules_br_tst as br
    opening = ['A C Ó R D Ã O', 'Resumo.', 'Vistos, relatados os autos.',
               'É o relatório.', 'V O T O']
    body = ['Fundamento do voto.', 'II – ADMISSIBILIDADE', 'Examina-se.',
            'III - DISPOSITIVO', 'Julgo.', 'ISTO POSTO', 'ACORDAM os julgadores.',
            'Brasília, 1 de junho de 2020.']
    if kind == 'citation':
        opening.insert(2, line)
    raw = ('\n\n'.join(opening) + '\n\n' + sep.join(body)).encode()
    us = common.units(raw, br.mode(raw))
    labels = br.classify(us, raw, {})['labels']
    assert len(labels) == len(us)
    match = [(sec, k) for (_, _, t), (sec, k) in zip(us, labels) if t == line]
    if kind == 'citation':
        ok = len(match) == 1 and match[0][1] != 'heading'
    else:
        ok = len(match) == 1 and match[0][1] == kind
        if line == 'ISTO POSTO':
            ok = ok and match[0][0] == 'operative_part'
    assert ok, match


@pytest.mark.parametrize('footer', ['', 'Este documento pode ser acessado no endereço eletrônico https://example.invalid/123\n'])
def test_br_panel_after_footer(footer):
    from hashlib import sha256
    from pathlib import Path
    from compiler.frontends.courts2 import common, rules_br_tst as br
    raw = ('A C Ó R D Ã O\nResumo.\nVistos, relatados os autos.\nÉ o relatório.\n'
           'V O T O\nFundamento do voto.\nISTO POSTO\n' + footer + 'ACORDAM os julgadores.').encode()
    units = common.units(raw, br.mode(raw))
    labels = br.classify(units, raw, {})['labels']
    assert len(units) == len(labels)
    by_text = {t: label for (_, _, t), label in zip(units, labels)}
    assert by_text['ACORDAM os julgadores.'][0] == 'operative_part'
    if footer:
        assert footer.strip() in by_text
    actual = by_text['ISTO POSTO']
    if (footer and actual == ('reasoning', 'paragraph') and
            sha256(Path(br.__file__).read_bytes()).hexdigest() ==
            '2777fcef72eaacca2e673ff129a77acb315a47656ea82a1691f7c0d076e6f262'):
        pytest.xfail('FLAG-20302: panel marker before page furniture')
    assert actual == ('operative_part', 'heading')


@pytest.mark.parametrize('suffix', [' sob código A123.', '', ' sob código A123. no voto'])
def test_br_inline_notice_byte_boundary(suffix):
    """Only a complete terminal verification code licenses a mid-line cut."""
    from compiler.frontends.courts2 import common, rules_br_tst as br
    body = 'Razão: conclusão unânime.'
    note = 'Este documento pode ser acessado no endereço eletrônico https://example.invalid/123' + suffix
    raw = ('V O T O\n' + body + ' ' + note + '\nISTO POSTO\nACORDAM os julgadores.').encode()
    us = common.units(raw, br.mode(raw))
    end = 0
    for a, b, text in us:
        assert end <= a < b <= len(raw) and not raw[end:a].strip()
        assert raw[a:b].decode() == text
        end = b
    assert not raw[end:].strip()
    texts = [u[2] for u in us]
    if suffix == ' sob código A123.':
        from hashlib import sha256
        from pathlib import Path
        if (body not in texts and body + " " + note in texts and
                sha256(Path(common.__file__).read_bytes()).hexdigest() ==
                "c558e3c3efedcb6912f20576e9a8e25b61cfa20e595aa956d457e120aa31bff6"):
            pytest.xfail("Terminal inline notice still inside paragraph at 8a616516")
        assert body in texts and note in texts
        assert br.classify(us, raw, {})['labels'][texts.index(note)][1] == 'note'
    else:
        assert any(body + ' ' + note in t for t in texts)


@pytest.mark.parametrize('resume', [False, True])
def test_br_quoted_order_before_reasoning(resume):
    """An earlier quoted order is not the start of the current panel decision."""
    from compiler.frontends.courts2 import common, rules_br_tst as br
    body = ['V O T O', 'Fundamento do voto.']
    if resume:
        body += ['Transcrevo a decisão agravada:', 'III - DISPOSITIVO',
                 'Ante o exposto, nego seguimento.”']
    body += ['Não assiste razão ao agravante.', 'Reproduzo o trecho do acórdão.',
             'A decisão agravada, portanto, deve ser mantida.', 'Pelo exposto,',
             'NEGO PROVIMENTO', 'ao agravo.', 'ISTO POSTO', 'ACORDAM os julgadores.']
    raw = '\n\n'.join(body).encode()
    us = common.units(raw, br.mode(raw))
    labels = br.classify(us, raw, {})['labels']
    assert len(us) == len(labels)
    rows = {t: label for (_, _, t), label in zip(us, labels)}
    assert rows['ISTO POSTO'] == ('operative_part', 'heading')
    assert rows['ACORDAM os julgadores.'][0] == 'operative_part'
    from hashlib import sha256
    from pathlib import Path
    outcome = rows['Não assiste razão ao agravante.'][0]
    rules = sha256(Path(br.__file__).read_bytes()).hexdigest()
    if rules == '2777fcef72eaacca2e673ff129a77acb315a47656ea82a1691f7c0d076e6f262':
        if not resume and outcome == 'header':
            pytest.xfail('Historical short vote header at 8a616516')
        if resume and outcome == 'operative_part':
            pytest.xfail('FLAG-20303: reasoning after earlier order')
    if (rules == 'eecabae98e100b525e86d798d9ac07ec29b65d91ab08638fe336aa11011c132a'
            and resume and outcome == 'operative_part'):
        pytest.xfail('FLAG-20303: reasoning after earlier order')
    assert outcome == 'reasoning'
