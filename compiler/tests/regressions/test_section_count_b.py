"""FLAG-20175: a note is not a provision and the count needs two witnesses."""
import gzip
import json
from pathlib import Path
from tempfile import TemporaryDirectory


def test_note_and_mixed_sections():
    from compiler.frontends.taxast.b1 import source_rows

    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / 'ast').mkdir()
        with (root / 'trees.jsonl').open('w') as trees, gzip.open(root / 'nodes.jsonl.gz', 'wt') as out:
            for i, (kinds, built) in enumerate([
                (['note'], ['note']),
                (['section', 'subsection'], ['provision', 'paragraph']),
                (['section', 'note'], ['paragraph', 'note']),
            ]):
                name = f'{i}.json'
                source = dict(stats={'sections': kinds.count('section')}, nodes=[dict(kind=k) for k in kinds])
                (root / 'ast' / name).write_text(json.dumps(source))
                print(json.dumps(dict(file=name, tree_key=str(i), nodes=len(kinds))), file=trees)
                print(json.dumps(dict(path=[], parent_key=None, kind='instrument')), file=out)
                for j, k in enumerate(built):
                    print(json.dumps(dict(path=[j], kind=k)), file=out)
        rows = source_rows(root, root, 'sample', 250)
        assert [r['stated_provisions'] for r in rows] == [0, 1, 1]
        assert [r['built_provisions'] for r in rows] == [0, 1, 0]
        assert [r['count_equal'] for r in rows] == [True, True, False]
        assert all(r['nodes_equal'] for r in rows)
