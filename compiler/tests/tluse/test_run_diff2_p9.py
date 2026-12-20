"""p9-lang trees: the act comes from inst (index_act is None); be keys are bare numbers,
ch keys 'art:N' and 'preamble' (index spelling 'praeambel')."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "tluse"))
import run_diff2 as RD

def test_locate_p9():
    r = {'inst': {'jur': 'BE', 'act': 'loi/x/1995/1'}, 'index_act': None}
    assert RD.locate('glc-p9-lang', r) == ('', 'be', 'loi/x/1995/1')
    assert RD.locate('glc-p9-lang', {'inst': {}}) is None

def test_compact_p9_keys():
    r = {'provs': [['1', '1', 0, 0, None], ['Art. 2', 'art:2', 0, 0, None], ['', 'preamble', 0, 0, None]]}
    ks = [p[1] for p in RD.compact('glc-p9-lang', r)]
    assert ks == ['art:1', 'art:2', 'praeambel']
