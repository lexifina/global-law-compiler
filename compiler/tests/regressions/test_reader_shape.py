import json
from glcv import accept, sample


def test_reader_pairs():
    ids = [str(i) for i in range(30)]
    votes = {i: ['right', 'right'] for i in ids}
    assert sample.score(ids, votes)['state'] == 'pass'
    for malformed in (['right'], {'right': 'wrong'}, ['right', 'invalid'], 'right', True):
        assert sample.score(ids, dict(votes, **{'1': malformed}))['state'] != 'pass'


def test_duplicate_member(tmp_path):
    ids = [str(i) for i in range(30)]
    votes = {i: ['right', 'right'] for i in ids}
    row = json.dumps({'ids': ids, 'verdicts': votes})
    f = tmp_path / 'votes.json'
    f.write_text('{"group":{},"group":' + row + '}')
    assert any(r['status'] != 'pass' for r in accept.blind_rows(None, str(f)))


def test_bad_rows(tmp_path):
    f = tmp_path / 'bad.json'
    for text in ('{"group":null}', '{"group":{}}', '{'):
        f.write_text(text)
        assert any(r['status'] != 'pass' for r in accept.blind_rows(None, str(f)))
