"""US municipal acts packaged with publisher notes or a packet of other records."""
import pytest
from .test_shared_boundaries import _nodes
from .test_forward import _GRANT


def read(text, state):
    return _nodes(text, unit='l:us-' + state + '-local', lang='en')[0]


@pytest.mark.parametrize('prefix', ['Address:', 'Common Address of Property:'])
def test_zoning_packet(prefix):
    rows = read('ORDINANCE\nBE IT ORDAINED BY THE CITY COUNCIL OF THE CITY OF CHICAGO:\n'
                'SECTION 1. Title 17 of the Municipal Code of Chicago is amended.\n'
                'SECTION 2. This ordinance shall be in force and effect from and after its passage and\n'
                'due publication.\n' + prefix + ' Parcel 1\nATTACHMEN T A\nTable\n'
                'CITY OF CHICAGO\nECONOMIC DISCLOSURE STATEMENT\nAND AFFIDAVIT\n'
                'SECTION I - GENERAL INFORMATION\nAnswer:\nVcr. 01-01-12 Page 1 of 13\n\n'
                'SECTION II ~ DISCLOSURE OF OWNERSHIP INTERESTS\nForm.\n'
                'CITY OF CHICAGO\nECONOMIC DISCLOSURE STATEMENT AND AFFIDAVIT\nAPPENDIX A\nList.', 'il')
    prov = [s for n, s in rows if n['kind'] == 'provision']
    assert len(prov) == 2 and prov[1].endswith('due publication.')
    assert any(n['kind'] == 'annex' and s.startswith('ATTACHMEN T A') for n, s in rows)
    assert any(n['kind'] == 'annex' and s.startswith('APPENDIX A') for n, s in rows)
    assert any(n['kind'] == 'furniture' and s.startswith('Vcr.') for n, s in rows)


@pytest.mark.parametrize('sign', ['Alderman\n23rdVWard\n', ''])
def test_grant_packet(sign):
    text = _GRANT.replace('Alderman\nA. B. 3rd Ward\n', sign)
    rows = read(text, 'il')
    assert [s for n, s in rows if n['kind'] == 'provision'][0].endswith('Date of Passage.')
    assert rows[-1][0]['kind'] == 'unparsed' and rows[-1][1] == 'Drawing.'


def test_council_parts():
    rows = read('The Mayor and Common Council of the City of Milwaukee do ordain as follows:\n'
                'Part 1:  Section 4-1 of the Code is amended.\nBody.\nPart 2. General.\n'
                '..LRB\nAPPROVED AS TO FORM\nList.', 'wi')
    assert [s for n, s in rows if n['kind'] == 'provision'] == [
        'Part 1:  Section 4-1 of the Code is amended.\nBody.', 'Part 2. General.']
    assert rows[-1][0]['kind'] == 'furniture'


def test_attachment_not_address():
    rows = read('ORDINANCE NO. 123\nBE IT ORDAINED BY THE COUNCIL OF THE CITY OF OKLAHOMA CITY:\n'
                'Section 1. Grant.\nSection 2. Conditions.\nSection 3, Amend\nSCHEDULE VI. Parking.\n'
                'Section 4. Effect.\nINTRODUCED AND READ in open meeting\nPASSED by the Council\n'
                'APPROVED by the Mayor\nCouncil Agenda\nDescription:\nS 30 degrees\nSection 6. More.', 'ok')
    assert [s for n, s in rows if n['kind'] == 'provision'] == [
        'Section 1. Grant.', 'Section 2. Conditions.', 'Section 3, Amend\nSCHEDULE VI. Parking.', 'Section 4. Effect.']
    assert rows[-2][0]['kind'] == 'furniture' and rows[-1][0]['kind'] == 'unparsed'
    assert rows[-1][1].startswith('Council Agenda')


def test_mixed_history_run():
    rows = read('Code.\nArea of the development. (Ord. 123 § 2 (part), 2008)\n'
                '(Ord. No. 456, § 2, 3-6-2012)', 'tx')
    assert rows[-2][1].endswith('development.')
    assert rows[-1][0]['kind'] == 'note' and rows[-1][1].startswith('(Ord. 123')


def test_chicago_zero_in_label():
    rows = read('CITY OF CHICAGO\nBE IT ORDAINED BY THE CITY COUNCIL OF THE CITY OF CHICAGO:\n'
                'SECTI0N1. That an ordinance is amended.\nSection 2. This ordinance shall take effect '
                'and be in force upon its passage and\npublication\nAlderman 31®\' Ward', 'il')
    assert [n.get('label_raw') for n, _ in rows if n['kind'] == 'provision'] == ['SECTI0N1', 'Section 2']
    assert rows[-1][0]['kind'] == 'furniture'


@pytest.mark.parametrize('one,two', [('Sectlon l', 'Sectton 2'), ('TY ERKSection 1', 'Section 2')])
def test_ok_degraded_pair(one, two):
    rows = read('ORDINANCE NO. 1\n' + one + '. Text.\n' + two + '. Effect.\nINTRODUCED AND READ\n'
                'PASSED by the Council\nAPPROVED by the Mayor\nCouncil Agenda\nDescription:', 'ok')
    assert [n.get('label_raw') for n, _ in rows if n['kind'] == 'provision'] == [one[-9:], two]
    assert rows[-1][0]['kind'] == 'unparsed'


_REGISTER = 'City of Chicago\nOffice of the City Clerk\nDocument Tracking Sheet\nOrdinance No. 17\n\n'
_LETTER = ('Department of Business Affairs and Consumer Protection\n'
           'Small Business Center - Public Way Use Unit\nCity Hall\n'
           'Re: An ordinance to use and maintain a public way\nDear Alderman:\nCopy.\n')


