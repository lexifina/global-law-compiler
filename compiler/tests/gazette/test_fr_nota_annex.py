"""B1.3 (W3, 18 Dec): a 'Nota.' at the end of a JORF annex is a note of that annex; a following
letter-spaced caption ('A N N E X E I I') opens the next annex instead of running on inside the note.
Layout of JORF arrete-2007-03-05-275487 (shortened)."""
from compiler.tests.gazette.test_adapter import bundle, rec, all_pass

JO = ("# Arrêté du 5 mars 2007 fixant les modalités des épreuves\n\n"
      "- Nature : Arrêté\n- Date du texte : 2007-03-05\n"
      "- Légifrance : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000275487\n\n"
      "Le ministre de la santé,\n\nArrête :\n\n"
      "### Article 1\n\nLes épreuves sont organisées chaque année.\n\n"
      "### Article 2\n\nLe présent arrêté sera publié au Journal officiel de la République française.\n\n"
      "## Article Annexe\n\nA N N E X E I\n\nDEMANDE DE CANDIDATURE AUX ÉPREUVES\n\n"
      "Tout dossier incomplet à la date de clôture des inscriptions est irrecevable.\n\n"
      "Nota. - Les informations recueillies font l'objet d'un traitement informatique.\n\n"
      "A N N E X E I I\n\nLISTE DES TEXTES RÉGLEMENTAIRES DÉFINISSANT LES PROGRAMMES DES ÉPREUVES\n\n"
      "Médecin : arrêté du 1er janvier 2005.\n\n"
      "---\n\nFait à Paris, le 5 mars 2007.\n").encode()


def test_spaced_annex_after_nota_opens_next_annex():
    b, _ = bundle([(rec("275487", unit="2:fr-jo-r3", path="2007/03/arrete-2007-03-05-275487.md"), JO)])
    nodes = list(b.rows("node"))
    at = JO.index("A N N E X E I I".encode())
    own = [n["kind"] for n in nodes if n["kind"] != "instrument"
           and any(g[1] <= at < g[2] for g in n["segments"])]
    assert own and set(own) <= {"annex", "heading"}, own
    nota = JO.index("Nota.".encode())
    for n in nodes:
        if n["kind"] == "note" and any(g[1] <= nota < g[2] for g in n["segments"]):
            assert all(g[2] <= at for g in n["segments"]), n["segments"]
    all_pass(b)
