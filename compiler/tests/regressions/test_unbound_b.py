"""Table 16 withdrawn requires a target with Table 13 evidence."""
from fixtures.synth import build
from glcv import checks


def test_unbound_withdrawal():
    b = build()
    assert all(r['ok'] for r in checks.run_all(b)[0])
    r = b.rows('reference')[0]
    assert not r.get('target_instrument') and not r.get('target_decision')
    r.update(resolution='withdrawn', explanation='withdrawal')
    result = next(x for x in checks.run_all(b)[0] if x['check']=='C05_references')
    assert 'check raised:' not in str(result) and not result['ok']


import pytest
from glcv import accept


@pytest.mark.parametrize("remote", [False, True])
@pytest.mark.parametrize("state", ["live", "other", "matching"])
def test_decision_bound(remote, state):
    b = build()
    dec = b.rows("decision")[0]
    ix = checks.Index(b)
    work = ix.work_of(ix.trees[dec["tree_id"]])
    if state != "live":
        target = work if state == "matching" else b.rows("rendition")[0]["work"]
        text = next(r["text"] for r in b.rows("rendition") if r["work"] == target)
        h = ix.texts.get(text, {}).get("source_sha256", text)
        ix.sources[h]["withdrawn"] = dict(date_basis="first_seen_absent", document=target,
            reason="publisher_removed", observed_at="2026-03-01T00:00:00Z", text_retained=True)
        assert target in checks.withdrawn_works(ix)
    corpus = None
    if remote:
        corpus = accept.corpus_map([b])
        assert dec["decision_id"] in corpus.decisions
        b = build()
        b.tables["decision"] = []
    b.rows("reference")[0].update(resolution="withdrawn", target_decision=dec["decision_id"], cited_as="ecli")
    result = next(x for x in checks.run_all(b, corpus)[0] if x["check"] == "C05_references")
    assert "check raised:" not in str(result) and result["ok"] == (state == "matching")
