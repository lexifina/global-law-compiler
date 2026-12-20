"""FLAG-70224: shard manifests mark the parser-local keys as draft; tree_ids are unchanged by it."""
from compiler.frontends.p6courts import adapter, run


def test_manifest_marks_keys_draft():
    b = run.bundle({"source": []}, "t")
    ks = b.manifest["key_state"]
    assert ks["status"] == "draft" and ks["canonical"] is False
    assert set(ks["fields"]) == {"tree.tree_id", "node.node_key", "node.content_key", "node.subtree_key"}
    assert b.manifest["releasable"] is False


def test_key_state_outside_tree_id_digests():
    import os
    covered = {os.path.basename(p) for p in adapter.SPEC_FILES} if hasattr(adapter, "SPEC_FILES") else None
    if covered is not None:
        assert "run.py" not in covered
    assert set(adapter.SPEC) == {"adapter", "labels", "rules", "schema"}
