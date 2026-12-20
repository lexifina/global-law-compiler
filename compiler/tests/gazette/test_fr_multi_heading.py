"""B1.7 #10: when several divisions open at the same point (Titre then Chapitre Ier), each one keeps its own
heading line, and "Ier" reads as number 1. Synthetic text in the layout of JORF loi 2019-1461 (no corpus access)."""
from compiler.tests.gazette.test_adapter import bundle, rec, all_pass

JO = ("# LOI n° 2019-1 du 1 janvier 2019 relative à un essai (1)\n\n"
      "- Nature : Loi\n- Numéro : 2019-1\n- Date du texte : 2019-01-01\n\n"
      "L'Assemblée nationale et le Sénat ont adopté,\n\n"
      "Le Président de la République promulgue la loi dont la teneur suit :\n\n"
      "## Titre IER : DISPOSITIONS GÉNÉRALES\n\n"
      "### Chapitre Ier : Le pacte de gouvernance\n\n"
      "#### Article 1\n\nLe code est ainsi modifié.\n\n"
      "#### Article 2\n\nLe même code est complété.\n\n"
      "## Titre II : DISPOSITIONS DIVERSES\n\n"
      "### Chapitre Ier : Les élus\n\n"
      "#### Article 3\n\nLa loi est modifiée.\n\n"
      "### Chapitre II : Les communes\n\n"
      "#### Article 4\n\nLa présente loi entre en vigueur le 1er mars 2019.\n").encode()


def test_each_opened_division_has_own_heading():
    b, [(tid, st)] = bundle([(rec("2019-1", unit="2:fr-jo-r5", path="2019/01/loi-2019-1.md"), JO)])
    nodes = list(b.rows("node"))
    by_key = {n["node_key"]: n for n in nodes}
    divs = [n for n in nodes if n["kind"] == "division"]
    heads = [n for n in nodes if n["kind"] == "heading" and by_key[n["parent_key"]]["kind"] == "division"]
    assert st["provisions"] == 4 and len(divs) == 5
    text = {n["node_key"]: JO[n["segments"][0][1]:n["segments"][0][2]].decode() for n in heads}
    owners = {}
    for n in heads:
        owners.setdefault(n["parent_key"], []).append(text[n["node_key"]])
    for d in divs:                                       # one heading per division, its own line
        h = owners.get(d["node_key"], [])
        assert len(h) == 1, (d["segments"], h)
        assert h[0].lstrip("# ").startswith(("Titre", "Chapitre")), h
        assert "\n" not in h[0].strip()
    chap = [d for d in divs if owners[d["node_key"]][0].lstrip("# ").startswith("Chapitre Ier")]
    assert len(chap) == 2
    for d in chap:                                       # a chapter nests in its title
        assert by_key[d["parent_key"]]["kind"] == "division"
    all_pass(b)
