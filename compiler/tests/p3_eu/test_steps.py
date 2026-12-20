"""A counted step does not substitute for a printed address."""
import pytest
from compiler.tests.fmx.test_adapter import _build
from compiler.frontends.fmx.labels import canon
from compiler.tests.shared.absorb import scan_tree


def nodes(body):
    b, _ = _build(('<ACT><GR.SEQ>' + body + '</GR.SEQ></ACT>').encode())
    return b.rows('node'), b.blobs.get


def title(s):
    return '<TITLE><TI><P>' + s + '</P></TI></TITLE>'


def np(label):
    return '<NP><NO.P>' + label + '</NO.P><TXT>Words</TXT></NP>'


@pytest.mark.parametrize('label', ['ANNEX XIII.1', 'ANNEX II A', 'ANNEX III-A', 'ANNEX I.H',
                                   'ANNEX E (II)', 'ANNEX 22-06A', 'CHAPTER 2(A)', 'APPENDIX 3',
                                   '1.', '2.3.', 'B.', 'PART TWO', 'Part II', 'PART-26',
                                   'SUBPART A', '11 09 000 000', '2.A.3', 'A.1.'])
def test_printed_division(label):
    rows, get = nodes(title(label) + np('(8)') + np('(9)'))
    div = rows[1]
    assert div['label_raw'] == label and div['label_source'] == 'text'
    assert [r['label_raw'] for r in rows if r['kind'] == 'point'] == ['(8)', '(9)']
    assert [r['kind'] for r in rows].count('heading') == 1
    h, a, b, _ = rows[2]['segments'][0]
    assert get(h)[a:b].decode() == label


def test_titled_np_not_child_np():
    rows, _ = nodes('<TITLE><TI>' + np('3.1.5.') + '</TI></TITLE>' + np('(8)'))
    assert rows[1]['label_raw'] == '3.1.5.'
    assert rows[-1]['kind'] == 'point' and rows[-1]['label_raw'] == '(8)'
    rows, _ = nodes(title('General terms') + np('1.'))
    assert rows[1]['label_source'] == 'counted' and 'label_raw' not in rows[1]


def test_partition():
    rows, _ = nodes('<NO.GR.SEQ>2.</NO.GR.SEQ><P>Text</P><P>More</P><P>Part 2</P>')
    assert [r['kind'] for r in rows[2:]] == ['heading', 'paragraph', 'paragraph', 'heading']


def test_bullets_are_not_numbers():
    rows, get = nodes('<LIST>' + ('<ITEM>' + np('—') + '</ITEM>') * 3 + '</LIST>')
    points = [r for r in rows if r['kind'] == 'point']
    assert len({r['provision_key'] for r in points}) == 3
    assert all(r['label_source'] == 'counted' and r['ext']['bullet'] == '—' for r in points)
    assert not [h for h in scan_tree(rows, get) if h.cls == 'dup_label']


def test_case_inversion():
    def key(a, b):
        rr, _ = nodes(np(a) + np(b))
        return {r['label_raw']: r['provision_key'] for r in rr if r['kind'] == 'point'}
    assert len(key('(A)', '(a)')) == 2
    assert key('(A)', '(a)') == key('(a)', '(A)')


def test_group_wrapping_only_a_titled_table():
    tbl = '<TBL><TITLE><TI>' + np('4.2.') + '</TI></TITLE><CORPUS><ROW><CELL>x</CELL></ROW></CORPUS></TBL>'
    rows, _ = nodes(tbl)
    assert rows[1]['label_raw'] == '4.2.'
    assert rows[2]['kind'] == 'table'
    for body in [np('5.') + tbl, tbl + np('5.'), title('Conditions') + tbl]:
        rows, _ = nodes(body)
        assert rows[1]['label_source'] == 'counted'


@pytest.mark.parametrize('label', ['ANNEX IA', 'ANNEX D1', 'ANNEX XXXVIIIA', 'TITLE IIA',
                                   'CHAPTER IIIA', 'III-A', 'II.A.', 'PART (A)', 'PART Ba',
                                   'SUBPART GEN', 'SUBPART AeMC', 'E 101 (ii)', 'E 160 a (i)', 'J.TH'])
def test_designation_codes(label):
    rows, _ = nodes(title(label + ' Subject'))
    assert rows[1]['label_raw'] == label


@pytest.mark.parametrize('s', ['ANNEX TO THE ANNEX', 'Part of packaging', 'Appendix to Annex I',
                               'Schedule and procedure', 'Title of activity', 'A description'])
