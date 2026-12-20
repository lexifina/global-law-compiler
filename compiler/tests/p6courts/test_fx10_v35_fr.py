"""FX10 (18 Dec 2026): V35 FR classes at 869ac4ca. C1 points printed without a space ("1.Selon"), one missed number;
C2 older ground and rubric captions on their own line, a first ground closing a joinder line; C3 orders with no
procedure or reasons caption (rectification, rabat, péremption)."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "compiler" / "frontends"))
from p6courts import adapter  # noqa: E402


def lay(text):
    addresses = {}
    data, method, basis, units, groups, s = adapter.layout("fr-cass", text.encode(), "text/plain", addresses)
    return [(sec, k, units[i][2], addresses.get(i, (None,))[0]) for sec, lst in groups for i, k in lst]


def test_c1_points_without_space_and_a_missed_number_keep_labels():
    t = ("Faits et procédure\n\n1.Selon l'arrêt attaqué, la société a licencié M. X.\n\n2. Il a saisi le juge.\n\n"
         "Examen du moyen\n\n3. Le moyen est recevable.\n\nmaintenant le texte d'un point sans numéro.\n\n"
         "5.Selon le second texte, la demande est fondée.\n\n6. Dès lors la cassation est encourue.\n\n"
         "PAR CES MOTIFS, la Cour :\n\nCASSE et ANNULE l'arrêt ;\n")
    labels = [r[3] for r in lay(t) if r[3]]
    assert labels == ["1.", "2.", "3.", "5.", "6."]


def test_c2_enumerated_ground_captions_open_the_reasons_as_headings():
    t = ("AU NOM DU PEUPLE FRANCAIS\n\nStatuant sur le pourvoi formé par :\n\n- X... Paul, contre l'arrêt de la cour.\n\n"
         "Vu les mémoires produits ;\n\nI) Sur le pourvoi formé contre l'arrêt civil ;\n\n"
         "Attendu que le pourvoi est irrecevable ;\n\nII) Sur le pourvoi formé contre l'arrêt pénal ;\n\n"
         "1) Sur le moyen de cassation tiré de ce que le ministère public aurait requis une peine inférieure ;\n\n"
         "Attendu que le moyen est inopérant ;\n\n"
         "Sur le premier moyen de cassation, pris de la violation des articles 249 et 593 du Code de procédure pénale ;\n\n"
         "\"en ce que l'arrêt attaqué a été rendu par une cour irrégulièrement composée ;\n\n"
         "Attendu que le moyen doit être écarté ;\n\nPAR CES MOTIFS :\n\nREJETTE le pourvoi ;\n")
    rows = lay(t)
    heads = [r[2] for r in rows if r[1] == "heading" and r[0] == "reasoning"]
    assert heads[:4] == ["I) Sur le pourvoi formé contre l'arrêt civil ;", "II) Sur le pourvoi formé contre l'arrêt pénal ;",
                         "1) Sur le moyen de cassation tiré de ce que le ministère public aurait requis une peine inférieure ;",
                         "Sur le premier moyen de cassation, pris de la violation des articles 249 et 593 du Code de procédure pénale ;"]
    assert not any(r[0] == "facts" and r[2].startswith("I)") for r in rows)


def test_c2_first_ground_closing_a_joinder_line_opens_the_reasons():
    t = ("VU LEUR CONNEXITE, JOINT LES POURVOIS N° 80-10.979 ET N° 80-11.366, SUR LE PREMIER MOYEN DU POURVOI N° 80-11.366 :\n\n"
         "ATTENDU QU'IL RESULTE DE L'ARRET ATTAQUE QUE LA SOCIETE A EXERCE SON DROIT ;\n\n"
         "PAR CES MOTIFS, CASSE ET ANNULE L'ARRET ;\n")
    rows = lay(t)
    assert rows[0][2].startswith("VU LEUR CONNEXITE") and rows[0][0] != "reasoning"
    assert rows[1][0] == "reasoning" and rows[1][2].startswith("SUR LE PREMIER MOYEN")


def test_c3_order_without_captions_gets_reasons_and_operative():
    t = ("LA COUR DE CASSATION, CHAMBRE CRIMINELLE, a rendu l'arrêt suivant :\n\nN° 60019\n\nJL3\n12 OCTOBRE 2021\n\n"
         "ORDONNANCE DE LA COUR DE CASSATION, CHAMBRE CRIMINELLE, DU 12 OCTOBRE 2021\n\n"
         "M. X a formé une requête en rabat d'arrêt.\n\n1. L'arrêt de la chambre criminelle a déclaré non admis son pourvoi.\n\n"
         "2. L'erreur alléguée ne relève pas de la catégorie des erreurs matérielles.\n\n"
         "EN CONSÉQUENCE, la requête est rejetée ;\n")
    rows = lay(t)
    assert [r[3] for r in rows if r[3]] == ["1.", "2."]
    assert {r[0] for r in rows} == {"header", "reasoning", "operative_part"}
    assert rows[-1][0] == "operative_part"
