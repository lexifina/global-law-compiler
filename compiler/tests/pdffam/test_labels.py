"""Label grammar regressions and near-miss controls (pdffam-labels)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from compiler.frontends.pdffam.labels import classify
from compiler.frontends.pdffam import adapter


def test_bab_is_chapter_both_cases():                       # FLAG-10151
    for chapter in ("BAB I", "Bab I", "BAB II", "Bab XIV"):
        assert classify(chapter + " KETENTUAN UMUM")[:2] == ("division", 4), chapter
        assert classify(chapter)[:2] == ("division", 4), chapter


def test_pasal_stays_provision():
    for p in ("Pasal 1", "PASAL 1", "Pasal 12A", "Pasal 3"):
        assert classify(p)[:2] == ("provision", None), p


def test_bab_near_misses():
    assert classify("Bab ini mengatur ketentuan umum.") is None   # word without a number is body text
    assert classify("Babak 1 dimulai") is None                    # longer word, not the label
    assert classify("bab I ketentuan umum") is None               # no case folding: lower-case is not a label


def test_other_profiles_unchanged():
    assert classify("CHAPTER I")[:2] == ("division", 4)
    assert classify("Article 1")[:2] == ("provision", None)
    assert classify("Artículo 5")[:2] == ("provision", None)
    assert classify("Seksyen 2")[:2] == ("provision", None)
    assert classify("TÍTULO II")[:2] == ("division", 3)


def test_bab_tree_ancestry():
    text = "BAB I\nKETENTUAN UMUM\nPasal 1\nDalam undang-undang ini.\nPasal 2\nCukup jelas.\nBab II\nPENUTUP\nPasal 3\nBerlaku.\n".encode()
    root, _ = adapter.build(text, [[1, 0, len(text)]])
    divs = [c for c in root.children if c.kind == "division"]
    assert [d.label for d in divs] == ["BAB I", "Bab II"]
    provs = [[c.label for c in d.children if c.kind == "provision"] for d in divs]
    assert provs == [["Pasal 1", "Pasal 2"], ["Pasal 3"]]


if __name__ == "__main__":
    bad = 0
    for k, f in sorted(globals().items()):
        if k.startswith("test_") and callable(f):
            try:
                f(); print("ok  ", k)
            except Exception as e:
                bad += 1; print("FAIL", k, repr(e)[:300])
    sys.exit(1 if bad else 0)
