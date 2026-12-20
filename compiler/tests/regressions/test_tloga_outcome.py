"""A vote result is not replacement text, even in an amendment wrapper."""
import pytest


@pytest.mark.parametrize('text', ['Respinto', 'Rejected', 'Rejeté', 'Rechazado'])
@pytest.mark.parametrize('tag', [
    pytest.param('outcome', marks=pytest.mark.xfail(
        raises=AssertionError, reason='FLAG-10311: status inherits quotation')),
    'quotedStructure',
])
def test_outcome_ownership(tag, text):
    adapter = pytest.importorskip('compiler.frontends.publisher.adapter')
    profiles = pytest.importorskip('compiler.frontends.publisher.profiles')
    payload = (f'<p><outcome id="esito">{text}</outcome></p>' if tag == 'outcome'
               else f'<quotedStructure><p>{text}</p></quotedStructure>')
    xml = ('<akomaNtoso xmlns="http://docs.oasis-open.org/legaldocml/ns/akn/3.0">'
           '<amendment><amendmentBody><amendmentContent>' + payload +
           '</amendmentContent></amendmentBody></amendment></akomaNtoso>')
    _, root, _, _, _ = adapter.parse(profiles.AKN, xml.encode())

    def kinds(node):
        yield node.kind
        for child in node.children:
            yield from kinds(child)

    actual = list(kinds(root))
    assert 'unparsed' not in actual
    assert ('quote' in actual) == (tag == 'quotedStructure'), actual
