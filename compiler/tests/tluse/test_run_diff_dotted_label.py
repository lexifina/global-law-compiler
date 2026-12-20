"""A dotted section label ('1416.109', file sec-0109.md) agrees with its file: the
comparator must use the component that names the section, not the part number."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "tluse"))
import run_diff as R

def prov(label, f):
    return [label, 'file:' + f, 0, 0, None]

def idx(f):
    return (None, ('sec', f), 'x/' + f)

def test_land_label_dotted():
    assert R.land_label('1416.109', 109)[0] == 109
    assert R.land_label('§ 1416.109', 109)[0] == 109
    assert R.land_label('3.1', 1)[0] == 1
    assert R.land_label('12', 12)[0] == 12
    assert R.land_label(None, 5) is None

def test_land_label_real_mismatch_kept():
    assert R.land_label('1', 7)[0] == 1          # title number read as label
    assert R.land_label('1416.200', 109)[0] == 1416

def test_land_no_false_mismatch_or_gap():
    files = ['sec-0108.md', 'sec-0109.md', 'sec-0110.md']
    provs = [prov(None, files[0]), prov('1416.109', files[1]), prov(None, files[2])]
    out = R.land(provs, [idx(f) for f in files], None)
    kinds = {k for _, k, _ in out}
    assert 'label_file_mismatch' not in kinds
    assert 'tree_only_gap' not in kinds and 'tree_only_out_of_order' not in kinds

def test_land_real_mismatch_still_reported():
    files = ['sec-0001.md', 'sec-0002.md']
    provs = [prov('1', files[0]), prov('1', files[1])]
    out = R.land(provs, [idx(f) for f in files], None)
    assert any(k == 'label_file_mismatch' for _, k, _ in out)
