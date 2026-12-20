"""Printed Justel addresses must be read at the head, not guessed from link targets."""
import pytest
from compiler.frontends.multilang.labels import anchor_label


@pytest.mark.parametrize('ident,word,num,key', [
    ('1er', 'Article', '1er', '1'), ('2.Objet', 'Art.', ' 2.', '2'),
    ('%205/1.', 'Art.', '5/1', '5%2F1'), ('N', 'Art.', 'N', 'n'),
    ('1', 'Artikel', '1', '1'),
])
def test_printed_designation(ident, word, num, key):
    line = f'<a name="Art.{ident}">{word}</a> <a href="#Art.7">{num}</a>. Suite'
    row = anchor_label(line)
    assert row['key'] == key
    assert row['label_raw'] == f'{word} {num}'.rstrip('.')


def test_variant_and_non_heading():
    assert anchor_label('<a name="Art.35%20DROIT%20FUTUR"></a>Art. 35.')['key'] == '35/alt:droit-futur'
    assert anchor_label('<a name="Art.2"></a>Voir Art. 7.')['key'] == '2'
