"""B1.3 (W3, 18 Dec; verdict 2c7ab715 read 422 of 600 TH documents as serious): a Thai secondary notice is
split at its clauses (ข้อ ๑, ข้อ ๒), its closing block (ประกาศ ณ วันที่, signer, office) is a signature, a
page pair inside a clause is a furniture child of that clause, and text printed after the closing block is an
attachment (annex), not a clause."""
from compiler.tests.gazette.test_absorption import rows
from compiler.tests.gazette.test_adapter import all_pass, bundle, rec
from compiler.frontends.gazette.adapter import as_text

MAST = 'หน้า ๓\nเล่ม ๑๓๕ ตอนพิเศษ ๒๗๑ ง ราชกิจจานุเบกษา ๓๐ พฤศจิกายน ๒๕๖๑'
DOC = ('# ประกาศกระทรวงอุตสาหกรรม\n\nหน้า ๑\nเล่ม ๑๓๕ ตอนพิเศษ ๒๗๑ ง ราชกิจจานุเบกษา ๓๐ พฤศจิกายน ๒๕๖๑\n'
       'ประกาศกระทรวงอุตสาหกรรม\nเรื่อง กำหนดมาตรฐานผลิตภัณฑ์อุตสาหกรรม\n'
       'อาศัยอำนาจตามความในมาตรา ๑๕ แห่งพระราชบัญญัติมาตรฐานผลิตภัณฑ์อุตสาหกรรม\n'
       'ข้อ ๑ ให้ยกเลิกประกาศฉบับเดิม\n'
       'ข้อ ๒ ให้กำหนดมาตรฐานตามท้ายประกาศนี้\nข้อความต่อเนื่อง\n' + MAST + '\nและข้อความหลังหน้า\n'
       'ประกาศ ณ วันที่ ๑ พฤศจิกายน พ.ศ. ๒๕๖๑\nนายอุตตม สาวนายน\nรัฐมนตรีว่าการกระทรวงอุตสาหกรรม\n'
       'ข้อมูลมาตรฐานผลิตภัณฑ์อุตสาหกรรม\n1. ขอบข่าย\nมาตรฐานนี้ครอบคลุมผลิตภัณฑ์\n')


def _nodes():
    b, _ = bundle([(rec('th-1', unit='2:th-royal-gazette-secondary', path='acts/2018/th-1.md'), DOC.encode())])
    all_pass(b)
    return list(b.rows('node')), as_text(DOC.encode())


def _text(data, n):
    return '\n'.join(data[g[1]:g[2]].decode() for g in n['segments'])


def test_clauses_split_and_closing_is_signature():
    nodes, data = _nodes()
    provs = [_text(data, n) for n in nodes if n['kind'] == 'provision']
    assert any(p.startswith('ข้อ ๑') for p in provs) and any(p.startswith('ข้อ ๒') for p in provs), provs
    assert not any('ข้อ ๒' in p for p in provs if p.startswith('ข้อ ๑'))
    sig = [_text(data, n) for n in nodes if n['kind'] == 'signature']
    assert any(s.startswith('ประกาศ ณ วันที่') and 'รัฐมนตรี' in s for s in sig), sig
    assert not any('ประกาศ ณ วันที่' in p for p in provs)


def test_page_pair_inside_clause_is_its_furniture_child():
    nodes, data = _nodes()
    c2 = [n for n in nodes if n['kind'] == 'provision' and _text(data, n).startswith('ข้อ ๒')][0]
    assert 'และข้อความหลังหน้า' in _text(data, c2)
    assert 'ราชกิจจานุเบกษา' not in _text(data, c2)
    assert any(n['kind'] == 'furniture' and n['parent_key'] == c2['node_key'] for n in nodes)


def test_text_after_closing_is_an_attachment():
    nodes, data = _nodes()
    att = [n for n in nodes if n['kind'] == 'annex']
    assert any(_text(data, n).startswith('ข้อมูลมาตรฐาน') for n in att), [(n['kind'], _text(data, n)[:20]) for n in nodes]


