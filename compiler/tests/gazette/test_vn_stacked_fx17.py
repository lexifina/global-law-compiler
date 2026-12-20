"""Gazette VN (FX17, 18 Dec 2026): a section head stacked under a chapter caption ('Chương II' / 'QUY ĐỊNH CỤ THỂ' /
'Mục 1' / 'QUY ĐỊNH VỀ ...' / '## Điều 4.') opens both divisions before the article instead of staying at the end of
the previous article (class vn-chapter-heading-caption-inside-an, residue after the folio line)."""
from compiler.frontends.gazette.adapter import layout

VN = """---
title: "Thông tư số 01/2025/TT-BTC"
language: "vi"
---

Chương I
QUY ĐỊNH CHUNG

## Điều 1. Phạm vi điều chỉnh

Thông tư này quy định việc kê khai thuế.

## Điều 2. Đối tượng áp dụng

1. Đơn vị hợp thành chịu trách nhiệm kê khai theo quy định về lựa chọn 5 năm.


7

Chương II
QUY ĐỊNH CỤ THỂ
Mục 1
QUY ĐỊNH VỀ THUẾ THU NHẬP DOANH NGHIỆP
BỔ SUNG TỐI THIỂU NỘI ĐỊA ĐẠT CHUẨN

## Điều 3. Nguyên tắc áp dụng

Nội dung điều 3.
"""


def test_vn_section_stacked_under_chapter_caption_opens_before_article():
    lines, fm, front, chunks, whole = layout(VN)
    ch2 = next(i for i, t in enumerate(lines) if t.strip() == 'Chương II')
    art2 = next(c for c in chunks if c['path'] and str(c['path'][-1]) == 'art:2')
    art3 = next(c for c in chunks if c['path'] and str(c['path'][-1]) == 'art:3')
    assert art2['b'] <= ch2
    assert any('Mục' in str(x) or 'div' in str(x) for x in art3['context'] + art3['path'])
