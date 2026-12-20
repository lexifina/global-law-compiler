"""B1.7 FR 565132: a JORF publishing decree prints the published agreement after its last article under an empty
'## Article' head ('## Article' / 'ACCORD ENTRE LE GOUVERNEMENT ...'). The agreement is an annex of the decree,
not part of Article 2; its own 'Article 1er' lines stay inside the annex."""
from compiler.tests.gazette.test_adapter import rec, bundle, all_pass       # noqa: E402

FR = ("---\ntitle: Décret portant publication de l'accord\nlanguage: fr\n---\n"
      "Le Président de la République,\n\nDécrète :\n\n"
      "## Article 1\n\nL'accord entre la France et le Pays, signé le 8 avril 2010, sera publié au Journal officiel.\n\n"
      "## Article 2\n\nLe Premier ministre est chargé de l'exécution du présent décret, qui sera publié au Journal officiel.\n\n"
      "## Article\n\nACCORD ENTRE LE GOUVERNEMENT DE LA RÉPUBLIQUE FRANÇAISE ET LE GOUVERNEMENT DU PAYS\n\n"
      "Article 1er\n\nObjet\n\nLe présent accord définit les principes de la coopération.\n\n"
      "Article 2\n\nLe présent accord entre en vigueur le jour de sa signature.\n\n"
      "Fait à Bangui le 8 avril 2010.\n")
NOT = ("---\ntitle: Arrêté\nlanguage: fr\n---\nLe ministre,\n\nArrête :\n\n"
       "## Article 1\n\nLe taux est fixé à 2 %.\n\n## Article\n\nPar dérogation, le taux est de 1 %.\n")


def prov(b, kind):
    return [r for r in b.rows("node") if r["kind"] == kind]


def test_published_agreement_after_empty_article_head_is_annex():
    b, [(tid, st)] = bundle([(rec("fr565132", unit="2:fr-jo"), FR.encode())])
    p = prov(b, "provision")
    assert [x["ext"]["path"][-1] for x in p] == ["art:1", "art:2"]
    a = prov(b, "annex")
    assert len(a) == 1
    all_pass(b)


def test_empty_article_head_with_plain_text_stays():
    b, [(tid, st)] = bundle([(rec("frnot", unit="2:fr-jo"), NOT.encode())])
    assert not prov(b, "annex")
    all_pass(b)
