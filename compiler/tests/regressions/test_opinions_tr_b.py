"""Separate independently marked votes, including hyphenated captions."""
from compiler.frontends.courts2 import common, rules_tr


def opinions(*captions):
    lines = ['T.C.', 'TÜRK MİLLETİ ADINA', 'Dosya incelendi.',
             'KARAR SONUCU', 'İstemin reddine oyçokluğuyla karar verildi.']
    for i, caption in enumerate(captions):
        lines.extend([caption, f'{i+1}. nedenle karara katılmıyorum.'])
    rec = dict(court_id='tr-danistay', key='fixture', path='fixture',
               holding='fixture', licence='fixture', authority='third_party',
               release='fixture', decision_type='judgment')
    out = {}
    common.emit(out, common.Minter(), 'fixture', rec, '\n'.join(lines).encode(), rules_tr)
    return len(out.get('opinion', []))


def test_distinct_captions():
    assert opinions('KARŞI OY:') == 1
    assert opinions('KARŞI OY:', 'KARŞI OY:') == 2


def test_punctuated_caption():
    assert opinions('(X)-KARŞI OY-') == 1
