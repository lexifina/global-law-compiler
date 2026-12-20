"""B1 bundle against the shared baseline reader (glcv): tree rows name their root, text rows carry
the spec's required fields, core segments replay the text with nothing lost, and the profile's
original segments come back unchanged from the core ones."""
import json
import os
import sys

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from compiler.frontends.taxast import b1, bundle  # noqa: E402

from .test_b1 import snapshot  # noqa: E402

glcv = pytest.importorskip("glcv.checks")
from glcv import spec  # noqa: E402
from glcv.baseline import _exact, _lost, Sample, bundle_row, read_inputs  # noqa: E402

PIN = "0" * 40


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    tmp = tmp_path_factory.mktemp("b1h")
    snap, rd = snapshot(tmp, n=5)
    d = tmp / "b1"
    b1.main([str(snap), str(rd), str(d), "--commit", PIN, "--seed", "7", "--per-shard", "2",
             "--harness", PIN, "--identity", PIN])
    return d


def shards(d):
    man = json.load(open(d / "bundle.json"))
    return man, {s: bundle.Shard.load(str(d / s)) for s in man["store"]}


def test_bundle_json_has_the_reader_fields(built):
    man, sh = shards(built)
    assert all(k in man for k in ("branch", "commit", "harness", "identity", "eligible", "seed", "sample",
                                  "store", "source_map"))
    assert man["store"] == ["sample/s00", "sample/s01", "sample/s02"]
    _, m, smap, stores = read_inputs(str(built / "bundle.json"))
    r = bundle_row(m, smap, stores, None)
    assert r["status"] == "pass", r


def test_tree_rows_name_root_and_identity(built):
    _, sh = shards(built)
    for s in sh.values():
        roots = {r["node_key"] for r in s.tables["node"] if r.get("parent_key") is None}
        for t in s.tables["tree"]:
            if t["status"] != "imported":
                continue
            assert t["root_key"] in roots and t["origin"] == "imported" and t["first_run"]
            assert all(t.get(f) not in (None, "", []) for f in spec.REQUIRED["tree"])


def test_text_and_acquisition_rows_meet_the_spec(built):
    _, sh = shards(built)
    n = 0
    for s in sh.values():
        for tb in ("text", "acquisition"):
            for r in s.tables[tb]:
                assert all(r.get(f) not in (None, "") for f in spec.REQUIRED[tb]), (tb, r)
        for r in s.tables["text"]:
            n += 1
            assert r["method"] == "as_received" and r["text_sha256"] in s.blobs
        assert {a["authority"] for a in s.tables["acquisition"]} <= set(spec.ENUMS["authority"]) \
            if "authority" in spec.ENUMS else True
    assert n > 0


def test_exact_source_and_nothing_lost(built):
    _, m, smap, stores = read_inputs(str(built / "bundle.json"))
    sm = Sample(m, smap, stores)
    for fn in (_exact, _lost):
        ok, den, bad = sm.each(fn)
        assert ok == den == 5, (fn.__name__, bad)


def test_roles_only_where_the_content_model_allows(built):
    _, m, smap, stores = read_inputs(str(built / "bundle.json"))
    for b in stores.values():
        r = glcv.c02_roles(glcv.Index(b))
        assert r["ok"], r


def test_core_segments_give_back_the_profile_segments(built):
    _, sh = shards(built)
    for s in sh.values():
        rows = [dict(r) for r in s.tables["node"]]
        back = bundle.export_rows(rows)
        assert [[list(x) for x in r.get("segments") or []] for r in back] == \
            [[list(x) for x in r["ext"]["tax"]["seg"]] for r in s.tables["node"]]
        ok, bad = bundle.replay(s)
        assert bad == [] and ok == sum(1 for t in s.tables["tree"] if t["status"] == "imported")
