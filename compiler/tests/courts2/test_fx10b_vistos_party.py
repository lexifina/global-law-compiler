"""FX10b (18 Dec 2026): BR Vistos sentence printed one piece per line is one paragraph (TRIAGE1 476fe95d
br-vistos-relatados-e-discutidos-sentence); TR counsel lists and numbered party names over several header lines are one
party element, a VEKİLİ line is never a heading (CLS1 TR-party-name-continuation / TR-party-line-heading at e34ff1f3).
Layouts follow br-tst/tst-doc-15552cbec69d, tst-doc-155dd396b609 and tr-danistay-835941400, -737631700."""
from compiler.frontends.courts2 import common, rules_br_tst as br, rules_tr as tr

BR_HEAD = ["A C Ó R D Ã O", "(4ª Turma)", "RECURSO DE REVISTA. ADMINISTRAÇÃO PÚBLICA. RESPONSABILIDADE SUBSIDIÁRIA."]


def seg(court, rules, text):
    data = text.encode()
    us, res = common.segment(data, rules, {"court_id": court})
    return data, us, res["labels"]


def test_br_vistos_sentence_is_one_paragraph_up_to_its_stop():
    text = "\n\n".join(BR_HEAD + [
        "Vistos, relatados e discutidos estes autos de", "Agravo em Agravo de Instrumento em Recurso de Revista",
        "nº TST-", "Ag-AIRR - 0010182-43.2024.5.03.0148", ", em que é AGRAVANTE", "COMPANHIA TECIDOS SANTANENSE",
        "e é AGRAVADO", "VENTURA SOUZA SILVA e FORTE'S SEGURANÇA E VIGILÂNCIA LTDA.", ".", "R E L A T Ó R I O",
        "Contra o despacho deste Relator, a parte interpõe agravo.", "É o relatório."])
    data, us, labels = seg("br-tst", br, text)
    (v,) = [u for u in us if u[2].startswith("Vistos")]
    assert v[2].endswith("LTDA.\n\n.") and "COMPANHIA TECIDOS SANTANENSE" in v[2]
    i = us.index(v)
    assert us[i + 1][2] == "R E L A T Ó R I O"
    assert not any(u[2].startswith(("Ag-AIRR", ", em que", "e é AGRAVADO")) for u in us)


def test_br_vistos_stops_at_prose_after_the_last_party():
    text = "\n\n".join(BR_HEAD + [
        "Vistos, relatados e discutidos estes autos de Recurso de Revista n°", "TST-RR-5843-55.2010.5.15.0000",
        ", em que é Recorrente", "FAZENDA PÚBLICA DO ESTADO DE SÃO PAULO", "e Recorrido", "SAP BRASIL LTDA.",
        "Trata-se de recurso de revista interposto pelo ente público.", "É o relatório."])
    data, us, labels = seg("br-tst", br, text)
    (v,) = [u for u in us if u[2].startswith("Vistos")]
    assert v[2].endswith("SAP BRASIL LTDA.") and us[us.index(v) + 1][2].startswith("Trata-se")


TR_HEAD = ["T.C.", "D A N I Ş T A Y", "DÖRDÜNCÜ DAİRE", "Esas No : 2021/1", "Karar No : 2022/2"]


def test_tr_counsel_list_and_numbered_party_name_are_one_element_each():
    text = "\n".join(TR_HEAD + [
        "TEMYİZ EDEN (DAVACI) : … Anonim Şirketi", "VEKİLLERİ : Av. …", "Av. …", "Av. …",
        "KARŞI TARAF (DAVALILAR) : 1- … Bakanlığı", "2- … Vergi Dairesi Başkanlığı", "( … Vergi Dairesi Müdürlüğü)",
        "İSTEMİN KONUSU : Vergi mahkemesi kararının temyizen incelenerek bozulması istenilmektedir."])
    data, us, labels = seg("tr-danistay", tr, text)
    (v,) = [u for u in us if u[2].startswith("VEKİLLERİ")]
    assert v[2].count("Av.") == 3 and labels[us.index(v)][1] != "heading"
    (p,) = [u for u in us if u[2].startswith("2- ")]
    assert p[2].endswith("Müdürlüğü)")


def test_tr_new_party_after_counsel_stays_apart():
    text = "\n".join(TR_HEAD + [
        "TEMYİZ EDEN (DAVACI) : …", "VEKİLİ : Av. …", "II- (DAVALI) … Büyükşehir Belediye Başkanlığı",
        "İSTEMİN KONUSU : Kararın bozulması istenilmektedir."])
    data, us, labels = seg("tr-danistay", tr, text)
    assert any(u[2] == "VEKİLİ : Av. …" for u in us) and any(u[2].startswith("II- (DAVALI)") for u in us)
