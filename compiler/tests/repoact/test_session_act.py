"""Printed approvals, marginal matter and headings in federal session laws."""
import pytest

from .test_shared_boundaries import _nodes


_START = '## An Act\n\nto establish a district.\n\nMarch 2, 1801.\n\n[Repealed.]\n\n'
_END = '\n\nApproved, March 2, 1801.\n'
_ENACT = ('Be it enacted by the Senate and House of Representatives of the '
          'United States of America in Congress assembled,')


def _read(t):
    return _nodes(t, '2:us-sal', lang='en')[0]


def test_unnumbered_with_marginal_reference():
    rows = _read(_START + 'District of Massac.\n\nThat all waters shall be included.\n\n'
                 'District of Palmyra.\n\nSection 16 Act of March 2, 1799, repealed.\n\n'
                 'And be it further enacted, That former entries shall remain valid.' + _END)
    assert [n['kind'] for n, _ in rows] == [
        'heading', 'note', 'note', 'provision', 'note', 'provision', 'furniture']
    assert rows[4][1].startswith('District') and rows[4][1].endswith('repealed.')
    assert all(n['label_source'] == 'counted' for n, _ in rows)
    assert rows[-1][1] == _END.strip()


def test_formula_mid_line_and_echo():
    body = _ENACT.replace('United States', 'UnitedTwo districts. States')
    rows = _read(_START + body + ' That both districts shall file.\n\nTwo districts.' + _END)
    assert [n['kind'] for n, _ in rows] == [
        'heading', 'note', 'preamble', 'provision', 'note', 'furniture']
    assert rows[2][1] == body and rows[3][1] == 'That both districts shall file.'


def test_displays_and_amendment_object():
    rows = _read('## AN ACT\nTo amend the reporting law.\nJune 3, 1998\n[S. 1500]\n'
                 '## REPORTING PERIOD.\nSection 2 of the Act is amended as follows:\n'
                 '## In general.—\nThe period shall be two years.\n8 USC 1221 note.\n'
                 '## EXPIRY.\nThe authority expires in July.\nApproved June 3, 1998.')
    assert [n['kind'] for n, _ in rows] == [
        'heading', 'note', 'heading', 'provision', 'heading', 'provision', 'note',
        'heading', 'provision', 'furniture']
    assert rows[3][0].get('label_raw') is None


def test_explicit_numbers_not_cross_references():
    rows = _read(_START + 'Sec. 1. That the crossing shall open.\n\n'
                 'Sec. 2. That the crossing shall close.' + _END)
    assert [n.get('label_raw') for n, t in rows if n['kind'] == 'provision'] == [
        'Sec. 1.', 'Sec. 2.']


@pytest.mark.parametrize('unit,end', [('2:us-fr', _END), ('n:gy', _END),
                                      ('2:us-sal', ''), ('2:us-sal', _END.replace('1801', '1802'))])
def test_no_borrowed_or_incomplete_frame(unit, end):
    rows, _ = _nodes(_START + 'That an entry may be made.' + end, unit, lang='en')
    assert not [t for n, t in rows if n['kind'] == 'furniture']


def test_amendments_are_counted_not_invented_section_numbers():
    rows = _read(_START + 'Hazardous duty.\n68A Stat. 498.\n'
                 'by striking out the period; and\nby adding the following phrase.\n'
                 'Section 204 (c) of such Act is amended by striking out “12”.\n'
                 'Section 205 of such Act is repealed.' + _END)
    assert [n['kind'] for n, _ in rows] == [
        'heading', 'note', 'note', 'provision', 'provision', 'provision', 'furniture']
    assert rows[2][1].endswith('498.')
    assert rows[3][1].startswith('by striking')
    assert all(n['label_source'] == 'counted' for n, _ in rows)


def test_statute_reference_continuation_and_schedule():
    rows = _read(_START + 'That the first rule is amended\n'
                 '60 Stat. 980.\nby substituting the following table.\n'
                 '## SCHEDULE I.\nFees\nSix dollars.\n'
                 'And be it further enacted, That all fees shall be published.' + _END)
    assert [n['kind'] for n, _ in rows] == [
        'heading', 'note', 'provision', 'note', 'annex', 'provision', 'furniture']
    assert len(rows[2][0]['segments']) == 2


def test_short_operative_sentence_before_enactment_not_a_note():
    rows = _read(_START + 'Payment is authorized.\nThat it shall be annual.' + _END)
    assert [n['kind'] for n, _ in rows].count('provision') == 2
