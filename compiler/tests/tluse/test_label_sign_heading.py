"""fi (Finlex): the flat index keeps the paragraph sign of a label line '1 §' as the
heading '§'. That is an index fault, not a heading the tree lost."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "tluse"))
import run_diff2 as RD

def test_sign_only():
    for h in ['§', '§.', ' § ', '§§', 'Art.']:
        assert RD.label_sign_heading(h), h

def test_real_headings():
    for h in ['Voimaantulo', '§ Voimaantulo', 'Soveltamisala', 'Section 3 Definitions', '', None]:
        assert not RD.label_sign_heading(h), h


def test_hungarian_cikk_sign():
    for h in ['Cikk', 'CIKK', 'cikk']:
        assert RD.label_sign_heading(h, '1.'), h


def test_table_punctuation():
    for h in ['|', ' | ', '.', '--']:
        assert RD.label_sign_heading(h, 'S13R'), h


def test_label_repeated_as_heading():
    assert RD.label_sign_heading('المادة الثانية', 'المادة الثانية')
    assert RD.label_sign_heading('§ 3', '§ 3')
    assert not RD.label_sign_heading('Účel opatření', '§ 1')
    assert not RD.label_sign_heading('Definice pojmů', None)
