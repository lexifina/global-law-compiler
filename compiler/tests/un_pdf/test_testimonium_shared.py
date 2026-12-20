"""A closing ends a treaty text; a phrase within an article is not a closing."""
import pytest
from compiler.frontends.un_pdf import adapter


@pytest.mark.parametrize('opening', [
    'Fait le 14 décembre 2002.', 'Dada en Madrid el día 14 de diciembre de 2002.',
    'Given under my hand and seal.', 'Donné à Genève, le 14 décembre 2002.',
    'IN    WITNESS WHEREOF the parties have signed.', 'DONE AT Geneva, 14 December 2002.',
])
def test_execution_after_final_article(opening):
    prefix = (b'Article 1. The two States undertake to apply the terms of this convention.\n'
              b'Article 2. The provisions shall apply to all the territories of the States.\n')
    data = prefix + ('    ' + opening + '\n').encode()
    parts = adapter.plan(data, [[1, 0, len(data)]])
    assert parts[-1][:4] == ['unparsed', len(prefix), len(data), 'closing']
    assert [p[3][1] for p in parts if p[0] == 'provision'] == [1, 2]


@pytest.mark.parametrize('line', ['Fait le nécessaire pour appliquer les règles.',
                                  'Dado en las circunstancias indicadas,', 'A N N E X E',
                                  'See the instrument Given under my hand.'])
def test_not_execution(line):
    assert not adapter.CLOSING.match(line)
