"""Regressions for schedule containers, staged paths, and embedded article runs."""
import pytest

from compiler.frontends.repo_prov import embedded as E, run
from test_b4_fixes import RS, _act, TF


@pytest.mark.parametrize('label', ['ПРИЛОГ I', 'ANNEX', 'Schedule 1'])
def test_annex_in_quote_is_a_container(tmp_path, label):
    root, rel = _act(tmp_path, 'rs', RS + label + '\nConditions of the agreement.\n')
    one, tid, st = TF.emit(root, rel)
    v = run.verify_one(one, 'dev')
    assert v['validator'] == v['replay'] == 'pass'
    annex, = [n for n in one['node'] if n['kind'] == 'annex']
    assert [n['kind'] for n in one['node'] if n.get('parent_key') == annex['node_key']] == ['heading', 'note']
    assert next(n for n in one['node'] if n['node_key'] == annex['parent_key'])['kind'] == 'quote'


def test_supplement_with_subject():
    t = ('부칙(기획재정부와 그 소속기관 직제) <제12345호,2000.1.1>\n제1조 (시행일) 공포한 날부터 시행한다.\n'
         '제2조 및 제3조 생략\n제4조 (다른 법령의 개정) ①생략').encode()
    p = E.split_file(t, 0, len(t), 'provision', {'path': ['buchik:12345']})
    assert p and [x.get('label') for x in p] == [None, '제1조', '제2조', '제4조']
    assert E._covers(t, 0, len(t), p)


def test_resolve_unique_canonical_spelling_only(tmp_path):
    a = 'x/ا\u0655يجار'
    b = 'x/إيجار'
    (tmp_path / a).mkdir(parents=True)
    assert run.source_path(tmp_path, b) == a
    (tmp_path / b).mkdir()
    assert run.source_path(tmp_path, b) == b
    assert run.source_path(tmp_path, 'x/not-present') == 'x/not-present'
    for spelling in ('A\u030a', 'Å'):
        (tmp_path / spelling).mkdir()
    assert run.source_path(tmp_path, 'Å') == 'Å'   # both equivalent, neither exact
