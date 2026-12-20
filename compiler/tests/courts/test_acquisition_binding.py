"""FLAG-70305: identical bytes under distinct receipts and terms; each decision binds its own receipt."""
import pytest


def _emit(tmp_path, monkeypatch, rows):
    from compiler.frontends.courts import adapter, ident
    monkeypatch.setattr(adapter.inventory, 'ROOT', str(tmp_path))
    out, m = {}, ident.Minter()
    data = b'DECIDE :\n\nArticle 1er : rejet.'
    for key, lic in rows:
        row = dict(decision_id=key, fetched_at='2026-12-14T00:00:00Z', upstream_license=lic)
        adapter.emit(out, 'fr-ce', row, '%s.txt' % key, data, m, 'r')
    return out


class B:
    def __init__(self, out):
        self.t = out

    def rows(self, name):
        return self.t.get(name, [])


def test_identical_bytes_distinct_terms_bind_own_receipt(tmp_path, monkeypatch):
    from compiler.frontends.courts.b1 import decision_acquisition
    out = _emit(tmp_path, monkeypatch, [('a1', 'Licence Ouverte 2.0'), ('a2', 'CC-BY-4.0')])
    acq = {a['acquisition_id']: a for a in out['acquisition']}
    assert len(acq) == 2
    assert {a['licence'] for a in acq.values()} == {'Licence Ouverte 2.0', 'CC-BY-4.0'}   # distinct terms
    assert len({a['source_sha256'] for a in acq.values()}) == 1      # same bytes
    assert len({t['text_sha256'] for t in out['text']}) == 1         # same text layer
    assert len(out['text']) == 2                                     # one text row per receipt
    decs = {d['decision_id']: d for d in out['decision']}
    for key in ('a1', 'a2'):
        d = decs['fr-ce/' + key]
        aid = d['ext']['acquisition']
        assert acq[aid]['path'] == key + '.txt'
        assert any(t['acquisition'] == aid and t['text_sha256'] ==
                   next(r for r in out['rendition'] if r['work'] == d['work'])['text'] for t in out['text'])
        assert decision_acquisition(B(out), d)['acquisition_id'] == aid
    assert decs['fr-ce/a1']['ext']['acquisition'] != decs['fr-ce/a2']['ext']['acquisition']


def test_bound_receipt_without_text_row_is_rejected(tmp_path, monkeypatch):
    from compiler.frontends.courts.b1 import decision_acquisition
    out = _emit(tmp_path, monkeypatch, [('a1', 'Licence Ouverte 2.0')])
    d = out['decision'][0]
    out['text'] = [t for t in out['text'] if t['acquisition'] != d['ext']['acquisition']]
    with pytest.raises(ValueError):
        decision_acquisition(B(out), d)
