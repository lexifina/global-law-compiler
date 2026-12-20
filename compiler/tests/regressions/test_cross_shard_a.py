"""C05: a work held only in another landed bundle resolves through corpus_map; absent stays a fault."""
from fixtures.synth import build
from glcv import checks, accept


def test_cross_shard():
    b, other = build(), build()
    row = b.rows("reference")[0]
    work = "w:uk/uksi/2001/911"
    assert work not in checks.held_works(checks.Index(b))
    other.rows("tree")[0]["work"] = work
    assert work in checks.held_works(checks.Index(other))
    row.update(resolution="resolved", target_instrument=work, explanation=None)

    def ok(corpus):
        return next(r for r in checks.run_all(b, corpus)[0] if r["check"] == "C05_references")["ok"]
    assert not ok(None)
    assert not ok(accept.corpus_map([build()]))
    assert ok(accept.corpus_map([other]))
