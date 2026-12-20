"""An equal layer must not discard the second decision's source witness."""
import pytest


@pytest.mark.parametrize('sep', [b'\n\n', b'\r\n\r\n', b'\n x\n'])
def test_each_text_has_its_own_receipt(tmp_path, monkeypatch, sep):
    from compiler.frontends.courts import adapter, ident
    monkeypatch.setattr(adapter.inventory, 'ROOT', str(tmp_path))
    out, minter = {}, ident.Minter()
    for key, gap in [('a', b'\n\n'), ('b', sep)]:
        row = dict(decision_id=key, fetched_at='2026-12-14T00:00:00Z')
        adapter.emit(out, 'fr-ce', row, key + '.txt', b'DECIDE :' + gap + b'Article 1er : rejet.', minter, 'r')
    receipts = {(a['acquisition_id'], a['source_sha256']) for a in out['acquisition']}
    assert len(receipts) == 2
    from types import SimpleNamespace
    from compiler.frontends.courts.b1 import decision_acquisition
    bundle = SimpleNamespace(rows=out.__getitem__)
    for decision in out['decision']:
        receipt = decision_acquisition(bundle, decision)
        assert receipt['path'].endswith(decision['decision_id'].split('/')[-1] + '.txt')
    assert receipts == {(x['acquisition'], x['source_sha256']) for x in out['text']}
