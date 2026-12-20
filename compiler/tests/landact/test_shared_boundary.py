"""Integrate shared end-of-stream evidence before the resolver reads the text."""
import pytest
from compiler.tests.landact.test_display import parts


@pytest.mark.parametrize('closing,kind', [
    ('Bijlage 2: Aanmeldformulier\n\nVraag 1. Gegevens', 'annex'),
    ('Bijlage A\n\nTarieven', 'annex'),
])
def test_terminal_marker(closing, kind):
    p = parts('# Law\n\n## Article 1\n\nIl est publié.\n\n' + closing + '\n')
    assert (kind, closing) in p
    assert all(closing not in text for k, text in p if k == 'provision')


@pytest.mark.parametrize('tail,more', [
    ('GIVEN under the Official Seal of the Minister.', '\n\n## Article 2\n\nIt applies.'),
    ('Bijlage A van toepassing.', ''),
    ('Lampiran I : Ringkasan Perubahan APBD.\nLampiran II : Ringkasan Perubahan APBD menurut Urusan\nPemerintahan Daerah.', ''),
    ('“Uitvoering.\n\nBijlage A\n\nTarieven”', ''),
])
def test_shared_negative(tail, more):
    p = parts('# Law\n\n## Article 1\n\nIl est publié.\n\n' + tail + more + '\n')
    assert any(tail in text for k, text in p if k == 'provision')


def test_prior_attachments_still_separate():
    p = parts('# Law\n\n## Article 1\n\nIl est publié.\n\nANEXO V – Demonstrativo da despesa.\n\n'
              'ANEXO VI – Demonstrativo do Planejamento de Despesas\nPúblicas.\n')
    assert sum(k == 'annex' for k, _ in p) == 2
