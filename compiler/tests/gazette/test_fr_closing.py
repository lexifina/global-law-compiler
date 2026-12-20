"""B1.7 #29, #8: the closing of a JORF text ('---', then 'Fait le/à ...' and the signatories) is not part of
the last article: the article ends before the separator and the closing is a signature node. Synthetic text in
the layout of JORF arrêté 2014-12-24 (no corpus access). Text after a closing that is not signature lines
stays in the article."""
from compiler.tests.gazette.test_adapter import bundle, rec, all_pass

HEAD = ("# Arrêté du 24 décembre 2014 relatif à un essai\n\n"
        "- Nature : Arrêté\n- Date du texte : 2014-12-24\n\n"
        "Le ministre de l'intérieur,\n\nVu le code ;\n\nArrête :\n\n"
        "## Article 1\n\nL'arrêté du 21 février 2012 susvisé est abrogé.\n\n"
        "## Article 2\n\nLe directeur est chargé de l'exécution du présent arrêté.\n\n")
SIGN = "---\n\nFait le 24 décembre 2014.\n\nLe ministre de l'intérieur,\n\nBernard Cazeneuve\n"


def _kinds(data):
    b, [(tid, st)] = bundle([(rec("2014-1", unit="2:fr-jo-r4", path="2014/12/arrete-2014-1.md"), data)])
    nodes = list(b.rows("node"))
    txt = lambda n: data[n["segments"][0][1]:n["segments"][0][2]].decode()
    return b, st, nodes, txt


def test_closing_is_signature():
    data = (HEAD + SIGN).encode()
    b, st, nodes, txt = _kinds(data)
    assert st["provisions"] == 2
    prov = [n for n in nodes if n["kind"] == "provision"]
    assert txt(prov[-1]).rstrip().endswith("présent arrêté.")
    sig = [n for n in nodes if n["kind"] == "signature"]
    assert len(sig) == 1 and txt(sig[0]).startswith("Fait le 24 décembre 2014.")
    assert txt(sig[0]).rstrip().endswith("Bernard Cazeneuve")
    all_pass(b)


def test_long_text_after_closing_stays():
    long = "Le texte annexé se lit comme suit et continue " * 6
    data = (HEAD + SIGN + "\n" + long + "\n").encode()
    b, st, nodes, txt = _kinds(data)
    assert not [n for n in nodes if n["kind"] == "signature"]
    prov = [n for n in nodes if n["kind"] == "provision"]
    assert "Bernard Cazeneuve" in txt(prov[-1])
    all_pass(b)


def test_closing_after_annex_is_signature():
    data = (HEAD + "## Annexe\n\nTABLEAU 1\n\nTotaux |\n\n71 395 450 |\n\n" + SIGN).encode()
    b, st, nodes, txt = _kinds(data)
    ann = [n for n in nodes if n["kind"] == "annex"]
    assert len(ann) == 1 and txt(ann[0]).rstrip().endswith("71 395 450 |")
    sig = [n for n in nodes if n["kind"] == "signature"]
    assert len(sig) == 1 and txt(sig[0]).startswith("Fait le")
    all_pass(b)
