"""FLAG-20165 / FLAG-20178: locators keep ordinals and suffixes that distinguish provisions and
instruments (1er, 29K, 338za, věta první, Sb.m.s., CPCivil), and end on a whole token."""
import pytest
from compiler.frontends.courts.families import fam_cz, fam_fr, fam_pt


@pytest.mark.parametrize("text", ["Article 1er", "articles 1er et 29K", "article L. 761-1",
                                  "article 1649 septies F", "article 8-a", "article 209-I"])
def test_fr_locator_kept_whole(text):
    m = fam_fr.leg.search(text + ", record")
    assert m and m.group() == text, (text, m and m.group())


def test_fr_ref_span_starts_with_whole_list():
    m = fam_fr.leg.search("vu les articles 1er et 29K de la loi")
    assert m and m.group().startswith("articles 1er et 29K")


def test_fr_no_glued_word():
    m = fam_fr.leg.search("article 12xyz")
    assert m and m.group() == "article 12"


@pytest.mark.parametrize("text", ["§ 338za", "§ 338a", "§ 694 věta první", "§ 694 odst. 1",
                                  "č. 96/2001 Sb.m.s.", "č. 96/2001 Sb.", "§ 241a odst. 2 písm. b)"])
def test_cz_fullmatch(text):
    assert fam_cz.leg.fullmatch(text), text


def test_cz_no_partial_word():
    m = fam_cz.leg.search("§ 694 věta prvníx")
    assert m and m.group() == "§ 694"


@pytest.mark.parametrize("name", ["CPC", "CPCI", "CPCivil", "CPC61", "CRP", "CPP", "CC"])
def test_pt_identifier_suffixes(name):
    text = "artigo 176 do " + name
    m = fam_pt.leg.search(text + ", record")
    assert m and m.group() == text, (name, m and m.group())


# FLAG-20185: CZ "věta prvá" and FR "article 75- I" kept whole; prose and punctuation negatives.
def test_cz_first_sentence_prva():
    from compiler.frontends.courts.families.fam_cz import leg
    assert leg.fullmatch('§ 243a odst. 1 věta prvá o.s.ř.')
    assert leg.fullmatch('§ 243a odst. 1 věta prvé')
    m = leg.search('podle § 12 věta prvák, dále')
    assert m and m.group() == '§ 12', m.group()


def test_fr_separated_roman():
    from compiler.frontends.courts.families.fam_fr import leg
    for text, want in (('article 75- I applicable', 'article 75- I'),
                       ('article 75- II. Le juge', 'article 75- II'),
                       ('article 75-I, et', 'article 75-I'),
                       ('article 12- Il en résulte', 'article 12'),
                       ('article 12- Vu la loi', 'article 12'),
                       ('article 12 - I ', 'article 12'),
                       ('article 12-  I', 'article 12')):
        m = leg.match(text)
        assert m and m.group() == want, (text, m and m.group())
