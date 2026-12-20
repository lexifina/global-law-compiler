"""fr-jo (gazette gen9): bare '## Article' blocks (enacting formula 'Arrête:', a signature
block) become unnumbered gap:n tree provisions. Where the index holds numbered articles for
the act, a gap:n key missing from the index is a tree fault, not an index fault."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "tluse"))
import run_diff2 as RD


def test_gap_key_with_numbered_index_is_tree_fault():
    f = [("index_bug", "provision_missing_in_index", "gap:2"),
         ("index_bug", "provision_missing_in_index", "art:8"),
         ("parser_bug", "provision_missing_in_tree", "art:9")]
    out = RD.unnumbered_tree_keys(f, ["art:1", "art:9"])
    assert ("parser_bug", "tree_unnumbered_provision", "gap:2") in out
    assert ("index_bug", "provision_missing_in_index", "art:8") in out
    assert ("parser_bug", "provision_missing_in_tree", "art:9") in out


def test_gap_key_without_numbered_index_unchanged():
    f = [("index_bug", "provision_missing_in_index", "gap:2")]
    assert RD.unnumbered_tree_keys(f, []) == f
    assert RD.unnumbered_tree_keys(f, ["gap:3"]) == f
