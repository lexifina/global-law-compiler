"""Royal Gazette page tokens are independent of adjacent normative headings."""
import hashlib
import pytest

HEADER = 'หน้า ๗๑\nเล่ม ๑๓๘ ตอนที่ ๗๓ ก ราชกิจจานุเบกษา ๘ พฤศจิกายน ๒๕๖๔\n'
LEFT = 'มาตรา ๑๕๗ ' + 'ข้อความ ' * 10 + '\n'
RIGHT = 'ลักษณะ ๖\nบทกำหนดโทษ\nมาตรา ๑๕๘ ข้อความ\n'


@pytest.mark.parametrize('before',[True,False])
@pytest.mark.parametrize('token', ['หน้า','ลักษณะ'])
@pytest.mark.xfail(reason='FLAG-10366', raises=AssertionError)
def test_preceding_article(token, before):
    a = pytest.importorskip('compiler.tests.gazette.test_adapter')
    title, article = RIGHT.split("มาตรา")
    body = title + HEADER + "มาตรา" + article if before else HEADER + RIGHT
    data = ('# พระราชบัญญัติ\n\n' + LEFT + body).encode()
    b, _ = a.bundle([(a.rec('sample','2:th-royal-gazette-acts'), data)])
    a.all_pass(b)
    raw = a.adapter.as_text(data)
    texts = [''.join(raw[s:e].decode() for _,s,e,*_ in n['segments'])
             for n in b.rows('node') if n['kind']=='provision']
    prior = [x for x in texts if 'มาตรา ๑๕๗' in x]
    assert len(prior)==1 and any('มาตรา ๑๕๘' in x for x in texts)
    assert token not in prior[0]


@pytest.mark.parametrize('page', [HEADER,
    '71\n', 'Seite 71\n',
    'stranica 71\n', 'ตาม “หน้า ๗๑ เล่ม ๑๓๘ ราชกิจจานุเบกษา” นั้น\n', None])
def test_detector(page):
    a = pytest.importorskip('compiler.tests.shared.absorb')
    bits = [LEFT, page or HEADER, 'ข้อความ ' * 10]
    raw = ''.join(bits).encode()
    h = hashlib.sha256(raw).hexdigest()
    rows = [dict(node_key='root', kind='instrument', segments=[])]
    start = 0
    for i, x in enumerate(bits if page is None else [''.join(bits)]):
        end = start + len(x.encode())
        rows.append(dict(node_key=str(i), parent_key='root', kind='furniture' if i==1 else 'provision',
                         segments=[[h,start,end]]))
        start = end
    assert any(x.conf=='high' for x in a.scan_tree(rows,{h:raw}.get)) == (page == HEADER)
