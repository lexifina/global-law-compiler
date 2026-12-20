"""Separately published annexes may begin with metadata and parallel titles."""
from compiler.tests.fmx.test_adapter import _build
from compiler.frontends.fmx import labels


def annex(title):
    xml = ('<ANNEX><BIB.INSTANCE><P>Metadata</P></BIB.INSTANCE><TITLE><TI><P>' + title +
           '</P></TI></TITLE><CONTENTS><P>Text</P></CONTENTS></ANNEX>')
    b, _ = _build(xml.encode())
    a, = (n for n in b.rows('node') if n['kind'] == 'annex')
    return a, b.blobs.get


def test_first_not_second_designation():
    for title in ('ANNEX II\nПРИЛОЖЕНИЕ II — ANEXO II', 'ANNEX II — BILAG II'):
        a, get = annex(title)
        assert a['label_source'] == 'text' and a.get('label_raw') == 'ANNEX II'
        h, start, end, _ = a['segments'][0]
        assert b'ANNEX II' in get(h)[start:end]


def test_annex_in_prose():
    for s in ('ANEXO — BILAG — ANNEX', 'ANNEXE IX du règlement', '‘ANNEX I’ means',
              'ПРИЛОЖЕНИЕ', '‘ANNEX IX to the Regulation', 'ANEXO IIB'):
        assert labels.heading_label(s) is None, s
        assert not labels.free_heading(s)


def test_direct_annex_title():
    for title, label in [('‘ANNEX\u00a0IV', 'ANNEX\u00a0IV'),
                         ('‘ANNEX\u00a0XIX\nList of vessels', 'ANNEX\u00a0XIX'),
                         ('ПРИЛОЖЕНИЕ I - ANEXO I - ANNEX I', 'ПРИЛОЖЕНИЕ I'),
                         ('ANEXO II — BILAG II — ANNEX II', 'ANEXO II'),
                         ('ANNEXE X', 'ANNEXE X')]:
        a, get = annex(title)
        assert a['label_source'] == 'text' and a.get('label_raw') == label
        h, start, end, _ = a['segments'][0]
        assert label.encode() in get(h)[start:end]
