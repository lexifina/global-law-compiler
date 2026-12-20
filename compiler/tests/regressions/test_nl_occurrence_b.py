"""Printed title positions should survive a verbatim quotation elsewhere."""
import pytest

from compiler.frontends.courts import adapter, ident


@pytest.mark.parametrize('court', ['nl-crvb', 'nl-rvs'])
@pytest.mark.parametrize('title', ['Bijlage II', 'Inleiding', 'Het oordeel van de Raad'])
@pytest.mark.parametrize('prefix', ['', 'Citaat: '])
def test_printed_title_offset(court, title, prefix):
    raw = ('<doc><uitspraak><section><title>OVERWEGINGEN</title>'
           f'<para>{prefix}{title}</para><para>1. De Raad overweegt.</para>'
           f'<section><title>{title}</title><para>2. Het beroep is ongegrond.</para>'
           '</section></section></uitspraak></doc>').encode()
    out = {}
    adapter.emit(out, court, dict(decision_id='doc', source='snapshot commit ' + 'b' * 40),
                 'doc.xml', raw, ident.Minter(), 'test')
    data = adapter.strip_markup(raw).encode()
    parts = sorted((a, n['kind']) for n in out['node'] for _, a, b, *_ in n['segments']
                   if data[a:b].decode() in [prefix + title, title])
    assert [a for a, _ in parts] == [data.index((prefix + title).encode()), data.rindex(title.encode())]
    kinds = [k for _, k in parts]
    assert kinds == ['paragraph', 'heading']
