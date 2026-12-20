"""Croatian replacement directions belong to the enacting article."""
import pytest


@pytest.mark.parametrize('line', [
    'Prilog I. zamjenjuje se novim Prilogom I.',
    'Prilog II. i Prilog III. zamjenjuju se novim prilozima.',
])
@pytest.mark.xfail(reason='FLAG-10309', raises=AssertionError, strict=False)
def test_replacement_owner(line):
    pytest.importorskip('lawlint.adapters.core')
    adapter = pytest.importorskip('compiler.frontends.repo_prov.adapter')
    src = ['Članak 1.', 'Tekst.', 'Članak 2.', '', line, '', 'Članak 3.', 'Kraj.']
    _, _, _, _, chunks, _ = adapter.layout('\n'.join(src))
    owners = [adapter._kind(c['path']) for c in chunks if c['a'] <= 4 < c['b']]
    if not owners:
        pytest.fail('no owner')
    assert owners == ['provision'], chunks


def test_real_annex_preserved():
    pytest.importorskip('lawlint.adapters.core')
    adapter = pytest.importorskip('compiler.frontends.repo_prov.adapter')
    src = 'Članak 1.\nTekst.\nČlanak 2.\nKraj.\n\nPRILOG I.\nObrazac'
    chunks = adapter.layout(src)[4]
    assert [adapter._kind(c['path']) for c in chunks if c['a'] <= 6 < c['b']] == ['annex']
