"""Unmarked displays inside an existing provision run."""
import pytest
from .test_ordinals import read


@pytest.mark.parametrize('country,first,last,titles', [
    ('br', 'Art. 1', 'Art. 2', ('ANEXO I – TABELA DE CARGOS', 'ANEXO II', 'ANEXO III')),
    ('br', 'Art. 1', 'Art. 2', ('ANEXO ÚNICO AO DECRETO Nº 24.',)),
    ('nl', 'Artikel 1', 'Artikel 2', ('Bijlage 1. Zwarte lijst', 'Bijlage 2 Kosten vervoer')),
    ('nl', 'Artikel 1', 'Artikel 2', ('Bijlage I – Beoordelingscriteria', 'Bijlage II – Prognose')),
])
def test_plain_attachments(country, first, last, titles):
    body = f'## {first}\nRegel.\n\n## {last}\nTekst.\n\n' + '\n\n'.join(
        f'{title}\n\nTABEL\nA | B' for title in titles)
    rows = read(f'l:{country}-test', body)
    assert [s.splitlines()[0] for k, l, s in rows if k == 'annex'] == list(titles)
    assert all(titles[0] not in s for k, l, s in rows if k == 'provision')


@pytest.mark.parametrize('country,cite', [('nl', 'Bijlage 1 is van toepassing.'),
                                          ('br', 'ANEXO IV, deste decreto.'),
                                          ('br', 'ANEXO I da Lei nº 40.')])
def test_reference_in_body(country, cite):
    rows = read(f'l:{country}-test', f'## Art. 1\nTexto.\n\n## Art. 2\nTexto.\n{cite}\nTexto.')
    assert not any(k == 'annex' for k, _, _ in rows)


@pytest.mark.parametrize('title,caption', [
    ('Hoofdstuk 3. Afstemming', '3.1 Het besluit'),
    ('HOOFDSTUK 2 Procedures', 'Paragraaf 2.1 Aanvraag voorzieningen'),
    ('Hoofdstuk 2 Regels', 'Stap 1. Meldingen'),
])
def test_chapter_and_intervening_caption(title, caption):
    body = (f'## Section 1\n\nArtikel 1\n\nTekst.\n\n{title}\n\n{caption}\n\n'
            '## Section 2\n\nArtikel 2\n\nSlot.\n\n## Section 3\n\nArtikel 3\n\nEinde.')
    rows = read('l:nl-test', body)
    assert all(any(k == 'heading' and line in s for k, l, s in rows) for line in (title, caption))
    assert all(title not in s for k, l, s in rows if k == 'provision')


def test_state_annex_letters():
    rows = read('s:br-pe', '## Art. 1\nPrimeiro.\n\n## Art. 2\nSegundo.\n\n' +
                '\n\n'.join(f'## ANEXO {n}\n\nANEXO {n}\n\nTABELA' for n in ('1','1-A','1-B')))
    assert [l for k,l,s in rows if k == 'annex'] == ['ANEXO 1', 'ANEXO 1-A', 'ANEXO 1-B']


def test_dated_execution():
    body = '§ 1\nErster Satz.\n\n§ 2\nZweiter Satz.\nAusgefertigt!\n17. Oktober 2014\n'
    rows = read('l:de-test', body)
    assert any('Ausgefertigt!' in s and k not in ('provision','division','instrument') for k,l,s in rows)
    assert not any('Ausgefertigt!' in s and k == 'provision' for k,l,s in rows)


@pytest.mark.parametrize('carry', ['pasal 3...\nPRESIDEN\nREPIJBLIK INOONESIA\n-3-',
                                    'Pasal   3...\nSK No27l7l5A\nPRESIDEN\nREPUBLIK INDONESIA\n-2-',
                                    'Pasal 3\nSK No 155637 A\nPRES IDEN\nREPUBLIK INDONESIA\n-3-'])
def test_carry(carry):
    text = 'Pasal 1\nIsi.\nPasal 2\nIsi.\n' + carry + '\nPasal 3\nIsi.'
    rows = read('l:id-test', text)
    assert any(k == 'furniture' and carry in s for k,l,s in rows)
    assert len([k for k,l,s in rows if k == 'provision']) == 3


