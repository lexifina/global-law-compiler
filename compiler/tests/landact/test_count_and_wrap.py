import pytest

from compiler.frontends.landact import adapter, b1
from compiler.tests.landact.test_adapter import bundle, rec


@pytest.mark.parametrize('case', ('Único', 'único'))
def test_sole_article_not_sole_provision(case):
    text = (f'DISPONGO:\n\n## Artículo {case}. Objeto.\n\nSe aprueba.\n\n'
            'Disposición adicional única. Aplicación.\n\nTexto.\n\n'
            'Disposición final. Entrada en vigor\n\nEl presente decreto entrará en vigor.')
    count, _, ev = b1.stated_by_source(text.encode(), adapter, adapter.MS)
    assert count == 3 and ev['disposition_lines'] == [7, 11]


def test_sole_article_cites_disposition():
    text = '## Artículo único. Modificación.\n\nDe conformidad con la\nDisposición final del Decreto, rige.'
    assert b1.stated_by_source(text.encode(), adapter, adapter.MS)[0] == 1


def test_obligation_split_by_page():
    s = ('Article 1\nLes redevables doivent établir une demande par écrit auprès de l’Office\n\n'
         'Burundais des Recettes. Le formulaire est disponible.\n\nArticle 2\nFin.')
    assert adapter.caption_line(s.encode(), 0, s.index('Article 2'), 'Article 1') is None
    t = s.replace('Les redevables doivent établir une demande par écrit auprès de l’Office', 'Office')
    assert adapter.caption_line(t.encode(), 0, t.index('Article 2'), 'Article 1')


@pytest.mark.parametrize('mark', ['JS 1', '| Ke\n\nr', 'rs\n\nvt', 'tr', 'sl'])
def test_scan_debris(mark):
    text = ('# Ordonnance\n\nORDONNE :\n\nArticle 1\n\nLa règle est applicable.\n\n' + mark +
            '\n\nArticle 2\n\nFin.').encode()
    b, _ = bundle([(rec('order', 'l:bi-local'), text)])
    a = text.index(mark.encode())
    assert any(n['kind'] == 'furniture' and any(l <= a < r for _, l, r, _ in n['segments'])
               for n in b.rows('node'))