def test_no_code(s):
    rows, _ = nodes(title(s))
    assert rows[1]['label_source'] == 'counted'


@pytest.mark.parametrize('marker', ['□', '+', '−', '•', '(*)', '+/-'])
def test_symbols(marker):
    rows, _ = nodes(np(marker) + np(marker))
    assert all(n['label_source'] == 'counted' and n['ext']['bullet'] == marker for n in rows[2:])


@pytest.mark.parametrize(('text', 'expected'), [
    ('(CHAPTER 3(B)', 'CHAPTER 3(B)'),
    ('(SUBPART C — NOT APPLICABLE)', 'SUBPART C'),
    ('(SUBPART N – NOT APPLICABLE)', 'SUBPART N'),
    ('(CHAPTER 2)', 'CHAPTER 2'),
    ('(Article 4 of this Regulation)', None),
    ('(Section 1, point 2)', None),
])
def test_parenthesised_title(text, expected):
    rows, get = nodes(title(text))
    assert rows[1].get('label_raw') == expected
    h, a, b, _ = rows[2]['segments'][0]
    assert get(h)[a:b].decode() == text


@pytest.mark.parametrize('label', [
    'Sub-chapter\xa0I', 'Sub-Chapter II', 'Sub-Section 1', 'Sub-Section - 1',
    'Sub-section 1', 'Sub-appendix 1', 'Sub-Appendix 1a', 'Appendice 2',
    'ΖΩΝΗ 6', 'ΖΩΝΗ ΙΣΤ', 'Ζώνη 3', 'Zone Q', 'MODEL 2', 'METHOD 1',
    'TIER II', 'SHEET H1/2', 'SPe 1', 'OPS 1.005', 'Note A', 'Figure 6.3.1.1',
    'Table III.1.2', 'ATCO.D.001', 'SA1a', 'PT11', 'Category I', 'Rule 5a',
    'Reform 1', 'Template 2', 'Series 1Z', 'Objective 1.1.1', 'Undertaking 1.2',
    'OPS1.1250', 'SHEET P21/5W/1', 'Sketch No\xa03', 'Note X', 'JAR-OPS 1.943',
    'Figure 2.3.1 (a)', 'MODEL A1 —PART 1', 'MODEL B —PART 1', 'ATTACHMENT 6–D',
    'SPo 1', 'SPr 2', 'RSh 1', 'Criterion 5', 'Table ST', 'Sub-section 1a', 'INF 3',
])
def test_numbered_structural_titles(label):
    rows, get = nodes(title(label + ' — Subject') + np('1.'))
    div, heading, point = rows[1:4]
    assert div['label_source'] == 'text' and div['label_raw'] == label
    assert point['parent_key'] == div['node_key']
    h, a, b, _ = heading['segments'][0]
    assert get(h)[a:b].decode() == label + ' — Subject'
    # Heading recognition does not promote a paragraph containing a value.
    if label.startswith(('Zone', 'Ζ', 'Model', 'TIER', 'METHOD', 'SPe', 'Note')):
        assert nodes('<P>' + label + '</P>')[0][2]['kind'] == 'paragraph'


@pytest.mark.parametrize('text', ['Zone of origin', 'ΖΩΝΗ', 'Model of certificate',
                                  'CATEGORY AND TYPE', 'CO2 emissions', 'Method of testing',
                                  'TIER', 'Sub-chapter', 'Table of contents', 'Parcel ID',
                                  'Appendices to Annex I', 'Zone Affected by measures'])
def test_genuinely_unnumbered(text):
    rows, _ = nodes(title(text) + np('1.'))
    assert rows[1]['label_source'] == 'counted' and 'label_raw' not in rows[1]


@pytest.mark.parametrize(('text', 'expected'), [('[ANNEX 7]', '[ANNEX 7]'), ('[SECTION III]', '[SECTION III]'),
                                                 ('[PART-FCL]', '[PART-FCL]'), ('[ANNEX 7] applies', None)])
def test_bracketed_heading(text, expected):
    assert nodes(title(text))[0][1].get('label_raw') == expected


def test_zone_is_stable_on_insertion():
    def points(labels):
        body = ''.join('<GR.SEQ>' + title(s) + np('1.') + '</GR.SEQ>' for s in labels)
        rows, _ = nodes(body)
        return [r['provision_key'] for r in rows if r['kind'] == 'point']
    for label in ['Zone Q', 'ΖΩΝΗ ΙΣΤ', 'Sub-Section - 1']:
        assert points([label]) == points(['Additional heading', label])[1:]
