"""FLAG-40175 (French Latin insertion suffixes read whole) and FLAG-40171 (German authority after a deep hanging indent)."""
import pytest
from compiler.frontends.courts.families import fam_fr, fam_de

def fr(t): return [m.group(0) for m in fam_fr.leg.finditer(t)]
def de(t): return [m.group(0) for m in fam_de.leg.finditer(t)]

@pytest.mark.parametrize("w", ["bis","ter","quater","nonies","novies","decies","undecies","duodecies","terdecies",
    "quaterdecies","quindecies","sexdecies","septdecies","octodecies","novodecies","vicies"])
def test_fr_suffix_attached_and_spaced(w):
    assert fr("selon l'article 4" + w + " du code général des impôts")[0].startswith("article 4" + w)
    assert fr("selon l'article 4 " + w + ", alinéa")[0] == "article 4 " + w

def test_fr_suffix_case_and_prefix():
    assert fr("Article L. 123-4 Undecies du code")[0].startswith("Article L. 123-4 Undecies")
    assert fr("article 1649 quaterdecies F du CGI")[0].startswith("article 1649 quaterdecies F")

@pytest.mark.parametrize("t,want", [
    ("article 4 decembre", "article 4"),     # a word, not a suffix
    ("article 4 vicieux", "article 4"),
    ("article 4 terme", "article 4"),
    ("article 4undecimo", None),             # unknown attached word: not read as a known suffix
])
def test_fr_negatives(t, want):
    s = fr(t)
    if want is None:
        assert not s or s[0] != "article 4undecies"
    else:
        assert s[0] == want

def test_de_deep_hanging_indent():
    t = "Art. 3 Abs. 1\n" + " " * 14 + "GG ist verletzt"
    assert de(t)[0] == "Art. 3 Abs. 1\n" + " " * 14 + "GG"
    t = "§ 5 Abs. 1\n" + " " * 16 + "BGB gilt"
    assert de(t)[0].endswith("BGB")

def test_de_indent_limits():
    assert de("Art. 3 Abs. 1\n" + " " * 17 + "GG")[0] == "Art. 3 Abs. 1"   # deeper than 16: not joined
    assert de("Art. 3 Abs. 1\n\n  GG")[0] == "Art. 3 Abs. 1"                # a blank line ends the chain
    assert de("Art. 3 Abs. 1 GG")[0] == "Art. 3 Abs. 1 GG"
    s = de("Art. 2 Abs. 1\n" + " " * 14 + "Art. 1 Abs. 1 GG")
    assert s[0] == "Art. 2 Abs. 1" and "Art. 1 Abs. 1 GG" in s

def test_de_deep_indent_subdivision_is_chain_not_authority():
    t = "§ 349\n" + " " * 15 + "Abs. 2\n" + " " * 15 + "StPO verworfen"
    assert de(t)[0] == t[:-len(" verworfen")]
    t = "Art. 5 Abs. 2\n" + " " * 14 + "Buchst. a VO"
    assert de(t)[0] == t
    for w in ("Abs", "Buchst", "Nr", "UAbs", "S"):
        assert not de("§ 1 " + w)[0].endswith(w)

def test_de_subdivision_without_stop():
    assert de("§ 286 Abs 2 StGB verwirklicht")[0] == "§ 286 Abs 2 StGB"
    assert de("§ 244 Abs 4\nSatz 2 Halbs 2 StPO - ")[0] == "§ 244 Abs 4\nSatz 2 Halbs 2 StPO"
    assert de("§§ 225, 340 Abs 2 würde")[0] == "§§ 225, 340 Abs 2"
    assert de("§ 5 Nr 3 BGB")[0] == "§ 5 Nr 3 BGB"
    assert de("§ 5 Absatz 3 BGB")[0] == "§ 5 Absatz 3 BGB"
