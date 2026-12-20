"""Locator boundaries (FLAG-20177): a legislation span never ends inside a token."""
from compiler.frontends.p6courts import cites


def _spans(court, text):
    return [text[a:b] for a, b, _, kind, _ in cites.find(court, text) if kind == "legislation"]


def test_de_ff_kept():
    assert _spans("de-bverwg", "§§ 3 ff. VwGO und § 113 Abs. 5 Satz 1 VwGO") == ["§§ 3 ff. VwGO", "§ 113 Abs. 5 Satz 1 VwGO"]


def test_de_f_and_genitive_law():
    assert _spans("de-bverwg", "§ 4 f. BImSchG") == ["§ 4 f. BImSchG"]
    assert _spans("de-bverwg", "§ 2 Abs. 1 des Aufenthaltsgesetzes") == ["§ 2 Abs. 1 des Aufenthaltsgesetzes"]


def test_fr_ordinal_alinea_not_member():
    assert _spans("fr-cass", "articles 485, 2e alinéa, du code pénal") == ["articles 485"]


def test_fr_code_at_end_of_text():
    assert _spans("fr-cass", "article 1er du code civil") == ["article 1er du code civil"]


def test_pl_lit_letter():
    assert _spans("pl-nsa", "art. 145 § 1 pkt 1 lit. a p.p.s.a.") == ["art. 145 § 1 pkt 1 lit. a p.p.s.a."]


def test_no_span_ends_inside_a_word():
    for court, text in [("fr-cass", "articles 485 et 486 alinéa 2"), ("pl-nsa", "art. 15zzs4 ust. 2"),
                        ("de-bverwg", "§ 2 Betäubungsmittelgesetz"), ("nl-hr", "artikel 6:162 BW")]:
        for a, b, *_ in cites.find(court, text):
            assert not (text[b - 1:b].isalnum() and text[b:b + 1].isalnum()), (court, text[a:b])
