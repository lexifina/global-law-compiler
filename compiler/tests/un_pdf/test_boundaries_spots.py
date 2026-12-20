"""Article boundaries at the closing clause, suffixed headings and misread numerals (B1.7 spots)."""
from compiler.frontends.un_pdf import adapter


def plan(text):
    data = text.encode()
    pieces = adapter.plan(data, [[1, 0, len(data)]])
    assert b''.join(data[a:b] for _, a, b, _, _ in pieces) == data
    return data, pieces


def provisions(text):
    data, pieces = plan(text)
    return [(info[0], info[1], data[a:b]) for kind, a, b, info, _ in pieces if kind == 'provision']


BODY = ('Article 1\nThe parties shall apply the terms of this instrument.\n'
        'Article 2\nThe parties shall notify the depositary of the measures taken.\n')


def test_testimonium_ends_last_article():
    for closing in ('IN FAITH WHEREOF the undersigned have signed this Convention.\n',
                    'IN WITNESS WHEREOF the undersigned, being duly authorized, have signed.\n',
                    'EN FOI DE QUOI les soussignés ont signé la présente Convention.\n',
                    '     FAIT en double exemplaire à Paris, le 3 mai 1950.\n',
                    'DONE at Geneva, this first day of June 1951.\n',
                    'EN FE DE LO CUAL los infrascritos firman el presente Convenio.\n'):
        text = BODY + closing + 'For the United Kingdom:\nSIGNATURE\n'
        data, pieces = plan(text)
        last = [p for p in pieces if p[0] == 'provision'][-1]
        assert data[last[1]:last[2]].endswith(b'measures taken.\n')
        tail = [p for p in pieces if p[1] >= last[2]]
        assert tail and all(p[0] == 'unparsed' and p[3] == 'closing' for p in tail)


def test_signature_pages_do_not_continue_the_article():
    p1 = BODY + 'IN FAITH WHEREOF the undersigned have signed.\n'
    p2 = 'For the Kingdom of Denmark:\nthe undersigned and the representatives of the parties shall sign\n'
    data = (p1 + p2).encode()
    pm = [[1, 0, len(p1.encode())], [2, len(p1.encode()), len(data)]]
    pieces = adapter.plan(data, pm)
    assert b''.join(data[a:b] for _, a, b, _, _ in pieces) == data
    prov = [p for p in pieces if p[0] == 'provision']
    assert max(p[2] for p in prov) <= data.index(b'IN FAITH')


def test_closing_words_inside_a_sentence_are_not_a_cut():
    text = ('Article 1\nThe parties agree that, done at the request of either, the review\n'
            'shall be held. In witness whereof is not at a line start here.\nArticle 2\nEnd text here.\n')
    labels = [x[0] for x in provisions(text)]
    assert labels == ['Article 1', 'Article 2']
    assert b'review' in provisions(text)[0][2]


def test_suffixed_headings_are_own_provisions():
    text = ('Article 1\nOpening text of the parties.\nArticle 9\nText nine of the parties.\nArticle 10\nText ten of the parties.\n'
            'Article 10bis\nText ten bis of the parties.\nArticle 10 ter\nText ten ter.\n'
            'Article 11\nText eleven of the parties.\n')
    got = [(lab, n) for lab, n, _ in provisions(text)]
    assert got == [('Article 1', 1), ('Article 9', 9), ('Article 10', 10), ('Article 10bis', 10),
                   ('Article 10 ter', 10), ('Article 11', 11)]


def test_misread_suffixed_heading():
    text = ('Article 1\nOpening text of the parties.\nArticle 9\nText nine of the parties.\nArticle 10\nText ten of the parties.\n'
            'Article lObis\nText ten bis of the parties.\nArticle lOter\nText ten ter.\n'
            'Article 11\nText eleven of the parties.\n')
    got = [(lab, n) for lab, n, _ in provisions(text)]
    assert ('Article lObis', 10) in got and ('Article lOter', 10) in got
    assert got[-1] == ('Article 11', 11)


def test_bracket_misread_for_one():
    # unts-i-39917: "Article 3]." printed for article 31, between 30 and 32
    text = ''.join('Article %d\nText of the parties.\n' % i for i in range(1, 31)) + (
        'Article 3].\nText thirty one of the parties.\nArticle 32\nText thirty two.\n')
    got = provisions(text)
    assert [(lab, n) for lab, n, _ in got][-3:] == [('Article 30', 30), ('Article 3]', 31), ('Article 32', 32)]
    assert b'thirty one' not in got[-4][2]
    # taken only as the expected next number
    text = ('Article 1\nText of the parties.\nArticle 2\nText of the parties.\n'
            'Article 1].\nText eleven of the parties.\nArticle 3\nText three.\n')
    assert [(lab, n) for lab, n, _ in provisions(text)] == [('Article 1', 1), ('Article 2', 2), ('Article 3', 3)]


def test_unreadable_numeral_fills_one_gap():
    text = ('Article 1\nText of the parties.\nArticle 2\nText of the parties.\n'
            'Article 12\nText of the parties.\nArticle 13\nText thirteen of the parties.\n'
            'Article lU •\nText fourteen of the parties.\nArticle 15\nText fifteen.\n')
    got = provisions(text)
    assert [(lab, n) for lab, n, _ in got] == [('Article 1', 1), ('Article 2', 2), ('Article 12', 12),
                                              ('Article 13', 13), ('Article lU', 14), ('Article 15', 15)]
    assert not got[3][2].count(b'fourteen')


def test_unreadable_numeral_without_gap_is_not_taken():
    text = ('Article 1\nText of the parties.\nArticle 2\nText of the parties.\n'
            'Article 12\nText of the parties.\nArticle 13\nText thirteen of the parties.\n'
            'Article lU •\nText of the parties.\nArticle 14\nText fourteen.\n')
    assert [(lab, n) for lab, n, _ in provisions(text)] == [
        ('Article 1', 1), ('Article 2', 2), ('Article 12', 12), ('Article 13', 13), ('Article 14', 14)]


def test_suffix_alone_never_starts_a_run():
    assert not provisions('Article 1bis\nText of the parties.\nArticle 2bis\nOther text.\n')
