"""Last numbered member of the statutory instrument, not a seal inside a form."""
import pytest

from compiler.frontends.repo_prov import embedded as E, folder


ROOT = 'statutory-instruments/1972/15-rules/'
REG = ('Regulation 2\n\n2. The following paragraphs shall be added:—\n'
       '" 8. All accounts must be filed.\n9. The returns must be certified."')
ART = 'Article 2\n2. This Order shall have effect throughout the State.'
STAMP = 'this 11th day of February, 1972.'
SEAL = ('GIVEN under the Official Seal of the Minister for Health ' + STAMP
        + '\n\nFIRST OFFICER,\n\nMinister for Health.')
SECOND = ('The Minister for Finance consents to these Regulations.\nDated ' + STAMP
          + '\nSECOND OFFICER,\nMinister for Finance.')
NOTE = 'EXPLANATORY NOTE.\nThese Regulations prescribe requirements for filing returns.'


def frame(body=REG, seal=SEAL, note=NOTE, *, law='regulation', root=ROOT, label='2', unit='n:ie',
          extra=False, last=True, nl='\n', **kw):
    data = ('\n\n'.join((body, seal, note))+'\n').replace('\n', nl).encode()
    data = folder.as_text(data)
    files, index = [], {}
    for i in range(1, 4 if extra else 3):
        name = root + law + f'-{i}.md'
        record = dict(file=name, path=[law[:3]+':'+str(i)])
        payload = data if i == 2 else (law.title()+f' {i}\n\n{i}. Terms apply.').encode()
        index[name] = [record]
        files.append((name, None, None, None, payload, None))
        if i == 2:
            current = record
            current['path'] = [law[:3]+':'+label]
            current.update(kw)
    members = E._member_index(files, index, unit)
    c = dict(current, _members=members)
    s, e = E.trim(data, 0, len(data))
    pieces = E.split_file(data, s, e, 'provision', c, last=last, unit=unit)
    if pieces:
        assert E._covers(data, s, e, pieces)
    return pieces or [], data


@pytest.mark.parametrize('law,body,seal,note,consent', [
    ('regulation', REG, SEAL, NOTE, ''),
    ('regulation', REG, SEAL, NOTE, SECOND),
    ('article', ART, SEAL.replace('the Official Seal of the Minister for Health', 'my Official Seal,'),
     NOTE.replace('These Regulations prescribe', 'This Order prescribes'), ''),
])
@pytest.mark.parametrize('nl', ['\n', '\r\n'])
def test_complete_signed_member(law, body, seal, note, consent, nl):
    pieces, data = frame(body, seal + ('\n' + consent if consent else ''), note, law=law, nl=nl)
    assert [p['kind'] for p in pieces] == ['provision', 'signature'] + ['signature'] * bool(consent) + ['note']
    assert pieces[0]['orig'] and pieces[-1]['role'] == 'explanatory_note'
    expected = [body, seal] + ([consent] if consent else []) + [note]
    assert [data[p['s']:p['e']] for p in pieces] == [x.encode() for x in expected]


@pytest.mark.parametrize('change', [dict(extra=True), dict(last=False), dict(label='3'), dict(unit='n:gb'),
    dict(root='statutory-instruments/1973/5-rules/'), dict(root='forms/1972/1/'),
    dict(context=['q1']), dict(contents=True), dict(form=True), dict(reserved=True), dict(join=True),
    dict(body='Regulation 2'), dict(body=REG[:-1]), dict(body=REG.replace('" 8.', '“ 8.')),
    dict(body=REG+'\n3.—(1) A further obligation applies to all accounts.'),
    dict(body=REG+'\nFORM\nThe document must be sealed as follows.'),
    dict(body=REG+'\nSCHEDULE\nEquipment in use.'), dict(body=REG.replace('2.', '1.')),
    dict(seal=SEAL.replace('11th', '11st')), dict(seal=SEAL.replace('11th', '31st')),
    dict(seal=SEAL.replace('Health.', 'Justice.')), dict(seal=SEAL.replace('FIRST OFFICER', '________')),
    dict(seal=SEAL+'\nThe preceding regulations shall be modified.'),
    dict(note=''), dict(note='EXPLANATORY NOTE.'), dict(note=NOTE+'\n3. Further regulations apply.'),
    dict(note=NOTE+'\nSCHEDULE'), dict(note=NOTE+'"'),
])
def test_incomplete_or_unrelated(change):
    parts, _ = frame(**change)
    assert not any(p.get('role') == 'explanatory_note' for p in parts)
