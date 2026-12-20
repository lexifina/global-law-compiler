"""A population must be checked independently of the reader-supplied votes."""
import json
from fixtures.synth import build
from glcv import accept


def test_invented_population(tmp_path):
    ids = ['absent/%d' % i for i in range(30)]
    path = tmp_path / 'votes.json'
    path.write_text(json.dumps({'absent': dict(ids=ids, verdicts={k:['right','right'] for k in ids})}))
    verdict = accept.verdict(build('fixture-parser-1'), branch='x', commit='c0', base='b0',
                             scope='fixture', stage='prototype', step='0',
                             b2=build('fixture-parser-1'), rebuild=build('fixture-parser-2'),
                             corpus={}, verdicts=str(path))
    assert not verdict['pass']


def test_unbound_votes_pending(tmp_path):
    ids = [str(i) for i in range(30)]
    path = tmp_path / "votes.json"
    path.write_text(json.dumps({"C03": dict(ids=ids, verdicts={i: ["right", "right"] for i in ids})}))
    rows = accept.blind_rows(None, str(path))
    assert any(r["status"] == "pending" for r in rows)
    assert not any(r["status"] == "pass" for r in rows)
