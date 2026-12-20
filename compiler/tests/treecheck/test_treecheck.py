"""treecheck finds each planted fault and stays quiet on the clean tree (real decision trees and the invented sample)."""
import copy
import gzip
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'compiler' / 'tools' / 'treecheck'))
import treecheck as tc

SAVED = ROOT / 'compiler' / 'tests' / 'classes' / 'fixtures' / 'trees'
SAMPLE = ROOT / 'compiler' / 'tools' / 'treecheck' / 'sample'


@pytest.fixture
def clean():
    return json.loads(gzip.decompress((SAVED / 'tr-pack03.json.gz').read_bytes()))      # operative part 1. to 6.


def run(tmp_path, data, check, capsys):
    f = tmp_path / 'tree.json'
    f.write_text(json.dumps(data), encoding='utf-8')
    code = tc.main([check, str(f)])
    return code, [line.split('\t')[1:3] for line in capsys.readouterr().out.splitlines()]


def relabel(data, old, new):
    data = copy.deepcopy(data)
    row, = (r for r in data['rows'] if r.get('label_raw') == old)
    row['label_raw'] = new
    return data


def test_clean_tree_is_quiet(tmp_path, clean, capsys):
    for check in ('numbering', 'unread'):
        assert run(tmp_path, clean, check, capsys) == (0, [])


def test_planted_numbering_faults(tmp_path, clean, capsys):
    twice = run(tmp_path, relabel(clean, '6.', '5.'), 'numbering', capsys)
    assert twice == (1, [['twice', '5. after 5.']])
    missed = relabel(clean, '4.', None)
    assert run(tmp_path, missed, 'numbering', capsys) == (
        1, [['skipped', '5. after 3. (the text prints it, the tree lacks it)']])
    assert run(tmp_path, missed, 'unread', capsys) == (1, [['unread', '4. of 1. 2. 3. 4. 5. 6.']])
    for k, v in missed['texts'].items():
        missed['texts'][k] = v.replace('\n4. ', '\n*. ')                                # same length, number not printed
    assert run(tmp_path, missed, 'numbering', capsys) == (1, [['skipped', '5. after 3.']])


def test_references(capsys):
    assert tc.main(['refs', str(SAMPLE)]) == 1
    out = capsys.readouterr()
    assert [line.split('\t')[:3] for line in out.out.splitlines()] == [
        ['order.xml', 'missing', 'article-9'], ['order.xml', 'missing', 'section 12 of w:gb/ukpga/2999/1']]
    assert out.err == '2 trees, 2 missing, 1 not held, 2 resolved\n'
    assert tc.main(['refs', str(SAMPLE / 'act.xml')]) == 0
    assert tc.main(['refs', str(SAVED / 'tr-pack03.json.gz')]) == 2                     # holds no reference rows


def test_bundle_folder_reads_like_the_saved_tree(tmp_path, clean, capsys):
    (tmp_path / 'b' / 'tables').mkdir(parents=True)
    (tmp_path / 'b' / 'blobs').mkdir()
    rows = relabel(clean, '4.', None)['rows']
    (tmp_path / 'b' / 'tables' / 'node.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in rows), encoding='utf-8')
    for k, v in clean['texts'].items():
        (tmp_path / 'b' / 'blobs' / k).write_bytes(v.encode())
    assert tc.main(['numbering', str(tmp_path / 'b')]) == 1
    assert 'skipped\t5. after 3. (the text prints it' in capsys.readouterr().out


@pytest.mark.parametrize('labels, hits', [
    ('a) b) c) d)', 0), ('a) b) d) e)', 1), ('(g) (h) (i) (j)', 0), ('(h) (i) (i) (ii)', 0), ('(g) (h) (j) (k)', 0),
    ('I. II. IV. V.', 1), ('1 2 3 1 2 3', 0), ('10 11 12 & 13 14', 0), ('1 2 2A 3', 0), ('1 2 2 3', 1), ('1 2 x9z 3', 0)])
def test_lists(labels, hits):
    names = ['10', '11', '12 & 13', '14'] if '&' in labels else labels.split()
    span = [['t', 0, 1]]
    rows = [dict(node_key='0', kind='annex', ord=1, segments=span)] + [
        dict(node_key=str(i), parent_key='0', kind='paragraph', ord=i, label_raw=x, segments=span) for i, x in enumerate(names, 1)]
    assert len(tc.numbering(tc.Tree('t', rows, lambda h: b' '))) == hits
