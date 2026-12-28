"""FLAG-70306: the shard map names every distinct (commit, implementation) pin per court."""
import json


def test_shard_map_reports_mixed_pins(tmp_path):
    from compiler.frontends.courts.shardmap import shard_map
    for court, shards in {'x-a': [('s00', 'c1'), ('s01', 'c2')], 'x-b': [('s00', 'c1')]}.items():
        for s, c in shards:
            d = tmp_path / court / s
            d.mkdir(parents=True)
            (d / 'manifest.json').write_text(json.dumps(dict(commit=c * 20, implementation='sha256:' + c,
                                                             trees=dict(emitted=1, provisions=2))))
    (tmp_path / 'x-a' / 's02.tmp').mkdir()
    m = shard_map(str(tmp_path))
    assert m['x-a']['single_pin'] is False and len(m['x-a']['pins']) == 2
    assert m['x-b']['single_pin'] is True
    assert [r['shard'] for r in m['x-a']['shards']] == ['s00', 's01']
    assert m['x-a']['shards'][1]['commit'] == 'c2' * 20


def test_command_prints_a_shard_without_a_commit(tmp_path):
    """run.commit() gives None outside a git checkout; the command still prints its line for the court."""
    import pathlib, subprocess, sys
    d = tmp_path / 'x-a' / 's00'
    d.mkdir(parents=True)
    (d / 'manifest.json').write_text(json.dumps(dict(commit=None, implementation='sha256:' + 'ab' * 20)))
    root = pathlib.Path(__file__).resolve().parents[3]
    r = subprocess.run([sys.executable, '-m', 'compiler.frontends.courts.shardmap', str(tmp_path)], cwd=root,
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert r.stdout.split()[:2] == ['x-a', '1']
