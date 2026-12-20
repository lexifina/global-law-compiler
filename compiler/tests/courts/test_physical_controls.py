"""Control characters in held OCR are not layout separators."""
import pytest

from compiler.frontends.common import absorb_census
from compiler.frontends.courts import adapter, ident


@pytest.mark.parametrize('court', ['br-stj', 'ch-bger', 'cz-ns', 'cz-us', 'de-bgh', 'fr-ce',
                                  'nl-crvb', 'nl-rvs', 'pt-sta', 'pt-stj', 'pt-tc'])
@pytest.mark.parametrize('text', ['Titel\n\nGründe\n\n1 Text. \x1f\n\n', '\x1c\n\nText.\n\nEnde.',
                                  'Text.\n\nVorinstanzen:\n\nAngabe.\n\n\x1e\x1d\n\n',
                                  'Text.\n\nAldus gegeven door de kamer.\n\n\x1c\n', '\x1d\n\n'])
def test_ocr_ownership(tmp_path, court, text):
    out = {}
    row = dict(decision_id='doc', source='snapshot commit ' + 'a' * 40)
    adapter.emit(out, court, row, 'doc.txt', text.encode(), ident.Minter(str(tmp_path / 'r')), 'test')
    ns = out['node']
    key = ns[0]['segments'][0][0]
    assert out['_blobs'][key] == text.encode()
    assert not absorb_census.physical(ns, {key: text.encode()})


def test_trim_layout_only():
    t = '\n\t\u2002\x1e\x1f\u00a0\r\f'
    assert adapter.trim(t, 0, len(t)) == (3, 5)
