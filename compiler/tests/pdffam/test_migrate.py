from compiler.frontends.pdffam.migrate import classify


def _p(p, seg, nk, lab="1."):
    return (p, lab, ((("h", seg[0], seg[1]),)), nk)


def test_classify_binds_retires_and_adds():
    old = [_p("p:a", (0, 10), "n1"), _p("p:b", (10, 20), "n2"), _p("p:c", (20, 30), "n3"), _p("p:d", (30, 40), "n4")]
    new = [_p("p:a", (0, 10), "m1"), _p("p:b", (10, 25), "m2"), _p("p:x", (20, 30), "m3"), _p("p:y", (50, 60), "m5")]
    rows = list(classify(old, new))
    st = {(r["old_p"], r["status"]) for r in rows}
    assert ("p:a", "same_candidate_key") in st
    assert ("p:b", "same_candidate_key_span_changed") in st
    assert ("p:c", "same_span_new_key") in st
    assert ("p:d", "retired_parser_change") in st
    added = [r for r in rows if r["status"] == "added_parser_change"]
    assert [r["new_p_candidate"] for r in added] == ["p:y"]


def test_every_old_provision_has_a_row():
    old = [_p("p:%d" % i, (i, i + 1), "n%d" % i) for i in range(5)]
    rows = [r for r in classify(old, []) if r["old_p"]]
    assert len(rows) == 5 and all(r["status"] == "retired_parser_change" for r in rows)


def _gen(root, trees):
    """trees: {source id: (tree id, [(provision key, start, end)])}; the root node comes first, as in a real shard."""
    import json
    d = root / "s00" / "tables"
    d.mkdir(parents=True)
    stats, nodes = [], []
    for sid, (tid, provs) in trees.items():
        stats.append(dict(id=sid, sha256="h" + sid, tree_id=tid, provisions=len(provs)))
        nodes.append(dict(tree_id=tid, node_key=tid + "/r", kind="instrument", subtree_key="b:0", segments=[], ext={}))
        nodes += [dict(tree_id=tid, node_key="%s/%d" % (tid, i), kind="provision", subtree_key="b:1", label_raw=None,
                       segments=[["h", a, b, None]], ext=dict(provision_candidate=p, identity_pending="no registry"))
                  for i, (p, a, b) in enumerate(provs)]
    (root / "s00" / "stats.jsonl").write_text("".join(json.dumps(r) + "\n" for r in stats))
    (d / "node.jsonl").write_text("".join(json.dumps(r) + "\n" for r in nodes))
    return str(root)


def test_provisions_of_unmatched_trees_have_rows(tmp_path):
    import gzip
    import json
    from compiler.frontends.pdffam.migrate import migrate
    old = _gen(tmp_path / "old", {"a": ("t:a1", [("p:1", 0, 5)]), "gone": ("t:g", [("p:2", 0, 5), ("p:3", 5, 9)])})
    new = _gen(tmp_path / "new", {"a": ("t:a2", [("p:1", 0, 5)]), "born": ("t:n", [("p:4", 0, 5)])})
    s = migrate(old, new, str(tmp_path / "out"), "test")
    with gzip.open(tmp_path / "out" / "provision_map.jsonl.gz", "rt") as f:
        rows = [json.loads(x) for x in f]
    assert sorted(r["old_p"] for r in rows if r["old_p"]) == ["p:1", "p:2", "p:3"]
    gone = [r for r in rows if r["old_tree"] == "t:g"]
    assert len(gone) == 2 and all(r["new_tree"] is None and r["status"] == "retired_parser_change" for r in gone)
    born = [r for r in rows if r["new_tree"] == "t:n"]
    assert [(r["old_tree"], r["new_p_candidate"], r["status"]) for r in born] == [(None, "p:4", "added_parser_change")]
    assert s["provisions"] == dict(tree_mapped=1, tree_retired=1, new_trees_unmapped=1, same_candidate_key=1,
                                   retired_parser_change=2, added_parser_change=1)
    assert s["runs"]["old"]["hash_version"] == dict(subtree_key_prefix="b:", identity_pending="no registry",
                                                    provision_key_field="ext.provision_candidate")
