import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "tluse"))
from extract import tree_work


def test_tree_row_work_wins_over_shared_rendition():
    # two works with identical bytes share one rendition id; the map keeps the last
    rw = {"m:1": ("w:b", "current")}
    a = {"tree_id": "t:a", "rendition": "m:1", "work": "w:a", "build_spec": {"expression": "current"}}
    b = {"tree_id": "t:b", "rendition": "m:1", "work": "w:b"}
    assert tree_work(a, rw) == ("w:a", "current")
    assert tree_work(b, rw) == ("w:b", "current")


def test_fallback_to_rendition_when_tree_has_no_work():
    rw = {"m:1": ("w:x", "e1")}
    assert tree_work({"tree_id": "t", "rendition": "m:1"}, rw) == ("w:x", "e1")
    assert tree_work({"tree_id": "t", "rendition": "m:9"}, rw) == (None, None)
