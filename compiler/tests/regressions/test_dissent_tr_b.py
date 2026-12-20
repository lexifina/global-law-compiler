"""The final paragraph of a dissent does not state the majority disposition."""
from compiler.frontends.courts2 import rules_tr


def test_opinion_boundary_before_fallback():
    lines = ['T.C.', 'TÜRK MİLLETİ ADINA', 'Dosya incelendi.',
             'İstemin reddine oyçokluğuyla karar verildi.',
             'KARŞI OY', 'Açıklanan nedenlerle çoğunluk kararına katılmıyorum.']
    pos, units = 0, []
    for line in lines:
        end = pos + len(line.encode())
        units.append((pos, end, line))
        pos = end + 1
    result = rules_tr.classify(units, '\n'.join(lines).encode(), {})
    assert [section for section, _ in result['labels']][-3:] == [
        'operative_part', 'opinion', 'opinion']
