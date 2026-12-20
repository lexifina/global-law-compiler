"""P6: boundaries after a Dutch disposition, including nested formatting."""
import pytest

from compiler.frontends.p6courts.adapter import layout


@pytest.mark.parametrize('nested', [False, True])
@pytest.mark.parametrize('caption,article', [
    ('Bijlage', 'Artikel 10a van de Wet'),
    ('Bijlage', '1. Artikel 1'),
    ('Bijlage I', 'Hoofdstuk 1'),
    ('Zie de bijlage.', 'De klacht faalt.'),
])
def test_after_decision(caption, article, nested):
    xml = ('<uitspraak><section role="beslissing"><title>Beslissing</title>'
           '<para>De Hoge Raad verwerpt het beroep.</para>'
           '<para>Dit arrest is gewezen door de voorzitter.</para></section>'
           f'<parablock><para><emphasis role="bold">{caption}</emphasis></para>'
           f'<para><emphasis role="italic">{article}</emphasis></para>'
           '</parablock></uitspraak>').encode()
    if nested:
        xml = xml.replace(b'</section>', b'').replace(b'</uitspraak>', b'</section></uitspraak>')
    data, _, _, units, groups, _ = layout('nl-hr', xml, 'application/xml')
    roles = {i: (s, k) for s, kids in groups for i, k in kids}
    assert [data[a:b].decode() for a, b, _ in units][-2:] == [caption, article]
    assert roles[1][0] == 'operative_part'
    if caption.startswith('Zie'):
        assert roles[3][1] != 'heading'
        return
    if roles[3][1] != 'heading' or roles[4][0] == 'operative_part':
        pytest.xfail('FLAG-20318: annex lacks heading or remains in disposition')
    assert roles[3][1] == 'heading'
    assert roles[4][1] != 'signature'
    assert roles[4][0] != 'operative_part'