@pytest.mark.parametrize('cc,lead,nums', [('ph', 'Section 1. Short title.\n\n', (2,3,4,5)),
                                           ('us', '', (101,102,201,202))])
def test_charter_runs(cc, lead, nums):
    text = lead + (f'ARTICLE I\nCorporate Power\nSection {nums[0]}. Body.\nSection {nums[1]}. Body.\n\n'
                   f'ARTICLE II\nFinance\nSection {nums[2]}. Body.\nSection {nums[3]}. Body.')
    rows = read(f'l:{cc}-test', text)
    assert [s.split('.')[0] for k,l,s in rows if k == 'provision'] == [
        f'Section {i}' for i in ((1,) if lead else ()) + nums]
    assert any(k == 'heading' and 'ARTICLE II' in s for k,l,s in rows)


def test_not_a_section_run():
    rows = read('l:us-test', 'ARTICLE I\nSection 101. Intro.\nSection 102. Provision.\n\n'
                'ARTICLE II\nSection 201. Finance.\nSection 203. Provision.')
    assert not any('ARTICLE II' in s and k == 'heading' for k,l,s in rows)


def test_contents_before_articles():
    rows = read('l:us-test', 'CHARTER\n\nCONTENTS\n\nARTICLE I\nPower\n\nARTICLE II\nFunds\n\n'
                'ARTICLE I\nPower\nSection 101. First.\nSection 102. Next.\n\n'
                'ARTICLE II\nFunds\nSection 201. One.\nSection 202. Two.')
    assert any('CONTENTS' in s and 'ARTICLE II' in s and k == 'note' for k,l,s in rows)
    assert len([k for k,l,s in rows if k == 'provision']) == 4


def test_wrapped_law_reference_inside_nested_run():
    rows = read('l:us-test', 'ARTICLE I\nPower\nSection 101. First.\nSection 102. As provided by\n'
                'Article 19 Section 40 of the Code.\n\nARTICLE II\nFunds\nSection 201. One.\nSection 202. Two.')
    assert any(k == 'provision' and s.startswith('Section 102.') and 'Article 19' in s for k,l,s in rows)


def test_editorial_number_is_not_a_silent_renumbering():
    rows = read('l:us-test', 'ARTICLE I\nPower\nSection 101. First.\nSection 101. [102.] Next.\n\n'
                'ARTICLE II\nFunds\nSection 201. One.\nSection 202. Two.')
    assert any(k == 'provision' and l == 'Section 101. [102.]' for k,l,s in rows)


@pytest.mark.parametrize('line', ['Publique-se e registre-se.', 'Publique-se, Registre-se,',
                                  'Registre-se\n\nPublique-se', 'Cumpra-se, publique-se e registre-se.',
                                  'Publique-se, registre-se e cumpra-se.', 'Publique-se na Forma da Lei.'])
def test_publication(line):
    rows = read('l:br-test', '## Art. 1\nTexto.\n\n## Art. 2\nOutro texto.\n\n' + line + '\n\nGabinete.')
    assert any(k not in ('provision','division','instrument') and line in s for k,l,s in rows)
    assert not any(k == 'provision' and line in s for k,l,s in rows)


@pytest.mark.parametrize('line', ['Publique-se na forma da lei que regular este artigo.',
                                  'Cumpra-se, publique-se e registre-se no prazo legal.',
                                  'Na ata constará: Publique-se na forma da lei.',
                                  '“Publique-se, registre-se e cumpra-se.”'])
def test_publication_prose(line):
    rows = read('l:br-test', '## Art. 1\nTexto.\n\n## Art. 2\nOutro texto.\n\n' + line + '\n\nTexto final.')
    assert any(k == 'provision' and line in s and 'Texto final.' in s for k,l,s in rows)