@pytest.mark.parametrize('opening', ['SECTION 1. Pernnission', 'SECTION 1 Permission',
                                     'SECTION 1. Permission', 'SECTION 1. Pennission'])
@pytest.mark.parametrize('tail', ['Alderman CL\nA. B. 42^ Wan\nPage 1', 'Alderman\nPage I\n\nA. B. 2nd Ward'])
def test_public_way_packet(opening, tail):
    t = _GRANT.split('Alderman')[0].replace('SECTION 1. Permission', opening).replace(
        'Be It', 'Se It').replace('Authority', 'Authonty').replace('years', '^eg^rs')
    rows = read(_REGISTER + t + tail + '\n\n(Page 2 of 7)\nDrawing.\n\n' + _LETTER, 'il')
    assert [(n.get('label_raw'), s) for n, s in rows if n['kind'] == 'provision'] == [
        ('SECTION 1', t[t.index('SECTION'):].strip())]
    assert [s for n, s in rows if n['kind'] == 'note'] == [_REGISTER.strip(), _LETTER.strip()]
    assert [s for n, s in rows if n['kind'] == 'preamble'] == [t.split('SECTION')[0].strip()]
    assert [s for n, s in rows if n['kind'] == 'unparsed'] == ['Drawing.']
    furniture = [s for n, s in rows if n['kind'] == 'furniture']
    assert furniture[-1] == '(Page 2 of 7)' and ('Page I' in furniture or 'Page 1' in furniture)
    assert 'Alderman' in ' '.join(furniture)


def test_clean_grant_and_following_section_are_not_a_drawing():
    rows = read(_REGISTER + _GRANT.replace('Drawing.', '(Page 2 of 3)\nDrawing.') + _LETTER, 'il')
    assert [s for n, s in rows if n['kind'] == 'unparsed'] == ['Drawing.']
    assert rows[-1][0]['kind'] == 'note'
    text = _GRANT.split('Alderman')[0] + 'SECTION 2. This ordinance takes effect on passage.\n'
    assert [s for n, s in read(_REGISTER + text, 'il') if n['kind'] == 'provision'][-1].startswith('SECTION 2.')


def test_other_city_no_grant_inference():
    text = _GRANT.replace('Chicago', 'Other').replace('SECTION 1.', 'SECTION 1')
    assert all(n.get('label_raw') != 'SECTION 1' for n, s in read(text, 'il'))


@pytest.mark.parametrize('mark', ['SECTION 1', 'SECTI0N1', 'Section 1'])
@pytest.mark.parametrize('effect,tail', [
    ('Section 2:\nThis ordinance Amendment shall be in effect upon its passage.',
     'ALDERMAN:\nA. B. Ward: 07 Date:\n\n' + _LETTER),
    ('SECTION 2, This ordinance shall take effect and be in force upon passage and\npublication.',
     'A. B.\nAlderman, 42^ Ward\n'),
])
def test_ordinance_effect_and_amendment(mark, effect, tail):
    first = mark + ';\nPursuant to Section 10-20-430 of the Municipal Code of Chicago,\nSection 10-28-015 is amended.'
    rows = read(_REGISTER + _GRANT.split('SECTION')[0] + first + '\n' + effect + '\n' + tail, 'il')
    assert [(n.get('label_raw'), s) for n, s in rows if n['kind'] == 'provision'] == [
        (mark, first), (effect[:9], effect)]
    assert any(n['kind'] == 'furniture' and 'A. B.' in s for n, s in rows)
    assert any(n['kind'] == 'preamble' and 'Be It' in s for n, s in rows)
    if 'Dear' in tail:
        assert rows[-1][0]['kind'] == 'note' and rows[-1][1] == _LETTER.strip()


def test_third_section_and_ward_signature():
    rows = read(_REGISTER + _GRANT.split('SECTION')[0] +
                'SECTION 1: That the following transfers are authorized.\n'
                'SECTION 2: The sole purpose of this transfer is the payment of bills.\n'
                'SECTION 3: This ordinance shall be in full force from and after its passage.\n'
                'C-Alderman, 17th Ward\n', 'il')
    assert [n.get('label_raw') for n, s in rows if n['kind'] == 'provision'] == [
        'SECTION 1', 'SECTION 2', 'SECTION 3']
    assert rows[-1][0]['kind'] == 'furniture'


def test_grant_folio_before_term():
    rows = read(_REGISTER + _GRANT.replace('Be It', 'Se //').replace('Authority', 'Page I\n\nAuthority'), 'il')
    assert any(s == 'Page I' and n['kind'] == 'furniture' for n, s in rows)
    assert len([n for n, s in rows if n['kind'] == 'provision']) == 1


def test_plural_section_and_inverted_ward_line():
    t = 'BE IT ORDAINED BY THE COUNCIL OF THE CITY OF CHICAGO:\n'
    rows = read(_REGISTER + t + 'SECTIONS 1. Pursuant to Section 10-20-430, the code is amended.\n'
                'SECTION 2. This ordinance shall take effect upon passage and publication.\n'
                'A. B.\n10^ Ward Alderman\n', 'il')
    assert [n.get('label_raw') for n, s in rows if n['kind'] == 'provision'] == ['SECTIONS 1', 'SECTION 2']
    assert rows[-1][0]['kind'] == 'furniture'


def test_grant_not_extended_into_name_and_page():
    rows = read(_REGISTER + _GRANT.replace('Alderman\n', '').replace('Page 1', 'Paee 1'), 'il')
    assert [s for n, s in rows if n['kind'] == 'provision'][0].endswith('Passage.')
    assert [s for n, s in rows if n['kind'] == 'furniture'] == ['A. B. 3rd Ward', 'Paee 1']
