"""Require a clean control and a transition in the check named by each mutation."""
import json
from compiler.tests.courts2.test_ids import rec, TEXTS, R
from compiler.frontends.courts2 import b1
from glcv import checks, planted


def probe(tmp_path, monkeypatch, faults):
    c = 'br-tst'
    monkeypatch.setattr(b1, 'COURTS3', (c,))
    monkeypatch.setattr(b1, 'COURT_FAULTS', faults)
    monkeypatch.setattr(planted, 'run_suite', lambda _: (True, []))
    b, _ = R.build_shard(c, [rec(c, str(i), TEXTS[c] + str(i)) for i in range(41)], 'plant')
    b.save(str(tmp_path / 'trees' / c / 's00'))
    b1.planted(str(tmp_path))
    return json.loads((tmp_path / 'planted.json').read_text())


def test_clean_slice(tmp_path, monkeypatch):
    r = probe(tmp_path, monkeypatch, [b1.COURT_FAULTS[3], b1.COURT_FAULTS[4],
                                      ('noop', 'C01_inventory', lambda b: None)])
    assert all(not x['clean_fails'] for x in r['court'])
    assert [x['rejected'] for x in r['court']] == [True, False, False]
    assert r['court_missing'] == 1 and r['court_faults'] == 3


def test_no_false_credit(tmp_path, monkeypatch):
    def results(b):
        ok = not b.manifest.get('changed')
        return ([dict(check='always', ok=False), dict(check='target', ok=ok)],)
    monkeypatch.setattr(checks, 'run_all', results)
    r = probe(tmp_path, monkeypatch, [('noop', 'always', lambda b: None),
                                     ('change', 'target', lambda b: b.manifest.update(changed=True))])
    assert r['court_rejected'] == 0


def test_missing_control_or_checker_exception(tmp_path, monkeypatch):
    def results(b):
        if not b.manifest.get('changed'):
            return ([dict(check='target', ok=True)],)
        return ([dict(check='target', ok=False, examples=['check raised: error']),
                 dict(check='absent', ok=False)],)
    monkeypatch.setattr(checks, 'run_all', results)
    r = probe(tmp_path, monkeypatch, [(k, k, lambda b: b.manifest.update(changed=True))
                                     for k in ('target', 'absent')])
    assert r['court_rejected'] == 0


def test_role_outside_first_forty():
    from glcv.bundle import Bundle
    b = Bundle(tables={'tree': [dict(tree_id=i) for i in range(42)],
                       'node': [dict(node_key='a', tree_id=0), dict(node_key='b', tree_id=41)],
                       'party': [dict(node='a'), dict(node='b', role_raw=['t', 0, 2])]})
    assert b1._slice_ids(b) == set(range(39)) | {41}
