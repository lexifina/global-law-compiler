"""Negative controls for the independent verdict; never draw from live reservations."""
import json
from glcv import accept, sample
from fixtures.synth import build


def test_unique_draw():
    st = ('C03', 'provision', 'uralic')
    drawn = sample.draw([('one', st)] * 30, 30, 'control')
    assert len(drawn[st]) == 1


def test_single_observation_is_not_thirty():
    score = sample.score(['one'] * 30, {'one': ['right', 'right']})
    assert score['state'] != 'pass'


def test_empty_verdict_file(tmp_path):
    path = tmp_path / 'empty.json'
    path.write_text(json.dumps({}))
    v = accept.verdict(build('fixture-parser-1'), branch='x', commit='c0', base='b0',
                       scope='fixture', stage='prototype', step='0',
                       b2=build('fixture-parser-1'), rebuild=build('fixture-parser-2'),
                       corpus={}, verdicts=str(path))
    assert not v['pass']


def test_unchanged_parser_is_not_a_parser_change():
    r = accept.retention_row(build('fixture-parser-1'), build('fixture-parser-1'))
    assert r['status'] != 'pass'


def test_parser_change_source_inventory():
    b = build('fixture-parser-2')
    b.rows('source').pop()
    assert accept.retention_row(build('fixture-parser-1'), b)['status'] != 'pass'
