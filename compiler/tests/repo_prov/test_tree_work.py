"""Each tree names its own work: equal bytes in two acts share a rendition row but never a work."""
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest

from compiler.frontends.repo_prov import adapter, folder, ids

DATA = b"# Section 1 Scope\n\nThis Act applies.\n"


@pytest.mark.parametrize("grouped", [False, True])
@pytest.mark.parametrize("order", ["ab", "ba"])
def test_tree_work_per_act(grouped, order):
    with TemporaryDirectory() as root:
        out = {}
        for act in order:
            rel = act if grouped else act + ".md"
            rec = dict(unit="t:xx", act=act, path=rel, root=root, title="Test", work="w:t:xx/" + act,
                       expression="current", holding="t:xx", licence="test", retrieved_from="file:" + rel)
            if grouped:
                d = Path(root, rel)
                d.mkdir()
                (d / "001-section-1.md").write_bytes(DATA)
                folder.emit_act(out, rec, ids, "dev", {})
            else:
                adapter.emit(out, rec, DATA, ids, "dev")
        trees = out["tree"]
        assert len({t["tree_id"] for t in trees}) == 2
        assert [t["work"] for t in trees] == ["w:t:xx/" + a for a in order]
        rend = {t["rendition"] for t in trees}
        assert all(r["work"] in {"w:t:xx/a", "w:t:xx/b"} for r in out["rendition"] if r["rendition_id"] in rend)
