"""Lost-text regression (S1 screen at 65d98ff6/7524234a, 276 FR documents): an annex that holds its printed
articles was widened over a section heading emitted beside it, so two nodes owned the same bytes (C03 sibling
overlap, C02 container words). Layout of the JORF arrêtés whose annex is split into 'Section 1', 'Section 2'."""
from compiler.tests.gazette.test_adapter import all_pass, bundle, rec
from compiler.frontends.gazette.adapter import as_text

JO = ("# Arrêté du 1er mars 2012 portant modification\n\n- Nature : Arrêté\n"
      "- Légifrance : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000000001\n\n"
      "Le ministre,\n\nArrête :\n\n## Article 1\n\nL'annexe est modifiée.\n\n"
      "## Article 2\n\nLe présent arrêté sera publié au Journal officiel de la République française.\n\n"
      "## Annexe\n\n### Article\n\nANNEXE\n\nMODIFICATIONS DU CAHIER DES CHARGES\n\n"
      "Article 1\n\nTexte du premier article.\n\n"
      "Section 1\n\nObligations en matière de gouvernance\n\n"
      "Article 2\n\nTexte du deuxième article.\n\n"
      "Section 2\n\nObligations en matière de gestion\n\n"
      "Article 3\n\nTexte du troisième article.\n").encode()


def test_annex_articles_never_overlap_a_sibling():
    b, _ = bundle([(rec("1", unit="2:fr-jo-r5", path="2012/03/arrete-2012-03-01-000001.md"), JO)])
    all_pass(b)                                   # C02 content model and C03 sibling overlap included
    data = as_text(JO)
    nodes = list(b.rows("node"))
    owned = {}
    kids = {}
    for n in nodes:
        kids.setdefault(n.get("parent_key"), []).append(n)
    for n in nodes:                               # own bytes: segments minus children; no byte twice
        ch = [(g[1], g[2]) for k in kids.get(n["node_key"], []) for g in k["segments"]]
        for g in n["segments"]:
            for x in range(g[1], g[2]):
                if not any(a <= x < z for a, z in ch) and data[x:x + 1].strip():
                    assert x not in owned, (x, n["kind"], owned[x])
                    owned[x] = n["kind"]
    text = [x for x in range(len(data)) if data[x:x + 1].strip()]
    assert set(text) <= set(owned) | set(range(0, data.index(b"Le ministre")))