_COUNCIL = 'Sala das Sessões\n\nCâmara Municipal de Exemplo, 17 de janeiro de 2017.'
_EXECUTIVE = ('Dado en la Residencia Oficial del Poder Ejecutivo Federal, en la Ciudad de México, '
              'Distrito Federal, a los diecisiete días del mes de agosto de mil novecientos noventa.')


@pytest.mark.parametrize('unit,tail,cut', [
    ('l:br-test', _COUNCIL + '\n\nPresidente', True),
    ('l:br-test', 'Sala das Sessões\n\nLugar reservado para o público.', False),
    ('l:br-test', 'Sala das Sessões\n\nCâmara Municipal de Exemplo', False),
    ('l:mx-test', _EXECUTIVE + '- Rúbrica.- Secretaría.- Rúbrica.', True),
    ('l:mx-test', _EXECUTIVE, False),
    ('l:mx-test', 'Dado en la Residencia Oficial del Poder Ejecutivo Federal, se exige Rúbrica.', False),
])
def test_dated_execution(unit, tail, cut):
    rows = read(unit, '## Art. 1\nTexto.\n\n## Art. 2\nTexto final.\n\n' + tail)
    assert any(k == 'provision' and 'Texto final.' in s for k,l,s in rows)
    assert any(k == 'provision' and tail.splitlines()[0] in s for k,l,s in rows) != cut
    if cut:
        assert any(k not in ('provision','division','instrument') and s.startswith(tail.splitlines()[0])
                   for k,l,s in rows)


_ORDER = "## Artikel 1\nRegel.\n\n## Artikel 2\nTekst.\n\n"


def _appendix(cover, nums):
    body = "\n\n".join(f"Artikel {n} De bij de aanvraag behorende " + "gegevens " * (14 if i < 2 else 2)
                         + "(vervallen)" for i, n in enumerate(nums))
    return _ORDER + cover + "\n\n" + body + "\n\nBijlage 2 Overzicht\n\nTABEL"


@pytest.mark.parametrize("cover", ["Bijlage\n\nBijlage 1 Gegevens en bescheiden", "Bijlage 1 Gegevens"])
def test_cvdr_annex_restarts_at_one(cover):
    rows = read("l:nl-test", _appendix(cover, [1, 2, 3, 4]))
    assert [l for k, l, s in rows if k == "provision"] == [f"Artikel {n}" for n in [1, 2, 1, 2, 3, 4]]
    assert cover in [s for k, l, s in rows if k == "heading"]
    first, last = [s for k, l, s in rows if k == "annex"]
    assert first.startswith(cover) and "Artikel 4" in first and "Bijlage 2" not in first
    assert last.startswith("Bijlage 2")


@pytest.mark.parametrize("cover", ["Bijlage\n\nBijlage 1 Tarieven", "BIJLAGE\n\nBIJLAGE 1: Tarieven"])
def test_cvdr_table_cover(cover):
    rows = read("l:nl-test", _ORDER + cover + "\n\nTABEL")
    assert [s for k, l, s in rows if k == "annex"] == [cover + "\n\nTABEL"]


@pytest.mark.parametrize("nums", [[1, 3, 4], [2, 3, 4], [1, 2, 4], [1, 1, 2]])
def test_no_inferred_series(nums):
    rows = read("l:nl-test", _appendix("Bijlage 1 Gegevens", nums))
    assert not any(k == "heading" and s.startswith("Bijlage 1") for k, l, s in rows)


@pytest.mark.parametrize("line", ["Bijlage bij de overeenkomst", "Bijlage: tekst artikel 36.",
                                  "bijlage: de bij de wet gevoegde lijst", "Bijlage 1 is van toepassing."])
def test_not_a_dutch_cover(line):
    from compiler.frontends.landact.adapter import orphan_pieces
    b = line.encode()
    assert orphan_pieces(b, (0, len(b)))[0][0] == "text"
    assert not any(k == "annex" for k, l, s in read("l:nl-test", _ORDER + line))


def test_cvdr_cover_is_local():
    rows = read("l:be-test", _appendix("Bijlage 1 Gegevens", [1, 2, 3]))
    assert not any(k == "heading" and s.startswith("Bijlage 1") for k, l, s in rows)
