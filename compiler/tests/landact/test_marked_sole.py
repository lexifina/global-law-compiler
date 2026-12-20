"""A marked singular article is separate from both the formula and the final clause."""
import pytest
from .test_ordinals import read
from compiler.frontends.landact.formulas import sole


def test_marked_galician_sole_and_final_clause():
    rows = read('s:es-galicia-regulations',
                'Preámbulo.\n\nRESOLVE:\n\n## Artigo único. Modificación da norma\n\nTexto.\n\n'
                'Disposición derradeira única. Vixencia\n\nEntra en vigor.\n\n'
                'Santiago de Compostela, 8 de abril de 2019\nSecretaría')
    assert ('enacting_words', None, 'RESOLVE:') in rows
    assert [(label, text) for k, label, text in rows if k == 'provision'] == [
        ('Artigo único', '## Artigo único. Modificación da norma\n\nTexto.'),
        ('Disposición derradeira única', 'Disposición derradeira única. Vixencia\n\nEntra en vigor.')]
    assert any(k == 'furniture' and t.startswith('Santiago de Compostela') for k, _, t in rows)


@pytest.mark.parametrize('lines', [
    ['Transcrición:', '## Artigo único. Cambios.'],
    ['RESOLVE:', '## Artigo único da lei.'],
    ['RESOLVE:', '## «Artigo único. Cambios.»'],
    ['RESOLVE:', '## Artigo único. Texto.', 'DECRETA:', '## Artigo único. Texto.'],
])
def test_no_marked_singular_for_citation_or_duplicate(lines):
    assert sole(lines, 0) is None
