"""Fixes from the B1 verification at d475ec4 (glc-verify4, 03:46Z): Portuguese article marks whose only
separator is the ordinal glyph ("Art. 1º As carreiras ...") open provisions, also right after the
preamble and a chapter heading; a heading or preamble node never holds a line-initial article mark."""
import re

from compiler.tests.repoact.test_verify3_fixes import nodes, kind

MARK = re.compile(r"^(?:Art\.|Artigo)\s?\d+", re.M)

# decreto 61.460/2022 (São Paulo) form: Art. 1º..9º with the glyph only, Art. 10. onwards with a dot
SP = ("---\ntitle: \"DECRETO Nº 1, DE 1 DE JANEIRO DE 2022\"\n---\n\nDECRETO Nº 1, DE 1 DE JANEIRO DE 2022\n\n"
      "Regulamenta a matéria.\n\nO PREFEITO, no uso das atribuições,\n\nD E C R E T A:\n\n"
      "CAPÍTULO I\n\nDISPOSIÇÕES PRELIMINARES\n\n"
      + "".join(f"Art. {i}º As regras do item {i} ficam definidas.\n\n" for i in range(1, 10))
      + "CAPÍTULO II\n\nDISPOSIÇÕES FINAIS\n\n"
      + "".join(f"Art. {i}. As regras do item {i} ficam definidas.\n\n" for i in range(10, 13)))


def _no_mark_outside_provisions(out):
    for k, t, _ in out:
        if k != "provision":
            assert not MARK.search(t), (k, t[:80])


def test_glyph_only_article_marks_open_provisions():
    out, st = nodes(SP)
    provs = kind(out, "provision")
    assert st["provisions"] == 12, st["provisions"]
    assert [p.split(" ", 2)[1] for p in provs] == [f"{i}º" for i in range(1, 10)] + [f"{i}." for i in range(10, 13)]
    _no_mark_outside_provisions(out)


def test_glyph_only_mark_needs_capital_word_negative():
    # adjacent negative: a wrapped reference "art. 8º deste decreto" in lower case continues the
    # provision and is not a new article
    t = SP.replace("Art. 3º As regras do item 3 ficam definidas.\n\n",
                   "Art. 3º As regras do item 3 seguem o\nart. 8º deste decreto.\n\n")
    out, st = nodes(t)
    assert st["provisions"] == 12, st["provisions"]
    assert any(p.startswith("Art. 3º") and "art. 8º deste" in p for p in kind(out, "provision"))


# portaria 064/2026 SEFAZ/MT form: a "## Art. 1º" heading over the provision's own "Art. 1º ..." line is ONE
# provision, not two overlapping ones
MT = ("---\ntitle: \"PORTARIA Nº 1/2026\"\n---\n\nPORTARIA Nº 1/2026\n\nO SECRETÁRIO, no uso das atribuições,\n\n"
      "RESOLVE:\n\n## Art. 1º\n\nArt. 1º Publicar a nota explicativa.\n\n## Art. 2º\n\n"
      "Art. 2º Esta portaria entra em vigor na data de sua publicação.\n\nCuiabá, 1 de janeiro de 2026.\n")


def test_md_heading_over_own_mark_line_is_one_provision():
    out, st = nodes(MT)
    assert st["provisions"] == 2, st["provisions"]
    provs = kind(out, "provision")
    assert provs[0].startswith("## Art. 1º") and "Art. 1º Publicar" in provs[0], provs


def test_md_heading_then_other_text_not_folded_negative():
    # adjacent negative: a heading followed by a different article's mark stays two provisions
    t = MT.replace("## Art. 2º\n\nArt. 2º", "## Art. 2º\n\nTexto do artigo.\n\nArt. 3º")
    out, st = nodes(t)
    assert st["provisions"] == 3, st["provisions"]
