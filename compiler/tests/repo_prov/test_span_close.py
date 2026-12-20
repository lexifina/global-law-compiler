import re
import pytest

from compiler.frontends.common.span_close import close_span, split_extent, unowned


def cut_words(text, **kw):
    data = text.encode("utf-8")
    cut, why = close_span(data, 0, len(data), **kw)
    return data[:cut].decode("utf-8"), why


# Patterns from the B1.7 evidence of 16 Dec (verifier spot checks), one per family.
CASES = [
    # f-scripts, JP: Article 51 ran through the chapter heading into Article 52
    ("第五十一条　本文。\n\n第七章　雑則\n\n第五十二条　次条。\n", "第五十一条　本文。\n", "heading"),
    # repo-prov, MZ: art-087 took the next SUBSECÇÃO III heading
    ("Artigo 87\nTexto do artigo.\nSUBSECÇÃO III\nDisposições finais\n", "Artigo 87\nTexto do artigo.\n", "heading"),
    # land-prov-2, CR: articulo-46 took CAPÍTULO VIII
    ("Artículo 46.- Texto.\nCAPÍTULO VIII\nDe las sanciones\n", "Artículo 46.- Texto.\n", "heading"),
    # repo-act, US-KY: sec:3 absorbed History and Addendum
    ("Section 3. Text of the section.\nHistory: 2019 c. 4.\nAddendum: note\n", "Section 3. Text of the section.\n", "trailing"),
    # repo-act, TR: GEÇİCİ MADDE left in art:22
    ("MADDE 22 – Metin.\nGEÇİCİ MADDE 1 – Geçici metin.\n", "MADDE 22 – Metin.\n", "trailing"),
    # gazette, FR: Art 6 absorbed ANNEXE; Art 3 absorbed "Fait le" and the signatures
    ("Art. 6. - Texte.\nANNEXE\nTableau\n", "Art. 6. - Texte.\n", "trailing"),
    ("Art. 3. - Texte.\n\nFait le 3 mars 2026.\nLe Premier ministre\n", "Art. 3. - Texte.\n", "trailing"),
    # gazette, FR: title:iv absorbed Chapitre Ier
    ("TITRE IV\nDispositions\nChapitre Ier\nArt. 9. - Texte.\n", "TITRE IV\nDispositions\n", "heading"),
    # f-scripts, JP: supplementary provisions
    ("第九十条　本文。\n附　則\n（施行期日）\n", "第九十条　本文。\n", "trailing"),
    # MX: transitional articles
    ("Artículo 12.- Texto.\nTRANSITORIOS\nPrimero.- Vigencia.\n", "Artículo 12.- Texto.\n", "trailing"),
]


@pytest.mark.parametrize("text,own,why", CASES)
def test_evidence_patterns(text, own, why):
    assert cut_words(text) == (own, why)


def test_caption_binds_forward():
    # f-scripts, RS: Члан 32 took the caption Документација of Члан 33
    text = "Члан 32.\nТекст члана.\nДокументација\nЧлан 33.\nТекст.\n"
    own, why = cut_words(text, next_label=r"Члан\s+\d+")
    assert own == "Члан 32.\nТекст члана.\n" and why == "caption"


def test_sentence_line_is_not_a_caption():
    text = "Члан 32.\nТекст члана.\nЧлан 33.\n"
    assert cut_words(text, next_label=r"Члан\s+\d+") == (text, None)


def test_own_label_line_never_cut():
    text = "CHAPTER 3\nText.\n"
    assert cut_words(text) == (text, None)


def test_sentence_starting_with_heading_word_not_cut():
    text = "Section 4. Text\nChapter 3 of the Act applies to all persons named in it,\nand more.\n"
    assert cut_words(text) == (text, None)


def test_word_boundary_on_trailing():
    text = "Section 5. Text\nHistorycal is not History.\n"
    assert cut_words(text) == (text, None)


def test_no_match_keeps_extent():
    text = "Article 1\nText one.\nText two.\n"
    assert cut_words(text) == (text, None)


def test_offsets_inside_buffer_and_split_covers_extent():
    pre = b"xx\n"
    body = "Art. 6. - Texte.\nANNEXE\nT\n".encode()
    data = pre + body + b"tail"
    a, e = len(pre), len(pre) + len(body)
    own, rest, why = split_extent(data, a, e)
    assert why == "trailing" and own[0] == a and rest[1] == e and own[1] == rest[0]
    assert data[own[0]:own[1]] + data[rest[0]:rest[1]] == body


def test_family_patterns_override_defaults():
    text = "§ 4\nText.\nAbschnitt 2\n"
    assert cut_words(text) == (text, None)
    assert cut_words(text, headings=[r"Abschnitt\s+\d+"]) == ("§ 4\nText.\n", "heading")
    assert cut_words(text, headings=[re.compile(r"Abschnitt")])[1] == "heading"


def test_spanish_closing_formula_is_trailing():
    # repo-prov, AR decrees: closing formula and signatures after the last article
    text = "ARTÍCULO 4.- Texto.\nDado en Buenos Aires, a 3 de marzo.\nFIRMA\n"
    assert cut_words(text) == ("ARTÍCULO 4.- Texto.\n", "trailing")


def test_vietnamese_article_as_next_label():
    # gazette, VN: Điều N collapsed into the previous article; the family passes its heading
    text = "Điều 3. Phạm vi\nNội dung.\nĐiều 4. Đối tượng\nNội dung.\n"
    own, why = cut_words(text, headings=[r"Điều\s+\d+\."])
    assert own == "Điều 3. Phạm vi\nNội dung.\n" and why == "heading"


def test_unowned_reports_tail_and_inner_gaps():
    assert unowned(0, 100, [(0, 40), (50, 80)]) == [(40, 50), (80, 100)]
    assert unowned(0, 10, [(0, 5), (3, 10)]) == []
    assert unowned(10, 20, []) == [(10, 20)]
    assert unowned(0, 10, [(-5, 2), (8, 30)]) == [(2, 8)]
