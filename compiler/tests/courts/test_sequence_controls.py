"""Printed sequence controls: distinguish addresses from citations and dates."""
import pytest
from compiler.frontends.courts import adapter, ident


def rows(tmp_path, court, text):
    out = {}
    row = dict(decision_id='doc', source='snapshot commit ' + 'a' * 40)
    raw = ('Titel\n\n' + text).encode()
    adapter.emit(out, court, row, 'doc.txt', raw, ident.Minter(str(tmp_path / 'r')), 'test')
    return [(n.get('label_raw'), raw[a:b].decode()) for n in out['node'] if n['kind'] == 'paragraph' and n['segments'][0][1] > 0
            for _, a, b, *_ in n['segments']]


def test_ch_own_block(tmp_path):
    items = ['%d.' % n for n in range(1, 15)]
    text = '\n\n'.join(item + '\n\nDer Entscheid.' for item in items)
    assert [m for m, _ in rows(tmp_path, 'ch-bger', text) if m] == items


def test_ch_own_line(tmp_path):
    text = '1. Am 2. März 2005. 2. März 2006.\n2.\nDie Beschwerde.\n3.\nDer Entscheid.'
    assert [m for m, _ in rows(tmp_path, 'ch-bger', text)] == ['1.', '2.', '3.']


@pytest.mark.parametrize('cite', ['FamRZ 2018,\n     950 Rn. 13 f. mwN).', 'BGHZ 41, 282,\n 286 f.; Urteil.'])
def test_de_number_continuation(tmp_path, cite):
    text = '9 Der Senat (' + cite + '\n10 Die Revision hat Erfolg.'
    got = rows(tmp_path, 'de-bgh', text)
    assert [m for m, _ in got] == ['9', '10']
    assert cite in got[0][1]


def test_br_printed_series(tmp_path):
    text = ('7. A petição inicial. 8. A controvérsia. Lei 8.123. 9. A lei. '
            '10. Não há motivo. 11. Há motivo.\n12. Pedido.')
    got = rows(tmp_path, 'br-stj', text)
    assert [m for m, _ in got] == ['7.', '8.', '9.', '10.', '11.', '12.']
    assert got[1][1].endswith('Lei 8.123.')


def test_br_contrast(tmp_path):
    text = '7. Aplicação da Lei n. 8.123. 20. Texto. Não incide.'
    assert rows(tmp_path, 'br-stj', text) == [('7.', text)]


def test_br_report_headings_and_joined_stops(tmp_path):
    text = ('EMENTA<br>I. CASO EM EXAME1. Pedido. 2. Recurso. II. QUESTÃO EM DISCUSSÃO3. Tese.'
            '<br>4. Texto.<br>5. Prazo. III. RAZÕES DE DECIDIR6. A lei. 7. Tese. 8. A regra.'
            '9. A razão.10. O teor.11. Prazo. 12. Voto.13. Lei.14. Pedido. IV. DISPOSITIVO 15. Fim.')
    assert [m for m, _ in rows(tmp_path, 'br-stj', text) if m and m[0].isdigit()] == [
        f'{i}.' for i in range(1, 16)]


def test_br_resumed_series_and_new_series(tmp_path):
    text = ('Antecedentes. 7. Texto. 8. Pedido.9. Prazo. IV. DISPOSITIVO E TESE 10. Fim. '
            'Fundamentos. 1. Prazo. 2. A lei.')
    assert [m for m, _ in rows(tmp_path, 'br-stj', text) if m] == ['7.', '8.', '9.', '10.', '1.', '2.']


def test_br_decimal_end(tmp_path):
    text = '7. Aplicação da Lei 10.008. Determinação. Outra Lei 10.8. Texto.'
    assert rows(tmp_path, 'br-stj', text) == [('7.', text)]


