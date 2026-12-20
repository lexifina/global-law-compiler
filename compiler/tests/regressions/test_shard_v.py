"""C05 and K06 across bundles: a remote target decision counts only on ids its own bundle proves (K05).

Companion to test_shard_b.py. There the other bundle sets the target's official id to an ECLI
that its own text only cites in the body (its header carries a different ECLI), so K05 in that
bundle does not prove it and the remote match is refused. Here the other bundle's header prints
the id, so K05 proves it and the cross-bundle citation is accepted; the unproved variant must fail.
"""
import pytest
from fixtures import synth
from glcv import checks, accept, court

CITED = 'ECLI:EE:RK:2019:3.2.1.1.19'

def _other(monkeypatch, prove):
    if prove:  # the header (identity region) prints the cited id as a whole token
        monkeypatch.setattr(synth, 'DEC', synth.DEC.replace('\nRiigikohus\n', '\nRiigikohus ' + CITED + '\n', 1))
    other = synth.build()
    monkeypatch.undo()
    target = other.rows('decision')[0]
    target.update(decision_id='ee-rk/3-2-1-1-19', official_ids=[['ecli', CITED]])
    return other, target

@pytest.mark.parametrize('check', ['C05_references', 'K06_decision_citations'])
@pytest.mark.parametrize('prove', [True, False])
def test_remote_target_needs_proved_id(monkeypatch, check, prove):
    other, target = _other(monkeypatch, prove)
    bad, _ = court.k05_failures(checks.Index(other))
    assert (not [x for x in bad if x[0] == target['decision_id']]) == prove
    citing = synth.build()
    for r in citing.rows('reference')[-2:]:
        r.pop('explanation')
        r.update(resolution='resolved', target_decision=target['decision_id'])
    result = next(x for x in checks.run_all(citing, accept.corpus_map([other]))[0] if x['check'] == check)
    assert 'check raised:' not in str(result)
    if check == 'C05_references':
        assert result['ok'], result  # C05 needs a held target only
    else:
        assert result['ok'] == prove, result
