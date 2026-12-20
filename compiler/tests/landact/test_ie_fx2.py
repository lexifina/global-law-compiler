"""Irish statutory instruments (FX2, 18 Dec 2026): markers in the contents list, schedules after the last provision."""
from .test_adapter import rec, all_pass
from .test_corekeys import build

FRONT = ('---\ntitle: "S.I. No. 1/1990 - Test Regulations, 1990."\nkind: "statutory_instrument"\n'
         'official_url: "https://www.irishstatutebook.ie/eli/1990/si/1/made/en/print"\njurisdiction: "IE"\n---\n')


def emit(text, unit='2:ie-statutory-instruments'):
    b, _ = build([(rec('acts/statutory-instrument/1990/1', unit=unit), text.encode())])
    all_pass(b)
    return list(b.rows('node'))


def texts(rows, text, kind):
    data = text.encode()
    return [b''.join(data[s[1]:s[2]] for s in n['segments']).decode() for n in rows if n['kind'] == kind]


def test_markers_in_the_contents_list_are_not_provisions():
    text = FRONT + ('S.I. No. 1 of 1990.\n\nTEST REGULATIONS, 1990.\n\nARRANGEMENT OF REGULATIONS\n\nPART I\n\nGENERAL\n\n'
                    '## 1.\n\n1. Citation.\n\n## 2.\n\n2. Interpretation.\n\n## 3.\n\n3. Licences.\n\n'
                    'S.I. No. 1 of 1990.\n\nTEST REGULATIONS, 1990.\n\nThe Minister, in exercise of the powers conferred on him '
                    'by section 5 of the Test Act, 1980, hereby makes the following Regulations:\n\nPART I General\n\n'
                    '1 Citation.\n\n1. These Regulations may be cited as the Test Regulations, 1990.\n\n'
                    '2. In these Regulations "the Act" means the Test Act, 1980.\n\nPART II Licences\n\n'
                    '3. (1) A person shall hold a licence.\n\n(2) A licence shall be in writing.\n')
    rows = emit(text)
    prov = texts(rows, text, 'provision')
    assert len(prov) == 3
    assert prov[0].startswith('1. These Regulations') and prov[2].startswith('3. (1) A person')
    assert any(t.startswith('ARRANGEMENT OF REGULATIONS') for t in texts(rows, text, 'note'))
    assert len([n for n in rows if n['kind'] == 'division']) == 2


def test_schedules_after_the_last_provision_are_annexes():
    text = FRONT + ('S.I. No. 1 of 1990.\n\nThe Minister, in exercise of the powers conferred on him, hereby orders as follows:\n\n'
                    '## 1.\n\n1. This Order may be cited as the Test Order, 1990.\n\n## 2.\n\n'
                    '2. The works mentioned in Schedule 2 are specified.\n\nSchedule 1\n\nMaps\n\nSchedule 2\n\n'
                    'Works specified for the purposes of section 19 of the Act.\n\n1. Drainage.\n\n'
                    'GIVEN under the Official Seal of the Minister for the Environment, this 1st day of May, 1990.\n\n'
                    'JOHN SMITH,\n\nMinister for the Environment.\n')
    rows = emit(text)
    ann = texts(rows, text, 'annex')
    assert [a.split('\n')[0] for a in ann] == ['Schedule 1', 'Schedule 2']
    assert texts(rows, text, 'provision')[-1].rstrip().endswith('are specified.')
    assert not any('GIVEN under' in a for a in ann)


def test_quoted_schedule_stays_in_the_provision():
    text = FRONT + ('S.I. No. 1 of 1990.\n\nThe Minister, in exercise of the powers conferred on him, hereby orders as follows:\n\n'
                    '## 1.\n\n1. This Order may be cited as the Test Order, 1990.\n\n## 2.\n\n'
                    '2. The Principal Order is amended by the substitution of the following Schedule:\n\n"SCHEDULE\n\n'
                    'Rates of pay.\n\nSchedule 1\n\nFirst class.".\n')
    rows = emit(text)
    assert not texts(rows, text, 'annex')
