"""Brazilian municipal acts whose article marks are "Art. 1º. Fica" (glyph, full stop, capital; São Paulo
decreto 42.950/2003) or "Art. 1º - Fica" with a first sentence over 80 characters (São Paulo lei, Passagem
Ondina Alves de Oliveira): each mark opens a provision (marker screen of B1 c6f58a0, 18 collapsed leaves)."""
from compiler.tests.repoact.test_verify3_fixes import nodes, kind

HEAD = ("---\ntitle: \"DECRETO Nº 1, DE 5 DE MARÇO DE 2003\"\n---\n\nDECRETO Nº 1, DE 5 DE MARÇO DE 2003\n\n"
        "Revoga o Decreto n° 8.138.\nA PREFEITA do Município, no uso das atribuições,\nDECRETA:\n")
LONG = "em todos os seus termos, o Decreto n° 8.138, de 7 de abril de 1969, que permitiu o uso da área municipal."


def _labels(t):
    out, st = nodes(t)
    return st["provisions"], [p.split(" ", 2)[1] for p in kind(out, "provision")]


def test_glyph_full_stop_capital():
    t = HEAD + f"Art. 1º. Fica revogado, {LONG}\nArt. 2º. Este decreto entrará em vigor na data de sua publicação.\n"
    n, labels = _labels(t)
    assert n == 2 and labels == ["1º.", "2º."], (n, labels)


def test_glyph_space_dash_long_first_sentence():
    t = HEAD + f"Art. 1º - Fica denominado o logradouro, {LONG}\n\nArt. 2º - As despesas correrão por conta, {LONG}\n\n" \
               "Art. 3º - Esta lei entrará em vigor na data de sua publicação.\n"
    n, labels = _labels(t)
    assert n == 3 and labels == ["1º", "2º", "3º"], (n, labels)


def test_lowercase_after_glyph_full_stop_is_reference():
    # adjacent negative: "art. 1º. do" wrapped in lower case continues the provision
    t = HEAD + f"Art. 1º. Fica revogado o disposto no\nart. 1º. do Decreto 8.138, {LONG}\nArt. 2º. Este decreto entra em vigor.\n"
    n, _ = _labels(t)
    assert n == 2, n
