from compiler.frontends.repoact.adapter import layout, _kind


def test_tariff_references_stay_in_signed_attachments():
    table = '„Tarifa\nA B C D\n4. § (1) bekezdés\nc) pont\n50 000\n4. § (1) bekezdés\nc) pont\n30 000\n”\n'
    text = '1. § A.\n2. § B.\nX. Y. s. k.,\nminiszterelnök\n' + ''.join(
        f'{i}. melléklet a 1/2020. (I. 1.) Korm. rendelethez\n' + table for i in (1, 2))
    cs = layout(text)[4]
    assert [_kind(c['path']) for c in cs[-3:]] == ['furniture', 'annex', 'annex']
    assert cs[-1]['path'] != cs[-2]['path']
    assert not any(c['path'] == ['par:4'] for c in cs)
