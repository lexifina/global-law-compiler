"""FLAG-20123: a decision id held with different rows in two places is a conflict, never a match."""
import pytest
from fixtures import synth
from glcv import checks, accept

CITED = 'ECLI:EE:RK:2019:3.2.1.1.19'

def _target_bundle(monkeypatch, date):
    monkeypatch.setattr(synth, 'DEC', synth.DEC.replace('\nRiigikohus\n', '\nRiigikohus ' + CITED + '\n', 1))
    b = synth.build()
    monkeypatch.undo()
    d = b.rows('decision')[0]
    d.update(decision_id='ee-rk/3-2-1-1-19', official_ids=[['ecli', CITED]], decision_date=date)
    return b, d

def _cite(b, td):
    for r in b.rows('reference')[-2:]:
        r.pop('explanation')
        r.update(resolution='resolved', target_decision=td)

def _k06(b, corpus):
    return next(x for x in checks.run_all(b, corpus)[0] if x['check'] == 'K06_decision_citations')

def test_two_remote_rows_conflict(monkeypatch):
    one, _ = _target_bundle(monkeypatch, '2024-03-12')
    two, _ = _target_bundle(monkeypatch, '2019-01-01')
    corpus = accept.corpus_map([one, two])
    assert 'ee-rk/3-2-1-1-19' in corpus.conflicts
    assert 'ee-rk/3-2-1-1-19' not in corpus.decisions
    citing = synth.build(); _cite(citing, 'ee-rk/3-2-1-1-19')
    assert not _k06(citing, corpus)['ok']

def test_local_and_remote_rows_differ(monkeypatch):
    other, d = _target_bundle(monkeypatch, '2024-03-12')
    corpus = accept.corpus_map([other])
    citing = synth.build(); _cite(citing, d['decision_id'])
    assert _k06(citing, corpus)['ok']  # positive control: remote proved row
    citing.rows('decision').append(dict(d, decision_date='2019-01-01'))
    r = _k06(citing, corpus)
    assert not r['ok'] and 'different row' in str(r), r
