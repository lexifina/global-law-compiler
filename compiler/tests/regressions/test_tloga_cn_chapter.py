"""The article following a chapter retains its printed address."""
import pytest

pytest.importorskip('pyarrow')
from compiler.frontends.landprov import adapter


@pytest.mark.parametrize('mark', [
    '', ' ',
    pytest.param('”', marks=pytest.mark.xfail(reason='FLAG-10368', raises=AssertionError)),
])
def test_chapter_article(mark):
    raw = ('第八章附則\n\n' + mark + '第三十五条本條適用。\n').encode()
    rows = adapter.build_act({'unit': '2:cn-gongbao-split'},
                             {'act_id': 'a', 'corpus_path': 'a'},
                             {'chap-008-zz-heading-1.md': raw})
    nodes = rows['node']
    assert any(n['kind'] == 'heading' and n.get('label_raw') == '第八章' for n in nodes)
    article, = [n for n in nodes if n['kind'] == 'provision']
    assert any('第三十五条'.encode() in raw[a:b] for _, a, b, *_ in article['segments'])
    assert article.get('label_raw') == '第三十五条'
