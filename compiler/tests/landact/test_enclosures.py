"""Regulation enclosures are independently captioned, including after subscriptions."""
import pytest
from .test_ordinals import read


UNIT = '2:vn-vbpl-snapshot'
ACT = ('QUYẾT ĐỊNH:\n## Điều 1. Quy định chung.\n## Điều 2. Thi hành\n'
       'Quyết định này có hiệu lực kể từ ngày ký.')
REF = '(Ban hành kèm theo Quyết định số 01/2020/QĐ-UBND ngày 01 tháng 01 năm 2020)'
BODY = 'DANH MỤC\n'+REF+'\n1. Mẫu văn bản.'
APP = 'PHỤ LỤC\n'+BODY
OFFICE = 'THỦ TƯỚNG\n(Đã ký)\nVăn phòng'
ROUTE = 'Nơi nhận:\n- Văn phòng;\n- Lưu: VT.\n'+OFFICE


@pytest.mark.parametrize('close', ['', OFFICE, ROUTE, 'TM. CHÍNH PHỦ\n'+OFFICE,
                                   'Nơi nhận : - Văn phòng; - Lưu: VT.', '(Đã ký) Văn phòng',
                                   'KT. THỦ TƯỚNG PHÓ THỦ TƯỚNG Văn phòng'])
def test_between_last_article_and_attachment(close):
    p = read(UNIT, '\n'.join(t for t in (ACT, close, APP) if t))
    assert [t for k, _, t in p if k == 'provision'][-1].endswith('ngày ký.')
    assert ('annex', 'PHỤ LỤC', APP) in p
    if close:
        assert close in [t for k, _, t in p if k == 'furniture']


@pytest.mark.parametrize('a,b', [('Phụ lục I', 'PHỤ LỤC II'), ('PHỤ LỤC 1', 'PHỤ LỤC 2'),
                                 ('PHỤ LỤC 1:', 'PHỤ LỤC 2:'), ('PHỤ\u00a0LỤC I', 'PHỤ LỤC II')])
def test_archive_enclosures(a, b):
    part = BODY.replace('\n(', ' (').replace('Ban hành kèm theo Quyết định', 'Kèm theo Thông tư')
    doc = ACT.replace('## ', '') + '\n(Đã ký) Văn phòng\n' + a + '\n' + part + '\n' + b + '\n' + part
    p = read('2:vn-tvpl-archive', doc.replace('\n', '\n\n'))
    assert [l for k, l, _ in p if k == 'annex'] == [a, b]
    assert [(k, t) for k, _, t in p if k in ('annex', 'provision', 'furniture') and '(Đã ký)' in t] == [('furniture', '(Đã ký) Văn phòng')]


@pytest.mark.parametrize('rest', ['\nPHỤ LỤC', '\nPhụ lục I\nDANH MỤC', '\nPHỤ LỤC\nTheo '+REF,
                                  '\nPHỤ LỤC III\n'+BODY, '\nPHỤ LỤC I\n'+BODY+'\nPHỤ LỤC 2\n'+BODY,
                                  '\nPHỤ LỤC I\n'+BODY+'\nPHỤ LỤC III\n'+BODY,
                                  '\nPHỤ LỤC I\n'+BODY+'\nPHỤ LỤC II\n'+REF,
                                  '\nPHỤ LỤC\n'+BODY+'\n'+APP, '\n“Trích:\n'+APP+'”',
                                  '\n'+APP.replace('01/2020', '.../2020'),
                                  '\n'+APP+'\nĐiều 1. Quy định mới.'])
def test_ambiguous_enclosure(rest):
    assert not any(k == 'annex' and l for k, l, _ in read(UNIT, ACT+rest))


def test_explicit_number_and_issuing_instrument_required():
    p = read(UNIT, ACT+'\n'+APP.replace('Quyết định số', 'danh mục số'))
    assert not any(k == 'annex' and l for k, l, _ in p)


def test_long_attachment_does_not_swallow_or_join_subscription():
    long = APP + '\nMẫu văn bản.' * 120
    rows = read(UNIT, ACT+'\n'+ROUTE+'\n'+long)
    assert [(k, t) for k, _, t in rows if k in ('annex', 'provision', 'furniture')][-3:] == [
        ('provision', ACT.split('\n', 2)[-1]), ('furniture', ROUTE), ('annex', long)]


@pytest.mark.parametrize('body', ['THỦ TƯỚNG\nquyết định theo quy định.', '(Đã ký) theo mẫu.',
                                  'KT. THỦ TƯỚNG PHÓ THỦ TƯỚNG theo uỷ quyền.',
                                  'Nơi nhận : quy định cụ thể tại văn bản.'])
def test_not_a_signature(body):
    rows = read(UNIT, ACT+'\n'+body+'\n'+APP)
    assert body in [t for k, _, t in rows if k == 'provision'][-1]


@pytest.mark.parametrize('close', [
    'KT. THỦ TƯỚNG CHÍNH PHỦ PHÓ THỦ TƯỚNG Văn phòng',
    'THỦ TƯỚNG CHÍNH PHỦ Văn phòng', 'THỨ TRƯỞNG\n(đã ký)\nVăn phòng',
    'Nơi nhận : - Văn phòng; - Lưu: VT.', 'Văn phòng (Đã ký)'])
def test_execution_only_after_body(close):
    p = read(UNIT, ACT+'\n'+close)
    assert [t for k, _, t in p if k == 'furniture'] == [close]
    p = read(UNIT, ACT+'\n'+close+'\n1. Mẫu văn bản.')
    assert not any(k == 'furniture' for k, _, _ in p)


@pytest.mark.parametrize('caption', ['PHỤ LỤC 02','PHỤ LỤC II - BẢNG MẪU','Phụ lục B','## PHỤ LỤC II'])
def test_partial_restart(caption):
    rest = 'PHỤ LỤC I\n'+BODY+'\n'+caption+'\n'+BODY
    assert not any(k == 'annex' and l for k, l, _ in read(UNIT, ACT+'\n'+rest))


@pytest.mark.parametrize('line', ['(Đã ký) Theo mẫu quy định', 'Văn phòng(Đã ký)',
                                  'KT. THỦ TƯỚNG PHÓ THỦ TƯỚNG Được quy định tại mục này'])
def test_sentence_like_end(line):
    p = read(UNIT, ACT+'\n'+line)
    assert not any(k == 'furniture' for k, _, _ in p)


def test_signature_text_in_nonterminal_article():
    p = read(UNIT, ACT+'\n(Đã ký) Văn phòng\n## Điều 3. Quy định khác.')
    assert not any(k == 'furniture' for k, _, _ in p)
