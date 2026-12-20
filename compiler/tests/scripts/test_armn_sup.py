"""Armenian article numbers with a superscript (Հոդված 7¹) and dotted annex numbers (Հավելված 17.83).

Lines are copied from /data/lint/corpora/armenia-law (code/1961/id-5/7.1.md, 23.2.md) and the am index label_raw.
The superscript is the inserted-article mark; it maps to art:7_1 like the Georgian and Cyrillic rules.
"""
import pytest

from scripts import hook

CASES = [
    ("Հոդված 7¹. ԾԱՆՐ ՀԱՆՑԱԳՈՐԾՈՒԹՅՈՒՆ ՀԱՍԿԱՑՈՒԹՅՈՒՆԸ", "provision", "art", "7_1"),
    ("Հոդված 23². ՊԱՅՄԱՆԱԿԱՆՈՐԵՆ ԱԶԱՏԱԶՐԿՄԱՆ", "provision", "art", "23_2"),
    ("Հոդված 12.1. Կիրառման ոլորտը", "provision", "art", "12.1"),
    ("Հոդված 7. Հողի հարկի պարտավորությունը", "provision", "art", "7"),
    ("Հավելված 17.83", "annex", "ann", "17.83"),
    ("Հավելված 1", "annex", "ann", "1"),
]


@pytest.mark.parametrize("line,kind,step,label", CASES)
def test_armn(line, kind, step, label):
    lab = hook.designation("hy-Armn/1", line)
    assert lab is not None
    assert (lab.kind, lab.step, lab.label) == (kind, step, label)


def test_armn_sup_not_cross_script():
    assert hook.designation("hy-Armn/1", "Статья 7¹") is None


SPACED = [
    ("Գ Լ ՈՒ Խ 4", "division", "chp", "4"),
    ("Գ Լ ՈՒ Խ IV", "division", "chp", "iv"),
    ("Գ Լ ՈՒ Խ 6.", "division", "chp", "6"),
    ("Բ Ա Ժ Ի Ն 15", "division", "pt", "15"),
]


@pytest.mark.parametrize("line,kind,step,label", SPACED)
def test_armn_spaced(line, kind, step, label):
    lab = hook.designation("hy-Armn/1", line)
    assert lab is not None and (lab.kind, lab.step, lab.label) == (kind, step, label)


def test_armn_spaced_needs_number():
    assert hook.designation("hy-Armn/1", "Կ Ա Ն Ո Ն Ա Գ Ի Ր Ք") is None
