"""Explicit single-article instruments, including parallel translations."""
from compiler.frontends.un_pdf import adapter


def spans(text):
    data = text.encode()
    pieces = adapter.plan(data, [[1, 0, len(data)]])
    assert b''.join(data[a:b] for _, a, b, _, _ in pieces) == data
    return [(data[a:b], info[0], run) for kind, a, b, info, run in pieces if kind == 'provision']


def test_parallel_singletons():
    first = 'SOLE ARTICLE\nThe parties shall apply the terms of this instrument.\n'
    second = 'ARTICLE UNIQUE\nLes parties sont tenues de respecter les termes du texte.\n'
    assert spans('  '+first+second+'ANNEX\nOther text\n') == [
        (first.encode(), 'SOLE ARTICLE', 1), (second.encode(), 'ARTICLE UNIQUE', 2)]


def test_numbered_body_on_same_line():
    for label in ['Sole article', 'Article unique']:
        text = label + '. 1. The parties shall apply the terms of this instrument.\n'
        assert spans(text) == [(text.encode(), label, 1)]


def test_no_singleton_inferences():
    for title in ('Article 1', 'Sole article of the convention', 'Article unique de cet accord',
                  'See Sole article', 'Sole article .... 4', 'List of articles\nSole article',
                  'Table of contents\nArticle unique', 'Sole article. 1.  42'):
        assert not spans(title + '\nThe parties shall apply the terms of this instrument.\n')
    assert not spans('Sole article\n')


def test_singleton_does_not_complete_an_unrelated_numbered_run():
    data = b'Article 1\nEarlier instrument.\nSole article\nThe new instrument applies.\nArticle 2\nOther text.'
    parts = adapter.plan(data, [[1, 0, len(data)]])
    assert parts[0][0] == 'unparsed'
    assert [p[3][0] for p in parts if p[0] == 'provision'] == ['Sole article']


def test_restart_after_article_list():
    text = 'Article unique\nLes parties sont tenues de respecter les termes du texte.\n'
    for title in ('Liste des articles', 'Table des matières'):
        assert spans(title+'\nArticle unique\n'+text) == [(text.encode(), 'Article unique', 1)]
    assert not spans('Sole article\n  45\n')
