"""A second path is not necessarily a second build."""
import os
import pytest
import test_baseline as fixture
from glcv import baseline as B


@pytest.mark.parametrize('case', ['clean', 'same', 'alias', 'manifest', 'node', 'tree', 'wrong_pin', 'no_pin'])
def test_rerun_store(tmp_path, monkeypatch, case):
    ns = {}
    exec(fixture.CORE, ns)
    core = type('Core', (), ns)
    monkeypatch.setattr(B, 'load_core', lambda *_: core)
    run = B.run

    def compare(path, again, repo):
        base = os.path.dirname(path)
        if case == 'same':
            again = base
        elif case == 'alias':
            os.symlink(base, base + '.alias')
            again = base + '.alias'
        elif case in {'manifest', 'node', 'tree'}:
            file = 'manifest.json' if case == 'manifest' else 'tables/' + case + '.jsonl'
            rel = os.path.join('sample/s00', file)
            os.unlink(os.path.join(again, rel))
            os.link(os.path.join(base, rel), os.path.join(again, rel))
        return run(path, again, repo)

    def edit(w):
        if case == 'wrong_pin':
            w['b'].manifest['commit'] = '1' * 40
        if case == 'no_pin':
            del w['b'].manifest['commit']

    monkeypatch.setattr(B, 'run', compare)
    rows, _ = fixture.run((str(tmp_path), None, fixture.PIN), case, edit2=edit, monkeypatch=monkeypatch)
    assert rows['keys']['status'] == ('pass' if case == 'clean' else 'fail')
