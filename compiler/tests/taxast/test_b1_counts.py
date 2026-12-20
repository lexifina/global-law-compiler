"""B1 source rows: stated provisions are the declared section count, not all nodes (FLAG-20175)."""
import gzip
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from compiler.frontends.taxast import b1


def _write(p, docs, built):
    (p / "ast").mkdir()
    rows, nodes = [], []
    for i, (kinds, stats) in enumerate(docs):
        f = "%d.json" % i
        d = {"nodes": [{"kind": k} for k in kinds]}
        if stats is not None:
            d["stats"] = stats
        (p / "ast" / f).write_text(json.dumps(d))
        rows.append(json.dumps(dict(file=f, tree_key="t%d" % i, nodes=len(kinds))))
        nodes.append(json.dumps({"path": [], "parent_key": None}))
        nodes += [json.dumps({"path": [j + 1], "kind": k}) for j, k in enumerate(built[i])]
    (p / "trees.jsonl").write_text("\n".join(rows) + "\n")
    with gzip.open(p / "nodes.jsonl.gz", "wt") as g:
        g.write("\n".join(nodes) + "\n")


def test_declared_sections_and_built_provisions():
    with TemporaryDirectory() as d:
        p = Path(d)
        docs = [(["section"], {"sections": 1}), (["note"], {"sections": 0}),
                (["section", "subsection", "item"], {"sections": 1}), (["section", "section"], None)]
        built = [["provision"], ["note"], ["provision", "paragraph", "point"], ["provision"]]
        _write(p, docs, built)
        r = b1.source_rows(p, p, "sample", 250)
        assert [x["stated_provisions"] for x in r] == [1, 0, 1, 2]
        assert [x["stated_basis"] for x in r][-1].startswith("unknown")
        assert [x["built_provisions"] for x in r] == [1, 0, 1, 1]
        assert [x["count_equal"] for x in r] == [True, True, True, False]
        assert [x["upstream_nodes"] for x in r] == [1, 1, 3, 2]
        assert all(x["nodes_equal"] for x in r)
