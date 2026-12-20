"""An index act whose only rows are short whole-text placeholders ('This section is
not printed ... Repealed by ...') against a tree with no provisions is not a
provision-count fault (repo-act gen6, us-in: 5,588 acts)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "tluse"))
import run_diff2 as RD

IR_TEXT = [(1, ['text'], None, None, 'a.md', None)]
IR_SPLIT = [(1, ['sec:1'], None, '1.', 'a.md', None)]
US_IN = ("This section is not printed in the Indiana Code 2025. Its chapter or article is printed as:\n"
         "Chapter 3.1. Repealed\nRepealed by P.L.242-2025, SEC.8.")

def test_us_in_not_printed_row():
    assert RD.index_placeholder(IR_TEXT, [], [US_IN])

def test_reserved_row():
    assert RD.index_placeholder(IR_TEXT, [], ["[Reserved]"])

def test_operative_text_stays_reported():
    assert not RD.index_placeholder(IR_TEXT, [], ["The board shall meet each month."])

def test_long_text_mentioning_repeal_stays_reported():
    assert not RD.index_placeholder(IR_TEXT, [], ["Section 4 is repealed and replaced. " * 20])

def test_tree_with_provisions_not_affected():
    assert not RD.index_placeholder(IR_TEXT, [['1.', 'sec:1', '', 0, 1]], [US_IN])

def test_split_index_not_affected():
    assert not RD.index_placeholder(IR_SPLIT, [], [US_IN])
    assert not RD.index_placeholder([], [], [US_IN])

def test_missing_text_not_affected():
    assert not RD.index_placeholder(IR_TEXT, [], [None])

def test_us_in_not_printed_with_long_note():
    t = ("This section is not printed in the Indiana Code 2020. Its chapter or article is printed as:\n"
         "Chapter 3. Repealed\nNote: This repeal of chapter effective 4-1-2020. See also preceding version "
         "of IC 20-33-3-7 amended by P.L.92-2020, SEC.77, effective 3-18-2020 until 4-1-2020, and " * 2)
    assert len(t) > 400
    assert RD.index_placeholder(IR_TEXT, [], [t])
