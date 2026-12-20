"""Official ids are stated only where the K05 check reads them (gen4 at cc98dc5: 135 NL, 13 FR held)."""
import unittest

from compiler.frontends.p6courts import run
from compiler.tests.p6courts.test_docket_p6 import ids_of


NL_XML = ('<?xml version="1.0" encoding="utf-8"?>\n<open-rechtspraak xmlns:rdf=\"http://www.w3.org/1999/02/22-rdf-syntax-ns#\" xmlns:rdfs=\"http://www.w3.org/2000/01/rdf-schema#\" xmlns:dcterms=\"http://purl.org/dc/terms/\" xmlns:psi=\"http://psi.rechtspraak.nl/\">\n<rdf:RDF><rdf:Description>'
          '<dcterms:identifier>ECLI:NL:HR:2009:BI1248</dcterms:identifier>'
          '<psi:zaaknummer rdfs:label="Zaaknr">43049</psi:zaaknummer></rdf:Description></rdf:RDF>\n'
          '<uitspraak id="ECLI:NL:HR:2009:BI1248:DOC"><para>HOGE RAAD DER NEDERLANDEN</para>'
          '<para>Arrest</para><para>1. Het geding in feitelijke instanties</para>'
          '<para>De Hoge Raad verklaart het beroep ongegrond.</para></uitspraak>\n</open-rechtspraak>\n')


def nl_ids(number, xml):
    rec = run.record("nl-hr", dict(decision_id="fixture", file="fixture.xml", case_number=number,
                                   official_identifier="ECLI:NL:HR:2009:BI1248", source="Fobbe"))
    out = {}
    run.adapter.emit(out, run.idkeys, "sample", rec, xml.encode())
    return out["decision"][0]["official_ids"]


class K05IdsP6(unittest.TestCase):
    def test_fr_no_identity_region(self):
        # a short copy with no header and no body node has no identity region: no docket is stated
        t = "LA COUR DE CASSATION, CHAMBRE CRIMINELLE, a rendu l'arrêt suivant :\n\nN° T 19-80.546 D\n\nN° 10279\n"
        self.assertEqual([x for x in ids_of("fr-cass", "19-80546", t) if x[0] == "docket"], [])

    def test_fr_head_still_taken(self):
        ids = ids_of("fr-cass", "94-11108", "Sur le pourvoi n° 94-11.108 ;\n\nAttendu que la cour")
        self.assertEqual([x for x in ids if x[0] == "docket"], [["docket", "94-11.108"]])

    def test_nl_zaaknummer_markup_only_not_taken(self):
        ids = nl_ids("43049", NL_XML)
        self.assertNotIn(["docket", "43049"], ids)
        self.assertIn(["ecli", "ECLI:NL:HR:2009:BI1248"], ids)


if __name__ == "__main__":
    unittest.main()
