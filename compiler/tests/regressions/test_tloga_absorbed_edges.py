"""A final line in a provision file/page need not belong to the provision."""
import pytest


@pytest.mark.parametrize('marker,turn', [
    pytest.param(b'112                  United Nations -     Treaty Series                 1951',
                 True, marks=pytest.mark.xfail(raises=AssertionError, reason='FLAG-10312')),
    pytest.param(b'                                         TITLE III', False,
                 marks=pytest.mark.xfail(raises=AssertionError, reason='FLAG-10313')),
    (b'                                         TITLE III', True),
])
def test_un_boundary(marker, turn):
    # The module probes a local binary at import.
    import shutil
    if not shutil.which('pdftotext'):
        pytest.skip('requires pdftotext for extractor import')
    adapter = pytest.importorskip('compiler.frontends.un_pdf.adapter')
    sentence = b'The States agree to these terms and to the application of the law of the State.\n'
    pre = (b'Article 1. ' + sentence +
           b'Article 2. The application of this title shall not be limited to nationals of the\n'
           b'Contracting States.\n')
    b = pre + marker + b'\n\n     Article 3. ' + sentence + b'Article 4. ' + sentence
    pm = [[1, 0, len(pre)], [2, len(pre), len(b)]] if turn else [[1, 0, len(b)]]
    # Exercise the public emitter exactly once: which stage detaches running
    # matter has changed. Supply a layer rather than extracting a PDF.
    keys = pytest.importorskip('glcv.keys')
    ex = dict(text=b, page_map=pm, pages=len(pm), blank=[], replaced=0,
              raw_sha256=adapter.sha(b), stream_pages=len(pm))
    out = {}
    adapter.emit(out, dict(path='test.pdf', id='test'), b, keys, 'test', ex=ex)
    spans = [(x, y) for n in out['node'] if n['kind'] == 'provision'
             for _, x, y, *_ in n['segments']]
    assert all(any(x <= b.index(w) < y for x, y in spans)
               for w in (b'Contracting States.', b'Article 3.'))
    at = b.index(marker.strip())
    assert not any(x <= at < y for x, y in spans), spans


@pytest.mark.parametrize('closing', [
    pytest.param(True, marks=pytest.mark.xfail(raises=AssertionError, reason='FLAG-10314')),
    False,
])
def test_ch_signatures(closing):
    adapter = pytest.importorskip('compiler.frontends.multilang.adapter')
    keys = pytest.importorskip('glcv.keys')
    pre = '# Art. 11 Schlussbestimmungen\nFür den Vollzug gilt Artikel 3.\n'
    end = ('Für den Schweizerischen Bundesrat:\n[Unterschrift]\n'
           'Für die andere Vertragspartei:\n[Unterschrift]\n') if closing else ''
    out = {}
    adapter.emit(out, 'CH', '0.123/art-11.md', (pre + end).encode(), keys, 'test', '0.123')
    spans = [(x, y) for n in out['node'] if n['kind'] == 'provision'
             for _, x, y, *_ in n['segments']]
    assert any(x <= pre.encode().index(b'Vollzug') < y for x, y in spans)
    assert all(y <= len(pre.encode()) for x, y in spans)
