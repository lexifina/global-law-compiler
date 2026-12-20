"""Structural boundaries in dedicated and ordinary UTF-8 provision members."""
from _lp_util import build, kind, text


def test_firma_can_carry_an_annex_separate_from_the_signature():
    sig = "Se certifica el acuerdo (última publicación)."
    extra = "ANEXO 1\n\n“Metodología de evaluación”\nCAPÍTULO I\nÁmbito."
    body = "Artículo 1º—Objeto."
    out = build({"articulo-1.md": body.encode(), "firma.md": (sig+"\n\n"+extra).encode()}, 1, unit="2:cr-gaceta")
    assert [text(out, n) for n in kind(out, "signature")] == [sig]
    assert [text(out, n) for n in kind(out, "annex")] == [extra]
    assert [text(out, n) for n in kind(out, "provision")] == [body]


def test_annex_belongs_outside_labelled_article_before_keying():
    body = "Artículo 1º—Ámbito de aplicación."
    extra = "ANEXO I\nRÉGIMEN DE INSCRIPCIÓN\nDatos."
    out = build({"articulo-1.md": (body+"\n\n"+extra).encode()}, 1, unit="s:ar-b")
    assert [text(out, n) for n in kind(out, "provision")] == [body]
    assert [text(out, n) for n in kind(out, "annex")] == [extra]


def test_cited_annex_or_insertion_stays_in_article():
    a = "Artículo 1º—El acuerdo confirma lo siguiente:\n“Texto.\nANEXO I\nDATOS”"
    b = "Artículo 2º—Efectos.\nAnexo I del acuerdo anterior queda vigente."
    out = build({"articulo-1.md": a.encode(), "articulo-2.md": b.encode()}, 2, unit="s:ar-b")
    assert not kind(out, "annex")
    assert [text(out, n) for n in kind(out, "provision")] == [a, b]
