"""A title inside an ementa is not the disposition of the judgment."""
import pytest


@pytest.mark.parametrize('title', ['III. Dispositivo', 'IV. DISPOSITIVO E TESE', 'Dispositivo legal invocado.'])
def test_summary_title(tmp_path, monkeypatch, title):
    from compiler.frontends.courts import adapter, ident
    monkeypatch.setattr(adapter.inventory, 'ROOT', str(tmp_path))
    out = {}
    row = dict(decision_id='a', fetched_at='2026-12-14T00:00:00Z')
    raw = ('EMENTA\nI. Caso em exame\n1. Texto.\nII. Razões de decidir\n'
           '2. Texto.\n3. Texto.\n' + title + '\n4. Recurso desprovido.\n'
           'RELATÓRIO\nTrata-se de recurso.\nVOTO\nTexto.').encode()
    adapter.emit(out, 'br-stj', row, 'a.txt', raw, ident.Minter(), 'r')
    want = title.encode()
    start = raw.index(want)
    end = start + len(want)
    spans = [(n['kind'], a, b) for n in out['node'] for _, a, b, *_ in n['segments']]
    assert not any(k == 'operative_part' and a <= start < b for k, a, b in spans)
    if title.startswith('Dispositivo legal'):
        assert not any(k == 'heading' and a <= start < b for k, a, b in spans)
    else:
        assert ('heading', start, end) in spans, 'FLAG-20325'
