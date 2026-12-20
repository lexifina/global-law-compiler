"""Land-prov routing is decided on the provision key shape: file keys go to the
file-name matcher, path keys do not (a run paired file keys with path keys)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "tluse"))
import run_diff2 as RD

FILE = [['1', 'file:us-sal/a/b.md', 0, 0, None]]
PATH = [['1', 'sec:1', 0, 0, None], ['2', 'sec:2', 0, 0, None]]

def test_file_keys_routed_by_file_name():
    assert RD.file_routed('glc-f-land-prov-2', FILE)
    assert RD.file_routed('glc-f-land-prov', FILE)

def test_path_keys_not_routed_by_file_name():
    assert not RD.file_routed('glc-f-land-prov', PATH)
    assert not RD.file_routed('glc-f-land-prov-2', PATH)

def test_other_jobs_and_empty_keys():
    assert not RD.file_routed('glc-f-gazette', FILE)
    assert not RD.file_routed('glc-f-land-prov', [['1', None, 0, 0, None]])