@pytest.mark.parametrize('court,ref', [
    ('ch-bger', '107 Ia 72 consid. 2'), ('ch-bger', '128 III 44'),
    ('cz-ns', '8 Tdo 203/2015-24'), ('cz-ns', '15 Co 36/2007-55'),
    ('cz-us', 'III. ÚS 336/96'), ('de-bgh', '2 ARs 84/06'), ('de-bgh', '1 StR 88/23')])
def test_report_and_docket_prefixes(tmp_path, court, ref):
    got = rows(tmp_path, court, '1. Text.\n\n' + ref + '\n\n2. Text.')
    assert [m for m, _ in got if m] == ['1.', '2.']
    assert any(ref in s for _, s in got)


@pytest.mark.parametrize('court,line,label', [
    ('ch-bger', '7 Im Mai.', '7'), ('ch-bger', '1. IV 25', '1.'),
    ('cz-us', 'III. ÚS uvádí.', 'III.'), ('de-bgh', '2 Am 15. Mai.', '2'),
    ('de-bgh', '2. StR 123/24', '2.'), ('pt-sta', 'III. ÚS 336/96', 'III.')])
def test_address_near_number(tmp_path, court, line, label):
    assert rows(tmp_path, court, line) == [(label, line)]


@pytest.mark.parametrize('court,ref', [
    ('ch-bger', '132 II 34'), ('cz-ns', '8 Tdo 203/2015-24'),
    ('cz-us', 'II. ÚS 300/20'), ('de-bgh', '2 ARs 84/06')])
def test_wrapped_reference(tmp_path, court, ref):
    text = '1. Text:\n  ' + ref + '\n2. Ende.'
    got = rows(tmp_path, court, text)
    assert [(m, s.rstrip()) for m, s in got] == [('1.', text.split('\n2.')[0]), ('2.', '2. Ende.')]


def test_long_inline_docket():
    text = '1. ' + 'A' * adapter.LONG + ': 8 Tdo 203/2015-24'
    assert adapter.blocks(text, 0, len(text), court='cz-ns') == [(0, len(text))]


@pytest.mark.parametrize('court,ref', [
    ('de-bgh', '15. August 2001'), ('de-bgh', '16. Aufl., Rn. 10'),
    ('ch-bger', '7. Auflage'), ('ch-bger', '3. März 2021'),
    ('ch-bger', '2 février 2001'), ('ch-bger', '17 ottobre 2004'),
    ('nl-crvb', '17 april 2015'), ('nl-rvs', '1 januari 2015'),
    ('cz-ns', '29. 6. 2009'), ('cz-us', '26.  9.   1994'),
    ('pt-sta', '1 de Janeiro de 1992'), ('br-stj', '2 de março de 2001'),
    ('fr-ce', '11 décembre 2011')])
def test_date_and_edition_not_address(tmp_path, court, ref):
    text = '1. Text:\n  ' + ref + '\n2. Ende.'
    got = rows(tmp_path, court, text + '\n\n' + ref)
    assert got == [('1.', text.split('\n2.')[0]), ('2.', '2. Ende.'), (None, ref)]


@pytest.mark.parametrize('court,line,label', [
    ('de-bgh', '2. Aufhebung.', '2.'), ('de-bgh', '16. März und April.', '16.'),
    ('nl-rvs', '1. Januari 2015 was de eerste maand.', '1.'),
    ('cz-ns', '3. 13. 2015', '3.'), ('ch-bger', '6.\nMärz 2012.', '6.'),
    ('de-bgh', '8 100 Euro.', '8'), ('pt-stj', '1. Janeiro de 2024.', '1.')])
def test_margin_numbers_before_month_or_amount(tmp_path, court, line, label):
    assert [m for m, _ in rows(tmp_path, court, line) if m] == [label]


