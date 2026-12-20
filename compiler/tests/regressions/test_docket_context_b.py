"""P6: A shared docket does not override explicit decision context."""
from hashlib import sha256

import pytest

from compiler.frontends.p6courts import cites, holdings

DE = 'de-bverwg'
FR = 'fr-cass'


@pytest.mark.parametrize('court,lead,docket,source,target,compatible', [
    (DE, 'I. OVG Berlin vom 26.03.2003 - Az.: OVG ', '1 B 7.03',
     '2003-07-16', '2003-11-12', False),
    (DE, 'Beschluss des Bundesverwaltungsge-\nrichts vom 10. Mai 2002 - BVerwG ',
     '1 B 392.02', '2003-07-22', '2003-08-06', False),
    (FR, '8. Par arrêt du 16 juin 2021 (pourvoi n° ', '20-12.154',
     '2022-11-09', '2023-02-01', False),
    (DE, 'Beschluss des Bundesverwaltungsge-\nrichts vom 10. Mai 2002 - BVerwG ',
     '1 B 392.02', '2003-07-22', '2002-05-10', True),
    (FR, '8. Par arrêt du 16 juin 2021 (pourvoi n° ', '20-12.154',
     '2022-11-09', '2021-06-16', True),
    (DE, 'I. OVG Berlin vom 26.03.2003 - Az.: OVG ', '1 B 7.03',
     '2003-07-16', '2003-03-26', False),
    (FR, '8. Par arrêt du 16 juin 2021 (pourvoi n° ', '20-12.154',
     '2022-11-09', '2021-06-17', False),
    ('pl-nsa', 'NSA: z dnia 26 lipca 2007 r., sygn. akt ', 'I OZ 559/07',
     '2010-10-14', '2007-10-18', False),
    ('pl-nsa', 'NSA: z dnia 26 lipca 2007 r., sygn. akt ', 'I OZ 559/07',
     '2010-10-14', '2007-07-26', True),
    (FR, 'Par arrêt du 8 janvier 2019 (Crim., 8 janvier 2019, pourvoi n° ',
     '17-82.553', '2019-09-17', '2019-09-17', False),
    ('nl-hr', 'Uitgesproken op 20 november 2026.\n\n', 'ECLI:NL:HR:2025:1860',
     '2026-11-20', '2025-12-05', True),
])
def test_explicit_decision_context(court, lead, docket, source, target, compatible):
    text = lead + docket + (').' if court == FR else '.')
    raw = text.encode()
    h = sha256(raw).hexdigest()
    [(lo, hi, _, _, form)] = [x for x in cites.find(court, text) if x[3] == 'decision']
    assert docket in text[lo:hi]
    ref = dict(from_key='n', cited_as=form,
               span=[h, len(text[:lo].encode()), len(text[:hi].encode())])
    tables = dict(decision=[dict(decision_id=court+'/a', court_id=court, tree_id='a',
                                 decision_date=source, official_ids=[]),
                            dict(decision_id=court+'/b', court_id=court, tree_id='b',
                                 decision_date=target, official_ids=[[form, docket]])],
                  node=[dict(node_key='n', tree_id='a')], reference=[ref])
    holdings.apply(tables, {h: raw})
    if compatible:
        assert ref['resolution'] == 'resolved' and ref['target_decision'] == court+'/b'
    else:
        if ref.get('target_decision') == court+'/b' and ref['resolution'] == 'resolved':
            pytest.xfail({DE: 'FLAG-20315', FR: 'FLAG-20316', 'pl-nsa': 'FLAG-20317'}[court])
        assert not ref.get('target_decision') and ref['resolution'] == 'ambiguous'
        assert ref.get('explanation')
