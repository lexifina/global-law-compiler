"""Municipal instruments followed by application packets."""
import pytest
from .test_shared_boundaries import _nodes

OK = ('ORDINANCE\nBe it ordained:\nSection 1. Grant.\nSection 2. Conditions.\n'
      'The plan is hereby incorporated.\n')
SIGN = ('INTRODUCED AND READ in open meeting.\nPASSED by the Council.\n'
        'APPROVED.\nASSISTANT MUNICIPAL COUNSELOR\nCouncil Agenda Item No. 5\nMap.')


@pytest.mark.parametrize('defect', ['Section', 'Section EMERGENCY) WHEREAS, it being necessary',
                                    'SECTION EMERGENCY. WHEREAS, it being necessary'])
def test_damaged_emergency_not_part_of_conditions(defect):
    rows, _ = _nodes(OK + defect + '\nby law.\n' + SIGN, 'l:us-ok-local', lang='en')
    assert [s.strip() for n, s in rows if n['kind'] == 'provision'][-1].endswith('incorporated.')
    assert any(n['kind'] == 'unparsed' and s.startswith(defect) for n, s in rows)
    assert rows[-1][0]['kind'] == 'unparsed'


@pytest.mark.parametrize('tag', ['', 'CE-345\n'])
def test_recorders_stamp(tag):
    rows, _ = _nodes(OK + 'Section 3. Emergency.\n\nBOOK5998 PAGE1776\n' + tag + SIGN,
                     'l:us-ok-local', lang='en')
    assert [s.strip() for n, s in rows if n['kind'] == 'provision'][-1].endswith('Emergency.')
    assert any(n['kind'] == 'furniture' and s.startswith('BOOK') for n, s in rows)


def test_references():
    rows, _ = _nodes(OK + 'Section Emergency measures apply.\nBOOK 7 PAGE 1\nis recorded.\n' + SIGN,
                     'l:us-ok-local', lang='en')
    assert any(n['kind'] == 'provision' and 'BOOK' in s and 'Emergency' in s for n, s in rows)


IL = ('ORDINANCE\nBE IT ORDAINED BY THE CITY COUNCIL OF THE CITY OF CHICAGO:\n'
      'SECTION 1. Title 17 of the Municipal Code of Chicago is amended.\n')
FORM = 'APPLICATION FOR AN AMENDMENT TO\nTHE CHICAGO ZONING ORDINANCE\nQuestions.\n'


@pytest.mark.parametrize('effect', ['SECTION 2. This Ordinance shall be in force',
                                    'SECTION 2 The ordinance shall be in force'])
@pytest.mark.parametrize('addr', ['Property Address: Lot 3\n', 'Common Address: Lot 3\n', ''])
def test_separate_survey_and_form(effect, addr):
    rows, _ = _nodes(IL + effect + ' after passage and due\npublication.\n' + addr +
                     '\nPLAT OF SURVEY\nLot 3\nCITY OF CHICAGO ^ o\n' + FORM,
                     'l:us-il-local', lang='en')
    prov = [s.strip() for n, s in rows if n['kind'] == 'provision']
    assert len(prov) == 2 and prov[-1].endswith('publication.')
    assert any(n['kind'] == 'annex' and s.startswith('PLAT OF SURVEY') for n, s in rows)
    assert any(n['kind'] == 'annex' and 'APPLICATION' in s and 'PLAT' not in s for n, s in rows)


def test_authorization_execution():
    rows, _ = _nodes(IL + 'SECTION 2. This ordinance takes effect after publication.\n'
                     'Address: Lot 1\nResidential-Business Planned Development Number 1\nPlan.\n'
                     'AUTHORIZATION\nAuthorization text.\nIN WITNESS WHEREOF, the undersigned has executed this Authorization\n'
                     'Signature.\n\nNotice.\n' + FORM, 'l:us-il-local', lang='en')
    assert any(n['kind'] == 'annex' and s.startswith('AUTHORIZATION') for n, s in rows)
    assert any(n['kind'] == 'furniture' and s.startswith('IN WITNESS') and 'Notice' not in s for n, s in rows)
    assert any(n['kind'] == 'annex' and s.startswith('APPLICATION') for n, s in rows)


@pytest.mark.parametrize('subject', ['That the Chicago Zoning Ordinance be amended.',
                                     'Title 17 of the Municipal Code, the Chicago Zoning Ordinance.',
                                     'Title 17 of the Municipal Code of Chicago.'])
@pytest.mark.parametrize('initial,addr', [('SECTION 1', 'Common addresses of property'),
                                          ('SECTION I', 'Common Address of the Property'),
                                          ('SECTION 1', 'Common Address(es)')])
@pytest.mark.parametrize('extra', [False, True])
def test_zoning_series_before_application(subject, initial, addr, extra):
    head = IL.split('SECTION')[0] + initial + '. ' + subject + '\n'
    head += 'SECTION 2. Plan.\nSECTION 3' if extra else 'SECTION 2'
    rows, _ = _nodes(head + '. This Ordinance shall take effect upon publication.\n' +
                     addr + ': Lot 2\nCITY OF CHICAGO\n' + FORM, 'l:us-il-local', lang='en')
    prov = [s.strip() for n, s in rows if n['kind'] == 'provision']
    assert len(prov) == 2 + extra and prov[0].startswith(initial)
    assert prov[-1].endswith('publication.')
    assert any(n['kind'] == 'note' and addr in s for n, s in rows)
    assert any(n['kind'] == 'annex' and 'APPLICATION' in s for n, s in rows)
