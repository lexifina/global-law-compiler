"""A damaged intervening heading must not divert the rest of a numbered run."""
from test_page_matter import tree, page, BODY
from test_stream_starts import provisions
from compiler.frontends.un_pdf import adapter as M
import pytest


def article(x):
    return f'    Article {x}. Scope\n{BODY}'


@pytest.mark.parametrize('missing', [('10', 'I'), ('10', '1'), ('10', '1)'), ('10', 'I I'),
                                    ('/0', '//'), ('/0', '1/'), ('/0', 'I'), ('/0', '/1'),
                                    ('10', 'li'), ('/0', '11')])
def test_intervening_strokes(missing):
    nums = [*map(str, range(1, 10)), *missing, '12', '13']
    leaves = tree(page(*map(article, nums[:10])), page(*map(article, nums[10:])))
    assert provisions(leaves) == [('Article '+x, n) for n, x in enumerate(nums, 1)]
    assert [n['label_raw'] for n, _ in leaves if n['ext'].get('number_repaired')] == [
        'Article '+x for n, x in enumerate(nums, 1) if x != str(n)]


@pytest.mark.parametrize('second', ['51', '31'])
def test_tens_with_later_anchor(second):
    nums = [*map(str, range(1, 30)), '50', second, '32']
    leaves = tree(page(*map(article, nums[:30]), 'CHAPTER V', *map(article, nums[30:])))
    assert provisions(leaves) == [('Article '+x, n) for n, x in enumerate(nums, 1)]


@pytest.mark.parametrize('mid', ['Article I\nArticle II', 'Article 1\nArticle 2',
                                 'Article 1. Scope\nANNEX I', 'Article 1 of the Protocol',
                                 'Article I\nArticle 1', 'Article I\nARTIKEL 12',
                                 'Article 1\nArticle 12 of the Convention'])
def test_not_witnessed(mid):
    text = '\n'.join([*map(article, range(1, 11)), mid, BODY, 'Article 12. Scope', BODY])
    hs = M.headings(text.encode(), lambda _: False, detail=True)
    assert all(not h[4]['repaired'] for h in hs)


def test_no_lookahead_through_missing_page_or_parallel_stream():
    text = '\n'.join([*map(article, range(1, 11)), 'Article I', BODY, 'Article 12', BODY]).encode()
    end = text.index(b'Article 12')
    rows = [M.headings(text, lambda a: a == end, detail=True),
            M.headings(text, lambda _: False, stream=lambda a: a < end, detail=True)]
    assert all(not h[4]['repaired'] for hs in rows for h in hs)


@pytest.mark.parametrize('first,rep', [('Article 1er', False), ('Article Ier', False), ('Article ler', True),
                                       ('Article jer', True), ('Article I er', True), ('Article prenier', True),
                                       ('A r t i c l e premier', True), ('Article prem ier', True),
                                       ('ARTICLE ler', True), ('Article i', True)])
@pytest.mark.parametrize('second', ['Article 2', 'Art. 2'])
def test_display_first(first, rep, second):
    leaves = tree(page('  '+first+'. Scope', BODY, '  '+second+'. Term', BODY, '  Article 3', BODY))
    assert provisions(leaves) == [(first, 1), (second, 2), ('Article 3', 3)]
    assert [n['label_raw'] for n, _ in leaves if n['ext'].get('number_repaired')] == ([first] if rep else [])
    assert not M.textless(first.encode())
    assert M.heading_like(first)


@pytest.mark.parametrize('first', ['Article ler du présent traité', 'Article 1er, paragraphe 2',
                                   'Article 1er. voir le texte', 'Article Ier bis', 'Article /',
                                   'Article ler\nArticle 3', 'Article I er\nANNEX I',
                                   'CONTENTS\nArticle ler. Scope', 'Article ler\nArticle ler of the Act'])
def test_not_first(first):
    text = '\n'.join([first, BODY, 'Article 2', BODY, 'Article 3', BODY])
    assert not M.headings(text.encode(), lambda _: False)


def test_other_stream_does_not_confirm():
    text = '\n'.join(['Article ler', BODY, 'Article 2', BODY, 'Article 3', BODY]).encode()
    assert not M.headings(text, lambda _: False, stream=lambda s: s < text.index(b'Article 2'))
