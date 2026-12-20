"""Whole issue boundaries after the signatures, not just the last two lines."""
import pytest
from .test_shared_boundaries import _nodes


RULE = '# A belügyminiszter 2/2025. (I. 13.) BM rendelete\n'
ACT = '# 2005. évi CXIX. törvény\n'
BODY = '\n1. § A szabály.\n2. § Ez a rendelet hatályba lép.\nX. Y. s. k.,\n'


def pieces(s):
    return [(n['kind'], t) for n, t in _nodes(s, '2:hu-kozlony', lang='hu')[0]]


@pytest.mark.parametrize('head,office,label,authority', [
    (RULE, 'belügyminiszter', '1. melléklet', 'a 2/2025. (I. 13.) BM rendelethez'),
    (RULE, 'felelős\ntárca nélküli miniszter', '1. számú melléklet', 'a 2/2025. (I. 13.) BM rendelethez'),
    (ACT, 'a Köztársaság elnöke az Országgyűlés elnöke', '1. számú melléklet',
     'a 2005. évi CXIX. törvényhez'),
    (ACT, 'köztársasági elnök az Országgyűlés elnöke', '1. melléklet',
     'az egyes törvények módosításáról szóló 2005. évi CXIX. törvényhez'),
])
def test_paired_and_compound_offices(head, office, label, authority):
    first = label + '\n' + authority + '\n„1. melléklet a 2000. évi I. törvényhez\nA.”'
    last = '2. melléklet ' + authority + '\nTábla'
    rows = pieces(head + BODY + office + '\n' + first + '\n' + last)
    assert rows[-3:] == [('furniture', 'X. Y. s. k.,\n' + office), ('annex', first), ('annex', last)]


def test_next_judicial_section_not_peer_paragraph():
    extra = 'VIII. A Kúria határozatai\nAz ügy száma: A.\n4. Lakcímlétesítési tilalom\n4. § A döntés.'
    rows = pieces(RULE + BODY + 'belügyminiszter\n\n' + extra)
    assert rows[-2:] == [('furniture', 'X. Y. s. k.,\nbelügyminiszter'), ('unparsed', extra)]


def test_parliamentary_registration():
    sig = 'X. Y. s. k.,\naz Országgyűlés elnöke\nA. B. s. k.,\naz Országgyűlés jegyzője'
    note = '* A határozatot az Országgyűlés a mai ülésnapján fogadta el.'
    rows = pieces('# Az Országgyűlés 1/2001. határozata\n\nA rendelkezés.\n' + sig + '\n' + note)
    assert rows[-2:] == [('furniture', sig), ('note', note)]


def test_numbered_subjects_before_live_sections():
    one = '1. Általános rendelkezések'
    two = '2. Az eljáró hatóságok\nkijelölése'
    rows = pieces(RULE + '\nElrendelem:\n' + one + '\n1. § A.\n' + two + '\n2. § Ez a rendelet.')
    assert [t for k, t in rows if k == 'heading'][-2:] == [one, two]
    assert ('provision', '1. § A.') in rows


def test_isolated_list_not_heading():
    rows = pieces(RULE + '\n1. § A.\n2. Az eset\n2. § Ez a rendelet.')
    assert ('provision', '1. § A.\n2. Az eset') in rows


def test_paired_subjects_after_chapter():
    body = ('\n1. § A.\nII. FEJEZET\nELJÁRÁS\n1. A központ\n2. § A.\n'
            '2. Az „A” szabály módosítása\n3. § A.')
    assert ('heading', '2. Az „A” szabály módosítása') in pieces(RULE + body)


def test_duplicate_printed_adoption_note_before_later_item():
    sig = 'X. Y. s. k.,\naz Országgyűlés elnöke'
    note = '* A határozatot az Országgyűlés a mai ülésnapján\nfogadta el.'
    extra = 'A Köztársasági Elnök\nhatározatai'
    rows = pieces(ACT + '\nA rendelkezés.\n' + sig + '\n' + (note + '\n')*2 + extra)
    assert rows[-2:] == [('note', note + '\n' + note), ('unparsed', extra)]


def test_office_not_continued_through_next_minister():
    extra = 'A munkaügyi miniszter\nk ö z l e m é n y e\nÚj közlemény.'
    rows = pieces(RULE + BODY + 'miniszterelnök\n\n' + extra)
    assert rows[-1] == ('unparsed', extra)
