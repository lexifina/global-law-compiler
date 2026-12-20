"""Evidence for Register status instructions and issue contents headers."""
import pytest
from compiler.tests.gazette.test_absorption import rows, LEAD, FILED


@pytest.mark.parametrize('status,action', [
    ('4.603  [Amended]', '2. Section 4.603 is amended by removing paragraph (a).'),
    ('**4.603**\n\n**[Removed]**', '2. Remove section 4.603.'),
    ('**4.603-1**\n\n**[Amended]**', '2. Amend section 4.603-1 by removing paragraph (b).'),
])
def test_status_is_not_a_veto_on_the_earlier_part(status, action):
    titles = ['PART 3--SCOPE', '## PART 4—ADMINISTRATIVE MATTERS']
    one = '1. Part 3 is removed.'
    out = rows(LEAD + '\n\n'.join([titles[0], one, titles[1], status, action, FILED]))
    assert [s for k, s in out if k == 'heading' and s != '# Correction'] == [titles[0], titles[1], status]
    assert [s for k, s in out if k == 'provision'] == [one, action]


@pytest.mark.parametrize('caption,action', [
    ('PART 660--[REMOVED]', 'Accordingly, for the reasons set forth above, part 660 is hereby removed.'),
    ('## PART 844—[REMOVED]', 'For the reasons set forth above, the chapter is amended by removing part 844.'),
    ('PART 922--[CORRECTED]', 'Accordingly, Part 922 is corrected by making the following changes.'),
    ('PART 916--FRUIT', '1. Accordingly, the interim final rule amending 7 CFR Part 916 is adopted as a final rule.'),
])
def test_confirmation(caption, action):
    out = rows(LEAD + '\n\n'.join([caption, action, FILED]))
    assert ('heading', caption) in out
    assert ('provision', action) in out


@pytest.mark.parametrize('tail', [
    'Sec.\n21.1 Purpose.\n21.2 Scope.',
    '**21.1**\n\n**[Removed]**\n\n2. Remove section 21.10.',
    '21.1 [Amended]\n\n2. Section 21.1-1 is amended by removing paragraph (b).',
    'Accordingly, Part 21 is discussed in the summary.',
])
def test_insufficient(tail):
    assert ('heading', 'PART 21--SCOPE') not in rows(LEAD + 'PART 21--SCOPE\n\n' + tail + '\n\n' + FILED)


@pytest.mark.parametrize('extra', [
    '1954        Ausgegeben zu Bonn am 24. Dezember 1954           Nr. 43',
    '1951  Ausgegeben zu Bonn am 29. Dezember 1951   1 Nr. 62',
    'Tag                      Inhalt         Seite',
])
def test_contents_page(extra):
    mast = 'Bundesgesetzblatt\nTeil II\n' + extra
    out = rows('# Gesetz\n\n- Fundstelle: BGBl.\n\n## Text\n\ncolumns interleaved.\n\n<!-- Seite 1 -->\n481\n' +
               mast + '\nNr. 38, ausgegeben am 13. August 1966\nVerordnung\nauf Grund der §§ 4 und 5.')
    assert any(k == 'furniture' and mast in s and 'Verordnung' not in s for k, s in out)
