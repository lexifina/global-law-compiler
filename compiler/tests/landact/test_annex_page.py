from compiler.tests.landact.test_adapter import bundle, rec


def test_repeated_page_header_not_new_annex():
    text = ('# Resolution\n\nArticle 1\n\nScope.\n\nArticle 2\n\nEnd.\n\nANNEX 5\n\nPart one.\n\n    ANNEX 5\n    Page 2\n\nPart two.\n\n'
            'ANNEX 6\nPage 3\n\nPart three.\n\nANNEX 6\n\nSeparate text.\n')
    b, _ = bundle([(rec('resolution'), text.encode())])
    assert [n.get('label_raw') for n in b.rows('node') if n['kind'] == 'annex'] == [
        'ANNEX 5', 'ANNEX 6', 'ANNEX 6']
