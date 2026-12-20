import pytest
from compiler.tests.gazette.test_absorption import rows, LEAD
from compiler.tests.gazette.test_jorf_boundaries import BG


@pytest.mark.parametrize('length', (1, 6))
def test_notice_after_dateline(length):
    second = 'Bekanntmachung\nüber das Inkrafttreten\n' + 'des Abkommens\n'*length + 'Vom 20. März 1970\nZweiter Text.'
    first = 'Bekanntmachung\nüber den Geltungsbereich\nVom 5. Januar 1970\nErster Text.\n'
    close = 'Bonn, den 5. Januar 1970\nDer Bundesminister'
    r = rows(BG + first + close + '\n' + second)
    assert any(t.startswith(second) for k,t in r if k in ('note','provision'))
    assert ('signature',close) in r


def test_nominal_reference():
    r = rows(BG + 'Sachtext.\nBekanntmachung\nüber die Wirtschaft.\nDie Frist gilt.')
    assert not any(t.startswith('Bekanntmachung') for k,t in r)


@pytest.mark.parametrize('marker', ('2. Revise subpart G to read as follows:\n\n', ''))
def test_subpart_after_authority(marker):
    first = '1. The authority citation for part 61 continues to read as follows:'
    next_ = ('3' if marker else '2') + '. In § 61.1, revise paragraph (a).'
    heading = '## Subpart G—Standards'
    r = rows(LEAD + '## PART 61—RULES\n\n' + first + '\n\n## Authority:\n\n5 U.S.C. 900.\n\n' + marker +
             heading + '\n\n' + next_ + '\n\n**§ 61.1**\n\nText.\n\n[FR Doc. 123]')
    assert ('heading', heading) in r
    if marker:
        assert any(t==marker.strip() for k,t in r if k=='provision')
    assert any(t.startswith(next_) for k,t in r if k=='provision')


@pytest.mark.parametrize('folio', ('554   Bundesgesetzblatt, Jahrgang 1985, Teil II',
                                   'Nr. 4 - Tag der Ausgabe: Bonn, den 12. Juli 1972 715'))
def test_same_page_publisher_title(folio):
    first = 'Bekanntmachung\nüber die Zusammenarbeit\nVom 2. Juli 1972\nErster Text.'
    title = 'Bekanntmachung über den Geltungsbereich des Übereinkommens über Gewässer'
    second = title.replace(' über', '\nüber') + '\nVom 8. Juli 1972\nZweiter Text.'
    page = '<!-- Seite 1 -->\n' + folio
    out = rows(BG.replace('# Gesetz', '# ' + title) + page + '\n' + first + '\n' + second)
    assert ('furniture', page) in out
    assert ('note', first) in out
    assert ('provision', second) in out


def test_contents_after_direction():
    heading = '## Subpart G—Standards'
    table = '**61.1**\n\n**General.**'
    out = rows(LEAD + '## PART 61—RULES\n\n1. The authority citation for part 61 continues to read as follows:\n\n'
               '## Authority:\n\n5 U.S.C. 900.\n\n2. Revise subpart G to read as follows:\n\n' + heading + '\n\n' +
               table + '\n\n**§ 61.1**\n\nText.\n\n[FR Doc. 123]')
    assert ('heading', heading) in out
    assert ('note', table) in out


def test_folded_subpart_before_authority():
    heading = 'Subpart A--Employee Benefits and\nMedical Insurance'
    out = rows(LEAD + 'PART 3--REQUIREMENTS\n\n' + heading + '\n\n'
               '    1. The authority citation for part 3, subpart A continues to read\nas follows:\n\n'
               '    Authority: 5 U.S.C. 101.\n\n    2. Section 3.811 is revised to read as follows:\n\n'
               'Sec. 3.811  Application.\n\nText.\n\n[FR Doc. 123]')
    assert ('heading', heading) in out, out


def test_issuance_in_supplementary_information():
    out = rows(LEAD + '## SUMMARY:\n\nChange.\n\n## SUPPLEMENTARY INFORMATION:\n\n## Background\n\n'
               'Discussion.\n\n## Authority and Issuance\n\nTitle 27 is amended as follows.\n\n'
               '[FR Doc. 02-1000 Filed 1-1-02; 8:45 am]')
    assert ('heading', '## Authority and Issuance') in out
