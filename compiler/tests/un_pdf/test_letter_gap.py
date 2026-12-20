from compiler.frontends.un_pdf.adapter import headings


def test_internal_space_needs_both_neighbours():
    for word in ('Artikel', 'Article', 'Articolo', 'Artículo', 'Artigo'):
        label = 'A ' + word[1:] + ' 2'

        def read(middle, end):
            data = f'{word} 1\nText.\n  {middle}\nText.\n{word} {end}\nText.'.encode()
            return [h[1] for h in headings(data, lambda _: False)]

        assert label in read(label, 3)
        assert label not in read(label, 4)
        assert label not in read(label + ' applies.', 3)
        assert label not in read(label + '\n' + label, 3)


def _read(text):
    return [(h[1], h[2]) for h in headings(text.encode(), lambda _: False)]


def test_two_consecutive_gaps_both_taken():
    for word in ('Artikel', 'Article', 'Articulo'):
        g = 'A ' + word[1:]
        got = _read(f'{word} 1\nText.\n{g} 2\nText.\n{g} 3\nText.\n{word} 4\nText.')
        assert (g + ' 2', 2) in got and (g + ' 3', 3) in got and (word + ' 4', 4) in got


def test_consecutive_gaps_need_the_unique_numbers():
    g = 'A rticle'
    # 2 then 2 again: ambiguous, neither taken
    got = _read(f'Article 1\nText.\n{g} 2\nText.\n{g} 2\nText.\nArticle 3\nText.')
    assert (g + ' 2', 2) not in got
    # 2 and 4 with 3 missing between: not a run of the missing numbers
    got = _read(f'Article 1\nText.\n{g} 2\nText.\n{g} 4\nText.\nArticle 4\nText.')
    assert (g + ' 2', 2) not in got and (g + ' 4', 4) not in got
    # two gap lines for one missing number: not taken
    got = _read(f'Article 1\nText.\n{g} 2\nText.\n{g} 3\nText.\nArticle 3\nText.')
    assert (g + ' 2', 2) not in got and (g + ' 3', 3) not in got


def test_roman_gap():
    got = _read('Article I\nText.\nArticle X\nText.\nA rticle XI\nText.\nArticle XII\nText.')
    assert ('A rticle XI', 11) in got
    got = _read('Artikel I\nText.\nArtikel II\nText.\nA rtikel III\nText.\nA rtikel IV\nText.\nArtikel V\nText.')
    assert ('A rtikel III', 3) in got and ('A rtikel IV', 4) in got
    got = _read('Article I\nText.\nArticle X\nText.\nA rticle XII\nText.\nArticle XII\nText.')
    assert ('A rticle XII', 12) not in got


def test_titled_gap():
    got = _read('Article 1\nText.\nArticle 2\nText.\nA rticle 3. Une Commission est créée\nText.\nArticle 4\nText.')
    assert ('A rticle 3', 3) in got
    got = _read('Article 1\nText.\nArticle 2\nText.\nA rticle 3 applies here.\nText.\nArticle 4\nText.')
    assert ('A rticle 3', 3) not in got
    got = _read('Article 1\nText.\nArticle 2\nText.\nA rticle 3. une suite\nText.\nArticle 4\nText.')
    assert ('A rticle 3', 3) not in got


def test_gap_line_with_inherited_stream_goes_to_the_one_fitting_stream():
    en = 'The parties shall be bound by this and the other of the provisions with which they agree.'
    es = 'Los Estados y las partes del convenio por lo dicho en esta parte y el anexo de los mismos.'
    text = (f'Article 1\n{en}\nArticle 2\n{en}\nArticle 3\n{en}\nArticulo 1\n{es}\nArticulo 2\n{es}\n'
            f'A rticulo 3\nx\nArticulo 4\n{es}\n')
    A = text.encode()

    def stream(s):
        return 'es' if s >= text.index('Articulo 1') else 'en'

    def sure(s):
        return not A[s:].startswith(b'A rticulo 3')
    got = [(h[1], h[2]) for h in headings(A, lambda _: False, stream, sure=sure)]
    assert ('A rticulo 3', 3) in got
