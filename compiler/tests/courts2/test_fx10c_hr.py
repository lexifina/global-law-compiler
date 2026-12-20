"""FX10c (18 Dec 2026): R-HR triage of b9eb6681 (draws 7, 8, 10, 14, 17, 23, 24) and the FX10c seeded HR sample: a citation
broken across a blank line stays one sentence, a reasoning sub-heading is a heading, the closing block keeps signer
captions (letter-spaced or not) and a place-date without a comma as signature lines, the appeal notice and the
distribution list after them are notes, and a short running case number ("I Kž 158/91") between paragraphs is a note."""
from compiler.frontends.courts2 import common, rules_hr as hr

HEAD = ["REPUBLIKA HRVATSKA", "VRHOVNI SUD REPUBLIKE HRVATSKE", "Z A G R E B", "Broj: Rev 100/2010-2", "P R E S U D A",
        "Vrhovni sud Republike Hrvatske u vijeću sastavljenom od sudaca odlučio je o reviziji.", "p r e s u d i o  j e:",
        "Revizija se odbija.", "Obrazloženje"]


def seg(paras):
    data = "\n\n".join(HEAD + paras).encode()
    us, res = common.segment(data, hr, {"court_id": "hr-vsrh"})
    return us, res["labels"]


def kind_of(us, labels, start):
    (k,) = [lab[1] for u, lab in zip(us, labels) if u[2].startswith(start)]
    return k


def test_citation_cut_after_abbreviation_or_number_is_one_sentence():
    for a, b in (("Revident se poziva na odredbu iz čl. 23. st.", "3. ZPP-a."),
                 ("Revizija je podnesena u smislu odredbe čl. 385.a. st. 1. al.", "1. ZPP-a zbog pravnog pitanja."),
                 ("Zbog navedenih razloga a na temelju čl. 397. st. 3.", "ZKP trebalo je odlučiti kao u izreci."),
                 ("Presudom Općinskog suda u Vrbovcu od 19. svibnja", "2008., br. K-121/98, odbijen je zahtjev."),
                 ("Narodne novine, broj 105/04, 84/05,", "71/06, 110/07 i 152/08 – dalje: KZ, propisuju kaznu.")):
        us, labels = seg(["Prvi odlomak je završen.", a, b, "Revizija nije osnovana."])
        assert any(u[2].startswith(a) and u[2].rstrip().endswith(b) for u in us), (a, b)


def test_list_label_after_a_closed_sentence_is_not_joined():
    us, labels = seg(["Pitanja su sljedeća:", "1. Je li sud pravilno primijenio čl. 5. st. 1.?", "2. Je li sud pogriješio?"])
    assert any(u[2].startswith("2. Je li") for u in us)
    us, labels = seg(["Odluka se temelji na čl. 154. st. 1.", "II. O troškovima postupka odlučit će se kasnije."])
    assert any(u[2].startswith("II. O troškovima") for u in us)


def test_reasoning_sub_heading_is_a_heading_and_a_sentence_is_not():
    us, labels = seg(["Revizija tuženika djelomično nije osnovana.",
                      "U odnosu na reviziju tuženika glede dosuđene naknade neimovinske štete (iznos od 448.000,00 kn)",
                      "Obzirom da vrijednost predmeta spora prelazi 200.000,00 kn, revizija je dopuštena.",
                      "Na žalbu optuženika zbog odluke o kazni",
                      "Nije u pravu optuženik kada tvrdi da mu je kazna prestroga, jer je sud sve ocijenio."])
    assert kind_of(us, labels, "U odnosu na reviziju") == "heading"
    assert kind_of(us, labels, "Na žalbu optuženika") == "heading"
    assert kind_of(us, labels, "Obzirom da") == "paragraph"


def test_closing_block_spaced_caption_place_date_without_comma_and_appeal_notice():
    us, labels = seg(["Revizija nije osnovana.", "U Zagrebu 31. listopada 2008.", "S U D A C", "Ivan Horvat, v. r.",
                      "Pouka o pravnom lijeku:", "Protiv ovog rješenja žalba nije dopuštena."])
    assert kind_of(us, labels, "U Zagrebu 31.") == "signature"
    assert kind_of(us, labels, "S U D A C") == "signature"
    assert kind_of(us, labels, "Ivan Horvat") == "signature"
    assert kind_of(us, labels, "Pouka o pravnom") == "note"
    assert kind_of(us, labels, "Protiv ovog rješenja") == "note"


def test_short_running_case_number_between_paragraphs_is_a_note():
    us, labels = seg(["Žalba optuženika nije osnovana jer je sud", "I Kž 158/91", "pravilno utvrdio činjenice.",
                      "II-4-Kr 389/92", "Stoga je odlučeno kao u izreci."])
    assert kind_of(us, labels, "I Kž 158/91") == "note"
    assert kind_of(us, labels, "II-4-Kr 389/92") == "note"
