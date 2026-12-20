"""Text-sourced address tails must not end mid-word or before Bis."""
import pytest
from compiler.frontends.gazette.adapter import register_chunk
from compiler.tests.gazette.test_printed_addresses import labels


@pytest.mark.parametrize(('path', 'old', 'title', 'want'), [
    ('art:77bis', 'Artículo 77', 'Artículo 77 Bis', 'Artículo 77 Bis'),
    ('art:77bis', 'Artículo 77', 'Artículo 77 Bis. Leyes.', 'Artículo 77 Bis.'),
    ('art:77', 'Artículo 77', 'Artículo 77 Bis', 'Artículo 77'),
    ('ann:02', 'PHỤ L', 'PHỤ LỤC 02', 'PHỤ LỤC 02'),
    ('ann:ii', 'PHỤ L', 'PHỤ LỤC II', 'PHỤ LỤC II'),
    ('ann:ii', 'PHỤ L', 'PHỤ LỤC II: TÊN', 'PHỤ LỤC II:'),
])
def test_extend_only_agreeing_addresses(path, old, title, want):
    seed = dict(line_start=1, line_end=1, path=[path], label_raw=old)
    out = register_chunk(seed, [title])
    assert out['label_raw'] == want
    assert out['path'] == [path]


def test_multi_part_labels_roundtrip():
    items = labels('Ley\n\nArtículo 77 Bis\n\nTexto.\n\nArtículo 78\n\nTexto.')
    assert ('provision', 'Artículo 77 Bis') in items
    items = labels('Điều 1. TÊN\n\nPHỤ LỤC 02\n\nABC\n\nPHỤ LỤC II\n\nTÊN')
    assert ('annex', 'PHỤ LỤC II') in items
