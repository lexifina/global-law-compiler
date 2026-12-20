"""Source witnesses survive changes to the tree, not changes to the text."""
import hashlib
import json
import pytest
from compiler.tests.gazette.relocate import compare


def fixture(p, nodes, text=b'  heading\nbody'):
    (p / 'tables').mkdir(parents=True)
    (p / 'blobs').mkdir()
    digest = hashlib.sha256(text).hexdigest()
    (p / 'blobs' / digest).write_bytes(text)
    source = 'b' * 64
    (p / 'stats.jsonl').write_text(json.dumps(dict(eligible_id='unit', tree_id='t', source_sha256=source)))
    (p / 'tables/text.jsonl').write_text(json.dumps(dict(source_sha256=source, text_sha256=digest)))
    with (p / 'tables/node.jsonl').open('w') as f:
        for key, a, b, k in nodes:
            print(json.dumps(dict(tree_id='t', node_key=key, kind=k, segments=[[digest, a, b, None]],
                                  quality='ok', ext={})), file=f)
    return p


def pair(p, **kwargs):
    old = fixture(p / 'old', [('d', 0, 14, 'division'), ('p', 2, 14, 'provision')])
    new = fixture(p / 'new', [('h', 2, 9, 'heading'), ('p', 10, 14, 'provision')], **kwargs)
    return old, new


def witness(key='d', span=(0, 14)):
    return {'unit': [dict(offset=0, key=key, span=list(span), category='structural')]}


def test_previous_parent_and_current_leaf(tmp_path):
    (row,) = compare(*pair(tmp_path), witness())
    assert (row['offset'], row['start'], row['end'], row['kind']) == (0, 2, 9, 'heading')


def test_reject_wrong_previous_owner_or_missing_case(tmp_path):
    old, new = pair(tmp_path)
    for cases in [witness('p'), witness(span=(1, 14)), {'absent': witness()['unit']}]:
        with pytest.raises(ValueError):
            compare(old, new, cases)


def test_text_drift_and_corrupt_blob(tmp_path):
    old, new = pair(tmp_path, text=b'  HEADING\nbody')
    with pytest.raises(ValueError):
        compare(old, new, witness())
    next((old / 'blobs').iterdir()).write_bytes(b'X heading\nbody')
    with pytest.raises(ValueError):
        compare(old, old, witness())


@pytest.mark.parametrize('extra', [[('q', 0, 6, 'quote'), ('h', 0, 7, 'heading')],
                                    [('p', 10, 14, 'provision')]])
def test_ambiguous_owner_or_gap_with_content(tmp_path, extra):
    old, _ = pair(tmp_path)
    with pytest.raises(ValueError):
        compare(old, fixture(tmp_path / 'other', extra), witness())
