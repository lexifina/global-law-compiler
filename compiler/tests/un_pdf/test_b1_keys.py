"""B1 bundle builder: key pins, the sample draw and the recipe name."""
import hashlib
import os

import pytest

from compiler.frontends.un_pdf import b1

IDS = os.environ.get("GLC_IDS")


def h(s):
    return hashlib.sha256(s.encode()).hexdigest()


@pytest.mark.skipif(not IDS, reason="GLC_IDS (frozen ids package) not set")
def test_key_pins():
    K = b1._ids(IDS).keys
    r = K.rendition_key("e", "plain_text", [(h("x"), "copy@1")])
    t = K.tree_key("w", "e", r, {s: h(s) for s in ("schema", "adapter", "rules", "labels")})
    assert t == "t:d579523d0babc7b63430d7d27041e284cac069e4a6056d3d0c7e35549fca0e97"
    assert K.node_key(t, []) == "n:df8f4c4fbc4be240b15f3c3fb3407276b4f790766c0df8b502af2b94a59862de"


def test_draw_deterministic():
    ids = ["unts-%d" % i for i in range(50)]
    a = b1.draw(ids, n=10, seed="s")
    assert a == b1.draw(list(ids), n=10, seed="s")
    assert len(a) == 10 and len(set(a)) == 10 and a == sorted(a)
    assert set(a) <= set(ids)
    assert b1.draw(ids, n=10, seed="other") != a
    assert b1.draw(ids[:5], n=10, seed="s") == sorted(ids[:5])


def test_draw_is_harness_rule():
    import random
    ids = ["u%d" % i for i in range(30)]
    assert b1.draw(ids, n=7, seed="s") == sorted(random.Random("s").sample(ids, 7))


def test_list_hash_and_recipe():
    assert b1.list_hash(["a", "b"]) == b1.list_hash(["a", "b"])
    assert b1.list_hash(["a", "b"]) != b1.list_hash(["b", "a"])
    assert b1.recipe("x-1") == "un-pdf-x-1"
