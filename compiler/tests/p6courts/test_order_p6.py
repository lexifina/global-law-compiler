"""FLAG-20199: operative parts of held decisions whose dispositive is an order, an opinion or a resolution (P6 courts)."""
import unittest

from compiler.frontends.p6courts import rules

PAD_FR = "Faits et procédure\n" + "1. Le demandeur a formé une demande dont le texte est reproduit ci-après pour mémoire.\n" * 12


def ops(text, court_rules):
    """Operative spans as (start text, segment) for each operative_part."""
    return [text[s:s + 60] for k, s, e, m in rules.segment(text, court_rules) if k == "operative"]


class FrenchOpinions(unittest.TestCase):
    def test_answer_to_question(self):
        t = PAD_FR + "7. Dès lors, il convient de répondre à la question posée que l'article s'applique.\n" \
            "Ainsi fait et jugé par la Cour de cassation, chambre criminelle.\n"
        o = ops(t, rules.FR)
        self.assertEqual(len(o), 1)
        self.assertTrue(o[0].startswith("7. Dès lors, il convient de répondre"), o)

    def test_transmission_of_opinion(self):
        t = PAD_FR + "8. Il y a lieu d'ordonner la transmission du dossier et du présent avis à la première chambre civile.\n" \
            "Ainsi fait et jugé par la Cour de cassation, chambre criminelle.\n"
        o = ops(t, rules.FR)
        self.assertEqual(len(o), 1)
        self.assertTrue(o[0].startswith("8. Il y a lieu d'ordonner la transmission"), o)

    def test_rectifying_judgment(self):
        t = "LA COUR DE CASSATION, PREMIÈRE CHAMBRE CIVILE, a rendu l'arrêt suivant :\n" \
            "Vu la requête en rectification d'erreur matérielle ;\n" \
            "DIT que mention du dispositif sera transcrite en marge ou à la suite de l'arrêt rectifié ;\n" \
            "Ainsi fait et jugé par la Cour de cassation, première chambre civile.\n"
        o = ops(t, rules.FR)
        self.assertEqual(len(o), 1)
        self.assertTrue(o[0].startswith("DIT que mention du dispositif"), o)

    def test_dit_que_inside_reasons_is_not_operative(self):
        t = "LA COUR a rendu l'arrêt suivant :\nAttendu que l'arrêt attaqué\n" \
            "Dit que la demande est irrecevable ;\nqu'en statuant ainsi la cour d'appel a violé le texte.\n"
        self.assertEqual(ops(t, rules.FR), [])

    def test_no_dispositive_text_stays_without_operative(self):
        t = "LA COUR DE CASSATION, CHAMBRE SOCIALE, a rendu l'arrêt suivant :\n" \
            "La chambre sociale, composée des conseillers précités, après en avoir délibéré conformément à la loi, " \
            "a rendu le présent arrêt.\nAinsi fait et jugé par la Cour de cassation, chambre sociale.\n"
        self.assertEqual(ops(t, rules.FR), [])


class PolishOrders(unittest.TestCase):
    HEAD = "SENTENCJA\nNaczelny Sąd Administracyjny w składzie: Przewodniczący Sędzia NSA A. B. po rozpoznaniu w dniu " \
           "10 maja 2023 r. na posiedzeniu niejawnym sprawy ze skargi kasacyjnej X. Y. postanawia: "

    def test_refer_to_hearing(self):
        t = self.HEAD.replace("postanawia: ", "") + "1. skierować sprawę na rozprawę, 2. wezwać strony do stawiennictwa.\n"
        o = ops(t, rules.PL)
        self.assertEqual(len(o), 1)
        self.assertTrue(o[0].startswith("1. skierować sprawę na rozprawę"), o)

    def test_existing_formula_still_first(self):
        t = self.HEAD + "1. skierować sprawę na rozprawę.\n"
        o = ops(t, rules.PL)
        self.assertEqual(len(o), 1)
        self.assertTrue(o[0].startswith("postanawia:"), o)

    def test_resume_and_join(self):
        for word in ("podjąć zawieszone postępowanie", "połączyć do łącznego rozpoznania sprawę II GSK 1/23"):
            t = self.HEAD.replace("postanawia: ", "") + word + ".\n"
            o = ops(t, rules.PL)
            self.assertEqual(len(o), 1, word)
            self.assertTrue(o[0].startswith(word.split(" ")[0]), o)

    def test_resolution_with_text(self):
        t = "SENTENCJA\nNaczelny Sąd Administracyjny w składzie siedmiu sędziów po rozpoznaniu zagadnienia prawnego " \
            "podjął następującą uchwałę: Przepis art. 1 ustawy ma zastosowanie do opłat.\nUZASADNIENIE\nUzasadnienie.\n"
        o = ops(t, rules.PL)
        self.assertEqual(len(o), 1)
        self.assertTrue(o[0].startswith("podjął następującą uchwałę:"), o)

    def test_resolution_formula_without_text(self):
        t = "SENTENCJA\nNaczelny Sąd Administracyjny w składzie siedmiu sędziów po rozpoznaniu zagadnienia prawnego " \
            "podjął następującą uchwałę:\nUZASADNIENIE\nUzasadnienie.\n"
        self.assertEqual(ops(t, rules.PL), [])

    def test_order_word_in_reasons_is_not_operative(self):
        t = "SENTENCJA\nWyrok.\nUZASADNIENIE\nSąd postanowił następnie skierować sprawę na rozprawę.\n"
        self.assertEqual(ops(t, rules.PL), [])


if __name__ == "__main__":
    unittest.main()
