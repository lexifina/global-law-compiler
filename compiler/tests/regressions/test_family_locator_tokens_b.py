"""FLAG-20178: preserve suffixes distinguishing provisions and instruments."""


def test_cz_multiletter_provision():
    from compiler.frontends.courts.families.fam_cz import leg
    assert leg.fullmatch('§ 338za')


def test_cz_ordinal_word():
    from compiler.frontends.courts.families.fam_cz import leg
    assert leg.fullmatch('§ 694 věta první')


def test_cz_collection_suffix():
    from compiler.frontends.courts.families.fam_cz import leg
    assert leg.fullmatch('č. 96/2001 Sb.m.s.')


def test_pt_identifier_suffixes():
    from compiler.frontends.courts.families.fam_pt import leg
    for name in ('CPC', 'CPCI', 'CPCivil', 'CPC61'):
        text = 'artigo 176 do ' + name
        match = leg.search(text + ', record')
        assert match and match.group() == text, name


def test_cz_ordinary_control():
    from compiler.frontends.courts.families.fam_cz import leg
    assert leg.fullmatch('§ 694 odst. 1')


def test_fr_article_list_boundaries():
    from compiler.frontends.courts.families.fam_fr import leg
    for locator in ('Article 1er', 'articles 1er et 29K', 'article 1649 septies F', 'article 1'):
        match = leg.search('Vu les ' + locator + ' applicables ;')
        assert match and match.group() == locator, locator


def test_cz_first_sentence_variant():
    from compiler.frontends.courts.families.fam_cz import leg
    assert leg.fullmatch('§ 243a odst. 1 věta prvá o.s.ř.')


def test_fr_separated_roman():
    from compiler.frontends.courts.families.fam_fr import leg
    text = 'article 75- I'
    assert leg.match(text + ' applicable').group() == text
