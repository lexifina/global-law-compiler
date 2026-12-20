"""Printed chapter and article boundaries in central bank regulations."""
from compiler.tests.landprov._lp_util import build, kind, text


def test_chapters_not_leaders():
    raw = ('Contents\n Chapter 1 .... 1\n Article 1. Basis .... 1\n Chapter 4 .... 2\n Article 3. Conditions wrapped\n over two lines .... 2\n'
           '        Chapter 1\nGeneral\nArticle 1. Basis\nWords.\nArticle 2: Purpose\nWords.\n'
           '        Chapter 4\nAuthorization\nArticle 3. Conditions\nWords.\n'
           '        SCHEDULE\nDetails.\n        Schedule -1\nAppendix.')
    t = build({'body.txt': raw.encode()}, 0, 'body.txt', '2:af-dab-payment-microfinance-secondary-wlr-r2-pk')
    assert [n.get('label_raw') for n in kind(t, 'division')] == ['Chapter 1', 'Chapter 4']
    assert [n.get('label_raw') for n in kind(t, 'provision')] == ['Article 1', 'Article 2', 'Article 3']
    assert [n.get('label_raw') for n in kind(t, 'annex')] == ['SCHEDULE', 'Schedule -1']
    assert text(t, kind(t, 'provision')[1]).endswith('Words.')
    assert len(kind(t, 'note', 'contents_list')) == 1


def test_bidi_folio():
    page = 'متن\n\n\n                    \u202b\u202a91\u202c\u202c\n'
    t = build({'body.txt': page.encode()}, 0, 'body.txt', '2:af-moj-secondary-wlr-r2-pk')
    assert len(kind(t, 'note', 'page_number')) == 1
    assert '91' not in text(t, kind(t, 'provision')[0])
