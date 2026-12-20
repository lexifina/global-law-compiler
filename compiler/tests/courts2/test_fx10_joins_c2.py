"""FX10 (18 Dec 2026): one sentence the held text breaks stays one node (V13 BR footer, V14 TR-1, HR-1, HR-2, HR-3).
Layouts follow br-tst/br-tst-1006611d15da574aac, tr-danistay/tr-danistay-17282000, hr-vsrh/00c9cfe88812fdc9d63bdc1a068f2911."""
from compiler.frontends.courts2 import common, rules_br_tst as br, rules_hr as hr, rules_tr as tr

HR_HEAD = ["REPUBLIKA HRVATSKA", "VRHOVNI SUD REPUBLIKE HRVATSKE", "Z A G R E B", "Broj: I Kr 362/1990-3",
           "P R E S U D A", "Vrhovni sud Republike Hrvatske u vijeću sastavljenom od sudaca odlučio je o zahtjevu."]


def seg(court, rules, text):
    data = text.encode()
    us, res = common.segment(data, rules, {"court_id": court})
    return data, us, res["labels"]


def test_hr_running_case_number_is_furniture_and_the_paragraph_continues():
    text = "\n\n".join(HR_HEAD + ["r i j e š i o  j e", "Zahtjev se odbija.", "Obrazloženje",
                                 "Okrivljeni je osudjen na jedinstvenu", "I Kr 362/1990-3",
                                 "kaznu zatvora u trajanju od dvije godine.", "Zahtjev nije osnovan."])
    data, us, labels = seg("hr-vsrh", hr, text)
    (p,) = [u for u in us if u[2].startswith("Okrivljeni")]
    assert len(p) == 4 and [data[a:b].decode() for a, b in p[3]] == ["Okrivljeni je osudjen na jedinstvenu",
                                                                     "kaznu zatvora u trajanju od dvije godine."]
    i = us.index(p)
    assert us[i + 1][2] == "I Kr 362/1990-3" and labels[i + 1][0] == labels[i][0] and not any(
        u[2].startswith("kaznu") for u in us)


def test_hr_capital_operative_verb_joins_its_sentence():
    text = "\n\n".join(HR_HEAD + ["r i j e š i o  j e", "Prihvaća se zahtjev i primjenom čl. 42. KZH,",
                                 "IZVANREDNO UBLAŽAVA", "na jedinstvenu kaznu zatvora od jedne godine.", "Obrazloženje",
                                 "Zahtjev je osnovan."])
    data, us, labels = seg("hr-vsrh", hr, text)
    (p,) = [u for u in us if u[2].startswith("Prihvaća")]
    assert p[2].endswith("na jedinstvenu kaznu zatvora od jedne godine.") and "IZVANREDNO UBLAŽAVA" in p[2]


def test_hr_list_items_and_sentence_ends_stay_apart():
    text = "\n\n".join(HR_HEAD + ["r i j e š i o  j e", "Zahtjev se odbija.", "Obrazloženje", "Okrivljeni prigovara",
                                 "a) da je presuda nezakonita,", "b) da je kazna prestroga.", "Prigovor nije osnovan."])
    data, us, labels = seg("hr-vsrh", hr, text)
    assert any(u[2] == "a) da je presuda nezakonita," for u in us) and any(u[2] == "Okrivljeni prigovara" for u in us)


def test_br_verification_footer_does_not_cut_the_sentence():
    foot = ("Este documento pode ser acessado no endereço eletrônico http://www.tst.jus.br/validador sob código "
            "1006611D15DA574AAC.")
    text = ("A C Ó R D Ã O\n(1ª Turma)\nV O T O\n1-CONHECIMENTO\nSatisfeitos os pressupostos extrínsecos de "
            "admissibilidade, conforme v. acórdão\n" + foot + "\npublicado em 06/06/2025.\nCONHEÇO do agravo.\n")
    data, us, labels = seg("br-tst", br, text)
    (p,) = [u for u in us if u[2].startswith("Satisfeitos")]
    assert len(p) == 4 and data[p[3][1][0]:p[3][1][1]] == b"publicado em 06/06/2025."
    assert us[us.index(p) + 1][2] == foot


def test_tr_hard_wrap_joins_the_sentence():
    text = ("T.C.\nD A N I Ş T A Y\nBEŞİNCİ DAİRE\nEsas No : 1989/1\nKarar No : 1989/2\n\nKARAR\n\n"
            "Kanunun 3. maddesinde belediyelerin bütçelerinin ayrı ayrı yüzde birini\n"
            "beden terbiyesi ve spor faaliyetleri için tahsis edecekleri hükme bağlanmıştır.\n\n"
            "Bu nedenle itirazın reddine karar verildi.\n")
    data, us, labels = seg("tr-danistay", tr, text)
    assert not any(u[2].startswith("beden terbiyesi") for u in us)
    assert any(u[2].endswith("hükme bağlanmıştır.") and "yüzde birini" in u[2] for u in us)


