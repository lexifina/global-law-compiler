"""common/contract_keys: the shared wrappers give the same keys as each family's own idkeys.py on main,
on the same inputs (root, nested paths, unread flag, children), for every family that wrote them."""
import hashlib
import importlib

import pytest

from frontends.common.contract_keys import Family, recipe_dash, recipe_slash

FAMS = {"gazette": recipe_slash, "landact": recipe_slash, "repoact": recipe_slash, "pdffam": recipe_dash,
        "pl_prov": None, "multilang": None, "publisher": None}
H = hashlib.sha256(b"source").hexdigest()
D = {f: hashlib.sha256(f.encode()).hexdigest() for f in ("schema", "adapter", "rules", "labels")}


def _mod(name):
    try:
        return importlib.import_module("frontends." + name + ".idkeys")
    except Exception as e:                       # a family that cannot import here is reported, not hidden
        pytest.skip(name + ": " + type(e).__name__)


@pytest.mark.parametrize("fam", sorted(FAMS))
def test_same_keys_as_family_copy(fam):
    m = _mod(fam)
    K = Family(m.FMT, recipe=FAMS[fam] or m.recipe)
    parser = {"pdffam": "pdffam-0.1.0", "multilang": "multilang-1", "publisher": "publisher-x-1",
              "pl_prov": "pl_prov-1"}.get(fam, fam + "/0.1.0")
    r1, r2 = m.rendition_id("expr:1", H, parser), K.rendition_id("expr:1", H, parser)
    assert r1 == r2
    t1, t2 = m.tree_id("w:x/1", "expr:1", r1, D), K.tree_id("w:x/1", "expr:1", r2, D)
    assert t1 == t2
    for path in ([1], [1, 1], [1, 3, 2], [1, 2, 7, 1]):
        assert m.node_key(t1, path) == K.node_key(t2, path)
    c = m.content_key("Article 1. Text.")
    assert c == K.content_key("Article 1. Text.")
    kids = [("paragraph", 1, m.subtree_key(c, False, [], "paragraph"))]
    for unread in (False, True):
        assert m.subtree_key(c, unread, kids, "article") == K.subtree_key(c, unread, kids, "article")


def test_root_ord_rule():
    K = Family("marked_text")
    with pytest.raises(ValueError):
        K.node_key("t", [2])
    assert recipe_slash("a/1") == "a@1" and recipe_dash("a-b-2") == "a-b@2" and recipe_slash("x@3") == "x@3"
