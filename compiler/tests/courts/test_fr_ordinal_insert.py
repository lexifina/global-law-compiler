"""FLAG-40184: French ordinal 1er followed by a Latin insertion (1erbis, 1er bis) or an inserted number (1er/2) is read whole."""
import pytest
from compiler.frontends.courts.families import fam_fr

def fr(t): return [m.group(0) for m in fam_fr.leg.finditer(t)]

@pytest.mark.parametrize("tok", ["article 1erbis", "article 1er bis", "article 1erSepties", "article 1er ter",
                                 "article 1er/2", "article 1er bis/2", "article 12/3", "article L. 2-1/4"])
def test_fr_ordinal_insert_whole(tok):
    assert fr("« " + tok + " ».") == [tok]

@pytest.mark.parametrize("t,want", [
    ("article 1er du code civil, alinéa 2", "article 1er du code civil"),
    ("selon l'article 29K, alinéa", "article 29K"),
    ("article 1er bisque", "article 1er"),          # a word, not a suffix
    ("article 1er/2a", "article 1er"),              # number with letters after the slash: not an inserted number
    ("article 1er/ 2", "article 1er"),
])
def test_fr_ordinal_insert_negatives(t, want):
    assert fr(t)[0] == want
