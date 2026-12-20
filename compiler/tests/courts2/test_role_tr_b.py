"""Role evidence must exclude padding, not cut a Turkish letter."""
from compiler.frontends.courts2 import common, rules_tr


def test_role_padding():
    rec = dict(court_id='tr-danistay', key='fixture', path='fixture',
               holding='fixture', licence='fixture', authority='third_party',
               decision_type='judgment', release='synthetic-fixture')
    for pad in ['', ' ', '  ', '   ', '    ', '\t', '\u2003 ']:
        data = ('T.C.\nTEMYİZ EDEN (' + pad + 'MÜDAHİL ) : …\n'
                'TÜRK MİLLETİ ADINA\nDosya incelendi.').encode()
        out = {}
        common.emit(out, common.Minter(), 'fixture', rec, data, rules_tr)
        party, = out['party']
        _, start, end = party['role_raw']
        assert data[start:end] == 'MÜDAHİL'.encode()
