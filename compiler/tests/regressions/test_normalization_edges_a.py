"""C01: sharing canonical bytes does not erase the second source edge."""
from hashlib import sha256

import pytest

adapter = pytest.importorskip('compiler.frontends.repo_prov.adapter')


@pytest.mark.parametrize('reverse', [False, True])
@pytest.mark.parametrize('other', ['é\r\n', 'é\r', 'e\u0301\n', 'é\n'])
def test_both_sources_of_shared_text(other, reverse):
    out = {}
    canonical = 'é\n'.encode()
    sources = [canonical, other.encode()]
    if reverse:
        sources.reverse()
    expected = {sha256(data).hexdigest() for data in sources}
    th = sha256(canonical).hexdigest()
    for i, data in enumerate(sources):
        rec = dict(unit='n:tr', path=f'{i}.md', holding='n:tr',
                   licence='fixture', release='fixture')
        adapter.acquisition_rows(out, rec, data)
    assert {r['source_sha256'] for r in out['source']} == expected
    assert len({r['acquisition_id'] for r in out['acquisition']}) == 2
    assert {r['source_sha256'] for r in out['acquisition']} == expected
    assert out['_blobs'][th] == canonical
    assert {r['source_sha256'] for r in out['text'] if r['text_sha256'] == th} == expected
