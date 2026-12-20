"""Hungarian gazette: wrap vs section, embedded instruments and displays."""
import pytest
from .test_shared_boundaries import _nodes


def rows(text):
    return _nodes(text, unit='2:hu-kozlony', lang='hu')[0]


@pytest.mark.parametrize('citation', [
    '1. § g) pontjában megállapított feladatkörömben eljárva',
    '6. § (1) bekezdése a következő ponttal egészül ki:',
    '5. § (1) és (2) bekezdéséből, valamint az 1. § alapján,',
    '66. § (1) bekezdés 30. pontjában meghatározott hatáskörömben',
])
def test_fold_continuation_not_article(citation):
    text = ('A rendelet\n' + citation + '\na következőket rendelem el:\n'
            '1. § (1) A törvény\n' + citation + '\n2. §\nAz eljárás.\n3. § (1) 2007. január 1-jén.')
    result = rows(text)
    assert [n['kind'] for n, s in result] == ['preamble'] + ['provision'] * 3
    assert citation in result[0][1] and citation in result[1][1]
    assert [n['label_raw'] for n, s in result[1:]] == ['1. §', '2. §', '3. §']


def test_treaty_not_in_place_of_promulgation():
    result = rows('Törvény\n1. § Az Országgyűlés\n2. § Az Egyezmény szövege:\n'
                  '1. cikk\nElső.\n2. cikk\nMásodik.\n3. § (1) E törvény.')
    assert [n['ext']['path'][0] for n, s in result] == ['pre', 'par:1', 'par:2', 'art:1', 'art:2', 'par:3']


def test_wrapped_article_reference_instead_of_treaty():
    result = rows('Törvény\n1. §\nSzöveg.\n2. § (1) Az R. 2. §-a\n'
                  '9. cikk (1) bekezdésének és 10. cikkének.”\n3. § A törvény.')
    assert [n['ext']['path'] for n, s in result] == [['pre'], ['par:1'], ['par:2'], ['par:3']]
    assert '9. cikk' in result[2][1]


def test_displays_in_two_registers():
    result = rows('Rendelet\nI. Fejezet\nA rendelet hatálya\n1. §\nElső.\n'
                  'II. Fejezet\nMásodik\n2. §\nAz alábbiak szerint:\n'
                  '„II. FEJEZET\nTESTÜLET\n84. § (1) A Testület.\nIII. FEJEZET\n'
                  'ALAP\n85. § (1) A szabály.”\n3. §\nZárás.')
    assert [s for n, s in result if n['kind'] == 'heading'] == [
        'I. Fejezet\nA rendelet hatálya', 'II. Fejezet\nMásodik',
        '„II. FEJEZET\nTESTÜLET', 'III. FEJEZET\nALAP']
    pars = [n for n, s in result if n['kind'] == 'provision']
    assert pars[1]['parent_key'] == pars[-1]['parent_key'] != pars[-2]['parent_key']


def test_opinions_in_decision_not_operative_section():
    result = rows('Az Alkotmánybíróság AB határozata\nA határozat.\nAlkotmánybírósági ügyszám: 1.\n'
                  'Dr. X. Y. alkotmánybíró párhuzamos indokolása\nIndok.\n'
                  'Dr. Z. W. alkotmánybíró különvéleménye\nTovábbi.')
    assert [n['kind'] for n, s in result] == ['unparsed'] * 3


def test_wrapped_titles_and_bracketed_authority():
    displays = [
        'II. Fejezet\nA Kjt. végrehajtásához kapcsolódó szabályok\n(A Kjt. 23. §-ához)',
        'III. Fejezet\nAz Ftv. végrehajtása\n[Az Ftv. 88. § (3) bekezdéséhez]',
        'IV. Fejezet\nA környezetvédelemről,\ntovábbá egyes termékekről\nszóló törvény módosítása',
    ]
    result = rows('Rendelet\n1. § Hatály.\n' + '\n'.join(
        f'{title}\n{i}. §\nSzöveg.' for i, title in enumerate(displays, 2)))
    assert [s for n, s in result if n['kind'] == 'heading'] == displays


@pytest.mark.parametrize('insert', [
    '„Minta\n41. § A végrehajtó.\n42. § További.”',
    '„184. § A szabály.\n185. § A végrehajtó.”',
    '„Minta\n9. § A szabály.\n10/A. § A végrehajtó.”',
])
def test_insert_is_not_outer_series(insert):
    result = rows('Rendelet\n1. § Hatály.\n2. § A következő lép:\n' + insert + '\n3. § Zárás.')
    assert [n['label_raw'] for n, s in result if n['kind'] == 'provision'] == ['1. §', '2. §', '3. §']
    assert insert in result[2][1]


def test_closed_phrases_dont_open_a_display():
    result = rows('Rendelet\n1. § Hatály.\n2. § A következő lép:\n„idézet” szöveg.\n'
                  '3. § Első.\n„más” szöveg.\n4. § További.\nA „helyére.”')
    assert [n['label_raw'] for n, s in result if n['kind'] == 'provision'] == [
        '1. §', '2. §', '3. §', '4. §']
