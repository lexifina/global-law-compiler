from compiler.frontends.landprov.labels import line_label


def test_attached_article_suffix():
    for x in 'abcdefO':
        assert line_label('## Article 29' + x + ' Title') == ('art:29-' + x.lower(), 'Article 29' + x)
    assert line_label('Article 19a') == ('art:19-a', 'Article 19a')
    assert line_label('Article 27b.') == ('art:27-b', 'Article 27b')
    assert line_label('Article 19 bis') == ('art:19-bis', 'Article 19 bis')
    assert line_label('Article 19 Scope') == ('art:19', 'Article 19')
    assert line_label('Artículo 19o') == ('art:19', 'Artículo 19o')
    assert line_label('Article 29ca') == ('art:29-ca', 'Article 29ca')
