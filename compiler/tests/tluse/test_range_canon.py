"""Polish index range spelling art:164/do:179 meets the tree spelling art:164-179."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "tluse"))
import run_diff2 as R

def test_do_range_matches_tree_range():
    assert R.canon("art:164/do:179") == R.canon("art:164-179") == "art:164_179"

def test_az_range_and_plain_key_unchanged():
    assert R.canon("art:12/az:15") == "art:12_15"
    assert R.canon("art:12") == "art:12"
    assert R.canon("art:155/to:157") == "art:155..157"

def test_pl_path_range_matches_tree_range():
    import run_diff as P
    provs = [["Art. 45", "art:45-54", "", 0, 1], ["Art. 55", "art:55", "", 0, 1]]
    ir = [(1, ["art:45/do:54"], ""), (2, ["art:55"], "")]
    assert not [x for x in P.pl(provs, ir) if x[1] == "provision_missing_in_tree"]


def test_pl_range_counts_as_its_numbers_in_continuity():
    import run_diff as P
    provs = [["Art. 1", "art:1-4", "", 0, 1], ["Art. 5", "art:5", "", 0, 1]]
    ir = [(1, ["art:1", "do:4"], ""), (2, ["art:5"], "")]
    got = P.pl(provs, ir)
    assert not [x for x in got if x[1] in ("numbering_gap", "provision_missing_in_tree", "provision_missing_in_index")], got


def test_pl_index_superscript_dash_is_not_a_range():
    import run_diff as P
    provs = [["Art. 39¹", "art:39¹", "", 0, 1], ["Art. 40", "art:40", "", 0, 1]]
    ir = [(1, ["art:39-1"], ""), (2, ["art:40"], "")]
    got = P.pl(provs, ir)
    assert not [x for x in got if x[1] in ("provision_missing_in_tree", "provision_missing_in_index")], got