def test_br_ementa_capitals_run_broken_at_a_line_joins():
    text = ("PROCESSO Nº TST-RR-1000-10.2020.5.01.0001\n\nA C Ó R D Ã O\n\n(1ª Turma)\n\n"
            "RECURSO DE REVISTA. RESPONSABILIDADE SUBSIDIÁRIA. ENTE PÚBLICO. TEMA 1.118 DA TABELA DE REPERCUSSÃO\n\n"
            "GERAL DO SUPREMO TRIBUNAL FEDERAL. Reconhecida a transcendência política da causa.\n\n"
            "Vistos, relatados e discutidos estes autos.\n\nV O T O\n\nConheço do recurso.\n")
    data, us, labels = seg("br-tst", br, text)
    assert any("REPERCUSSÃO\n\nGERAL DO SUPREMO" in u[2] for u in us)
    assert any(u[2] == "A C Ó R D Ã O" for u in us)


def test_tr_suffix_after_a_wrapped_name_joins():
    text = ("T.C.\nD A N I Ş T A Y\nBEŞİNCİ DAİRE\nEsas No : 2020/1\nKarar No : 2020/2\n\nKARAR\n\n"
            "Olayda, Mekansal Planlar Yapım Yönetmeliği\n'nin 5. maddesi uygulanmıştır.\n\n"
            "Bu nedenle itirazın reddine karar verildi.\n")
    data, us, labels = seg("tr-danistay", tr, text)
    assert any(u[2].endswith("uygulanmıştır.") and "Yönetmeliği" in u[2] for u in us)


def test_tr_party_role_label_over_two_header_lines_is_one_unit():
    text = ("T.C.\nD A N I Ş T A Y\nONUNCU DAİRE\nEsas No : 2014/1\nKarar No : 2015/2\n\n"
            "KARAR DÜZELTME İSTEMİNDE\nBULUNAN (DAVALI) : ... Bakanlığı\n\nKARŞI TARAF (DAVACI) : ...\n\n"
            "İSTEMİN ÖZETİ : Danıştay Onuncu Dairesinin kararının düzeltilmesi istenmektedir.\n\n"
            "Bu nedenle istemin reddine karar verildi.\n")
    data, us, labels = seg("tr-danistay", tr, text)
    assert any(u[2].startswith("KARAR DÜZELTME İSTEMİNDE\nBULUNAN (DAVALI)") for u in us)
    assert not any(u[2] == "KARAR DÜZELTME İSTEMİNDE" for u in us)


def test_hr_number_announced_at_a_line_end_joins_the_number():
    text = "\n\n".join(HR_HEAD + ["r i j e š i o  j e", "Zahtjev se odbija.", "Obrazloženje",
                                 "Presudom Općinskog suda u Zagrebu od 12. veljače 2001. godine, broj:",
                                 "P-994/95 odbijen je tužbeni zahtjev.", "Zahtjev nije osnovan."])
    data, us, labels = seg("hr-vsrh", hr, text)
    assert any(u[2].endswith("odbijen je tužbeni zahtjev.") and "broj:" in u[2] for u in us)


def test_hr_triage1_date_and_hanging_word_continue_but_a_spaced_caption_does_not():
    text = "\n\n".join(HR_HEAD + ["Odluka je donesena na sjednici održanoj dana 21. srpnja 2003. godine, a pravomoćna je od 18.",
                                 "1. 2003. godine.", "Zahtjev je podnesen prema", "ZPP-u kao izvanredni pravni lijek.",
                                 "Tužitelj je zastupan po odvjetniku N. S.,", "r i j e š i o  j e :",
                                 "Zahtjev se odbija.", "Obrazloženje", "Zahtjev nije osnovan."])
    data, us, labels = seg("hr-vsrh", hr, text)
    assert any("od 18.\n\n1. 2003. godine." in u[2] for u in us)
    assert any("prema\n\nZPP-u kao" in u[2] for u in us)
    assert not any("N. S.,\n\nr i j e" in u[2] for u in us)


def test_tr_party_name_on_the_next_header_line_joins_and_party_line_is_no_heading():
    text = ("T.C.\nD A N I Ş T A Y\nDOKUZUNCU DAİRE\nEsas No : 2014/1\nKarar No : 2015/2\n\n"
            "TEMYİZ EDEN (DAVALI) : ... Vergi Dairesi Başkanlığı\n(... Vergi Dairesi Müdürlüğü)\n\n"
            "KARŞI TARAF (DAVACI) : ...\n\nİSTEMİN ÖZETİ : Vergi Mahkemesinin kararının bozulması istenmektedir.\n\n"
            "Bu nedenle istemin reddine karar verildi.\n")
    data, us, labels = seg("tr-danistay", tr, text)
    assert any(u[2].endswith("Başkanlığı\n(... Vergi Dairesi Müdürlüğü)") for u in us)
    assert not any(l == ("header", "heading") and "(DAVA" in u[2] for u, l in zip(us, labels))


def test_hr_closing_block_after_the_place_date_line_is_signature():
    text = "\n\n".join(HR_HEAD + ["r i j e š i o  j e :", "Zahtjev se odbija.", "Obrazloženje", "Zahtjev nije osnovan.",
                                 "Zagreb, 10. rujna 2024.", "Predsjednik vijeća:", "dr. Ivo Grbin, v.r.",
                                 "Dokument je elektronički potpisan:", "VRHOVNI SUD REPUBLIKE HRVATSKE, C=HR"])
    data, us, labels = seg("hr-vsrh", hr, text)
    kinds = {u[2]: l[1] for u, l in zip(us, labels)}
    assert kinds["Zagreb, 10. rujna 2024."] == "signature" and kinds["Predsjednik vijeća:"] == "signature"
    assert kinds["Zahtjev nije osnovan."] == "paragraph"
