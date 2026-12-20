"""Standalone publication and attribution matter after an otherwise unmarked body."""
import pytest

from .test_verify3_fdb1c89 import _lay, _owner


@pytest.mark.parametrize('citation', [
    'L.2023, c.277, s.2.',
    'L. 1986, c. 89, s. 3, eff. Aug. 14, 1986.',
    'amended 1938, c.280; 1946, c.11, ss.5,17',
    'Enacted by Stats. 1937, Ch. 368.',
    'Enacted 1872.',
    'Sec. 2. of Stats. 2017, ch. 701 (AB 377), as chaptered',
])
def test_state_source_notes(citation):
    lines, cs = _lay('A person shall comply.\n\nSource: ' + citation + '\n')
    assert _owner(lines, cs, 'A person') == [('provision', ['text'])]
    assert _owner(lines, cs, 'Source:') == [('note', ['note:source'])]


@pytest.mark.parametrize('tail', [
    'Source: Enacted proposals must be reviewed.',
    'Source: L.2023, c.277, s.2.\nA later requirement follows.',
    'History: This is a new application.',
    'History\n\nAddendum\n\nAdditional requirements',
    '---\n\n**Notes**\n\nThe application shall state:',
    '---\n\nصدر عن بيروت قانون جديد.',
])
def test_no_incidental_note(tail):
    lines, cs = _lay('The form shall read:\n\n' + tail + '\n')
    assert _owner(lines, cs, tail.splitlines()[-1])[0][0] == 'provision'


def test_ky_end_labels():
    lines, cs = _lay('A person shall comply.\n\nHistory\n\nAddendum\n\nForms (Trailing Info)\n')
    assert _owner(lines, cs, 'History') == [('note', ['note:history'])]
    assert _owner(lines, cs, 'Forms') == [('note', ['note:addendum'])]


def test_pa_notes_block():
    lines, cs = _lay('A person shall comply.\n\n---\n\n**Notes**\n\n51 Added, Bill No. 051024 (approved December 15, 2005).\n\n---\n')
    assert _owner(lines, cs, '51 Added') == [('note', ['note:history'])]
    assert _owner(lines, cs, 'A person')[0][0] == 'provision'


@pytest.mark.parametrize('citation', ['NEW, 2019 MAR p. 2338, Eff. 12/28/19.', 'Eff. 12/31/72; TRANS, from Dept.'])
def test_mt_citations_and_history(citation):
    lines, cs = _lay('A person shall comply.\n\nAuthorizing statute(s): 32-9-122 , MCA\n\n'
                     'Implementing statute(s): 32-9-122 , MCA\n\nHistory: ' + citation + '\n')
    for label in ('Authorizing', 'Implementing', 'History'):
        assert _owner(lines, cs, label)[0][0] == 'note'


def test_fr_doc():
    lines, cs = _lay('A person shall comply.\n\n[FR Doc. 2025-00622\n')
    assert _owner(lines, cs, '[FR Doc.') == [('note', ['note:register'])]


def test_hu_gazette_date_not_last_body():
    lines, cs = _lay('A szöveg vége.\nBudapest, 2002. január 8.\nA. B. s. k.,\nminiszterelnök\nIII. rész HATÁROZATOK\n')
    assert _owner(lines, cs, 'Budapest')[0][0] == 'furniture'
    assert _owner(lines, cs, 'III. rész')[0][0] == 'unparsed'


@pytest.mark.parametrize('sign', ['صدر عن بيروت\nفي 28/2/1956\nالقاضي العقاري',
                                  'مفتي الجمهورية اللبنانية\nرئيس المجلس الشرعي الاسلامي الاعلى'])
def test_lb_rule_then_office(sign):
    lines, cs = _lay('نص القرار\n\n---\n\n' + sign + '\n')
    assert _owner(lines, cs, sign.splitlines()[0])[0][0] == 'furniture'
