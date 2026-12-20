"""A printed list of articles must not mint a second set of provisions."""
from compiler.frontends.un_pdf import adapter


def test_index_and_text():
    for title, word in [('List of Articles', 'Article'), ('Liste des articles', 'Article'),
                        ('Lista de articulos', 'Articulo')]:
        index = (title+'\n'+''.join(f'{word} {i}: Title {i}\n' for i in range(1, 6))).encode()
        body = ''.join(f'{word} {i}\nThe parties shall apply the provisions of this agreement.\n'
                       for i in range(1, 6)).encode()
        data = index + body
        spans = [(s, e) for k, s, e, _, _ in adapter.plan(data, [[1, 0, len(index)],
                 [2, len(index), len(data)]]) if k == 'provision']
        assert len(spans) == 5 and min(spans)[0] == len(index), spans


def test_multilingual_index_boundaries():
    for title, first, word in [('List of Articles', 'I', 'Article'),
                               ('Liste des articles', 'premier', 'Article'),
                               ('LISTA DE ARTÍCULOS', '1', 'Artículo')]:
        previous = b'Article 1\nText\nArticle 2\nText\n'
        index = f'{title}\n{word} {first}: Alpha\n{word} 2: Beta\n'.encode()
        text = f'{word} {first}\nText\n{word} 2\nText\n'.encode()
        data = previous + index + text
        plan = adapter.plan(data, [[1, 0, len(data)]])
        assert b''.join(data[a:b] for _, a, b, _, _ in plan) == data
        assert b''.join(data[a:b] for k, a, b, _, _ in plan if k == 'note') == index
        assert [i[1] for k, _, _, i, _ in plan if k == 'provision'] == [1, 2, 1, 2]
        assert not any(k == 'provision' for k, *_ in adapter.plan(index, [[1, 0, len(index)]]))


def test_not_an_index():
    data = b'The List of Articles is attached.\nArticle 1: Alpha\nArticle 2: Beta\n'
    assert sum(k == 'provision' for k, *_ in adapter.plan(data, [[1, 0, len(data)]])) == 2