@pytest.mark.parametrize('court,lead,num', [
    ('cz-ns', 'článku 6 odst.', '1 Úmluvy'), ('cz-us', '§ 104 odst.', '2 Listiny'),
    ('ch-bger', 'Art. 107 Abs.', '2 ZPO'), ('ch-bger', 'art. 208 al.', '1 CPC'),
    ('ch-bger', 'Ziff.', '5.3 BGG'), ('de-bgh', 'Urteil, Rn.', '31 - Sache'),
    ('pt-stj', 'do artigo', '722 do Código'), ('pt-sta', 'do artigo', '21 do Decreto-Lei'),
    ('pt-tc', 'do artigo', '21 da Lei'), ('br-stj', 'do art.', '33 da Lei'),
])
@pytest.mark.parametrize('sep', ['\n', '\n\n', ' '])
def test_reference_number(tmp_path, court, lead, num, sep):
    intro = '1. ' + 'Test. ' * 800
    got = rows(tmp_path, court, intro + lead + sep + num + '.\n2. Text.')
    assert [m for m, _ in got if m] == ['1.', '2.']
    assert any(lead + sep + num in txt for _, txt in got)


@pytest.mark.parametrize('court,text,labels', [
    ('pt-tc', 'O artigo.\n\n3. De novo.', ['3.']),
    ('fr-ce', 'Cet article.\n\n8. Sur le recours.', ['8.']),
    ('cz-us', 'Viz čl. 36 odst. 1.\n2. Ústavní soud.', ['2.']),
    ('de-bgh', 'Abs.\n2. Der Antrag.', ['2.']),
    ('de-bgh', 'Urteil vom Mai.\n8 252 Seiten umfassen die Akten.', ['8']),
    ('cz-ns', 'IV. Odůvodnění je stručné.\nV. Závěr.', ['IV.', 'V.']),
    ('ch-bger', 'II. Der Kläger.\n3.1. Le recours.', ['II.', '3.1.']),
])
def test_new_paragraph_not_a_reference(tmp_path, court, text, labels):
    assert [m for m, _ in rows(tmp_path, court, text) if m] == labels


@pytest.mark.parametrize('court,cite', [
    ('de-bgh', 'StGB\n8 252 zu Nr. 2'), ('de-bgh', 'siehe\n8 73 Abs. 3 StGB'),
    ('de-bgh', 'nach\n8 812 f. BGB'), ('de-bgh', '9. Aufl.\n8 242 Rn. 80'),
    ('cz-ns', 'A. V. B., v řízení'), ('cz-us', 'A. V. V tomto'),
    ('ch-bger', 'II. zivilrechtliche Abteilung'), ('ch-bger', 'II. öffentlichrechtliche Abteilung'),
])
def test_citation_initials_and_divisions(tmp_path, court, cite):
    assert not any(m for m, _ in rows(tmp_path, court, 'Slovo. ' * 700 + cite))


@pytest.mark.parametrize('text,labels', [
    ('1.2. Pas démontré. 3. 3.1. Selon le droit.', ['1.2.', '3.', '3.1.']),
    ('5.1. Wie es sich verhalte. 6.\n6.1. Es folgt.', ['5.1.', '6.', '6.1.']),
    ('5.1. Blatt 6. 7.1. Angabe.', ['5.1.']),
])
def test_ch_matching_child(tmp_path, text, labels):
    assert [m for m, _ in rows(tmp_path, 'ch-bger', text) if m] == labels


@pytest.mark.parametrize('court', ['cz-ns', 'cz-us'])
@pytest.mark.parametrize('cite', ['Ing. V. B., ve věci', 'JUDr. I. A. ze dne',
                                  'Mgr. V. Rozhodnutí', 'MUDr.\nV. B. podle', 'J. I. D. a další',
                                  'Bc. X. Y. věc', 'Š. V. ze dne', 'Ž. V.\n\nNávrh'])
def test_cz_dotted_initial(tmp_path, court, cite):
    assert not any(m for m, _ in rows(tmp_path, court, 'Slovo. ' * 700 + cite))


@pytest.mark.parametrize('text', ['Část IV.\nV. Rozhodnutí bylo zrušeno.', 'Řízení o A.\n\nV. Závěr.'])
def test_cz_new_roman_part(tmp_path, text):
    assert 'V.' in [m for m, _ in rows(tmp_path, 'cz-ns', text)]
