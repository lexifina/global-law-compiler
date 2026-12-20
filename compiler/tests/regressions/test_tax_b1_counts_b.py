"""A native note is not a provision. Keep total payload counts separate."""
import json
from tempfile import TemporaryDirectory
from pathlib import Path
from importlib.util import find_spec as _find_spec
from unittest import SkipTest as _SkipTest

if _find_spec("compiler.frontends.taxast") is None:
    raise _SkipTest("compiler.frontends.taxast is not integrated on this branch")

from compiler.frontends.taxast import b1


def test_b1_stated_provisions_match_profile():
    with TemporaryDirectory() as d:
        p = Path(d)
        (p / 'ast').mkdir()
        rows = []
        for i, kinds in enumerate((['section'], ['note'], ['section', 'subsection', 'item'])):
            file = str(i) + '.json'
            doc = {'nodes': [{'kind': k} for k in kinds], 'stats': {'sections': kinds.count('section')}}
            (p / 'ast' / file).write_text(json.dumps(doc))
            rows.append(json.dumps(dict(file=file, tree_key=str(i), nodes=len(kinds))))
        (p / 'trees.jsonl').write_text('\n'.join(rows) + '\n')
        result = b1.source_rows(p, p, 'sample', 250)
        assert [r['stated_provisions'] for r in result] == [1, 0, 1]
