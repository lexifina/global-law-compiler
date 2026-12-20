"""An index act held as one whole-text row against a tree split into keyed
provisions is a granularity difference, not a fault (repo-act gen6, us-ks/us-ct/fi)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "tluse"))
import run_diff2 as RD

IR_TEXT = [(1, ['text'], None, None, 'a.md', None)]
IR_SPLIT = [(1, ['reg:1-1-1'], None, '1-1-1.', 'a.md', None)]
TREE_KEYED = [['1-1-1.', 'reg:1-1-1', '', 0, 1]]
TREE_TEXT = [[None, 'text', '', 0, 0]]

def test_index_whole_text_vs_keyed_tree():
    assert RD.index_whole_text(IR_TEXT, TREE_KEYED)

def test_both_whole_text_compared_normally():
    assert not RD.index_whole_text(IR_TEXT, TREE_TEXT)

def test_split_index_compared_normally():
    assert not RD.index_whole_text(IR_SPLIT, TREE_KEYED)
    assert not RD.index_whole_text([], TREE_KEYED)