def test_title_of_notice_without_clauses_is_preamble():
    doc = ('# ประกาศสำนักนายกรัฐมนตรี\n\nหน้า ๓\nเล่ม ๑๒๒ ตอนพิเศษ ๑๔ ง ราชกิจจานุเบกษา ๒๑ กุมภาพันธ์ ๒๕๔๘\n'
           'ประกาศสำนักนายกรัฐมนตรี\nเรื่อง กำหนดให้การเวนคืนอสังหาริมทรัพย์เป็นการเร่งด่วน\n'
           'ด้วยรัฐบาลมีความจำเป็นต้องเวนคืนอสังหาริมทรัพย์\nจึงประกาศให้ทราบโดยทั่วกัน\n'
           'ประกาศ ณ วันที่ ๑๑ กุมภาพันธ์ พ.ศ. ๒๕๔๘\nพันตำรวจโท ทักษิณ ชินวัตร\nนายกรัฐมนตรี\n')
    b, _ = bundle([(rec('th-2', unit='2:th-royal-gazette-secondary', path='acts/2005/th-2.md'), doc.encode())])
    all_pass(b)
    data = as_text(doc.encode())
    nodes = list(b.rows('node'))
    pre = [_text(data, n) for n in nodes if n['kind'] == 'preamble']
    provs = [_text(data, n) for n in nodes if n['kind'] == 'provision']
    assert any(p.startswith('ประกาศสำนักนายกรัฐมนตรี\nเรื่อง') for p in pre), (pre, provs)
    assert provs and all(not p.startswith('ประกาศสำนัก') for p in provs)
    assert any(p.startswith('ด้วยรัฐบาล') for p in provs)


def test_dated_reference_is_body_and_regulation_closing_with_note():
    doc = ('# กฎกระทรวง\n\nหน้า ๑\nเล่ม ๑๒๓ ตอนที่ ๑ ก ราชกิจจานุเบกษา ๖ มกราคม ๒๕๔๙\n'
           'กฎกระทรวง\nว่าด้วยการขนส่ง\nพ.ศ. ๒๕๔๘\n'
           'อาศัยอำนาจตามความในมาตรา ๕ แห่งพระราชบัญญัติการขนส่งทางบก\n'
           'ข้อ ๑ ให้ยกเลิกประกาศคณะกรรมการ ฉบับที่ ๑๔๓๖\n'
           'ประกาศ ณ วันที่ ๒๕ มีนาคม ๒๕๔๗ กำหนด (ปรับปรุง) เส้นทางสำหรับการขนส่ง\n'
           'ข้อ ๒ กฎกระทรวงนี้ให้ใช้บังคับเมื่อพ้นกำหนดหกสิบวัน\n'
           'ให้ไว้ ณ วันที่ ๑ ธันวาคม พ.ศ. ๒๕๔๘\nพลตำรวจโท ชิดชัย วรรณสถิตย์\nรัฐมนตรีว่าการกระทรวงคมนาคม\n'
           'หมายเหตุ : - เหตุผลในการประกาศใช้กฎกระทรวงฉบับนี้ คือ เพื่อปรับปรุงเส้นทาง\n')
    b, _ = bundle([(rec('th-3', unit='2:th-royal-gazette-secondary', path='acts/2006/th-3.md'), doc.encode())])
    all_pass(b)
    data = as_text(doc.encode())
    nodes = list(b.rows('node'))
    c1 = [_text(data, n) for n in nodes if n['kind'] == 'provision' and _text(data, n).startswith('ข้อ ๑')]
    assert c1 and 'ประกาศ ณ วันที่ ๒๕ มีนาคม' in c1[0]
    sig = [_text(data, n) for n in nodes if n['kind'] == 'signature']
    assert any(s.startswith('ให้ไว้ ณ วันที่') for s in sig), sig
    assert any(n['kind'] == 'note' and _text(data, n).startswith('หมายเหตุ') for n in nodes)
