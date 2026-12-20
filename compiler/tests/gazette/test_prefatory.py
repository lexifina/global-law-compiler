"""Publisher prefaces in flat Register notices and French enacting wrappers."""
import pytest
from compiler.tests.gazette.test_absorption import LEAD, PART, AUTH, FILED, rows
from compiler.tests.gazette.test_jorf_boundaries import HEADER
from compiler.tests.gazette.test_printed_addresses import labels


SUPP = '## SUPPLEMENTARY INFORMATION:'
PREFACE = LEAD.replace('The rules are amended:', '## SUMMARY:\n\nThe rules are amended.\n\n## DATES:\n\nTomorrow.')


@pytest.mark.parametrize('body', ['The closure applies until next week.', '## Background\n\nThere is no further delay.'])
def test_flat_register_notice(body):
    text = PREFACE + SUPP + '\n\n' + body + '\n\n' + FILED
    out = rows(text)
    assert any(k == 'preamble' and '## AGENCY:' in x and '## SUMMARY:' in x for k, x in out)
    assert ('heading', SUPP) in out
    assert ('provision', body) in out
    assert out[-1] == ('furniture', FILED)


def test_unrelated_supplementary_line_is_not_a_boundary():
    text = LEAD + SUPP + '\n\nDetails.\n\n' + FILED
    assert ('heading', SUPP) not in rows(text)


def test_do_not_displace_real_sections():
    text = PREFACE + SUPP + '\n\n' + PART + AUTH + '**§ 21.1**\n\n**[Revised]**\n\n' + FILED
    assert ('provision', '§ 21.1') in labels(text)


@pytest.mark.parametrize('first', ["L'Assemblée nationale et le Sénat ont adopté,", 'Le Parlement a adopté,'])
def test_enacting_words_before_sole_article(first):
    formula = 'Le Président de la République promulgue la loi dont la teneur suit :'
    text = HEADER + '## Article\n\n' + first + '\n\n' + formula + '\n\n## Article unique\n\nDisposition.'
    out = rows(text)
    assert any(k == 'preamble' and formula in x for k, x in out)
    assert [x for k, x in out if k == 'provision'] == ['## Article unique\n\nDisposition.']


def test_do_not_turn_a_bare_operative_article_into_a_preamble():
    out = rows(HEADER + '## Article\n\nDisposition.\n\n## Article 2\n\nAutre.')
    assert any(k == 'provision' and 'Disposition.' in x for k, x in out)


@pytest.mark.parametrize('direction', [
    'Accordingly, the interim rule is adopted as a final rule without change.',
    '1. Part 21 is removed.\n\n## PART 22—[Removed]\n\n2. Part 22 is removed.',
    AUTH + '## Appendix B—[Amended]\n\n2. Table 1 of Appendix B is amended.',
])
def test_notice_metadata_does_not_disable_operating_parts(direction):
    out = rows(PREFACE + SUPP + '\n\nBackground.\n\n' + PART + direction + '\n\n' + FILED)
    assert any(k == 'preamble' and '## AGENCY:' in x for k, x in out)
    assert ('heading', PART.strip()) in out
    assert not any('## PART' in x for k, x in out if k == 'provision')
    assert out[-1] == ('furniture', FILED)


def test_grouped_annex_addresses():
    body = '## Article 1\n\nTexte.\n\n## Article Annexe\n\nANNEXE I\n\nTexte.\n\nANNEXE II\n\nSuite.\n\n'
    text = HEADER + body + 'ANNEXE III (A)\n\nPremier.\n\nANNEXE III(B)\n\nSecond.\n\nANNEXE IV (*)\n\nDernier.'
    out = labels(text)
    for lab in ('ANNEXE III (A)', 'ANNEXE III(B)', 'ANNEXE IV'):
        assert ('annex', lab) in out


def test_status_followed_by_in_section_amendment():
    body = ('**21.11**\n\n**[Amended]**\n\n2. In section 21.11, amend paragraph (b) by removing the first word.\n\n')
    text = PREFACE + SUPP + '\n\nBackground.\n\n' + PART + body + PART.replace('21', '32') + AUTH.replace('21', '32') + FILED
    assert ('heading', PART.strip()) in rows(text)
    assert ('heading', PART.strip()) not in rows(text.replace('In section 21.11', 'In section 32.11'))
