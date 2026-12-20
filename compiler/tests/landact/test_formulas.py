"""Keep enacting words apart from both recitals and the operative body."""
import pytest
from compiler.tests.landact.test_adapter import bundle, rec, all_pass


def nodes(text):
    raw = text.encode()
    b, _ = bundle([(rec('demo'), raw)])
    all_pass(b)
    return [(n['kind'], b''.join(raw[a:e] for _, a, e, _ in n['segments']).decode())
            for n in b.rows('node') if n['kind'] not in ('instrument', 'division')]


BODY = '\n\n## Article 1\n\nThe order applies.\n\n## Article 2\n\nThis order expires.'


@pytest.mark.parametrize('words', [
    'DECRETA:', 'D E C R E T A :', 'RESUELVE:', 'RESOLVE:', 'Arrête :',
    'Faço saber que o Legislativo decreta e eu sanciono a seguinte Lei:',
    'O PRESIDENTE DA REPÚBLICA, no uso de suas atribuições,\n\nDecreta:',
    'BE IT ENACTED by the Parliament\nassembled as follows:—',
    'NOW, THEREFORE the Council of the City\n    ENACTS AS FOLLOWS:',
])
def test_detached_formula(words):
    result = nodes('# Order\n\nConsidering the matter.\n\n' + words + BODY)
    assert ('enacting_words', words) in result
    assert ('preamble', 'Considering the matter.') in result
    assert sum(k == 'provision' for k, _ in result) == 2


def test_no_label_body_after_formula():
    result = nodes('# Order\n\nThe Council\n\nDECRETA:\n\nThe order applies.')
    assert result[-3:] == [('preamble', 'The Council'), ('enacting_words', 'DECRETA:'),
                           ('provision', 'The order applies.')]


@pytest.mark.parametrize('line', ['RESUELVE: cada cuestión se resuelve por escrito.',
                                  'NOW THEREFORE this is the title.', '«DECRETA:»'])
def test_not_a_formula(line):
    assert not any(k == 'enacting_words' for k, _ in nodes('# Order\n\nTitle\n' + line + BODY))


def test_enacting_words_before_first_division():
    result = nodes('# Edition\n\nConsiderando o pedido.\n\nDECRETA:\n\n'
                   'CAPÍTULO I\n\nDAS DISPOSIÇÕES GERAIS' + BODY)
    assert ('enacting_words', 'DECRETA:') in result
    assert ('heading', 'CAPÍTULO I\n\nDAS DISPOSIÇÕES GERAIS') in result
