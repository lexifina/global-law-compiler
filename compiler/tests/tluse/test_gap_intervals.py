"""FLAG-60120: gaps are compared as sets of missing numbers, not as range strings."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "tluse"))
import difflint as D

def run(nums):
    return [(n, '') for n in nums]

def test_shared_gap_with_one_extra_tree_number():
    # index lacks 11..371; tree lacks 11..372 (372 unlabelled in the tree)
    tree = run(list(range(1, 11)) + list(range(373, 400)))
    idx = run(list(range(1, 11)) + list(range(372, 400)))
    out = D.agree_runs(tree, idx)
    kinds = {(c, k) for c, k, v in out}
    assert ('candidate_law_fault', 'numbering_gap') in kinds
    assert ('index_bug', 'index_only_gap') not in kinds
    assert ('parser_bug', 'tree_only_gap', '372') in out
    assert ('candidate_law_fault', 'numbering_gap', '11..371 (361 missing)') in out

def test_identical_gaps_are_one_candidate():
    t = run([1, 2, 5, 6])
    assert D.agree_runs(t, t) == [('candidate_law_fault', 'numbering_gap', '3'), ('candidate_law_fault', 'numbering_gap', '4')]

def test_index_only_gap():
    out = D.agree_runs(run([1, 2, 3, 4]), run([1, 4]))
    assert out == [('index_bug', 'index_only_gap', '2'), ('index_bug', 'index_only_gap', '3')]

def test_interval_ops():
    assert D.iv_sub([(1, 10)], [(3, 4), (8, 12)]) == [(1, 2), (5, 7)]
    assert D.iv_and([(1, 10), (20, 30)], [(5, 25)]) == [(5, 10), (20, 25)]
